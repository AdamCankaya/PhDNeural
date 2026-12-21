"""P0 authorization and publication gate tests. All values are fabricated."""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.integrity.gate import (
    ARTIFACTS, REQUIRED_AUTHORIZATIONS, SCHEMA, audit_research,
    require_publication, require_research,
)


def fabricated_evidence():
    artifact = {
        "data_origin": "real_patient",
        "is_synthetic": False,
        "run_purpose": "research",
        "sha256": "a" * 64,
        "parent_artifact_ids": ["fabricated-parent"],
    }
    return {
        "schema": SCHEMA,
        "candidate_commit": "fabricated-commit",
        "endpoint_version": "fabricated-provisional",
        "endpoint_sha256": "b" * 64,
        "snapshot_id": "fabricated-snapshot",
        "split_version": "fabricated-split",
        "run_purpose": "research",
        "data_origin": "real_patient",
        "is_synthetic": False,
        "source_checksums": {"fabricated-source": "c" * 64},
        "parent_artifact_ids": ["fabricated-root"],
        "authorization": {name: True for name in REQUIRED_AUTHORIZATIONS},
        "independent_verification": True,
        "artifacts": {name: dict(artifact) for name in ARTIFACTS},
    }


class GateTests(unittest.TestCase):
    def test_research_always_denied_in_unconfigured_environment(self):
        for evidence in (None, fabricated_evidence()):
            with self.subTest(present=evidence is not None):
                with self.assertRaises(PermissionError):
                    require_research(evidence)
                report = audit_research(evidence)
                self.assertFalse(report["authorized"])
                self.assertEqual(set(report["gate_results"].values()), {"DENIED"})
                self.assertIn("external_trust_service_unconfigured", report["reasons"])
                self.assertIn("provisional_endpoint_not_frozen", report["reasons"])

    def test_mixed_or_untrusted_evidence_is_rejected(self):
        for field, value in (
            ("is_synthetic", True),
            ("data_origin", "unknown"),
            ("authorization", {}),
            ("source_checksums", {}),
            ("parent_artifact_ids", []),
        ):
            evidence = fabricated_evidence()
            evidence[field] = value
            with self.subTest(field=field), self.assertRaises(PermissionError):
                require_research(evidence)

    def test_every_artifact_class_requires_lineage(self):
        for kind in ARTIFACTS:
            evidence = fabricated_evidence()
            evidence["artifacts"][kind]["is_synthetic"] = True
            with self.subTest(kind=kind):
                self.assertIn("unverified_artifact_" + kind,
                              audit_research(evidence)["reasons"])

    def test_boolean_attestations_and_derivative_substitution(self):
        evidence = fabricated_evidence()
        self.assertIn("authorization_evidence_incomplete", audit_research(evidence)["reasons"])
        for field, value in (("label_origin", "median"), ("fallback_used", True),
                             ("synthetic_record_count", 1), ("synthetic_record_count", False),
                             ("is_synthetic", True)):
            bad = dict(evidence, **{field: value})
            self.assertIn("research_origin_or_purpose_invalid", audit_research(bad)["reasons"])
        for kind in ARTIFACTS:
            bad = copy.deepcopy(evidence)
            bad["artifacts"][kind]["parent_artifact_ids"] = ["0" * 64]
            self.assertIn("unverified_artifact_" + kind, audit_research(bad)["reasons"])

    def test_approval_cannot_be_supplied_as_a_string(self):
        evidence = fabricated_evidence()
        evidence["authorization"] = "approved"
        self.assertIn("authorization_evidence_incomplete",
                      audit_research(evidence)["reasons"])

    def test_publication_rejects_synthetic_unknown_and_forged_artifacts(self):
        for item in (
            None,
            {"is_synthetic": True, "run_purpose": "research"},
            {"is_synthetic": None, "run_purpose": "research"},
            {"is_synthetic": False, "run_purpose": "demo"},
            {"is_synthetic": False, "run_purpose": "research",
             "parent_artifact_ids": [], "sha256": "d" * 64},
            {"is_synthetic": False, "run_purpose": "research",
             "parent_artifact_ids": ["fake"], "sha256": "not-a-checksum"},
            {"is_synthetic": False, "run_purpose": "research",
             "parent_artifact_ids": ["fake"], "sha256": "e" * 64},
        ):
            with self.subTest(item=item), self.assertRaises(PermissionError):
                require_publication(item)


if __name__ == "__main__":
    unittest.main()
