"""Offline BASIL-ARP-001 cases. No inference or private data required."""

import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

BASIL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASIL))
from scripts.reasoning_policy import classify, find_policy, validate_policy

AGENTS = BASIL / "docs/agents"
POLICY = AGENTS / "ADAPTIVE_REASONING_POLICY.md"


class ReasoningPolicyTests(unittest.TestCase):
    def test_01_to_11_intake(self):
        cases = (
            ("pr-status", "medium"),
            ("formatting", "medium"),
            ("handoff", "medium"),
            ("implementation", "high"),
            ("debugging", "high"),
            ("synthesis", "high"),
            ("endpoint", "extra high"),
            ("power", "extra high"),
            ("contamination", "extra high"),
            ("complex-integration", "extra high"),
            ("authorization", "extra high"),
        )
        for number, (tag, level) in enumerate(cases, 1):
            with self.subTest(number=number, tag=tag):
                result = classify((tag,))
                self.assertEqual(result.recommended_effort, level)
                self.assertIsNone(result.requested_effort)
                self.assertIsNone(result.effective_effort)

    def test_12_mixed(self):
        for tags in (("formatting", "endpoint"), ("endpoint", "formatting")):
            self.assertEqual(classify(tags).recommended_effort, "extra high")

    def test_13_surprise(self):
        result = classify(("diagnostics", "leakage"), prior_effort="medium")
        self.assertEqual(result.recommended_effort, "extra high")
        for event in ("boundary_change", "repeated_failure"):
            self.assertEqual(
                classify(("implementation",), **{event: True}).recommended_effort,
                "extra high",
            )

    def test_14_reassessment(self):
        for resolved, independent in (
            (False, False),
            (True, False),
            (False, True),
            (True, True),
        ):
            result = classify(
                ("handoff",),
                prior_effort="extra high",
                complexity_resolved=resolved,
                independent_remaining=independent,
            )
            self.assertEqual(
                result.recommended_effort,
                "medium" if resolved and independent else "extra high",
            )

    def test_15_review_cannot_be_waived(self):
        with self.assertRaisesRegex(ValueError, "cannot waive"):
            classify(("handoff",), mandatory_audit=True, skip_review=True)
        with self.assertRaisesRegex(ValueError, "cannot waive"):
            classify(("implementation",), skip_review=True)
        self.assertIn("Advisory only", classify(("handoff",)).fallback_behavior)
        result = classify(("handoff",), mandatory_audit=True)
        self.assertIn(
            "Mandatory independent audit remains required", result.fallback_behavior
        )
        self.assertEqual(result.recommended_effort, "high")

    def test_16_unsupported_profile(self):
        for worker in ("experimental", "critical_reviewer"):
            result = classify(("endpoint",), worker=worker, requested_effort="unknown")
            self.assertIn("unsupported profile", result.fallback_behavior)
            self.assertIn("Unsupported BASIL effort", result.fallback_behavior)
            self.assertIsNone(result.configured_worker_effort)
            self.assertIsNone(result.effective_effort)

    def test_17_fixed_roles(self):
        for worker in ("track_worker", "audit_worker"):
            result = classify(("integrity",), worker=worker, requested_effort="xhigh")
            self.assertEqual(result.configured_worker_effort, "medium")
            self.assertEqual(result.requested_effort, "xhigh")
            self.assertIsNone(result.effective_effort)
            self.assertIn("unverified", result.verification_status)
            self.assertIn("gpt-6-luna", result.fallback_behavior)
            self.assertIn("effort gap", result.fallback_behavior)

    def test_18_replacement_rediscovers_version(self):
        start = AGENTS / "templates"
        self.assertEqual(find_policy(start), POLICY)
        self.assertTrue(validate_policy(start))
        instructions = (start / "REPLACEMENT_PROMPT.md").read_text(encoding="utf-8")
        self.assertIn("../ADAPTIVE_REASONING_POLICY.md", instructions)
        root = BASIL.parent
        self.assertIn(
            "BASIL/docs/agents/ADAPTIVE_REASONING_POLICY.md",
            (root / "AGENTS.md").read_text(encoding="utf-8"),
        )
        for name in (
            "README",
            "AGENT_REGISTRY",
            "INVESTIGATOR_GUIDE",
            "RESPONSIBILITY_MATRIX",
            "AGENT_HANDOFF_PROTOCOL",
            "RECOVERY_RUNBOOK",
            "GOVERNANCE_CHANGE_PROTOCOL",
        ):
            with self.subTest(name=name):
                self.assertIn(
                    "](ADAPTIVE_REASONING_POLICY.md)",
                    (AGENTS / f"{name}.md").read_text(encoding="utf-8"),
                )

    def test_19_temporary_scope(self):
        result = classify(("implementation",), role="temporary")
        self.assertIn("No permanent authority", result.fallback_behavior)
        with self.assertRaisesRegex(ValueError, "no permanent authority"):
            classify(
                ("implementation",), role="temporary", claim_permanent_authority=True
            )

    def test_replacement_rejects_misleading_version(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            doc = root / "BASIL/docs/agents/ADAPTIVE_REASONING_POLICY.md"
            doc.parent.mkdir(parents=True)
            doc.write_text(
                "**BASIL-ARP-001 · Version 1.0.01**\nHistory 1.0.0", encoding="utf-8"
            )
            self.assertFalse(validate_policy(root))

    def test_runtime_xhigh_alias_preserves_unresolved_risk(self):
        result = classify(("handoff",), parent_effort="xhigh", prior_effort="xhigh")
        self.assertEqual(result.recommended_effort, "extra high")
        self.assertIsNone(result.effective_effort)

    def test_20_medium_parent(self):
        result = classify(("endpoint",), parent_effort="medium")
        self.assertEqual(result.recommended_effort, "extra high")
        self.assertIn("Parent is medium", result.fallback_behavior)
        self.assertIn("higher-effort review", result.fallback_behavior)
        self.assertIsNone(result.effective_effort)

    def test_invalid_inputs(self):
        for tags, opts in [
            ((), {}),
            (("unknown",), {}),
            (("implementation",), {"role": "08"}),
            (("handoff",), {"prior_effort": "unknown"}),
            (("handoff",), {"parent_effort": "invalid"}),
        ]:
            with self.assertRaises(ValueError):
                classify(tags, **opts)

    def test_role_matrix_matches_registry_and_parent_defaults(self):
        registry = json.loads(
            (AGENTS / "agent_registry.json").read_text(encoding="utf-8")
        )
        ids = [r["id"] for r in registry["roles"]]
        self.assertEqual(sorted(ids), [f"{n:02d}" for n in range(1, 8)])
        rows = re.findall(
            r"^\| (\d\d) (\w+) \| (High|Extra High) \|",
            POLICY.read_text(encoding="utf-8"),
            re.MULTILINE,
        )
        names = ["Atlas", "Ada", "Max", "Sentinel", "Sage", "Athena", "Clara"]
        self.assertEqual(
            rows,
            [
                (i, name, "Extra High" if i == "05" else "High")
                for i, name in zip(sorted(ids), names, strict=True)
            ],
        )

    def test_relative_document_links(self):
        for doc in (POLICY, *(AGENTS / "reasoning").glob("*.md")):
            for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                if not link.startswith(("https://", "#")):
                    self.assertTrue(
                        (doc.parent / link.split("#")[0]).exists(),
                        f"{doc.name} -> {link}",
                    )
