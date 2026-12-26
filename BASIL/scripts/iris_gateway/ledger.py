"""Private gateway state. Provision one durable database per installation."""
import re
import hashlib
import sqlite3
import time
from contextlib import closing, contextmanager
from pathlib import Path


class Ledger:
    """One writer at a time. A timeout leaves a reservation until reconciliation."""

    def __init__(self, path: str | Path, *, max_per_hour=4, max_per_day=12):
        if not 1 <= max_per_hour <= max_per_day <= 12:
            raise ValueError("invalid limits")
        self.path = Path(path)
        self.limits = (max_per_hour, max_per_day)
        with self._transaction() as db:
            db.execute("CREATE TABLE IF NOT EXISTS config (id INTEGER PRIMARY KEY, enabled INTEGER, generation INTEGER)")
            db.execute("CREATE TABLE IF NOT EXISTS requests "
                       "(digest TEXT PRIMARY KEY, reserved REAL NOT NULL, remote_id TEXT UNIQUE)")
            db.execute("CREATE TABLE IF NOT EXISTS grant_events "
                       "(grant_hash TEXT PRIMARY KEY, digest TEXT NOT NULL, generation INTEGER NOT NULL, "
                       "reserved REAL NOT NULL, confirmed REAL, remote_id TEXT UNIQUE)")
            db.execute("CREATE TABLE IF NOT EXISTS consumed_grants "
                       "(grant_hash TEXT PRIMARY KEY, generation INTEGER NOT NULL)")
            db.execute("CREATE TABLE IF NOT EXISTS audit (at REAL NOT NULL, action TEXT NOT NULL)")
            db.execute("CREATE TABLE IF NOT EXISTS used (nonce TEXT PRIMARY KEY)")
            db.execute("INSERT OR IGNORE INTO config VALUES (1,0,0)")

    @contextmanager
    def _transaction(self):
        with closing(sqlite3.connect(self.path, timeout=5)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            yield db

    def _switch(self, enabled):
        with self._transaction() as db:
            db.execute("UPDATE config SET enabled=?, generation=generation+1 WHERE id=1", (enabled,))
            db.execute("INSERT INTO audit VALUES (?,?)", (time.time(), "enable" if enabled else "suspend"))

    def suspend(self):
        self._switch(False)

    def enable(self):
        self._switch(True)

    @staticmethod
    def _check(db):
        if db.execute("SELECT enabled FROM config WHERE id=1").fetchone() != (1,):
            raise PermissionError("suspended")

    def check(self):
        with self._transaction() as db:
            self._check(db)

    def _generation(self, db, expected):
        self._check(db)
        require_current = db.execute("SELECT generation FROM config WHERE id=1").fetchone()
        if type(expected) is not int or require_current != (expected,):
            raise PermissionError("stale grant")

    def consume(self, nonce, generation):
        if not isinstance(nonce, str) or not re.fullmatch("[0-9a-f]{64}", nonce):
            raise PermissionError("invalid grant")
        with self._transaction() as db:
            self._generation(db, generation)
            key = hashlib.sha256(nonce.encode()).hexdigest()
            if db.execute("SELECT 1 FROM used WHERE nonce IN (?,?)", (nonce, key)).fetchone():
                raise PermissionError("consumed grant")
            if db.execute("INSERT OR IGNORE INTO used VALUES (?)", (key,)).rowcount != 1:
                raise PermissionError("consumed grant")

            db.execute("INSERT INTO consumed_grants VALUES (?,?)", (key, generation))

    @contextmanager
    def outbound(self, generation):
        # Serialize dispatch with suspension. The broker must bound its I/O timeout.
        with self._transaction() as db:
            self._generation(db, generation)
            yield

    def charge(self):
        """Bound all upstream calls, including public reads and failed requests."""
        with self._transaction() as db:
            self._check(db)
            now = time.time()
            count, = db.execute("SELECT COUNT(*) FROM audit WHERE action='call' AND at>=?",
                                (now - 60,)).fetchone()
            if count >= 30:
                raise PermissionError("request rate limit")
            db.execute("INSERT INTO audit VALUES (?, 'call')", (now,))

    def reserve(self, digest: str, *, nonce=None):
        if not isinstance(digest, str) or not re.fullmatch("[0-9a-f]{64}", digest):
            raise ValueError("invalid digest")
        with self._transaction() as db:
            self._check(db)
            now = time.time()
            if db.execute("SELECT 1 FROM requests WHERE digest=? OR remote_id IS NULL "
                          "OR reserved>? LIMIT 1", (digest, now)).fetchone():
                raise PermissionError("duplicate, uncertain outcome or clock")
            for seconds, limit in zip((3600, 86400), self.limits):
                count, = db.execute("SELECT COUNT(*) FROM requests WHERE reserved>=?",
                                    (now - seconds,)).fetchone()
                if count >= limit:
                    raise PermissionError("rate limit")
            db.execute("INSERT INTO requests VALUES (?,?,NULL)", (digest, now))
            if nonce is not None:
                if not isinstance(nonce, str) or not re.fullmatch("[0-9a-f]{64}", nonce):
                    raise ValueError("invalid grant")
                generation, = db.execute("SELECT generation FROM config WHERE id=1").fetchone()
                grant_hash = hashlib.sha256(nonce.encode()).hexdigest()
                if not db.execute("SELECT 1 FROM consumed_grants WHERE grant_hash=? AND generation=?",
                                  (grant_hash, generation)).fetchone():
                    raise PermissionError("no current consumed grant")
                db.execute("INSERT INTO grant_events VALUES (?,?,?,?,NULL,NULL)",
                           (grant_hash, digest, generation, now))
            db.execute("INSERT INTO audit VALUES (?, 'reserve')", (now,))

    def complete(self, digest: str, remote_id: str, *, nonce=None):
        if not isinstance(remote_id, str) or not re.fullmatch("D(?:C)?_[A-Za-z0-9_-]{8,96}", remote_id):
            raise ValueError("invalid ID")
        with self._transaction() as db:
            result = db.execute("UPDATE requests SET remote_id=? WHERE digest=? "
                                "AND remote_id IS NULL", (remote_id, digest))
            if result.rowcount != 1:
                raise PermissionError("unknown or reconciled request")
            if nonce is not None:
                key = hashlib.sha256(nonce.encode()).hexdigest()
                updated = db.execute("UPDATE grant_events SET confirmed=?, remote_id=? "
                                     "WHERE digest=? AND grant_hash=? AND confirmed IS NULL",
                                     (time.time(), remote_id, digest, key))
                if updated.rowcount != 1:
                    raise PermissionError("grant mismatch")
            elif db.execute("SELECT 1 FROM grant_events WHERE digest=?", (digest,)).fetchone():
                raise PermissionError("grant required")
            db.execute("INSERT INTO audit VALUES (?, 'confirmed')", (time.time(),))

    def audit_record(self, digest):
        """Trusted operator only. No payloads, credentials or raw nonces."""
        with self._transaction() as db:
            rows = db.execute(
                "SELECT e.grant_hash,e.generation,e.reserved,e.confirmed,e.remote_id "
                "FROM grant_events e JOIN consumed_grants c USING(grant_hash,generation) "
                "JOIN requests r ON r.digest=e.digest AND r.remote_id IS e.remote_id "
                "WHERE e.digest=?", (digest,)
            ).fetchall()
            if len(rows) != 1:
                raise PermissionError("missing or ambiguous correlation")
            return rows[0]
