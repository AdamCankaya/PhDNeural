"""Independent, deterministic software smoke data. Never clinical evidence."""
from __future__ import annotations

from hashlib import sha256
import json


WARNING = "SYNTHETIC · DEVELOPMENT ONLY · INELIGIBLE FOR SCIENTIFIC EVIDENCE"
SEED = 42027
COUNT = 12


def _record(index: int) -> dict[str, object]:
    key = f"fixture-{index:02d}"
    return {
        "record_id": key,
        "run_purpose": "development_only",
        "warning": WARNING,
        "fallback_used": False,
        "scientific_evidence": False,
        "parent_artifact_ids": ["BASIL.integrity.demo.v1"],
        "data_origin": "independently_fabricated",
        "is_synthetic": True,
        "label_origin": "deterministic_software_fixture",
        "source": "BASIL.integrity.demo.v1",
        "synthetic_record_count": COUNT,
        "seed": SEED,
        "values": [((index * 17 + j * 11 + SEED) % 101) / 101 for j in range(4)],
    }


def smoke_report() -> dict[str, object]:
    """Return a deterministic fabricated payload for software plumbing tests."""
    records = [_record(i) for i in range(COUNT)]
    payload = json.dumps(records, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return {
        "schema": "basil-synthetic-smoke/1",
        "run_purpose": "development_only",
        "warning": WARNING,
        "data_origin": "independently_fabricated",
        "is_synthetic": True,
        "label_origin": "deterministic_software_fixture",
        "source": "BASIL.integrity.demo.v1",
        "snapshot_id": sha256(payload.encode("utf-8")).hexdigest(),
        "synthetic_record_count": COUNT,
        "fallback_used": False,
        "parent_artifact_ids": ["BASIL.integrity.demo.v1"],
        "source_checksums": {"fabricated_rows": sha256(payload.encode("utf-8")).hexdigest()},
        "records": records,
        "scientific_evidence": False,
        "research_eligible": False,
    }
