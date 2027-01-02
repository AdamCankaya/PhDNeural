import json
import ssl
import struct
from hashlib import sha256
from tempfile import TemporaryDirectory
from unittest.mock import Mock
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.iris_gateway import gateway as g
from scripts.iris_gateway.ledger import Ledger
from scripts.iris_gateway.proxy import issue_session, serve_once

def channel(cert=b"fabricated peer",frame=None):
    s=Mock(spec=ssl.SSLSocket)
    s.server_side=True
    s.context.verify_mode=ssl.CERT_REQUIRED
    s.version.return_value="TLSv1.3"
    s.getpeercert.return_value=cert
    s.settimeout.return_value=None
    s.shutdown.return_value=None
    s.sendall.return_value=None
    data=frame if frame is not None else struct.pack("!I",len(b'{"op":"read","topic":"journal"}'))+b'{"op":"read","topic":"journal"}'
    remaining=bytearray(data)
    def recv(n):
        part=bytes(remaining[:n]);del remaining[:n];return part
    s.recv.side_effect=recv
    return s

class Broker:
    def __init__(self):
        self.calls=[]
        self.proof=dict(app=17,installation=23,bot="basil-iris-advisor[bot]",
          suspended=False,selection="selected",repositories=[g.NUMBER],
          permissions=g.PERMISSIONS.copy())
        self.repo=dict(id=g.NODE,nameWithOwner=g.REPO,visibility="PUBLIC",isArchived=False)
        self.node=dict(repository=self.repo,id=g.TOPICS["journal"][0],number=543,
          category=dict(id=g.GENERAL),closed=False,locked=False,title="Journal",body="Public discussion")
    def attestation(self): return self.proof
    def execute(self,document,variables, *, expires):
        self.calls.append(document)
        if document==g.LOOKUP: return {"data":{"node":self.node}}
        raise AssertionError("unexpected fixed operation")

def policy(cert=b"fabricated peer"):
    return dict(app=17,installation=23,bot="basil-iris-advisor[bot]",
      pinned_fingerprint=sha256(cert).hexdigest(),generation=1,
      operation="read",topic="journal",snapshot=sha256(b"Journal\nPublic discussion").hexdigest())

def test_session_and_gateway_integration():
    cert=b"fabricated peer"
    c=channel(cert)
    broker=Broker()
    with TemporaryDirectory() as tmp:
        ledger=Ledger(tmp+"/ledger.db")
        ledger.enable()
        result=serve_once(c,ledger,broker,**policy(cert))
        assert result["untrusted_public_text"]=="Journal\nPublic discussion"
        assert broker.calls==[g.LOOKUP]
        grant=issue_session(channel(cert),**policy(cert),now=100)
        assert len(grant.nonce)==64 and grant.app==17 and grant.installation==23

def test_denies_wrong_peer_and_ambiguous_or_oversize_frame():
    cert=b"fabricated peer"
    with pytest.raises(PermissionError):
        issue_session(channel(b"wrong"),**policy(cert))
    for frame in (b"\x00\x00\x00\x00",struct.pack("!I",1025)):
        with TemporaryDirectory() as tmp:
            ledger=Ledger(tmp+"/ledger.db");ledger.enable()
            with pytest.raises(PermissionError):
                serve_once(channel(cert,frame),ledger,Broker(),**policy(cert))

def test_invalid_operator_identity_and_snapshot_rejected():
    cert=b"fabricated peer"
    with pytest.raises(PermissionError):
        issue_session(channel(cert),**dict(policy(cert),app=True))
    with pytest.raises(PermissionError):
        issue_session(channel(cert),**dict(policy(cert),snapshot="bad"))


def test_write_intents_require_snapshot_and_reviewed_content():
    for op in ("comment", "reply"):
        args = dict(policy(), operation=op, card="timing")
        if op == "reply":
            args.update(parent="DC_12345678", parent_hash="e" * 64)
        grant = issue_session(channel(), **args)
        assert grant.operation == op and grant.snapshot
        for field, bad in (("snapshot", ""), ("card", "arbitrary")):
            with pytest.raises(PermissionError):
                issue_session(channel(), **dict(args, **{field: bad}))
    desk = dict(policy(), operation="create", topic="desk", snapshot="")
    assert issue_session(channel(), **desk).topic == "desk"
    with pytest.raises(PermissionError):
        issue_session(channel(), **dict(desk, topic="journal"))
