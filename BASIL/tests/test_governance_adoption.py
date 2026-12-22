"""Fabricated decisions and resumption scenarios, without dispatch or external access."""
import json
from pathlib import Path
import sys

import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import governance_lifecycle as policy
import validate_governance as cli
from governance_drift import classify_paths


def cycle(level="G2"):
    revision = "c" * 40
    reference = "https://github.com/AdamCankaya/PhDNeural/pull/100#issuecomment-"
    row = dict(id="04", owner="04", action="Review synthetic contract", notification=reference+"100",
               ack=None, status="NOTIFIED", revision=None, implementation=None, verification=None,
               dependency="Waiting for evidence", updated="2026-12-01", reviewer=None)
    change = dict(id="GOV-2026-101", title="Fabricated ownership change", effective="2026-12-01",
                  authority="Investigator directive", approval=reference+"101", source_pr=100,
                  revision=revision, previous="1", version="2", impact=level, affected=["04"],
                  requirements="Reconcile ownership", ack_required=level!="G0",
                  verification_required="Independent acceptance", dependencies="None",
                  status="OPEN", supersedes=[], agents=[row])
    return {"version": 1, "changes": [change]}, change, row


def advise(change, row, **kwargs):
    args = dict(active=False, restored=False, released=False, eligible=False,
                dispatch_enabled=False, existing=set())
    return policy.plan(change, row, **{**args, **kwargs})


class GovernanceAdoptionTests(unittest.TestCase):
    """Exercise the same cases under stdlib discovery and the dedicated pytest job."""

    root = Path("fabricated-root")

    def replace(self, target, attribute, value):
        change = patch.object(target, attribute, value)
        change.start()
        self.addCleanup(change.stop)

    def test_no_implicit_ack_for_informational_change(self):
        data, change, row = cycle("G0")
        change["status"] = "COMPLETE"
        assert any("authority review" in e for e in policy.validate(data, {"04"}))
        change["authority_review"] = dict(revision=change["revision"], reviewer="05",
                                          receipt=change["approval"].split("#")[0]+"#pullrequestreview-333")
        assert policy.validate(data, {"04", "05"}) == []
        assert row["ack"] is None
        assert advise(change, row) == "NO_ACTION"


    def test_critical_hold_precedes_dispatch_and_recovery(self):
        _, change, row = cycle("G3")
        assert advise(change, row, active=True, restored=True) == "SUSPEND_AFFECTED_AND_ESCALATE"
        assert advise(change, row, eligible=True) == "SUSPEND_AFFECTED_AND_ESCALATE"


    def test_replacement_after_context_loss_and_duplicate_requests(self):
        data, change, row = cycle()
        assert advise(change, row, active=True) == "RESTORE_BEFORE_WORK"
        restored = json.loads(json.dumps(data))["changes"][0]
        assert advise(restored, restored["agents"][0], active=True, restored=True) == "REVIEW_REQUEST"
        assert advise(change, row) == "HOLD_FOR_RESUMPTION"
        enabled = dict(eligible=True, dispatch_enabled=True)
        assert advise(change, row, released="yes", **enabled) == "HOLD_FOR_RESUMPTION"
        assert advise(change, row, released=True, **enabled) == "REQUEST_BOUNDED_REVIEW"
        key = change["id"], change["revision"], row["id"]
        assert advise(change, row, released=True, existing={key}, **enabled) == "ALREADY_QUEUED"


    def test_unauthorized_or_unverifiable_change(self):
        for key, value in [
            ("approval", "approved"), ("authority", "untrusted comment"), ("ack_required", False),
            ("version", "1"), ("source_pr", False), ("revision", "main"), ("affected", []),
            ("status", "COMPLETE"), ("supersedes", ["GOV-2026-101"])
        ]:
            with self.subTest(field=key):
                data, change, _ = cycle()
                change[key] = value
                assert policy.validate(data, {"04"})


    def test_blocked_cannot_be_promoted_and_stale_replies_rejected(self):
        data, change, row = cycle("G1")
        row.update(status="REVIEWED", ack=change["approval"], revision="d"*40)
        assert any("stale" in msg for msg in policy.validate(data, {"04"}))
        row.update(status="VERIFIED", revision=change["revision"], reviewer="agent 04")
        errors = policy.validate(data, {"04"})
        assert any("self-certify" in msg for msg in errors)
        assert any("lacks evidence" in msg for msg in errors)


    def test_unjustified_exclusion_rejected(self):
        data, _, row = cycle()
        row.update(status="NOT_APPLICABLE", dependency=" ")
        assert policy.validate(data, {"04"})


    def test_register_and_decision_updates_do_not_retrigger(self):
        files = ["BASIL/docs/agents/"+name for name in (
            "governance_adoption.json", "GOVERNANCE_ADOPTION_REGISTER.md",
            "GOVERNANCE_CHANGELOG.md", "agent_02/HANDOFF.md", "agent_01/DECISIONS.md")]
        assert classify_paths(files) == []
        assert classify_paths(files+["AGENTS.md"]) == ["AGENTS.md"]


    def test_duplicate_json_and_removed_or_rewritten_history(self):
        with self.assertRaises(ValueError):
            json.loads('{"version": 1, "version": 1}', object_pairs_hook=cli.unique)
        old, _, _ = cycle()
        self.replace(cli, "git", lambda *args: json.dumps(old))
        new, change, _ = cycle()
        change["requirements"] = "Quietly rewrite scope"
        assert cli.history_errors(self.root, new, "e"*40)
        assert cli.history_errors(self.root, {"changes": []}, "e"*40)


    def test_dry_run_does_not_make_an_adoption_decision(self):
        self.replace(cli, "evaluate", lambda *a, **k: ([], ["missing ACK"], []))
        self.replace(sys, "argv", ["check", "--root", str(self.root)])
        assert cli.main() == 0
        sys.argv.append("--strict")
        assert cli.main() == 1


    def test_arbitrary_approval_link_cannot_finalize_even_informational_change(self):
        data, change, _ = cycle("G0")
        change["status"] = "COMPLETE"
        change["approval"] = change["approval"].split("#")[0] + "#issuecomment-1"
        assert policy.validate(data, {"04"})
        change["authority_review"] = dict(reviewer="04", revision=change["revision"],
                                          receipt=change["approval"].split("#")[0]+"#pullrequestreview-999")
        assert policy.validate(data, {"04"})
        change["authority_review"]["reviewer"] = "independent maintainer"
        assert policy.validate(data, {"04", "05"})
        change["authority_review"]["reviewer"] = "05"
        assert not policy.validate(data, {"04", "05"})
        self.replace(cli, "git", lambda *args: "")
        assert cli.history_errors(self.root, data, "e"*40)


    def test_trusted_receipt_must_bind_reviewer_subject_and_revision(self):
        data, change, row = cycle()
        review = "https://github.com/AdamCankaya/PhDNeural/pull/101#pullrequestreview-984"
        row.update(status="VERIFIED", reviewer="05", verification=review,
                   implementation="https://github.com/AdamCankaya/PhDNeural/commit/" + "a"*40)
        base = "c"*40
        self.replace(cli, "git", lambda *args: "")
        assert cli.receipt_errors(self.root, data, base)
        item = dict(change=change["id"], owner=row["id"], reviewer="05",
                    revision=change["revision"], subject=row["implementation"], receipt=review)
        self.replace(cli, "git", lambda *args: json.dumps([item]))
        assert not cli.receipt_errors(self.root, data, base)
        for key in item:
            original = item[key]
            item[key] = "spoof"
            assert cli.receipt_errors(self.root, data, base)
            item[key] = original
        change["authority_review"] = dict(reviewer="05", revision=change["revision"], receipt=review)
        assert cli.receipt_errors(self.root, data, base)


    def test_runbook_is_renderable_and_explicit_about_agent_07(self):
        docs = Path(__file__).resolve().parents[1] / "docs" / "agents"
        for filename in ("RECOVERY_RUNBOOK.md", "AGENT_HANDOFF_PROTOCOL.md"):
            text = (docs / filename).read_text(encoding="utf-8")
            assert text.count("docs/continuity-agent-07") == 1
            assert chr(96)+"r"+chr(96)+"n" not in text
