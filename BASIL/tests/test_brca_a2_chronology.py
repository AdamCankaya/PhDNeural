"""Atlas R12. Only fabricated A2 examples, never an input or authorization API."""
import json
import sys
from copy import deepcopy
from pathlib import Path
from uuid import UUID

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.data.adapters.brca import assay, retrospective  # noqa: E402
from src.data.adapters.brca.endpoint import EXPERIMENT  # noqa: E402
from src.data.adapters.brca.feasibility import flow  # noqa: E402
from tests.test_brca_research_audit import pair  # noqa: E402


def uid(n):
    return str(UUID(int=n))


def candidates(example, start):
    diagnosis = dict(
        diagnosis_id=uid(1), diagnosis_is_primary_disease=True, days_to_diagnosis=0,
        classification_of_tumor="primary", tissue_or_organ_of_origin="Breast, NOS",
        morphology="0000/3", prior_treatment="No", treatments=[{"days_to_treatment_start": start}],
        ajcc_staging_system_edition=example["edition"], ajcc_pathologic_n=example["ajcc_pathologic_n"],
    )
    case = dict(case_id=uid(2), index_date="Diagnosis", diagnoses=[diagnosis],
                tissue_source_site={"code": "artificial"})

    def row(n, day, suffix):
        sample = dict(sample_id=uid(n), sample_type="Primary Tumor", tissue_type="Tumor",
                      tumor_descriptor="Primary", preservation_method="Unknown",
                      submitter_id="TCGA-ZZ-FAKE-01" + suffix,
                      days_to_sample_procurement=day, days_to_collection=6)
        return case, sample, {"aliquot_id": uid(n + 1)}, {
            "file_id": uid(n + 2), "analysis": {"workflow_version": "synthetic"}}

    return [row(3, 4, "A"), row(6, 2, "B")]


def project(record):
    return retrospective.project_retrospective(
        record, assessment=retrospective.ASSESSMENT, synthetic=True)


def check_choice(index, reverse, start, *, require_combined):
    example = json.loads((EXPERIMENT / "synthetic.json").read_bytes())["examples"][index]
    rows = candidates(example, start)
    case = rows[0][0]
    assert flow([case], rows[1:])["counts"]["eligible"] == 1
    result = flow([case], rows[::-1] if reverse else rows)
    decision, = result["decisions"]
    keys = ("sample_id", "aliquot_id", "file_id")
    assert tuple(decision[k] for k in keys) == (uid(3), uid(4), uid(5))
    assert result["counts"]["eligible"] == int(start == 9)
    if start == 3:
        assert decision["decision"] == "timing_conflict"
        assert "labels" not in decision
    else:
        assert decision["labels"]["nodal7"] == example["label"]

    scenario = "multiple" if start == 9 else "timing_conflict"
    if not require_combined:
        return
    record = retrospective.synthetic_decision(scenario, example_index=index)
    assert record["decision"] == decision
    # Independently built in UUID order, including the non-selected candidate.
    digest = retrospective.shared_digest
    assert record["selection_parent"] == digest(rows)
    changed = deepcopy(rows)
    changed[1][1]["days_to_sample_procurement"] = 1
    for invalid in (rows[:1], rows + rows[1:], changed, candidates(example, start + 1)):
        with pytest.raises(ValueError, match="altered retrospective"):
            project(dict(record, selection_parent=digest(invalid)))
    with pytest.raises(ValueError, match="altered retrospective"):
        project(dict(record, decision=flow([case], rows[1:])["decisions"][0]))

    if start == 3:
        with pytest.raises(ValueError, match="upstream exclusion"):
            project(record)
        return
    out = project(record)
    for key in ("case_id", "diagnosis_id", *keys):
        assert getattr(out, key) == decision[key]
    assert out.label == example["label"]
    assert out.values == tuple(example["tpm_unstranded"])
    assert out.timing.procurement_days == 4
    assert out.lineage.parent_artifact_ids == (
        digest(rows), retrospective.fingerprint(decision), digest(record))


@pytest.mark.parametrize("index", [0, 1])
@pytest.mark.parametrize("reverse", [False, True])
@pytest.mark.parametrize("start", [3, 9])
def test_atlas_choice(index, reverse, start):
    # Standalone A still has the older B module. Require rejection there.
    if "multiple" not in retrospective.SCENARIOS:
        with pytest.raises(ValueError):
            retrospective.synthetic_decision("multiple")
        check_choice(index, reverse, start, require_combined=False)
    else:
        check_choice(index, reverse, start, require_combined=True)


@pytest.mark.parametrize("reverse", [False, True])
def test_ambiguous_aliquot_refused_before_selection(reverse):
    case, file = pair(1)
    duplicate = deepcopy(case["samples"][0])
    duplicate.update(sample_id=uid(700), submitter_id=case["submitter_id"] + "-01B")
    case["samples"].append(duplicate)
    if reverse:
        case["samples"].reverse()
    with pytest.raises(ValueError, match="Ambiguous aliquot"):
        assay.link([case], [file])


def verify_combined_r12():
    """Explicit cross-branch check. A standalone pass never substitutes for this."""
    if not __debug__:
        raise RuntimeError("assertions required")
    for reverse in (False, True):
        test_ambiguous_aliquot_refused_before_selection(reverse)
        for index in (0, 1):
            for start in (3, 9):
                check_choice(index, reverse, start, require_combined=True)


if __name__ == "__main__":
    verify_combined_r12()
    print("SYNTHETIC ONLY: R12 combined checks passed")
