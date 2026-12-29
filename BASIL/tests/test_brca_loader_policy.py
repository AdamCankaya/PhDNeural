"""Fabricated UUIDs and class counts only. No records or reservations."""

import sys
from copy import deepcopy
from pathlib import Path
from uuid import UUID

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data.adapters.brca.endpoint import SPEC
from src.data.adapters.brca.provisional import propose_split, select_uuid
from src.data.adapters.brca.research_loader import load_cohort
from tests.fixtures.brca_data.synthetic import synthetic


def test_a2_uuid_selection_disagrees_with_earliest_specimen():
    """R12. The generic dated example is not the archived A2 selector."""
    data, policy = synthetic(scenario="repeat")
    extra = data["assays"][-1]
    pair = [row for row in data["assays"] if row["case_id"] == extra["case_id"]]
    early, late = sorted(pair, key=lambda row: row["collected"])
    assert early["collected"] < late["collected"]
    assert policy.selection == "earliest"
    dated = load_cohort(data, policy, synthetic=True)
    selected, = [row for row in dated.rows if row.case_id == extra["case_id"]]
    assert selected.specimen_id == early["specimen_id"]

    # Fabricated one-case links. Keep the verified dated records unchanged.
    links = {
        late["specimen_id"]: tuple(str(UUID(int=i)) for i in (1, 5, 6)),
        early["specimen_id"]: tuple(str(UUID(int=i)) for i in (2, 3, 4)),
    }
    for order in (pair, pair[::-1]):
        result = select_uuid([links[row["specimen_id"]] for row in order])
        assert result == links[late["specimen_id"]]
        assert result != links[selected.specimen_id]


def test_selector_requires_ordered_links():
    link = tuple(str(UUID(int=i)) for i in (1, 2, 3))
    for malformed in ([dict.fromkeys(link)], [set(link)], [None], None, [link[:2]], {link}):
        with pytest.raises(ValueError):
            select_uuid(malformed)


@pytest.mark.parametrize("drift", [
    {"rule": "ignore minima"}, {"max_recall_half_width": 0.3},
    {"development_folds": [5.0, 4, 3, 2]}, {"fallback": True},
])
def test_planner_rejects_same_version_drift(drift):
    spec = deepcopy(SPEC)
    spec["split"].update(drift)
    with pytest.raises(ValueError):
        propose_split(spec, {"pN0": 125, "pN1-3": 125}, seed=13)


def test_planner_rejects_malformed_or_partial_contract():
    partial = deepcopy(SPEC)
    del partial["split"]["rule"]
    for spec in (partial, {}, None, dict(SPEC, split=None), dict(SPEC, prospective=True)):
        with pytest.raises(ValueError):
            propose_split(spec, {"pN0": 125, "pN1-3": 125}, seed=13)
