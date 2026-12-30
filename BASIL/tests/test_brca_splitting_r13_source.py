"""R13 issuance controls. Only the independently pinned A module enables positive replay."""
from __future__ import annotations

import os
import sys
from collections import Counter
from copy import deepcopy
from dataclasses import replace
from importlib.util import find_spec
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data.adapters.brca.b_provenance import evidence_for, shared_digest
from src.data.adapters.brca.endpoint import SPEC
from src.data.preprocessing.brca import Options, fit, verify_payload
from src.data.splitting.r13 import _records, r13_development

PROVIDER = "src.data.adapters.brca.r13_source"
REQUIRE_ATLAS = "BASIL_R13_REQUIRE_ATLAS"


def _atlas_available():
    # A combined run must fail on a missing provider, never switch to standalone evidence.
    required = os.environ.get(REQUIRE_ATLAS)
    assert required in (None, "1"), f"set {REQUIRE_ATLAS}=1 or leave unset"
    available = find_spec(PROVIDER) is not None
    if required:
        assert available, "combined R13 requires the Atlas source module"
    return available


def test_r13_never_falls_back_or_accepts_a_self_declared_source():
    for value in (None, True, "K4", "k4 ", "k3", ["k5"]):
        with pytest.raises(ValueError, match="scenario"):
            r13_development(value)
    with patch.dict(sys.modules, {PROVIDER: None}):
        with pytest.raises(ValueError, match="verifier unavailable"):
            r13_development("k4")
    fake = SimpleNamespace(
        r13_source=lambda scenario: {"is_synthetic": True, "scenario": scenario},
        r13_parent=lambda source: {"snapshot_id": shared_digest(source)},
        verify_r13_parent=lambda source, parent: parent,
    )
    with patch.dict(sys.modules, {PROVIDER: fake}):
        with pytest.raises(ValueError, match="unverified R13"):
            r13_development("k5")
        with patch.object(fake, "verify_r13_parent", side_effect=RuntimeError("unavailable")), \
                patch("src.data.splitting.r13.reserve_once") as issue:
            with pytest.raises(ValueError, match="verification failed") as exc:
                r13_development("k4")
            assert isinstance(exc.value.__cause__, RuntimeError)
            issue.assert_not_called()


def test_r13_row_checks_precede_any_issuance():
    # Tiny, untrusted input for the row validator alone. Never a source or receipt.
    axis = ["ENSG90000000000.1", "ENSG90000000001.1"]
    ids = ("participant", "case", "diagnosis", "specimen", "aliquot", "file")
    rows = [
        dict({f"{key}_id": f"toy-{key}-{i}" for key in ids},
             edition="7th", ajcc_pathologic_n=raw, label=SPEC["label_mapping"][raw],
             tpm_unstranded=[0, 2.0])
        for i, raw in enumerate(("N0", "N1"))
    ]
    source = dict(records=rows, feature_names=axis)
    assert _records(source, (1, 1))[0] == tuple(axis)
    for key in ids:
        field = f"{key}_id"
        changed = deepcopy(source)
        changed["records"][1][field] = rows[0][field]
        with pytest.raises(ValueError, match="duplicate"):
            _records(changed, (1, 1))
    for values in ([0], [None, 1], [True, 1], [-1, 0], [float("nan"), 1], [1, float("inf")]):
        with pytest.raises(ValueError):
            _records(dict(source, records=[dict(rows[0], tpm_unstranded=values), rows[1]]), (1, 1))
    for changes in (dict(edition="8th"), dict(ajcc_pathologic_n="NX"), dict(label="pN1-3"),
                    dict(follow_up=3), dict(diagnosis_id="")):
        with pytest.raises(ValueError):
            _records(dict(source, records=[dict(rows[0], **changes), rows[1]]), (1, 1))
    for bad_axis in ([axis[0]] * 2, ["ENSG90000000000", axis[1]], ["pN0", axis[1]]):
        with pytest.raises(ValueError):
            _records(dict(source, feature_names=bad_axis), (1, 1))


def test_r13_source_boundary_rejects_unverified_parents():
    if not _atlas_available():
        # A partial provider cannot issue even if it can manufacture a source and parent.
        partial = SimpleNamespace(r13_source=lambda scenario: {}, r13_parent=lambda source: {})
        with patch.dict(sys.modules, {PROVIDER: partial}):
            for scenario in ("k4", "k5"):
                with pytest.raises(ValueError, match="verifier unavailable"):
                    r13_development(scenario)
        return
    _check_atlas_substitutions()


def _check_atlas_substitutions():
    from src.data.adapters.brca import r13_source as a

    from src.data.splitting.r13 import _PARENT_PINS

    # Even internally consistent A evidence must match B's independent parent pin.
    with patch.dict(_PARENT_PINS, k5=_PARENT_PINS["k4"]):
        with pytest.raises(ValueError, match="inconsistent R13 parent"):
            r13_development("k5")

    source = a.r13_source("k5")
    parent = a.r13_parent(source)
    with patch.object(a, "r13_source", return_value=source):
        with pytest.raises(ValueError):
            r13_development("k4")
    with patch.object(a, "r13_parent", return_value=parent):
        with pytest.raises(ValueError):
            r13_development("k4")
    for field in ("class_labels", "feature_names", "file_id", "diagnosis_id", "label", "tpm_unstranded"):
        changed = deepcopy(source)
        if field in ("class_labels", "feature_names"):
            changed[field].reverse()
        elif field == "tpm_unstranded":
            changed["records"][0][field][0] += 1
        else:
            changed["records"][0][field] = "replaced"
        with patch.object(a, "r13_source", return_value=changed):
            with pytest.raises(ValueError):
                r13_development("k5")


def test_r13_issuance_requires_complete_verified_source():
    if not _atlas_available():
        # Exercise the actual standalone installation without injecting an import failure.
        with patch("src.data.splitting.r13.reserve_once") as issue:
            for scenario in ("k4", "k5"):
                with pytest.raises(ValueError, match="verifier unavailable"):
                    r13_development(scenario)
            issue.assert_not_called()
        return
    _check_nine_training_only_folds()


def _check_nine_training_only_folds():
    from src.data.adapters.brca.r13_source import r13_parent, r13_source

    four, five = (r13_development(s) for s in ("k4", "k5"))
    assert four.receipt != five.receipt
    for scenario, dev, other, counts, k in (
        ("k4", four, five, (93, 104), 4), ("k5", five, four, (100, 104), 5),
    ):
        source = r13_source(scenario)
        assert r13_development(scenario).receipt == dev.receipt
        changed = ((dev.validation_folds[0] + 1) % k, *dev.validation_folds[1:])
        with pytest.raises(ValueError):
            replace(dev, validation_folds=changed).partition(0)
        assert dev.policy.split_version == "a2-proposed-1" and dev.policy.seed == 72
        assert dev.policy.folds == k
        assert dev.schema.class_labels == ("pN0", "pN1-3")
        assert Counter(r.label for r in dev.rows) == dict(zip(dev.schema.class_labels, counts, strict=True))
        origin = evidence_for(dev).origin
        assert not origin.research_eligible and not origin.scientific_release
        assert origin.parent_artifact_ids[-1] == shared_digest(r13_parent(source))
        assert origin.snapshot_id == shared_digest(source)
        indexed = {r["case_id"]: r for r in source["records"]}
        for row in dev.rows:
            original = indexed[row.case_id]
            assert row.label == original["label"]
            assert row.values == tuple(original["tpm_unstranded"])
        sizes = []
        appearances = Counter()
        for fold_id in range(k):
            train, valid = dev.partition(fold_id)
            assert {r.participant_id for r in train}.isdisjoint(r.participant_id for r in valid)
            appearances.update(r.participant_id for r in valid)
            support = Counter(r.label for r in valid)
            sizes.append(tuple(support[label] for label in dev.schema.class_labels))
            state = fit(dev, fold_id, Options(standardize=True),
                        train_participant_ids=tuple(row.case_id for row in train))
            payload = state.payload(dev)
            assert payload.feature_names == tuple(source["feature_names"])
            matrix = np.asarray([r.values for r in train])
            np.testing.assert_allclose(state.means, matrix.mean(axis=0))
            np.testing.assert_allclose(state.scales, matrix.std(axis=0))
            np.testing.assert_allclose(
                payload.X_valid, (np.asarray([r.values for r in valid]) - state.means) / state.scales,
            )
            verify_payload(dev, dev.receipt, state, payload)
            with pytest.raises(ValueError):
                verify_payload(dev, other.receipt, state, payload)
            with pytest.raises(ValueError, match="receipt"):
                verify_payload(dev, dev.receipt + "0", state, payload)
        assert appearances == {r.participant_id: 1 for r in dev.rows}
        expected = [(23, 26)] * 3 + [(24, 26)] if k == 4 else [(20, 20)] + [(20, 21)] * 4
        assert sorted(sizes) == expected
        assert sum(a * b for a, b in sizes) == (2418 if k == 4 else 2080)
