"""Synthetic development-only probes. No participant records, credentials or live requests."""

import hashlib
import sys
from pathlib import Path
from uuid import UUID

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from data.adapters.brca import assay, snapshot  # noqa: E402


def fabricated(n):
    def uid(offset):
        return str(UUID(int=n * 100 + offset))

    name = f"TCGA-ZZ-Z{n:03}"
    parent = dict(case_id=uid(1), submitter_id=name, project={"project_id": snapshot.PROJECT})
    tube = dict(aliquot_id=uid(3), submitter_id=name + "-01-FAKE")
    specimen = dict(sample_id=uid(2), submitter_id=name + "-01",
                    portions=[{"analytes": [{"aliquots": [tube]}]}])
    person = dict(parent, samples=[specimen])
    content = f"fabricated assay number {n}".encode()
    entity = dict(entity_id=uid(3), case_id=uid(1), entity_type="aliquot",
                  entity_submitter_id=tube["submitter_id"])
    listing = dict(file_id=uid(4), cases=[parent], associated_entities=[entity],
                   data_type=snapshot.KIND, data_format="TSV", experimental_strategy="RNA-Seq",
                   analysis=dict(workflow_type=snapshot.WORKFLOW, workflow_version="fabricated"),
                   access="open", state="released", file_size=len(content), file_name=f"fake-{n}.tsv",
                   md5sum=hashlib.md5(content, usedforsecurity=False).hexdigest())
    return person, listing, content


def test_cohort_identity_survives_input_permutation_and_rejects_cross_case_links():
    first, x, _ = fabricated(1)
    second, y, _ = fabricated(2)

    def mapping(cases, rows):
        return {case["case_id"]: row["file_id"]
                for case, _, _, row in assay.link(cases, rows)}

    expected = {first["case_id"]: x["file_id"], second["case_id"]: y["file_id"]}
    assert mapping([first, second], [y, x]) == expected
    assert mapping([second, first], [x, y]) == expected
    with pytest.raises(ValueError, match="Duplicate file"):
        mapping([first, second], [x, y, x])
    # Preserve each case and file identifier but exchange the actual aliquot.
    x["associated_entities"][0]["entity_id"] = y["associated_entities"][0]["entity_id"]
    with pytest.raises(ValueError, match="Conflicting specimen"):
        mapping([second, first], [x, y])


def test_cached_source_rejects_equal_length_corruption(tmp_path):
    _, row, raw = fabricated(3)
    original = assay.acquire(tmp_path, row, get=lambda *_: raw)
    assert original["sha256"] == hashlib.sha256(raw).hexdigest()
    assert assay.acquire(tmp_path, row, offline=True) == original
    path = next(tmp_path.rglob("*.tsv"))
    path.write_bytes(raw[:-1] + b"!")
    with pytest.raises(ValueError, match="checksum mismatch"):
        assay.acquire(tmp_path, row, offline=True)


def test_different_content_with_recomputed_md5_cannot_reuse_receipt(tmp_path):
    _, row, raw = fabricated(4)
    assay.acquire(tmp_path, row, get=lambda *_: raw)
    changed = raw[::-1]
    next(tmp_path.rglob("*.tsv")).write_bytes(changed)
    row["md5sum"] = hashlib.md5(changed, usedforsecurity=False).hexdigest()
    with pytest.raises(ValueError, match="receipt mismatch"):
        assay.acquire(tmp_path, row, offline=True)
