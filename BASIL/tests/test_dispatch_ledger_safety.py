"""Regression tests for ledger-wide execution identity safety."""
from pathlib import Path
import sys
import unittest
import uuid

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))
from agent_dispatch.ledger import Denied, Ledger, MemoryStore
from agent_dispatch.policy import make_request


class LedgerRunIdentityTests(unittest.TestCase):
    def setUp(self):
        self.now = 1000
        self.store = MemoryStore()
        self.store.state["disabled"] = False
        self.ledger = Ledger(self.store, clock=lambda: self.now)

    def release(self, role):
        session = "session-" + role
        self.ledger.local(role, "actor-" + role, session, "claim")
        self.ledger.local(role, "actor-" + role, session, "release")

    def request(self, role):
        return make_request("04", role, "c" * 40, str(uuid.uuid4()), "review")

    def test_run_id_cannot_be_reused_across_requests(self):
        self.release("03")
        self.release("02")
        first = self.request("03")
        self.ledger.start(first, "123")
        with self.assertRaises(Denied):
            self.ledger.start(self.request("02"), "123")

    def test_run_id_cannot_be_reused_after_completed_attempt(self):
        self.release("03")
        self.release("02")
        first = self.request("03")
        self.ledger.start(first, "123")
        self.ledger.finish(first["request_id"], "123", "failed", {})
        with self.assertRaises(Denied):
            self.ledger.start(self.request("02"), "123")

    def test_run_id_must_be_canonical_decimal_identifier(self):
        self.release("03")
        for invalid in ("", "0", "01", "bad run", 123, "9" * 65):
            with self.subTest(run=invalid), self.assertRaises(Denied):
                self.ledger.start(self.request("03"), invalid)


if __name__ == "__main__":
    unittest.main()
