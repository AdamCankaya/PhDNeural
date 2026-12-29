"""M1 synthetic replay of A's archived characterization decisions.

No clinical timestamp, prospective interpretation or research import is available.
"""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from types import MappingProxyType
from uuid import UUID

from .b_provenance import Ephemeral, Lineage, _issue, fingerprint, shared_digest
from .provisional import synthetic_projection

ASSESSMENT = "archived_expression_readout"

# Independent scenarios exercise missing, observed and same-day offsets. These
# are not a timeline for a patient and are not derived from any research inputs.
SCENARIOS = MappingProxyType({
    "missing": (None, 90, ()), "same_day": (5, None, (5, None)),
    "unknown": (None, None, (None,)), "observed": (4, 7, (9, None)),
    "multiple": (4, 6, (9,)), "timing_conflict": (4, 6, (3,)),
})


@dataclass(frozen=True)
class Timing:
    procurement_days: int | None
    receipt_days: int | None
    treatment_start_days: tuple[int | None, ...]
    timing_flags: tuple[bool, bool, bool]


def timing(procurement, receipt, starts) -> Timing:
    if type(starts) not in (list, tuple):
        raise ValueError("ordered treatment history required")
    for day in (procurement, receipt, *starts):
        if day is not None and (type(day) is not int or day < 0):
            raise ValueError("invalid diagnosis-relative day")
    if procurement is not None and any(
            day is not None and day < procurement for day in (receipt, *starts)):
        raise ValueError("receipt or treatment before known procurement")
    flags = procurement is None, receipt is None, all(day is None for day in starts)
    return Timing(procurement, receipt, tuple(starts), flags)


@dataclass(frozen=True)
class ArchivedProjection(Ephemeral):
    assessment: str
    case_id: str
    diagnosis_id: str
    sample_id: str
    aliquot_id: str
    file_id: str
    timing: Timing
    label: str
    feature_names: tuple[str, ...]
    values: tuple[float, ...]
    lineage: Lineage


def _fixture_links(case, sample, aliquot, file, scenario):
    links = [(case, sample, aliquot, file)]
    if scenario in ("multiple", "timing_conflict"):
        # The other assay is earlier and would pass even when treatment
        # predates the UUID-first specimen. It has no verified expression vector.
        other = dict(sample, sample_id=str(UUID(int=6)), days_to_sample_procurement=2,
                     submitter_id=sample["submitter_id"][:-1] + "B")
        links.insert(0, (case, other, dict(aliquot, aliquot_id=str(UUID(int=7))),
                         dict(file, file_id=str(UUID(int=8)))))
    return links


def _replay(scenario, example_index):
    if type(scenario) is not str or scenario not in SCENARIOS:
        raise ValueError("unsupported retrospective fixture")
    try:
        from .endpoint import EXPERIMENT, SPEC
        from .feasibility import flow, specimen_order
    except ImportError as error:
        raise ValueError("A eligibility verifier unavailable") from error

    fixture = json.loads((EXPERIMENT / "synthetic.json").read_bytes())
    schema, examples = synthetic_projection(SPEC, fixture)
    # Each index denotes a separate artificial replay, never a label override.
    if type(example_index) is not int or not 0 <= example_index < len(examples):
        raise ValueError("invalid verified example index")
    participant, label, values = examples[example_index]
    source, = (row for row in fixture["examples"] if row["participant"] == participant)
    procurement, receipt, starts = SCENARIOS[scenario]
    dx = dict(diagnosis_id=str(UUID(int=1)), diagnosis_is_primary_disease=True,
              days_to_diagnosis=0, classification_of_tumor="primary",
              tissue_or_organ_of_origin="Breast, NOS", morphology="0000/3",
              prior_treatment="No", ajcc_staging_system_edition=source["edition"],
              ajcc_pathologic_n=source["ajcc_pathologic_n"],
              treatments=[dict(days_to_treatment_start=t) for t in starts])
    case = dict(case_id=str(UUID(int=2)), index_date="Diagnosis",
                diagnoses=[dx], tissue_source_site={"code": "artificial"})
    # A validates the sample barcode syntax. Generate an artificial syntax-only key.
    sample = dict(sample_id=str(UUID(int=3)), sample_type="Primary Tumor", tissue_type="Tumor",
                  tumor_descriptor="Primary", preservation_method="Unknown",
                  submitter_id="-".join(("TCGA", "ZZ", "FAKE", "01A")),
                  days_to_sample_procurement=procurement, days_to_collection=receipt)
    aliquot = {"aliquot_id": str(UUID(int=4))}
    file = dict(file_id=str(UUID(int=5)), analysis={"workflow_version": "synthetic"})
    linked = _fixture_links(case, sample, aliquot, file, scenario)
    # A alone selects. Bind the complete candidate set (including treatment
    # history) in canonical order and require the exact assay carrying the vector.
    parent = shared_digest(sorted(linked, key=specimen_order))
    assay = {"case_id": case["case_id"], "sample_id": sample["sample_id"],
             "aliquot_id": aliquot["aliquot_id"], "file_id": file["file_id"]}
    result = flow([case], linked)
    decision, = result["decisions"]
    if any(decision.get(key) != value for key, value in assay.items()):
        raise ValueError("unexpected upstream specimen identity")
    projection = dict(scenario=scenario, assessment=ASSESSMENT, selection_parent=parent,
                      source=asdict(schema.origin), decision=decision)
    if example_index:
        projection["example_index"] = example_index
    if scenario == "timing_conflict":
        if decision != dict(assay, decision="timing_conflict") or result["counts"]["eligible"]:
            raise ValueError("expected upstream timing exclusion")
        return projection, schema.origin, None

    observed = timing(procurement, receipt, starts)
    if (decision.get("decision") != "eligible" or result["counts"]["eligible"] != 1
            or decision["labels"]["nodal7"] != label
            or decision["diagnosis_id"] != dx["diagnosis_id"]
            or observed.timing_flags != tuple(bool(result["flags"][name]) for name in
                ("procedure_unknown", "receipt_unknown", "treatment_dates_unknown"))):
        raise ValueError("inconsistent A eligibility decision")
    projection.update(timing=asdict(observed), label=label, tpm_unstranded=values,
                      features=tuple(name for name, _ in schema.columns))
    return projection, schema.origin, observed


def synthetic_decision(scenario: str, *, example_index: int = 0) -> dict:
    """Replay one complete verified synthetic example without overriding its label."""
    return _replay(scenario, example_index)[0]


def project_retrospective(candidate: dict, *, assessment: str, synthetic: bool) -> ArchivedProjection:
    if synthetic is not True or assessment != ASSESSMENT or type(candidate) is not dict:
        raise ValueError("research and prospective interpretations disabled")
    expected, origin, observed = _replay(candidate.get("scenario"), candidate.get("example_index", 0))
    if shared_digest(candidate) != shared_digest(expected):
        raise ValueError("altered retrospective evidence or eligibility")
    decision = expected["decision"]
    if observed is None or decision["decision"] != "eligible":
        raise ValueError("upstream exclusion cannot be projected")
    lineage = Lineage(origin, "unassigned", 1,
                      (expected["selection_parent"], fingerprint(decision),
                       shared_digest(expected)), "archived-characterization/2")
    result = ArchivedProjection(
        assessment=ASSESSMENT, case_id=decision["case_id"], diagnosis_id=decision["diagnosis_id"],
        sample_id=decision["sample_id"], aliquot_id=decision["aliquot_id"], file_id=decision["file_id"],
        timing=observed, label=expected["label"], feature_names=expected["features"],
        values=expected["tpm_unstranded"], lineage=lineage,
    )
    return _issue(result, lineage)
