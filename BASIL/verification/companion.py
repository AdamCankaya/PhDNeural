"""Independent H4 source-to-derived-artifact verification on fabricated fixtures only."""
from __future__ import annotations

from copy import deepcopy
from dataclasses import replace
import json
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path("BASIL").resolve()))
sys.path.insert(0, str(Path("BASIL/tests").resolve()))

from src.data.adapters.brca import provenance as a
from src.data.adapters.brca.b_provenance import WARNING, evidence_for
from src.data.adapters.brca.fixture_parent import fixture_parent, verify_fixture_parent
from src.data.adapters.brca.provisional import synthetic_projection
from src.data.preprocessing.brca import verify_payload
from tests.test_brca_loader_combined import verify_combined
from tests.test_brca_model_integration import fixture_inputs


def reject(name, operation):
    try:
        operation()
    except (ValueError, PermissionError):
        return
    raise AssertionError("accepted altered source or derivative " + name)


a.policy_check()
fixture = a.POLICY["fixture_policy"]
sample = json.loads((a.EXPERIMENT / "synthetic.json").read_bytes())
parent = fixture_parent(sample, fixture)
origin = verify_fixture_parent(sample, fixture, parent)
assert a.verify_fixture(sample, fixture) == fixture["warning"]
assert origin["warning"] == WARNING
assert origin["synthetic_record_count"] == fixture["synthetic_record_count"]
print("PASS A verified synthetic fixture parent and permanent warning")

# Mutations are applied to copies of fabricated fixtures and parent receipts.
for name, changed in (
    ("missing-parent-list", dict(parent, parent_artifact_ids=[])),
    ("lost-warning", dict(parent, warning="")),
    ("publication-promotion", dict(parent, scientific_release=True)),
    ("reordered-parent-records", dict(parent, records=list(reversed(parent["records"])))),
    ("substituted-label-parent", dict(parent, records=[
        dict(row, label_sha256="0" * 64) for row in parent["records"]
    ])),
    ("fallback-parent", dict(parent, fallback_used=True)),
    ("altered-source-measurement", None),
):
    if name == "altered-source-measurement":
        changed_sample = deepcopy(sample)
        changed_sample["examples"][0]["tpm_unstranded"][0] += 1
        reject(name, lambda value=changed_sample: a.verify_fixture(value, fixture))
        reject("altered-measurement-parent", lambda value=changed_sample:
               verify_fixture_parent(value, fixture, parent))
    else:
        reject(name, lambda value=changed: verify_fixture_parent(sample, fixture, value))

schema, projected = synthetic_projection(a.SPEC, sample, companion=a.POLICY, parent=parent)
assert schema.snapshot_id == origin["snapshot_id"]
assert schema.origin == evidence_for(schema) and schema.origin.warning == WARNING
assert len(projected) == fixture["synthetic_record_count"]
assert schema.class_labels == tuple(a.SPEC["class_labels"])
print("PASS B projection preserves A snapshot, parent and warning")

altered = deepcopy(sample)
altered["examples"][0]["tpm_unstranded"][0] += 1
for declaration in (
    dict(fixture, label_origin="simulated-other"), dict(fixture, fallback_used=True),
    dict(fixture, scientific_evidence=True), dict(fixture, snapshot_id="forged"),
    {key: value for key, value in fixture.items() if key != "source"},
):
    reject("substituted A declaration", lambda: a.verify_fixture(sample, declaration))
reject("B default projection with altered fixture", lambda: synthetic_projection(a.SPEC, altered))
reject("B projection with altered fixture", lambda:
       synthetic_projection(a.SPEC, altered, companion=a.POLICY, parent=parent))

records = fixture_inputs(a.EXPERIMENT)
assert records, "no independently prepared synthetic folds"
verified = []
for fold_index, record in enumerate(records):
    lineage = verify_payload(record["development"], record["receipt"],
                             record["fitted"], record["payload"])
    assert lineage.origin == schema.origin
    assert lineage.origin.snapshot_id == origin["snapshot_id"]
    assert lineage.warning == WARNING
    assert record["payload"].fold_id == record["fitted"].fold_id == fold_index
    assert lineage.parent_artifact_ids
    assert lineage.origin.endpoint_sha256 == a.POLICY["endpoint_sha256"]
    verified.append((record, lineage))
print("PASS each fold independently replays A source through B fit and payload")

first_record, first_lineage = verified[0]
other_record, _ = verified[1]
reject("changed receipt", lambda: verify_payload(
    first_record["development"], "0" * 64, first_record["fitted"], first_record["payload"]))
reject("cross-fold fitted state", lambda: verify_payload(
    first_record["development"], first_record["receipt"], other_record["fitted"],
    first_record["payload"]))
reject("cross-fold payload", lambda: verify_payload(
    first_record["development"], first_record["receipt"], first_record["fitted"],
    other_record["payload"]))
reject("altered payload values", lambda: verify_payload(
    first_record["development"], first_record["receipt"], first_record["fitted"],
    replace(first_record["payload"], X_valid=first_record["payload"].X_valid + 0.5)))
assert evidence_for(first_record["payload"]) == first_lineage
for forged in (replace(first_lineage, parent_artifact_ids=()), replace(first_lineage, warning=""),
               replace(first_lineage, origin=replace(first_lineage.origin, source_checksums=()))):
    reject("altered payload lineage", lambda: verify_payload(
        first_record["development"], first_record["receipt"], first_record["fitted"],
        replace(first_record["payload"], lineage=forged)))
print("PASS receipt, parent, fit and payload substitutions denied")

# Ensure a process-local artifact cannot become a persistent cache or be reopened.
from src.data.splitting.private_archive import location
reject("persistent synthetic cache", lambda: location(Path(tempfile.gettempdir()) / "basil-p0-cache",
                                                       True, "cache.json"))
combined_schema, combined_rows = verify_combined()
assert combined_schema.origin == schema.origin and combined_rows == projected
print("PASS combined A/B source and fold replay, synthetic outputs remain ineligible")
