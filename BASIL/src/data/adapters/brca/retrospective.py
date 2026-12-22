"""M1 1.0.0 synthetic replay of A's archived characterization decisions.

No clinical timestamp, prospective interpretation or research import is available.
"""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from uuid import UUID

from .b_provenance import Ephemeral, Lineage, _issue, fingerprint, shared_digest
from .provisional import synthetic_projection

ASSESSMENT = "archived_expression_readout"

# Independent scenarios exercise missing, observed and same-day offsets. These
# are not a timeline for a patient and are not derived from any research inputs.
SCENARIOS = {"missing": (None, 90, ()), "same_day": (5, None, (5, None)),
             "unknown": (None, None, (None,)), "observed": (4, 7, (9, None))}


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
    timing: Timing
    label: str
    feature_names: tuple[str, ...]
    values: tuple[float, ...]
    lineage: Lineage


def _replay(scenario):
    if type(scenario) is not str or scenario not in SCENARIOS:
        raise ValueError("unsupported retrospective fixture")
    try:
        from .endpoint import EXPERIMENT, SPEC
        from .feasibility import flow
    except ImportError as error:
        raise ValueError("A eligibility verifier unavailable") from error

    fixture = json.loads((EXPERIMENT / "synthetic.json").read_bytes())
    schema, examples = synthetic_projection(SPEC, fixture)
    source = fixture["examples"][0]
    _, label, values = examples[0]
    procurement, receipt, starts = SCENARIOS[scenario]
    observed = timing(procurement, receipt, starts)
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
    linked = [(case, sample, aliquot, file)]
    result = flow([case], linked)
    decision, = result["decisions"]
    if (decision["decision"] != "eligible" or decision["labels"]["nodal7"] != label
            or decision["case_id"] != case["case_id"] or decision["sample_id"] != sample["sample_id"]
            or decision["aliquot_id"] != aliquot["aliquot_id"] or decision["file_id"] != file["file_id"]
            or decision["diagnosis_id"] != dx["diagnosis_id"]
            or observed.timing_flags != tuple(bool(result["flags"][name]) for name in
                ("procedure_unknown", "receipt_unknown", "treatment_dates_unknown"))):
        raise ValueError("inconsistent A eligibility decision")
    projection = dict(scenario=scenario, assessment=ASSESSMENT, timing=asdict(observed),
                      source=asdict(schema.origin), decision=decision, label=label,
                      features=tuple(name for name, _ in schema.columns), tpm_unstranded=values,
                      selection_parent=shared_digest(linked))
    return projection, schema.origin, observed


def synthetic_decision(scenario: str) -> dict:
    """Reproduce an artificial A decision for M1 interoperability and hostile tests."""
    return _replay(scenario)[0]


def project_retrospective(candidate: dict, *, assessment: str, synthetic: bool) -> ArchivedProjection:
    if synthetic is not True or assessment != ASSESSMENT or type(candidate) is not dict:
        raise ValueError("research and prospective interpretations disabled")
    expected, origin, observed = _replay(candidate.get("scenario"))
    if shared_digest(candidate) != shared_digest(expected):
        raise ValueError("altered retrospective evidence or eligibility")
    lineage = Lineage(origin, "unassigned", 1,
                      (expected["selection_parent"], fingerprint(expected["decision"]),
                       shared_digest(expected)), "archived-characterization/1")
    result = ArchivedProjection(assessment, observed, expected["label"], expected["features"],
                                expected["tpm_unstranded"], lineage)
    return _issue(result, lineage)
