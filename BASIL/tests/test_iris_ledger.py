from concurrent.futures import ThreadPoolExecutor
import hashlib
import sqlite3
from contextlib import closing

import sys
import unittest
from tempfile import TemporaryDirectory
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.iris_gateway.ledger import Ledger


class IrisLedgerTests(unittest.TestCase):

    def test_suspended_dedupe_and_reconciliation(self):
        with TemporaryDirectory() as tmp:
            ledger = Ledger(Path(tmp) / "private.sqlite")
            with self.assertRaises(PermissionError):
                ledger.reserve("a" * 64)
            ledger.enable()
            ledger.reserve("a" * 64)
            reopened = Ledger(ledger.path)
            for key in ("a", "b"):
                with self.assertRaises(PermissionError):
                    reopened.reserve(key * 64)
            reopened.complete("a" * 64, "D_kwDOS_kKc84AsZEx")
            with self.assertRaises(PermissionError):
                ledger.complete("a" * 64, "D_kwDOS_kKc84AsZEx")
            with self.assertRaises(PermissionError):
                ledger.reserve("a" * 64)
            reopened.suspend()
            with self.assertRaises(PermissionError):
                ledger.check()

    def test_limits_are_atomic_and_persistent(self):
        with TemporaryDirectory() as tmp:
            ledger = Ledger(Path(tmp) / "private.sqlite", max_per_hour=1, max_per_day=2)
            ledger.enable()

            def attempt(key):
                try:
                    ledger.reserve(key * 64)
                    return True
                except PermissionError:
                    return False

            with ThreadPoolExecutor(2) as pool:
                outcomes = list(pool.map(attempt, "ab"))
            assert sum(outcomes) == 1
            ledger.complete("ab"[outcomes.index(True)] * 64, "DC_12345678")
            assert not attempt("c")

    def test_digest_validation(self):
        cases = ["x", "A" * 64, "a" * 63]
        for value in cases:
            with self.subTest(case=(value)):
                with TemporaryDirectory() as tmp:
                    ledger = Ledger(Path(tmp) / "private.sqlite")
                    with self.assertRaises(ValueError):
                        ledger.reserve(value)
                    with self.assertRaises(ValueError):
                        ledger.complete("a" * 64, "not-a-node")

    def test_reservation_records_only_hashed_grant_and_confirmation(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "private.sqlite"
            ledger = Ledger(path)
            ledger.enable()
            nonce = "c" * 64
            digest = "a" * 64
            with self.assertRaises(PermissionError):
                ledger.reserve(digest, nonce=nonce)
            ledger.consume(nonce, 1)
            ledger.reserve(digest, nonce=nonce)
            for wrong in (None, "d" * 64):
                with self.assertRaises(PermissionError):
                    ledger.complete(digest, "DC_12345678", nonce=wrong)
            self.assertIsNone(ledger.audit_record(digest)[3])
            ledger.complete(digest, "DC_12345678", nonce=nonce)
            self.assertEqual(ledger.audit_record(digest)[4], "DC_12345678")
            with closing(sqlite3.connect(path)) as db:
                row = db.execute(
                    "SELECT grant_hash,digest,generation,confirmed,remote_id "
                    "FROM grant_events"
                ).fetchone()
            self.assertEqual(row[0], hashlib.sha256(nonce.encode()).hexdigest())
            self.assertNotEqual(row[0], nonce)
            self.assertEqual(row[1:3], (digest, 1))
            self.assertIsInstance(row[3], float)
            self.assertEqual(row[4], "DC_12345678")
