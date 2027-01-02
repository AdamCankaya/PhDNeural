"""Fabricated R8 linkage checks. Hand-scored outcomes are not source evidence."""
import copy
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "scripts"), str(ROOT.parent)]

import audit_brca_preview as audit  # noqa: E402
from data.adapters.brca import assay  # noqa: E402
from data.adapters.brca.feasibility import (  # noqa: E402
    candidates, flow, index_diagnosis, select, valid_time,
)
from BASIL.tests.test_brca_research_audit import pair, uid  # noqa: E402


def competing_pair():
    case, first = pair(1, "N1mi")
    other = copy.deepcopy(case["samples"][0])
    other.update(sample_id=uid(302), submitter_id=case["submitter_id"] + "-01B")
    aliquot = other["portions"][0]["analytes"][0]["aliquots"][0]
    aliquot.update(aliquot_id=uid(202), submitter_id=other["submitter_id"] + "-fixture")
    case["samples"].append(other)
    later = copy.deepcopy(first)
    later.update(id=uid(2), file_id=uid(2))
    later["associated_entities"][0].update(
        entity_id=uid(202), entity_submitter_id=aliquot["submitter_id"]
    )
    return case, [first, later]


def ancestry(row):
    case, sample, aliquot, file = row
    return (case["submitter_id"], case["case_id"], index_diagnosis(case)["diagnosis_id"],
            sample["sample_id"], aliquot["aliquot_id"], file["file_id"])


@pytest.mark.parametrize("reverse", [False, True])
@pytest.mark.parametrize("masked", [False, True])
def test_complete_candidate_ancestry_and_label_masking(reverse, masked):
    case, files = competing_pair()
    if reverse:
        files.reverse()
        case["samples"].reverse()
    if masked:
        dx = case["diagnoses"][0]
        for field in ("ajcc_pathologic_n", "ajcc_pathologic_stage", "ajcc_staging_system_edition"):
            del dx[field]
    links = assay.link([case], files)
    expected = [("TCGA-ZZ-0001", uid(101), uid(401), uid(300+i), uid(200+i), uid(i))
                for i in (1, 2)]
    assert sorted(map(ancestry, links)) == sorted(expected)
    assert ancestry(select(links)[uid(101)]) == expected[0]


def test_timing_failure_keeps_selected_link_even_with_eligible_alternative():
    case, files = competing_pair()
    case["samples"][0]["days_to_sample_procurement"] = 4
    case["samples"][1]["days_to_sample_procurement"] = 2
    case["diagnoses"][0]["treatments"] = [{"days_to_treatment_start": 3}]
    links = assay.link([case], files[::-1])
    assert valid_time(case["samples"][1], index_diagnosis(case))
    decision, = flow([case], links)["decisions"]
    assert decision["decision"] == "timing_conflict"
    assert (decision["sample_id"], decision["aliquot_id"], decision["file_id"]) == (
        uid(301), uid(201), uid(1)
    )


def test_first_exclusion_crosswalk_and_eligible_roster():
    fixtures = [pair(i, label) for i, label in enumerate(
        ["N0", "N1", "N2", "N0", "NX", "N1", "NX"], start=10
    )]
    cases, files = map(list, zip(*fixtures))
    cases[0]["samples"][0]["preservation_method"] = "FFPE"
    cases[0]["diagnoses"].append(dict(cases[0]["diagnoses"][0], diagnosis_id=uid(900)))
    cases[1]["diagnoses"][0]["prior_treatment"] = "Yes"
    cases[2]["samples"][0]["preservation_method"] = "Unknown"
    cases[4]["samples"][0]["days_to_sample_procurement"] = -1
    cases[5]["diagnoses"][0]["ajcc_staging_system_edition"] = "6th"
    cases[6]["samples"][0].pop("preservation_method")
    links = assay.link(cases, files[::-1])
    selected = select(links)
    result = flow(cases[::-1], links)
    owner = {row["case_id"]: row for row in result["decisions"]}
    assert len(owner) == len(result["decisions"]) == len(cases)
    # Hand-scored pairs in fixture order. Same filters, different first failures.
    expected = [
        ("no_eligible_specimen", "ambiguous_or_missing_index"),
        ("prior_treatment_or_unknown", "prior_treatment_or_unknown"),
        ("eligible", "eligible"), ("eligible", "eligible"),
        ("timing_conflict", "unknown_n"),
        ("unsupported_or_missing_edition", "unsupported_or_missing_edition"),
        ("no_eligible_specimen", "unknown_n"),
    ]
    crosswalk, alternate, original = [], set(), set()
    for case in cases:
        key = case["case_id"]
        dx = index_diagnosis(case)
        link = selected.get(key)
        # Test-only ordering of existing predicates, never a second runtime selector.
        if dx is None:
            reason = "ambiguous_or_missing_index"
        elif dx["prior_treatment"] != "No":
            reason = "prior_treatment_or_unknown"
        elif dx["ajcc_staging_system_edition"] != "7th":
            reason = "unsupported_or_missing_edition"
        elif "nodal7" not in dict(candidates(dx)):
            reason = "unknown_n"
        elif link is None:
            reason = "no_eligible_specimen"
        elif not valid_time(link[1], dx):
            reason = "timing_conflict"
        else:
            reason = "eligible"
            alternate.add((*ancestry(link), dict(candidates(dx))["nodal7"]))
        row = owner[key]
        crosswalk.append((row["decision"], reason))
        if row["decision"] == "eligible":
            original.add((case["submitter_id"], key, row["diagnosis_id"], row["sample_id"],
                          row["aliquot_id"], row["file_id"], row["labels"]["nodal7"]))
    assert crosswalk == expected
    assert alternate == original == {
        (f"TCGA-ZZ-{i:04}", uid(100+i), uid(400+i), uid(300+i), uid(200+i), uid(i), label)
        for i, label in [(12, "pN1-3"), (13, "pN0")]
    }
    assert result["classes"]["nodal7"] == {"pN1-3": 1, "pN0": 1}


def test_inventory_rejects_diagnosis_id_reused_across_cases():
    first, first_file = pair(20, "N0")
    second, second_file = pair(21, "N1")
    second["diagnoses"][0]["diagnosis_id"] = first["diagnoses"][0]["diagnosis_id"]
    linked = assay.link([first, second], [first_file, second_file])
    with pytest.raises(ValueError, match="Repeated diagnosis identifier"):
        audit.inventory([first, second], [first_file, second_file], linked, {})


@pytest.mark.parametrize("fault", ["sample", "aliquot", "parent", "missing"])
def test_inconsistent_unselected_candidate_stops_before_ranking(fault):
    case, files = competing_pair()
    other = case["samples"][1]
    if fault == "sample":
        other["sample_id"] = case["samples"][0]["sample_id"]
    elif fault == "aliquot":
        other["portions"][0]["analytes"][0]["aliquots"][0]["aliquot_id"] = uid(201)
    elif fault == "parent":
        files[1]["associated_entities"][0]["case_id"] = uid(999)
    else:
        files[1]["associated_entities"] = []
    with pytest.raises(ValueError):
        assay.link([case], files)
