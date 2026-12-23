"""Fabricated documentation checks for the continuity validator."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.validate_agent_continuity import GOVERNANCE, validate


def fixture(root: Path) -> None:
    base = root / "BASIL" / "docs" / "agents"
    source = Path(__file__).resolve().parents[1] / "docs" / "agents"
    for name in (*GOVERNANCE, "agent_registry.json"):
        _write(base / name, (source / name).read_text(encoding="utf-8"))
    _write(root / "AGENTS.md", "Fabricated repository instructions")
    for filename in ("GOVERNANCE_CHANGELOG.md", "GOVERNANCE_CHANGE_PROTOCOL.md"):
        _write(base / filename, "Fabricated governance reference")
    for name in ("RESEARCH_INTEGRITY.md", "ROADMAP.md"):
        _write(base.parent / "plans" / name, "fixture")
    _write(base / "GOVERNANCE_ADOPTION_REGISTER.md", "Fabricated adoption register")
    shared = {
        "README.md": ("Start here", "Verification"),
        "AGENT_REGISTRY.md": ("Roles", "Exclusive ownership"),
        "AGENT_HANDOFF_PROTOCOL.md": ("Startup", "Checkpoints", "Publication"),
        "AGENT_COORDINATION_PROTOCOL.md": ("Ownership", "Coordination", "Research integrity"),
        "RECOVERY_RUNBOOK.md": ("Recovery", "Scenarios"),
        "templates/ROLE_TEMPLATE.md": ("Identity", "Mission", "Phase", "Scope and exclusions", "Ownership", "Policies", "Verification", "Dependencies", "Investigator approval", "Deliverables", "References"),
        "templates/HANDOFF_TEMPLATE.md": ("Identity", "Assignment", "Revision", "Progress", "Verification", "Dependencies", "Blockers", "Restrictions", "Next action", "Recovery"),
        "templates/DECISION_LOG_TEMPLATE.md": ("Identity", "Decisions"),
        "templates/REPLACEMENT_PROMPT.md": ("Prompt",),
    }
    roles = shared["templates/ROLE_TEMPLATE.md"]
    handoffs = shared["templates/HANDOFF_TEMPLATE.md"]
    for name, headings in shared.items():
        _write(base / name, "\n".join(f"## {heading}\ntext" for heading in headings))
    with (base / "AGENT_COORDINATION_PROTOCOL.md").open("a", encoding="utf-8") as policy:
        policy.write("P0 #492 #520 RESEARCH_INTEGRITY.md\n")
    with (base / "AGENT_REGISTRY.md").open("a", encoding="utf-8") as registry:
        for i in range(1, 8):
            registry.write(f"| 0{i} | BASIL/docs/agents/agent_0{i} |\n")
    fields = {"Assignment": "Milestone: Check fabricated draft",
              "Revision": "Branch: example/sandbox",
              "Next action": "Action: Compare the draft to the approved copy"}
    for i in range(1, 8):
        folder = base / f"agent_{i:02}"
        _write(folder / "ROLE.md", f"Agent: {i:02}\n" + "\n".join(f"## {h}\ntext" for h in roles))
        _write(folder / "HANDOFF.md", f"## Identity\nAgent: {i:02}\nUpdated: 2026-12-21T12:00:00Z\nRole: Fixture reviewer\n" + "\n".join(f"## {h}\n{fields.get(h, 'text')}" for h in handoffs[1:]))
        _write(folder / "DECISIONS.md", f"Agent: {i:02}\n## Identity\ntext\n## Decisions\nPending")


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")


class ContinuityValidatorTests(unittest.TestCase):
    def test_governance_document_drift(self):
        for name, old, new in (
            ("COMMUNICATION_MATRIX", "| 01 | 02 |", "| 01 | 99 |"),
            ("COMMUNICATION_MATRIX", "Source data, eligibility and preprocessing contracts", ""),
            ("WORKSTREAMS", "STREAM-B-01", "B1"),
            ("WORKSTREAMS", "```mermaid", "```text"),
            ("ORGANIZATIONAL_STRUCTURE", "A | Engineering, Scientific Research", "A | Engineering"),
            ("INVESTIGATOR_GUIDE", "(ORGANIZATIONAL_STRUCTURE.md)", "(missing.md)"),
            ("RESPONSIBILITY_MATRIX", "| 01 | 04 | 07 | 05 |", "| 01 | 04 | 07 | 01 |"),
        ):
            with self.subTest(name=name, old=old), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                fixture(root)
                path = root / "BASIL/docs/agents" / (name + ".md")
                text = path.read_text(encoding="utf-8")
                self.assertIn(old, text)
                _write(path, text.replace(old, new))
                self.assertTrue(validate(root))

    def test_registry_rejects_drift(self):
        for key, value in (("id", "06"), ("identifier", "A"), ("automation_eligible", True),
                           ("title", "Other"), ("dependencies", ["08"]), ("research_restrictions", ""),
                           ("exclusive_paths", ["BASIL/docs/agents/agent_07", "BASIL/docs/agents/agent_01/a"])):
            with self.subTest(key=key), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                fixture(root)
                path = root / "BASIL/docs/agents/agent_registry.json"
                data = json.loads(path.read_text(encoding="utf-8"))
                data["roles"][-1][key] = value
                _write(path, json.dumps(data))
                self.assertTrue(validate(root))

    def test_merge_governance_requires_both_recovery_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fixture(root)
            for name in ("PR_MERGE_AND_RELEASE_POLICY.md", "PR_MERGE_REGISTER.md"):
                path = root / "BASIL/docs/agents" / name
                original = path.read_bytes()
                path.unlink()
                self.assertIn(f"missing required file {name}", validate(root))
                path.write_bytes(original)

    def test_fabricated_complete_records_pass(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fixture(root)
            self.assertEqual([], validate(root))

    def test_missing_file_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fixture(root)
            (root / "BASIL/docs/agents/agent_01/ROLE.md").unlink()
            self.assertTrue(any("missing required file" in x for x in validate(root)))

    def test_bad_identifier_and_missing_heading_are_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fixture(root)
            p = root / "BASIL/docs/agents/agent_01/ROLE.md"
            p.write_text("Agent: 06\n## Identity\ntext\n", encoding="utf-8")
            errors = validate(root)
            self.assertTrue(any("invalid or missing agent identifier" in x for x in errors))
            self.assertTrue(any("missing section" in x for x in errors))

    def test_long_handoff_and_broken_link_are_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fixture(root)
            p = root / "BASIL/docs/agents/agent_02/HANDOFF.md"
            p.write_text(p.read_text(encoding="utf-8") + "\n" * 60, encoding="utf-8")
            (root / "BASIL/docs/agents/README.md").write_text("## Start here\n[missing](gone.md)\n## Verification\nok", encoding="utf-8")
            errors = validate(root)
            self.assertTrue(any("exceeds 59 lines" in x for x in errors))
            self.assertTrue(any("broken link" in x for x in errors))

    def test_empty_recovery_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fixture(root)
            p = root / "BASIL/docs/agents/agent_03/HANDOFF.md"
            p.write_text(p.read_text(encoding="utf-8").replace("## Recovery\ntext", "## Recovery\n"), encoding="utf-8")
            self.assertTrue(any("recovery instructions are empty" in x for x in validate(root)))

    def test_duplicate_ownership_and_missing_integrity_reference(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fixture(root)
            registry = root / "BASIL/docs/agents/AGENT_REGISTRY.md"
            registry.write_text("## Roles\ntext\n## Exclusive ownership\n| Agent | Path |\n| --- | --- |\n| 01 | BASIL/docs/agents/agent_01 |\n| 02 | BASIL/docs/agents/agent_01/subdir |\n", encoding="utf-8")
            coord = root / "BASIL/docs/agents/AGENT_COORDINATION_PROTOCOL.md"
            coord.write_text("## Ownership\ntext\n## Coordination\ntext\n## Research integrity\nP0 #520 #492", encoding="utf-8")
            errors = validate(root)
            self.assertTrue(any("overlapping exclusive ownership" in x for x in errors))
            self.assertTrue(any("research_integrity.md" in x for x in errors))

    def test_missing_superseded_decision_reference_and_bad_anchor(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fixture(root)
            decisions = root / "BASIL/docs/agents/agent_01/DECISIONS.md"
            decisions.write_text("Agent: 01\n## Identity\ntext\n## Decisions\n### A01-DEC-0001\n" + "\n".join(f"{x}: value" for x in ("Date", "Context", "Decision", "Alternatives", "Evidence", "Consequences", "Authority", "Approval")) + "\nSupersedes: earlier choice\n", encoding="utf-8")
            readme = root / "BASIL/docs/agents/README.md"
            readme.write_text("## Start here\n[bad](AGENT_REGISTRY.md#unknown-heading)\n## Verification\nok", encoding="utf-8")
            errors = validate(root)
            self.assertTrue(any("supersession must name" in x for x in errors))
            self.assertTrue(any("broken anchor" in x for x in errors))


    def test_recovery_at_limit_and_bad_date(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fixture(root)
            path = root / "BASIL/docs/agents/agent_05/HANDOFF.md"
            text = path.read_text(encoding="utf-8")
            text += "\n" * (59 - len(text.splitlines()))
            path.write_text(text, encoding="utf-8")
            self.assertEqual([], validate(root))
            path.write_text(text.replace("12-21", "13-32"), encoding="utf-8")
            self.assertTrue(any("UTC" in error for error in validate(root)))


    def test_incomplete_transfer_cannot_pass_with_only_headings(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fixture(root)
            path = root / "BASIL/docs/agents/agent_04/HANDOFF.md"
            original = path.read_text(encoding="utf-8")
            for label in ("Role", "Branch", "Action", "Milestone"):
                with self.subTest(label=label):
                    path.write_text(original.replace(label + ":", "Note:"), encoding="utf-8")
                    self.assertTrue(any("missing usable " + label in e for e in validate(root)))


if __name__ == "__main__":
    unittest.main()
