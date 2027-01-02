"""Fail-closed one-shot adapter for a separately managed Iris TLS proxy.

No listener, credential, or network client is created by importing this module.
The deployment must supply authenticated mTLS sockets and app observations.
"""
from __future__ import annotations

import hashlib
import json
import re
import secrets
import socket
import ssl
import struct
import time

from .gateway import CARDS, TOPICS, Gateway, Session

MAX_FRAME = 1024
MAX_TTL = 900
OPERATIONS = frozenset({"create", "comment", "reply", "read", "search"})



def _deny():
    raise PermissionError("Iris proxy request denied")


def issue_session(channel, *, app: int, installation: int, bot: str,
                  pinned_fingerprint: str, generation: int, operation: str,
                  topic: str, now: float | None = None, ttl: int = 300,
                  parent: str = "", parent_hash: str = "", card: str = "",
                  snapshot: str = "") -> Session:
    """Build a single intent grant only from operator-supplied verified identity."""
    try:
        if (type(app) is not int or app <= 0 or type(installation) is not int
                or installation <= 0 or bot != "basil-iris-advisor[bot]"):
            _deny()
        if (not isinstance(pinned_fingerprint, str) or len(pinned_fingerprint) != 64
                or any(char not in "0123456789abcdef" for char in pinned_fingerprint)):
            _deny()
        if type(generation) is not int or generation < 1:
            _deny()
        if operation not in OPERATIONS or type(ttl) is not int or not 1 <= ttl <= MAX_TTL:
            _deny()
        if operation == "create":
            if topic != "desk" or snapshot or card or parent or parent_hash:
                _deny()
        elif topic not in TOPICS or not re.fullmatch("[0-9a-f]{64}", snapshot):
            _deny()
        if operation in {"comment", "reply"}:
            if card not in CARDS:
                _deny()
        elif card:
            _deny()
        if operation == "reply":
            if not re.fullmatch("DC_[A-Za-z0-9_-]{8,96}", parent) or not re.fullmatch("[0-9a-f]{64}", parent_hash):
                _deny()
        elif parent or parent_hash:
            _deny()
        if not (isinstance(channel, ssl.SSLSocket) and channel.server_side is True
                and channel.context.verify_mode == ssl.CERT_REQUIRED
                and channel.version() == "TLSv1.3"):
            _deny()
        peer = channel.getpeercert(binary_form=True)
        if not isinstance(peer, bytes) or not peer:
            _deny()
        fingerprint = hashlib.sha256(peer).hexdigest()
        if not secrets.compare_digest(fingerprint, pinned_fingerprint):
            _deny()
        stamp = time.time() if now is None else now
        return Session(app=app, installation=installation, bot=bot,
                       peer="basil/08/iris", expires=stamp + ttl,
                       nonce=secrets.token_hex(32), fingerprint=fingerprint,
                       generation=generation, operation=operation, topic=topic,
                       parent=parent, parent_hash=parent_hash, card=card,
                       snapshot=snapshot)
    except PermissionError:
        raise
    except Exception:
        _deny()


def _read_exact(channel, size: int, deadline) -> bytes:
    chunks = bytearray()
    while len(chunks) < size:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            _deny()
        channel.settimeout(remaining)
        part = channel.recv(size - len(chunks))
        if not part:
            _deny()
        chunks.extend(part)
    return bytes(chunks)


def serve_once(channel, ledger, broker, *, app: int, installation: int,
               bot: str, pinned_fingerprint: str, generation: int,
               operation: str, topic: str, parent: str = "",
               parent_hash: str = "", card: str = "", snapshot: str = "",
               timeout: float = 5.0) -> dict:
    """Consume one client's fixed-length frame; no implicit command is invented.

    The trusted listener supplies a server TLS socket. A four-byte network-order
    length precedes UTF-8 JSON. The client frame is passed unchanged to Gateway.
    """
    try:
        if not (isinstance(channel, ssl.SSLSocket) and channel.server_side is True
                and channel.version() == "TLSv1.3"
                and channel.context.verify_mode == ssl.CERT_REQUIRED):
            _deny()
        if type(timeout) not in {int, float} or not 0 < timeout <= 30:
            _deny()
        channel.settimeout(timeout)
        grant = issue_session(
            channel, app=app, installation=installation, bot=bot,
            pinned_fingerprint=pinned_fingerprint, generation=generation,
            operation=operation, topic=topic, parent=parent,
            parent_hash=parent_hash, card=card, snapshot=snapshot)
        deadline = time.monotonic() + timeout
        length = struct.unpack("!I", _read_exact(channel, 4, deadline))[0]
        if not 0 < length <= MAX_FRAME:
            _deny()
        frame = _read_exact(channel, length, deadline)
        response = Gateway(ledger, broker, grant).request(channel, frame)
        body = json.dumps(response, separators=(",", ":"), sort_keys=True).encode()
        if not 0 < len(body) <= 100_000:
            _deny()
        channel.sendall(struct.pack("!I", len(body)) + body)
        return response
    except Exception:
        try:
            channel.shutdown(socket.SHUT_RDWR)
        except Exception:
            pass
        raise PermissionError("Iris proxy request denied") from None
