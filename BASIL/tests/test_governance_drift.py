"""Fabricated checks for governance drift and nonrecursive path classification."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.governance_drift import check, classify_paths


def fixture(root: Path) -> None:
    source = Path(__file__).resolve().parents[1] / "docs/agents"
    base = root / "BASIL/docs/agents"
    for item in ("agent_registry.json", "AGENT_COORDINATION_PROTOCOL.md", "RESPONSIBILITY_MATRIX.md"):
        dest = base / item
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes((source / item).read_bytes())
    for agent in range(1, 8):
        role = json.loads((base / "agent_registry.json").read_text(encoding="utf-8"))["roles"][agent - 1]
        for field in ("charter", "handoff", "decisions"):
            dest = root / role[field]
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(role["title"] + "\n", encoding="utf-8")
    approved = Path(__file__).resolve().parents[1] / "tests/fixtures/approved_roles.json"
    dest = root / "BASIL/tests/fixtures/approved_roles.json"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(approved.read_bytes())


class GovernanceDriftTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        fixture(self.root)

    def tearDown(self):
        self.tmp.cleanup()

    def registry(self):
        path = self.root / "BASIL/docs/agents/agent_registry.json"
        return path, json.loads(path.read_text(encoding="utf-8"))

    def test_valid_registry_and_independent_titles(self):
        errors, debts = check(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(debts, [])

    def test_missing_role_and_wrong_title_are_hard_errors(self):
        path, data = self.registry()
        data["roles"][0]["title"] = "01 — Incorrect title"
        data["roles"][0]["automation_eligible"] = True
        path.write_text(json.dumps(data), encoding="utf-8")
        (self.root / data["roles"][1]["charter"]).unlink()
        errors, _ = check(self.root)
        self.assertTrue(any("approved identity" in item for item in errors))
        self.assertTrue(any("eligibility" in item for item in errors))
        self.assertTrue(any("missing registered charter" in item for item in errors))

    def test_overlapping_paths_and_bad_routing_fail(self):
        path, data = self.registry()
        data["roles"][0]["exclusive_paths"].append("BASIL/docs/agents/agent_02/private")
        data["roles"][2]["identifier"] = "INTEGRATION"
        path.write_text(json.dumps(data), encoding="utf-8")
        errors, _ = check(self.root)
        self.assertTrue(any("overlap" in item for item in errors))
        self.assertTrue(any("communication identifier" in item for item in errors))

    def test_missing_or_empty_exclusive_paths_fail_closed(self):
        for scopes in (None, [], "BASIL/docs/agents/agent_01"):
            with self.subTest(scopes=scopes):
                path, data = self.registry()
                if scopes is None:
                    del data["roles"][0]["exclusive_paths"]
                else:
                    data["roles"][0]["exclusive_paths"] = scopes
                path.write_text(json.dumps(data), encoding="utf-8")
                errors, _ = check(self.root)
                self.assertTrue(any("exclusive ownership paths must be a non-empty array" in item for item in errors))

    def test_invalid_or_non_role_scope_fails_closed(self):
        path, data = self.registry()
        data["roles"][0]["exclusive_paths"] = ["BASIL/docs/agents/agent_01/../agent_02"]
        path.write_text(json.dumps(data), encoding="utf-8")
        errors, _ = check(self.root)
        self.assertTrue(any("invalid exclusive ownership path" in item for item in errors))

        data["roles"][0]["exclusive_paths"] = ["BASIL/docs/agents/agent_02"]
        path.write_text(json.dumps(data), encoding="utf-8")
        errors, _ = check(self.root)
        self.assertTrue(any("scope is not registered for this role" in item for item in errors))

    def test_dispatch_checklist_stewardship_is_path_and_role_specific(self):
        path, data = self.registry()
        roles = {role["id"]: role for role in data["roles"]}
        checklist = "BASIL/docs/agents/DISPATCH_ADOPTION.md"
        scopes = roles["04"]["exclusive_paths"]
        if checklist not in scopes:
            scopes.append(checklist)
        path.write_text(json.dumps(data), encoding="utf-8")
        errors, _ = check(self.root)
        self.assertFalse(errors, errors)
        scopes.remove(checklist)
        for role, extra in (("01", checklist), ("04", checklist + ".bak"), ("04", "BASIL/docs/agents/dispatch")):
            with self.subTest(role=role, path=extra):
                roles[role]["exclusive_paths"].append(extra)
                path.write_text(json.dumps(data), encoding="utf-8")
                errors, _ = check(self.root)
                self.assertTrue(any("scope is not registered for this role" in error for error in errors))
                roles[role]["exclusive_paths"].pop()

    def test_registration_staleness_is_a_debt_not_a_false_ack(self):
        path, data = self.registry()
        data["roles"][6]["registration"] = "Pending registration"
        path.write_text(json.dumps(data), encoding="utf-8")
        errors, debts = check(self.root)
        self.assertEqual(errors, [])
        self.assertTrue(any("07: registration metadata" in item for item in debts))

    def test_missing_p0_route_is_an_error(self):
        path = self.root / "BASIL/docs/agents/AGENT_COORDINATION_PROTOCOL.md"
        path.write_text("roles only", encoding="utf-8")
        errors, _ = check(self.root)
        self.assertTrue(any("P0" in item for item in errors))
        self.assertTrue(any("#520" in item for item in errors))

    def test_agent_cannot_be_human_approver(self):
        path = self.root / "BASIL/docs/agents/RESPONSIBILITY_MATRIX.md"
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace("| 05 | Investigator | A | Code", "| 05 | 05 | A | Code"), encoding="utf-8")
        self.assertTrue(any("human decision" in error for error in check(self.root)[0]))

    def test_classification_excludes_handoffs_and_adoption_churn(self):
        paths = [
            "AGENTS.md",
            "BASIL/docs/agents/agent_registry.json",
            "BASIL/docs/agents/agent_01/HANDOFF.md",
            "BASIL/docs/agents/agent_04/DECISIONS.md",
            "BASIL/docs/agents/GOVERNANCE_ADOPTION_REGISTER.md",
            "BASIL/docs/agents/GOVERNANCE_CHANGELOG.md",
            "BASIL/docs/agents/COMMUNICATION_MATRIX.md",
            ".github/workflows/basil-governance.yml",
        ]
        self.assertEqual(classify_paths(paths), sorted([
            "AGENTS.md", "BASIL/docs/agents/agent_registry.json",
            "BASIL/docs/agents/COMMUNICATION_MATRIX.md", ".github/workflows/basil-governance.yml",
        ]))


if __name__ == "__main__":
    unittest.main()
