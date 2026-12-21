"""Fabricated adversarial metadata only. No patient data, trust roots or grants."""
import hashlib
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.integrity.gate import audit_research, require_publication, require_research


# Pin the expected policy independently. A removed gate must fail the test.
GATES = (
    "institutional_access", "permitted_use", "endpoint_approval", "eligibility_approval",
    "partition_approval", "preprocessing_approval", "isolation_approval", "contamination_tests",
    "environment_approval", "independent_acceptance", "research_training", "storage_permission",
    "source_verification", "participant_isolation", "leakage_review", "end_to_end_lineage",
    "model_contract", "evaluation_contract", "scientific_release",
)
KINDS = (
    "raw", "processed", "intermediate", "preprocessing", "partition", "cache", "checkpoint",
    "prediction", "metric", "manifest", "dashboard", "figure", "export",
)
DENIALS = {"external_trust_service_unconfigured", "provisional_endpoint_not_frozen"}


def fabricated_digest(name):
    return hashlib.sha256(("fabricated:" + name).encode()).hexdigest()


def forged_chain():
    # Simulate a caller claiming research origin for an entirely invented chain.
    identity = dict(
        data_origin="real_patient", is_synthetic=False, synthetic_record_count=0,
        run_purpose="research", fallback_used=False, label_origin="GDC.diagnoses.ajcc_pathologic_n",
        candidate_commit="a" * 40, endpoint_version="fabricated-endpoint",
        endpoint_sha256=fabricated_digest("endpoint"), snapshot_id="fabricated-snapshot",
        eligibility_version="fabricated-eligibility", split_version="fabricated-split",
        source="fabricated-source", run_id="fabricated-audit-sentinel",
    )
    root = parent = fabricated_digest("source")
    artifacts = {}
    for kind in KINDS:
        content = fabricated_digest(kind)
        artifacts[kind] = dict(identity, sha256=content, parent_artifact_ids=[parent])
        parent = content
    return dict(
        identity, schema="basil-research-gate/1", source_checksums={"fabricated-source": root},
        parent_artifact_ids=[root], artifacts=artifacts,
        independent_verification=fabricated_digest("independent"),
        authorization={key: fabricated_digest(key) for key in GATES},
    )


class UntrustedChainTests(unittest.TestCase):
    def assert_denied(self, evidence):
        report = audit_research(evidence)
        self.assertIs(report["authorized"], False)
        self.assertEqual(report["gate_results"], dict.fromkeys(GATES, "DENIED"))
        self.assertTrue(DENIALS.issubset(report["reasons"]))
        with self.assertRaises(PermissionError) as denied:
            require_research(evidence)
        public = json.dumps(report) + str(denied.exception)
        self.assertNotIn("fabricated-audit-sentinel", public)
        self.assertNotIn(fabricated_digest("source"), public)
        return set(report["reasons"])

    def test_structurally_consistent_forgery_never_grants_authority(self):
        evidence = forged_chain()
        # Prove that an incidental fixture error is not the reason for denial.
        self.assertEqual(self.assert_denied(evidence), DENIALS)
        for kind, artifact in evidence["artifacts"].items():
            with self.subTest(kind=kind), self.assertRaisesRegex(
                PermissionError, "independent_research_gate_unconfigured"
            ):
                require_publication(artifact)

    def test_omitted_or_self_declared_grant_at_every_gate(self):
        for gate in GATES:
            for mutation in ("absent", "boolean", "string"):
                evidence = forged_chain()
                claims = evidence["authorization"]
                if mutation == "absent":
                    del claims[gate]
                else:
                    claims[gate] = True if mutation == "boolean" else "approved"
                with self.subTest(gate=gate, mutation=mutation):
                    self.assertIn("authorization_evidence_incomplete", self.assert_denied(evidence))

    def test_individual_derivative_substitutions(self):
        for kind in KINDS:
            for field, value in (
                ("parent_artifact_ids", [fabricated_digest(kind)]),
                ("parent_artifact_ids", [fabricated_digest("unknown")]),
                ("sha256", fabricated_digest("source")),
                ("snapshot_id", "other-snapshot"), ("endpoint_version", "other-endpoint"),
                ("endpoint_sha256", fabricated_digest("other-endpoint")),
                ("split_version", "other-split"), ("run_id", "other-run"),
                ("eligibility_version", "other-eligibility"), ("candidate_commit", "b" * 40),
                ("data_origin", "synthetic"), ("synthetic_record_count", 1),
                ("label_origin", "alternating"), ("fallback_used", True),
            ):
                with self.subTest(kind=kind, field=field, value=value):
                    evidence = forged_chain()
                    evidence["artifacts"][kind][field] = value
                    self.assertIn("unverified_artifact_" + kind, self.assert_denied(evidence))
