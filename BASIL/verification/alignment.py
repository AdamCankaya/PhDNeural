"""Independent A/B synthetic alignment and fold checks, in memory only."""
from dataclasses import replace
from pathlib import Path
import json
import sys

import numpy as np

sys.path.insert(0, str(Path("BASIL").resolve()))
from src.data.adapters.brca.endpoint import EXPERIMENT, SPEC
from src.data.adapters.brca.fixture_parent import fixture_parent
from src.data.adapters.brca.provenance import POLICY
from src.data.adapters.brca.provisional import replay_a_cohort, synthetic_projection
from src.data.preprocessing.brca import Options, fit, verify_payload
from src.data.splitting.brca import SplitPolicy, reserve_once, open_development
from src.data.splitting.private_archive import SyntheticArchive
from src.data.adapters.brca.development_fixtures import synthetic
from src.data.adapters.brca.research_loader import load_cohort

assert __debug__ and SPEC["research_training_allowed"] is False
example = json.loads((EXPERIMENT / "synthetic.json").read_bytes())
parent = fixture_parent(example, POLICY["fixture_policy"])
schema, examples = synthetic_projection(SPEC, example, companion=POLICY, parent=parent)
cohort = replay_a_cohort()
assert schema == cohort.schema and schema.origin.parent_artifact_ids
# The pinned software recipe expands two hand-authored vectors, with no new information.
assert len(examples) == 2 and len(cohort.rows) == 20
for i, row in enumerate(cohort.rows):
    assert (row.case_id, row.participant_id) == (f"fake-case-{i}", f"fake-person-{i}")
    assert (row.label, row.values) == examples[i % 2][1:]
assert schema.class_labels == ("pN0", "pN1-3")
assert all(r.participant_id and len(r.values) == len(schema.columns) for r in cohort.rows)

# Exercise origin-derived membership changes using only generated records.
archive = SyntheticArchive()
policy = SplitPolicy("synthetic-split-v1", 42, 4, .2, True, 1, 2, 1, 4)
development = reserve_once(cohort, policy, archive)
assert development.receipt == reserve_once(cohort, policy, SyntheticArchive()).receipt
assert development is open_development(archive, schema, policy, development.rows[::-1],
                                       receipt=development.receipt)
indices = set(r.case_id for r in development.rows)
assert len(indices) == 16 and len(indices) < len(cohort.rows)
seen = set()
for fold in range(policy.folds):
    train, valid = development.partition(fold)
    training_ids = tuple(r.case_id for r in train)
    validation_ids = tuple(r.case_id for r in valid)
    assert not set(training_ids) & set(validation_ids)
    assert not seen & set(validation_ids)
    assert set(training_ids) | set(validation_ids) == indices
    seen.update(validation_ids)
    fitted = fit(development, fold, Options(standardize=True), train_participant_ids=training_ids)
    payload = fitted.payload(development)
    lineage = verify_payload(development, development.receipt, fitted, payload)
    assert lineage == payload.lineage
    assert payload.is_synthetic and payload.class_labels == schema.class_labels
    assert payload.feature_names == tuple(g for g, _ in schema.columns)
    assert payload.train_participant_ids == training_ids
    assert payload.valid_participant_ids == validation_ids
    assert tuple(payload.y_train) == tuple(r.label for r in train)
    assert tuple(payload.y_valid) == tuple(r.label for r in valid)
    raw = np.asarray([r.values for r in train])
    held = np.asarray([r.values for r in valid])
    np.testing.assert_allclose(payload.X_train, (raw - raw.mean(0)) / raw.std(0), atol=1e-12)
    np.testing.assert_allclose(payload.X_valid, (held - raw.mean(0)) / raw.std(0), atol=1e-12)

    changed = replace(payload, X_valid=payload.X_valid + 1000)
    try:
        verify_payload(development, development.receipt, fitted, changed)
    except ValueError:
        pass
    else:
        raise AssertionError("accepted independently perturbed validation values")

assert seen == indices

# Perturb only validation measurements in an independent, non-duplicated recipe.
def normalized(**kwargs):
    data, definition = synthetic((14, 14), **kwargs)
    data["clinical"].reverse()
    data["assays"] = data["assays"][7:] + data["assays"][:7]
    loaded = load_cohort(data, definition, synthetic=True)
    assert len(loaded.rows) == 28
    for row in loaded.rows:
        index = int(row.case_id.rsplit("-", 1)[1])
        assert row.label == definition.class_labels[index // 14]
        assert row.participant_id == row.case_id.replace("case", "person")
    return reserve_once(loaded, policy, SyntheticArchive())


base = normalized()
settings = Options(standardize=True, impute="median", all_missing="drop", unknown="ignore")
for index in range(policy.folds):
    train, valid = base.partition(index)
    ids = tuple(row.case_id for row in train)
    changed = normalized(scenario="stress", stress=[int(r.case_id.rsplit("-", 1)[1]) for r in valid])
    assert tuple(r.case_id for r in changed.partition(index)[1]) == tuple(r.case_id for r in valid)
    original = fit(base, index, settings, train_participant_ids=ids)
    perturbed = fit(changed, index, settings, train_participant_ids=ids)
    assert original.training_hash == perturbed.training_hash and original.lineage != perturbed.lineage
    assert original.means == perturbed.means and original.scales == perturbed.scales
    x, y = original.payload(base), perturbed.payload(changed)
    assert np.isfinite(x.X_train).all() and np.isfinite(y.X_valid).all()
    np.testing.assert_array_equal(x.X_train, y.X_train)
    assert not np.array_equal(x.X_valid, y.X_valid)
    try:
        verify_payload(base, base.receipt, perturbed, y)
    except ValueError:
        pass
    else:
        raise AssertionError("accepted a different synthetic recipe with identical training rows")

# A fully fabricated unsupported payload cannot enter the trusted adapter.
for bad in (
    dict(companion=dict(POLICY, endpoint_sha256="0" * 64)),
    dict(parent=dict(parent, snapshot_id="forged")),
    dict(example=dict(example, class_labels=list(reversed(example["class_labels"])))),
):
    try:
        synthetic_projection(SPEC, bad.get("example", example), companion=bad.get("companion", POLICY),
                             parent=bad.get("parent", parent))
    except ValueError:
        continue
    raise AssertionError("accepted unsupported fixture metadata")

print("PASS verified A parents, B in-memory receipt, four aligned patient-grouped folds, training-only scaling and fabricated tamper refusal")
