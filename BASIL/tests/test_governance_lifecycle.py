from __future__ import annotations

import copy

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.governance_lifecycle import pending, plan, validate

IDS = {f"{i:02}" for i in range(1, 8)}
URL = "https://github.com/AdamCankaya/PhDNeural/pull/535#issuecomment-111"
SHA = "a" * 40


def agent(i: str, status: str = "NOTIFIED") -> dict:
    return {"id": i, "owner": i, "action": "Review governance and report evidence",
            "notification": URL, "ack": None, "revision": None, "implementation": None,
            "verification": None, "reviewer": None, "status": status, "dependency": "",
            "updated": "2026-12-22"}


def change(impact: str = "G2", status: str = "OPEN") -> dict:
    return {"id": "GOV-2026-001", "title": "Seven role governance adoption",
            "effective": "2026-12-22", "authority": "Investigator directive",
            "approval": URL, "source_pr": 535, "revision": SHA, "previous": "baseline",
            "version": "1.0", "impact": impact, "affected": sorted(IDS),
            "requirements": "Read and reconcile role records", "ack_required": True,
            "verification_required": "Independent record review", "dependencies": "none",
            "status": status, "supersedes": [], "agents": [agent(i) for i in sorted(IDS)]}


def test_open_changes_for_every_impact_are_valid_and_pending() -> None:
    for impact in ("G0", "G1", "G2", "G3"):
        data = {"version": 1, "changes": [change(impact)]}
        assert validate(data, IDS) == []
        debts = pending(data)
        assert len(debts) == 7
        assert debts == sorted(set(debts))


def test_inactive_agent_remains_a_debt_without_dispatch_or_lease() -> None:
    c = change()
    c["agents"][2]["dependency"] = "Inactive session; request on next resumption"
    assert not any(a["status"] == "VERIFIED" for a in c["agents"])
    assert any("agent 03" in x for x in pending({"version": 1, "changes": [c]}))


def test_duplicate_notifications_are_one_tracked_agent_row() -> None:
    c = change()
    data = {"version": 1, "changes": [c]}
    assert validate(data, IDS) == []
    c["agents"].append(copy.deepcopy(c["agents"][0]))
    assert any("duplicate agent id" in e for e in validate(data, IDS))


def test_replacement_and_stale_ack_do_not_verify() -> None:
    c = change()
    a = c["agents"][0]
    a.update(status="RECEIVED", ack=URL+"2", dependency="Replacement session must reacquire ownership")
    assert validate({"version": 1, "changes": [c]}, IDS) == []
    assert any("agent 01" in x for x in pending({"version": 1, "changes": [c]}))


def test_completion_requires_ack_revision_implementation_and_independent_review() -> None:
    c = change(status="COMPLETE")
    c["authority_review"] = {"revision": SHA, "reviewer": "02",
                             "receipt": URL.split("#")[0]+"#pullrequestreview-333"}
    c["agents"] = []
    for i in sorted(IDS):
        a = agent(i, "VERIFIED")
        a.update(ack=URL+i, revision=SHA, implementation=URL.split("/pull")[0]+"/commit/"+SHA,
                 verification=URL+"99", reviewer="02" if i != "02" else "03")
        c["agents"].append(a)
    assert validate({"version": 1, "changes": [c]}, IDS) == []
    c["agents"][0]["reviewer"] = "01"
    errors = validate({"version": 1, "changes": [c]}, IDS)
    assert any("self-certify" in e for e in errors)
    for alias in ("external-reviewer", "Agent 1", "1", " 01", "99", "independent"):
        c["agents"][0]["reviewer"] = alias
        assert any("registered peer" in e for e in validate({"version": 1, "changes": [c]}, IDS))
    c["agents"][0]["reviewer"] = "02"
    c["agents"][0]["ack"] = None
    assert any("VERIFIED lacks evidence" in e for e in validate({"version": 1, "changes": [c]}, IDS))


def test_missing_governance_authorization_and_bad_revision_fail_closed() -> None:
    c = change()
    c["approval"] = ""
    c["revision"] = "main"
    errors = validate({"version": 1, "changes": [c]}, IDS)
    assert any("approval evidence" in e for e in errors)
    assert any("immutable full source revision" in e for e in errors)


def test_supersession_requires_existing_successor_and_cannot_recurse() -> None:
    old = change(status="SUPERSEDED")
    old["supersedes"] = ["GOV-2026-002"]
    errors = validate({"version": 1, "changes": [old]}, IDS)
    assert any("unknown change" in e for e in errors)
    old["supersedes"] = ["GOV-2026-001"]
    assert any("supersede itself" in e for e in validate({"version": 1, "changes": [old]}, IDS))
    old["supersedes"] = []
    new = change()
    new["id"] = "GOV-2026-002"
    new["supersedes"] = ["GOV-2026-001"]
    assert validate({"version": 1, "changes": [old, new]}, IDS) == []


def test_unapproved_or_invalid_change_class_is_rejected() -> None:
    c = change()
    c["impact"] = "G4"
    c["source_pr"] = True
    assert len(validate({"version": 1, "changes": [c]}, IDS)) >= 2
