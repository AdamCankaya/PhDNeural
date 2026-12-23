"""Unprivileged admission rehearsals. No GitHub, keys or local agent identity."""
import io
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))
from agent_dispatch import runner, governance
from agent_dispatch.ledger import Denied, Ledger, MemoryStore

HEAD = "a" * 40


class Admission(unittest.TestCase):
    def setUp(self):
        self.policy = {"principals": {"10": {"role": "04"}, "20": {"role": "03"}},
                       "governance_receipts": True}
        self.q = dict(version="1.0", kind="governance-delivery", role="03", governance_id="GOV-2026-005",
                      revision="b" * 40, source_pr=572, notice=123)
        self.ledger = Ledger(MemoryStore())
        ctx = self.enterContext
        self.env = dict(OPERATION="request", REQUEST="{}", GITHUB_ACTOR_ID="10", PHASE="3")
        ctx(patch.object(runner, "ENV", self.env))
        ctx(patch.object(runner, "approval", return_value=self.policy))
        self.authenticate = ctx(patch.object(runner, "authenticate", return_value=self.q))
        self.send = ctx(patch.object(runner, "send", return_value={"object": {"sha": HEAD}}))
        ctx(patch.object(runner, "git", side_effect=lambda op, *_: HEAD if op == "rev-parse" else ""))
        ctx(patch.object(runner, "registry", return_value={}))
        self.process = ctx(patch.object(governance, "process", return_value={"status": "NOTICE_INDEXED"}))
        self.emit = ctx(patch.object(runner, "emit"))
        self.output = ctx(patch("sys.stdout", new_callable=io.StringIO))

    def test_no_packet_notice_or_chain(self):
        runner.admit(self.ledger, HEAD, "91")
        self.authenticate.assert_called_once_with("request", "10", HEAD, {}, self.policy)
        self.process.assert_called_once()
        self.emit.assert_not_called()
        self.assertEqual([c.args for c in self.send.call_args_list], [("/git/ref/heads/main",)])
        self.assertNotIn("AGENT=", self.output.getvalue())

    def test_requires_separate_opt_in(self):
        for flag in (None, "true", 1, False):
            self.policy["governance_receipts"] = flag
            with self.assertRaises(Denied):
                runner.admit(self.ledger, HEAD, "91")
        self.process.assert_not_called()

    def test_bad_signature_stops_before_evidence(self):
        self.authenticate.side_effect = Denied("signature")
        with self.assertRaises(Denied):
            runner.admit(self.ledger, HEAD, "91")
        self.process.assert_not_called()

    def test_moved_branch_blocks(self):
        self.send.return_value = {"object": {"sha": "f" * 40}}
        with self.assertRaises(Denied):
            runner.admit(self.ledger, HEAD, "91")
        self.process.assert_not_called()

    def test_cannot_masquerade_as_claim(self):
        self.env["OPERATION"] = "claim"
        with self.assertRaises(Denied):
            runner.admit(self.ledger, HEAD, "91")
        self.process.assert_not_called()

    def test_receipt_mode_refuses_model_and_all_continuation_routes(self):
        self.authenticate.return_value = {"parent": None, "template": "review"}
        with patch.object(runner, "identify", side_effect=AssertionError("routed to model")):
            for op in ("request", "resume", "retry", "reconcile", "callback"):
                self.env["OPERATION"] = op
                with self.subTest(op=op), self.assertRaises(Denied):
                    runner.admit(self.ledger, HEAD, "91")
        self.process.assert_not_called()
        self.emit.assert_not_called()

    def test_no_downstream_stages_even_with_injected_outputs(self):
        with patch.object(runner, "trusted", return_value=HEAD):
            for stage in ("verify", "complete", "notify", "chain"):
                with self.subTest(stage=stage), self.assertRaises(Denied):
                    runner.main(stage)
        self.send.assert_not_called()
        self.emit.assert_not_called()

    def test_no_claim_when_disabled_or_role_ineligible(self):
        self.env["OPERATION"] = "claim"
        self.authenticate.return_value = {"session": "11111111-1111-4111-8111-111111111111"}
        for eligible in (True, False):
            self.ledger.store.state["disabled"] = eligible
            with patch.object(runner, "registry", return_value={"roles": [
                    dict(id="04", registration="Existing role", automation_eligible=eligible)]}):
                with self.assertRaises(Denied):
                    runner.admit(self.ledger, HEAD, "91")
        self.assertFalse(self.ledger.store.state["owners"])

    def test_custody_is_bound_to_signer_and_release_attestation(self):
        session = "11111111-1111-4111-8111-111111111111"
        self.ledger.store.state["disabled"] = False
        self.ledger.local("03", "20", session, "claim")
        before = self.ledger.read()
        with patch.object(runner, "registry", return_value={"roles": [
                dict(id="04", registration="Existing role", automation_eligible=True)]}):
            for op in ("claim", "renew", "release"):
                self.env["OPERATION"] = op
                for extra in ({}, {"role": "03"}):
                    body = dict(session=session, **extra)
                    if op == "release":
                        body["custody"] = "all-workspaces-stopped-and-published"
                    self.authenticate.return_value = body
                    with self.subTest(op=op, extra=extra), self.assertRaises(Denied):
                        runner.admit(self.ledger, HEAD, "91")
                    self.assertEqual(before, self.ledger.read())
            own = "22222222-2222-4222-8222-222222222222"
            self.ledger.local("04", "10", own, "claim")
            self.authenticate.return_value = dict(session=own)
            with self.assertRaises(Denied):
                runner.admit(self.ledger, HEAD, "91")
            self.assertEqual(self.ledger.read()[0]["owners"]["04"]["kind"], "local")

    def test_workflow_downstream_jobs_require_admission_outputs(self):
        workflow = (Path(__file__).parents[2] / ".github/workflows/basil-agent-dispatch.yml").read_text()
        self.assertIn("if: needs.admit.outputs.rid != '' && needs.admit.outputs.packet != ''", workflow)
        self.assertEqual(workflow.count("needs.admit.result == 'success' && needs.admit.outputs.rid != ''"), 2)
        self.assertIn("needs.complete.outputs.chain != ''", workflow)
