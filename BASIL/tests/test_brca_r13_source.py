"""Synthetic R13 source and parent integrity checks.

These tests exercise fabricated records only. They confer no clinical or
research eligibility.
"""
from copy import deepcopy

import pytest

from BASIL.src.data.adapters.brca.r13_source import (
    r13_parent,
    r13_source,
    verify_r13_parent,
)
from BASIL.src.data.adapters.brca.snapshot import encode, sha


SCENARIOS = {"k4": (117, 131), "k5": (125, 131)}
IDENTIFIERS = (
    "participant_id", "case_id", "diagnosis_id", "specimen_id", "aliquot_id", "file_id"
)
WARNING = "SYNTHETIC · DEVELOPMENT ONLY · INELIGIBLE FOR SCIENTIFIC EVIDENCE"


@pytest.mark.parametrize("scenario,expected_counts", SCENARIOS.items())
def test_source_is_deterministic_complete_and_synthetic(scenario, expected_counts):
    source = r13_source(scenario)
    assert source == r13_source(scenario)
    assert source["scenario"] == scenario
    assert source["class_labels"] == ["pN0", "pN1-3"]
    assert source["is_synthetic"] is True
    assert source["research_eligible"] is False
    assert source["scientific_release"] is False
    assert source["warning"] == WARNING
    assert source["feature_names"] and len(source["feature_names"]) == 4
    assert len(source["records"]) == sum(expected_counts)
    assert [sum(row["label"] == label for row in source["records"])
            for label in source["class_labels"]] == list(expected_counts)

    for field in IDENTIFIERS:
        identifiers = [row[field] for row in source["records"]]
        assert all(type(value) is str and value for value in identifiers)
        assert len(identifiers) == len(set(identifiers))
    assert len({row["participant_id"] for row in source["records"]}) == len(source["records"])
    for row in source["records"]:
        assert row["edition"] == "7th"
        assert row["label"] == ("pN0" if row["ajcc_pathologic_n"] == "N0" else "pN1-3")
        assert type(row["label"]) is str
        assert type(row["tpm_unstranded"]) is list
        assert len(row["tpm_unstranded"]) == len(source["feature_names"])
        assert all(type(value) is float and value >= 0 for value in row["tpm_unstranded"])


def test_scenarios_have_disjoint_identifiers():
    left, right = r13_source("k4"), r13_source("k5")
    for field in IDENTIFIERS:
        assert {row[field] for row in left["records"]}.isdisjoint(
            {row[field] for row in right["records"]}
        )


@pytest.mark.parametrize("scenario", SCENARIOS)
def test_parent_digest_and_record_digests_are_independently_reproducible(scenario):
    source = r13_source(scenario)
    parent = r13_parent(source)
    assert parent["snapshot_id"] == sha(encode(source))
    assert parent["synthetic_record_count"] == len(source["records"])
    assert parent["warning"] == WARNING
    assert parent["research_split"] is False
    assert parent["research_training"] is False
    assert parent["scientific_release"] is False
    assert len(parent["records"]) == len(source["records"])
    for row, evidence in zip(source["records"], parent["records"], strict=True):
        assert evidence["record_sha256"] == sha(encode(row))
        assert evidence["measurement_sha256"] == sha(encode([
            source["feature_names"], row["tpm_unstranded"]
        ]))
        assert evidence["label_sha256"] == sha(encode([
            row["edition"], row["ajcc_pathologic_n"], row["label"]
        ]))
    assert verify_r13_parent(source, parent) == parent


@pytest.mark.parametrize("scenario", SCENARIOS)
def test_parent_rejects_changed_measurement_label_and_parent_flags(scenario):
    source = r13_source(scenario)
    parent = r13_parent(source)
    altered = deepcopy(source)
    altered["records"][0]["tpm_unstranded"][0] += 1.0
    with pytest.raises(ValueError):
        verify_r13_parent(altered, parent)
    altered = deepcopy(source)
    altered["records"][0]["label"] = (
        "pN1-3" if altered["records"][0]["label"] == "pN0" else "pN0"
    )
    with pytest.raises(ValueError):
        verify_r13_parent(altered, parent)
    promoted = deepcopy(parent)
    promoted["research_eligible"] = True
    with pytest.raises(ValueError):
        verify_r13_parent(source, promoted)
    promoted = deepcopy(parent)
    promoted["scientific_release"] = True
    with pytest.raises(ValueError):
        verify_r13_parent(source, promoted)


def test_parent_rejects_duplicate_ids_cross_scenario_and_type_substitution():
    source = r13_source("k4")
    parent = r13_parent(source)
    duplicate = deepcopy(source)
    duplicate["records"][1]["participant_id"] = duplicate["records"][0]["participant_id"]
    with pytest.raises(ValueError):
        r13_parent(duplicate)

    tuple_substitution = deepcopy(source)
    tuple_substitution["records"][0]["tpm_unstranded"] = tuple(
        tuple_substitution["records"][0]["tpm_unstranded"]
    )
    with pytest.raises(ValueError):
        r13_parent(tuple_substitution)

    with pytest.raises(ValueError):
        verify_r13_parent(r13_source("k5"), parent)


@pytest.mark.parametrize("scenario", ["", "K4", "k6", None, 4])
def test_unknown_scenarios_fail_closed(scenario):
    with pytest.raises(ValueError):
        r13_source(scenario)


@pytest.mark.parametrize("scenario, digest", [
    ("k4", "e14b3dfa0bbd263cd20399264c81ff87235daec5412df509e6994f91685f528e"),
    ("k5", "ec15ae9e56bd2cc93c09c1952a01806960d48bcec12678082a19a55efdd849f2"),
])
def test_published_parent_identity_and_rejection_boundaries(scenario, digest):
    source = r13_source(scenario)
    parent = r13_parent(source)
    assert sha(encode(parent)) == digest
    for field in ("diagnosis_id", "file_id"):
        altered = deepcopy(source)
        altered["records"][0][field] = altered["records"][1][field]
        with pytest.raises(ValueError):
            r13_parent(altered)
    for field in ("records", "feature_names"):
        altered = deepcopy(source)
        altered[field].reverse()
        with pytest.raises(ValueError):
            r13_parent(altered)
    for value in (float("nan"), float("inf"), None):
        altered = deepcopy(source)
        altered["records"][0]["tpm_unstranded"][0] = value
        with pytest.raises(ValueError):
            r13_parent(altered)
    for key, value in (("is_synthetic", 1), ("warning", ""), ("endpoint_sha256", "0" * 64),
                       ("research_eligible", 0), ("receipt", {})):
        with pytest.raises(ValueError):
            verify_r13_parent(source, {**parent, key: value})
    parent["records"][0]["record_sha256"] = "0" * 64
    with pytest.raises(ValueError):
        verify_r13_parent(source, parent)
