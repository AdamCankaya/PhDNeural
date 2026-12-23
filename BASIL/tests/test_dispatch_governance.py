"""Fabricated governance receipt tests for the bounded dispatcher."""
import json
import sys
import tempfile
import unittest
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))
from agent_dispatch.governance import process
from agent_dispatch.demo import fabricated
from agent_dispatch.ledger import Ledger, MemoryStore, Denied


REV = "a" * 40  # merged source PR commit, deliberately distinct from checkout
MAIN = "b" * 40
NOTICE = "[BASIL-CONTINUITY] FROM=04 TO=ALL TYPE=GOVERNANCE_CHANGE\nGOVERNANCE_ID=GOV-2026-005\nREVISION=" + REV


class GovernanceReceiptTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.registry = fabricated(self.root)
        agents = self.root / "BASIL/docs/agents"
        (agents / "GOVERNANCE_CHANGE_PROTOCOL.md").write_text("review protocol")
        (agents / "GOVERNANCE_ADOPTION_REGISTER.md").write_text("adoption register")
        record = {"id": "GOV-2026-005", "revision": REV, "source_pr": 572,
                  "status": "OPEN", "ack_required": True, "affected": ["03"],
                  "agents": [{"id": "03", "owner": "03",
                              "notification": "https://github.com/AdamCankaya/PhDNeural/pull/572#issuecomment-123",
                              "ack": None, "status": "NOTIFIED"}]}
        (agents / "governance_adoption.json").write_text(json.dumps({"version": 1, "changes": [record]}))
        self.store = MemoryStore()
        self.store.state["disabled"] = False
        self.ledger = Ledger(self.store)
        self.principals = {"10": "04", "20": "03"}
        self.notice = {"id": 123, "issue_url": "https://api.github.com/repos/AdamCankaya/PhDNeural/issues/572",
                       "html_url": "https://github.com/AdamCankaya/PhDNeural/pull/572#issuecomment-123",
                       "body": NOTICE, "user": {"id": 10}}
        self.replies = {}
        self.send = self.fake_send

    def fake_send(self, path):
        if path == "/git/ref/heads/main":
            return {"object": {"sha": MAIN}}
        if path == "/pulls/572":
            return {"merged": True, "base": {"repo": {"full_name": "AdamCankaya/PhDNeural"}, "ref": "main"},
                    "merge_commit_sha": REV}
        if path == "/issues/comments/123":
            return self.notice
        if path.startswith("/issues/comments/"):
            return self.replies[int(path.rsplit("/", 1)[1])]
        raise ValueError("unapproved request")

    def payload(self, kind, **extra):
        value = {"version": "1.0", "kind": kind, "role": "03", "governance_id": "GOV-2026-005",
                 "revision": REV, "source_pr": 572, "notice": 123}
        value.update(extra)
        return value

    def reply(self, blocker=False):
        status = "BLOCKED" if blocker else "RECEIVED"
        header = "[BASIL-CONTINUITY] AGENT=03 TYPE=BLOCKER REPLY_TO=123" if blocker else "[BASIL-CONTINUITY] AGENT=03 TYPE=ACK REPLY_TO=123"
        self.replies[456] = {"id": 456, "issue_url": self.notice["issue_url"],
                            "html_url": "https://github.com/AdamCankaya/PhDNeural/pull/572#issuecomment-456",
                            "body": f"{header}\nAGENT_ID=03\nGOVERNANCE_ID=GOV-2026-005\nAUTHORITATIVE_REVISION={REV}\nSTATUS={status}",
                            "user": {"id": 20}}

    def call(self, payload, actor="10"):
        return process(self.root, payload, actor, self.principals, MAIN, self.registry, self.ledger, "77", self.send)

    def test_delivery_requires_release_and_does_not_change_ownership(self):
        session = str(uuid.uuid4())
        self.ledger.local("03", "20", session, "claim")
        self.ledger.local("03", "20", session, "release")
        owners = dict(self.store.state["owners"])
        result = self.call(self.payload("governance-delivery"))
        self.assertEqual(result["status"], "NOTICE_INDEXED")
        self.assertEqual(self.store.state["owners"], owners)
        with self.assertRaises((Denied, ValueError)):
            self.call(self.payload("governance-delivery"))

    def test_role_receipt(self):
        session = str(uuid.uuid4())
        self.ledger.local("03", "20", session, "claim")
        self.reply(False)
        result = self.call(self.payload("governance-receipt", session=session, reply=456), "20")
        self.assertEqual(result["status"], "RECEIVED")

    def claimed(self):
        session = str(uuid.uuid4())
        self.ledger.local("03", "20", session, "claim")
        self.reply()
        return self.payload("governance-receipt", session=session, reply=456)

    def test_blocker_is_only_a_receipt(self):
        q = self.claimed()
        self.reply(True)
        self.assertEqual(self.call(q, "20")["status"], "BLOCKED")
        self.assertEqual(self.store.state["owners"]["03"]["kind"], "local")
        job, = self.store.state["requests"].values()
        self.assertEqual(job["status"], "recorded")
        self.assertNotIn("session", job["evidence"])
        self.assertNotIn("verified", job["evidence"])
        with self.assertRaises(Denied):
            process(self.root, q, "20", self.principals, MAIN, self.registry, self.ledger, "88", self.send)

    def test_owner_session_is_mandatory_and_cannot_be_stolen(self):
        q = self.claimed()
        for payload, actor in [(q, "10"), (dict(q, session=str(uuid.uuid4())), "20"),
                               (self.payload("governance-delivery"), "10")]:
            with self.assertRaises(Denied):
                self.call(payload, actor)
        self.store.state["owners"]["03"]["at"] -= 901
        with self.assertRaises(Denied):
            self.call(q, "20")
        self.assertFalse(self.store.state["requests"])

    def test_untrusted_fields_and_forged_receipts(self):
        q = self.claimed()
        for change in ({"scope": []}, {"prompt": "do something"}, {"role": "04"},
                       {"notice": 124}, {"revision": MAIN}, {"source_pr": True},
                       {"continuation": "review"}, {"governance_id": "GOV-2026-999"}):
            with self.subTest(change=change), self.assertRaises(Denied):
                self.call(dict(q, **change), "20")
        original = self.replies[456]
        for change in ({"user": {"id": 10}}, {"issue_url": "https://invalid.example"},
                       {"body": original["body"] + "\nSTATUS=VERIFIED"},
                       {"body": original["body"].replace(REV, MAIN)},
                       {"body": original["body"].replace("03", "07")},
                       {"body": original["body"].replace("123", "124")},
                       {"body": original["body"].replace("RECEIVED", "VERIFIED")}):
            self.replies[456] = dict(original, **change)
            with self.subTest(change=change), self.assertRaises(Denied):
                self.call(q, "20")
        self.assertFalse(self.store.state["requests"])

    def test_revoked_superseded_and_missing_continuity(self):
        q = self.claimed()
        path = self.root / "BASIL/docs/agents/governance_adoption.json"
        original = json.loads(path.read_text())
        for mod in ({"status": "SUPERSEDED"}, {"ack_required": False}, {"affected": ["04"]}):
            path.write_text(json.dumps({"version": 1, "changes": [dict(original["changes"][0], **mod)]}))
            with self.assertRaises(Denied):
                self.call(q, "20")
        path.write_text(json.dumps(original))
        self.registry["roles"][0]["automation_eligible"] = False
        with self.assertRaises(ValueError):
            self.call(q, "20")
        self.registry["roles"][0]["automation_eligible"] = True
        (path.parent / "agent_03/HANDOFF.md").write_text("")
        with self.assertRaises(ValueError):
            self.call(q, "20")

    def test_disabled_and_daily_cap(self):
        q = self.claimed()
        self.store.state["disabled"] = True
        with self.assertRaises(Denied):
            self.call(q, "20")
        self.store.state["disabled"] = False
        self.ledger.limits["daily"] = 1
        self.store.state["requests"]["other"] = dict(run="1", status="recorded",
            attempts=[dict(start=self.ledger.clock(), status="recorded")])
        with self.assertRaises(Denied):
            self.call(q, "20")

    def test_no_approval_by_pr_metadata_or_notice_alone(self):
        q = self.claimed()
        for change in ({"merge_commit_sha": MAIN}, {"merged": False}):
            self.send = lambda path: dict(self.fake_send(path), **change)
            with self.assertRaises(Denied):
                self.call(q, "20")
        self.send = self.fake_send
        self.notice["user"]["id"] = 20
        with self.assertRaises(Denied):
            self.call(q, "20")

    def test_main_moves_during_persistence_never_reports_success(self):
        q = self.claimed()
        def changed(path):
            if path == "/git/ref/heads/main" and self.store.state["requests"]:
                return {"object": {"sha": "c" * 40}}
            return self.fake_send(path)
        self.send = changed
        with self.assertRaises(Denied):
            self.call(q, "20")
        job, = self.store.state["requests"].values()
        self.assertEqual((job["status"], job["evidence"]["checkout"]), ("recorded", MAIN))
        self.assertNotIn("callback", job)

    def test_main_moves_before_write(self):
        q = self.claimed()
        self.send = lambda path: ({"object": {"sha": REV}} if path == "/git/ref/heads/main"
                                  else self.fake_send(path))
        with self.assertRaises(Denied):
            self.call(q, "20")
        self.assertFalse(self.store.state["requests"])

    def test_fresh_owner_required_through_completion(self):
        q = self.claimed()
        self.store.state["owners"]["03"]["at"] = 100
        self.ledger.clock = iter((999, 1001)).__next__
        with self.assertRaises(Denied):
            self.call(q, "20")
        self.assertFalse(self.store.state["requests"])
