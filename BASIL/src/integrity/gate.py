"""Fail-closed research and publication boundary.

This module contains no trust roots. Production authorization must be supplied
by an independently verified integration service, which is not yet implemented.
"""
from __future__ import annotations

import re
from collections.abc import Mapping

SCHEMA = "basil-research-gate/1"
ARTIFACTS = (
    "raw", "processed", "intermediate", "preprocessing",
    "partition", "cache", "checkpoint", "prediction", "metric",
    "manifest", "dashboard", "figure", "export",
)
REQUIRED_EVIDENCE = frozenset({
    "schema", "candidate_commit", "endpoint_version", "endpoint_sha256",
    "snapshot_id", "split_version", "run_purpose", "data_origin",
    "is_synthetic", "source_checksums", "parent_artifact_ids",
    "authorization", "independent_verification", "artifacts", "source", "label_origin",
    "fallback_used", "synthetic_record_count", "eligibility_version", "run_id",
})
REQUIRED_AUTHORIZATIONS = (
    "institutional_access", "permitted_use", "endpoint_approval",
    "eligibility_approval", "partition_approval", "preprocessing_approval",
    "isolation_approval", "contamination_tests", "environment_approval",
    "independent_acceptance", "research_training", "storage_permission",
    "source_verification", "participant_isolation", "leakage_review",
    "end_to_end_lineage", "model_contract", "evaluation_contract", "scientific_release",
)


def _valid_sha(value: object) -> bool:
    return (isinstance(value, str) and len(value) == 64
            and all(char in "0123456789abcdef" for char in value))


def _clean_origin(item: Mapping) -> bool:
    return (item.get("run_purpose") == "research"
            and item.get("data_origin") == "real_patient"
            and item.get("is_synthetic") is False
            and item.get("label_origin") == "GDC.diagnoses.ajcc_pathologic_n"
            and item.get("fallback_used") is False
            and type(item.get("synthetic_record_count")) is int
            and item["synthetic_record_count"] == 0)


def _evidence_errors(evidence: object) -> list[str]:
    errors: list[str] = []
    if not isinstance(evidence, Mapping):
        return ["trusted_evidence_absent"]
    if set(evidence) != REQUIRED_EVIDENCE:
        errors.append("evidence_schema_incomplete_or_unknown")
    if evidence.get("schema") != SCHEMA:
        errors.append("evidence_schema_invalid")
    commit = evidence.get("candidate_commit")
    if not isinstance(commit, str) or not re.fullmatch("[a-f0-9]{40}", commit):
        errors.append("invalid_candidate_commit")
    for key in ("source", "run_id", "eligibility_version", "endpoint_version", "snapshot_id", "split_version"):
        value = evidence.get(key)
        if not isinstance(value, str) or not value or value != value.strip():
            errors.append("invalid_" + key)
    if not _valid_sha(evidence.get("endpoint_sha256")):
        errors.append("invalid_endpoint_digest")
    checksums = evidence.get("source_checksums")
    if (not isinstance(checksums, Mapping) or not checksums
            or any(not isinstance(k, str) or not k or not _valid_sha(v)
                   for k, v in checksums.items())):
        errors.append("source_checksums_unverified")
    parents = evidence.get("parent_artifact_ids")
    if (not isinstance(parents, (list, tuple)) or not parents
            or any(not isinstance(p, str) or not p for p in parents)
            or len(set(parents)) != len(parents)):
        errors.append("parent_lineage_incomplete")
    if not _clean_origin(evidence):
        errors.append("research_origin_or_purpose_invalid")
    auth = evidence.get("authorization")
    # Evidence references are necessary for triage, never sufficient for authority.
    if (not isinstance(auth, Mapping) or set(auth) != set(REQUIRED_AUTHORIZATIONS)
            or any(not _valid_sha(auth.get(k)) for k in REQUIRED_AUTHORIZATIONS)):
        errors.append("authorization_evidence_incomplete")
    if not _valid_sha(evidence.get("independent_verification")):
        errors.append("independent_verification_missing")
    artifacts = evidence.get("artifacts")
    if not isinstance(artifacts, Mapping) or set(artifacts) != set(ARTIFACTS):
        errors.append("artifact_lineage_incomplete")
    else:
        # Only earlier referenced content can be a parent, never a forward or self reference.
        seen = set(checksums.values()) if isinstance(checksums, Mapping) and all(
            _valid_sha(v) for v in checksums.values()) else set()
        if not isinstance(parents, list) or any(not _valid_sha(k) or k not in seen for k in parents):
            errors.append("unknown_source_parent")
        for name in ARTIFACTS:
            item = artifacts[name]
            if not isinstance(item, Mapping):
                errors.append("invalid_artifact_" + name)
                continue
            previous = item.get("parent_artifact_ids")
            content = item.get("sha256")
            identity = ("source", "run_id", "snapshot_id", "endpoint_version", "endpoint_sha256",
                        "split_version", "eligibility_version", "candidate_commit")
            if (not _clean_origin(item) or not _valid_sha(content) or content in seen
                    or any(not item.get(k) or item[k] != evidence.get(k) for k in identity)
                    or not isinstance(previous, list) or not previous
                    or any(not _valid_sha(k) or k not in seen for k in previous)):
                errors.append("unverified_artifact_" + name)
            else:
                seen.add(content)
    return sorted(set(errors))


def audit_research(evidence: object = None) -> dict[str, object]:
    """Return sanitized gate status. No caller-provided evidence can self-authorize."""
    errors = _evidence_errors(evidence)
    errors.append("external_trust_service_unconfigured")
    errors.append("provisional_endpoint_not_frozen")
    errors = sorted(set(errors))
    return {
        "schema": SCHEMA,
        "authorized": False,
        "run_purpose": "research",
        "gate_results": {name: "DENIED" for name in REQUIRED_AUTHORIZATIONS},
        "reasons": errors,
        "evidence_digest": None,
    }


def require_research(evidence: object = None) -> None:
    report = audit_research(evidence)
    raise PermissionError("Research execution denied: " + ",".join(report["reasons"]))


def require_publication(artifact: object) -> None:
    if not isinstance(artifact, Mapping):
        raise PermissionError("Publication denied: artifact_unverified")
    if not _clean_origin(artifact):
        raise PermissionError("Publication denied: synthetic_or_unknown_origin")
    parents = artifact.get("parent_artifact_ids")
    if not isinstance(parents, (list, tuple)) or not parents:
        raise PermissionError("Publication denied: parent_lineage_incomplete")
    if not _valid_sha(artifact.get("sha256")):
        raise PermissionError("Publication denied: artifact_checksum_invalid")
    raise PermissionError("Publication denied: independent_research_gate_unconfigured")
