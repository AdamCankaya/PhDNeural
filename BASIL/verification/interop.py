"""Independent P0 probes. Inputs are public schemas and fabricated rows only."""
import hashlib
import json
from copy import deepcopy
from pathlib import Path
import sys

sys.path.insert(0, str(Path("BASIL").resolve()))
from src.data.adapters.brca import provenance as a
from src.data.adapters.brca.feasibility import valid_time
from src.data.adapters.brca.retrospective import project_retrospective, synthetic_decision, timing
from src.data.adapters.brca.research_loader import load_cohort
from src.evaluation.brca import BinaryPolicy
from src.models.brca_provenance import verify_endpoint
from tests.fixtures.brca_data.synthetic import synthetic
from src.data.adapters.brca.provisional import synthetic_projection

a.policy_check()
policy = BinaryPolicy.from_endpoint(a.SPEC)
assert policy.positive_column == 1 and policy.threshold == .5
shared = json.dumps(a.SPEC, sort_keys=True, allow_nan=False, ensure_ascii=True) + "\n"
digest = hashlib.sha256(shared.encode("utf-8")).hexdigest()
assert digest == a.POLICY["endpoint_sha256"]
assert verify_endpoint(a.SPEC, digest) == digest
for encoding in (shared.rstrip("\n"), shared + "\n",
                 json.dumps(a.SPEC, sort_keys=True, separators=(",", ":"))):
    try:
        verify_endpoint(a.SPEC, hashlib.sha256(encoding.encode("utf-8")).hexdigest())
    except ValueError:
        continue
    raise AssertionError("accepted noncanonical endpoint digest")
print("PASS shared A/C digest and rejection of compact, missing-LF and extra-LF hashes")
for key in ("research_split", "research_training", "scientific_release"):
    assert a.POLICY["authorization"][key] is False
for key in ("available", "collected"):
    for missing in (True, False):
        data, contract = synthetic()
        if missing:
            del data["assays"][0][key]
        else:
            data["assays"][0][key] = None
        try:
            load_cohort(data, contract, synthetic=True)
        except (TypeError, ValueError):
            continue
        raise AssertionError("missing dates cannot authorize dated eligibility")
print("PASS A encoding, policy denial, clinical column order and four missing/null time cases")

# A retrospective screen can preserve unknowns. It cannot establish a dated baseline.
for procurement, receipt, treatment, allowed in (
    (None, 90, [], True), (5, None, [5, None], True), (None, None, [None], True),
    (6, 5, [], False), (6, 9, [3], False), (None, 9, [-1], False),
    (False, 9, [], False), (None, 0, [None, True], False), (0, 0, [0], True),
    (-1, None, [None], False), (7, 8, [9, None, 6], False), (0, 0.0, [], False),
):
    sample = {"days_to_sample_procurement": procurement, "days_to_collection": receipt}
    diagnosis = {"treatments": [{"days_to_treatment_start": day} for day in treatment]}
    assert valid_time(sample, diagnosis) is allowed
    try:
        observed = timing(procurement, receipt, treatment)
    except ValueError:
        assert not allowed
    else:
        assert allowed
        assert (observed.procurement_days, observed.receipt_days, observed.treatment_start_days) == (
            procurement, receipt, tuple(treatment))
        assert observed.timing_flags == (procurement is None, receipt is None,
                                         all(day is None for day in treatment))
data, contract = synthetic()
data["assays"][0].update(collected=-1, available=-2)
try:
    load_cohort(data, contract, synthetic=True)
except ValueError:
    pass
else:
    raise AssertionError("accepted reversed acquisition and availability")
print("PASS A/B retrospective timing (12 cases) and B reversed-date rejection")

example = json.loads((a.EXPERIMENT / "synthetic.json").read_bytes())
schema, rows = synthetic_projection(a.SPEC, example)
assert schema.origin.endpoint_sha256 == digest and len(rows) == a.POLICY["fixture_policy"]["synthetic_record_count"]
archive = "archived_expression_readout"


def deny(candidate, mode=archive, synthetic_only=True):
    try:
        project_retrospective(candidate, assessment=mode, synthetic=synthetic_only)
    except ValueError:
        return
    raise AssertionError("accepted altered timing, source, endpoint or assessment")


for name, offsets in (
    ("missing", (None, 90, ())), ("same_day", (5, None, (5, None))),
    ("unknown", (None, None, (None,))), ("observed", (4, 7, (9, None))),
):
    decision = synthetic_decision(name)
    result = project_retrospective(decision, assessment=archive, synthetic=True)
    assert result.assessment == archive and result.timing == timing(*offsets)
    assert result.label == rows[0][1] and result.values == rows[0][2]
    assert result.feature_names == tuple(gene for gene, _ in schema.columns)
    assert result.lineage.origin == schema.origin and result.lineage.split_version == "unassigned"
    assert decision["selection_parent"] in result.lineage.parent_artifact_ids
    deny(decision, mode="prospective")
    deny(decision, synthetic_only=False)
    for key in ("source", "selection_parent", "decision"):
        deny({k: v for k, v in decision.items() if k != key})
    for field, key, value in (
        ("timing", "timing_flags", tuple(not flag for flag in result.timing.timing_flags)),
        ("timing", "treatment_start_days", (*offsets[2], None)),
        ("timing", "procurement_days", offsets[1] if offsets[1] is not None else 91),
        ("source", "snapshot_id", "stale"),
        ("decision", "diagnosis_id", "wrong-parent"),
    ):
        altered = deepcopy(decision)
        altered[field][key] = value
        deny(altered)
    deny(dict(decision, features=(*result.feature_names, "timing_flags")))
    deny(dict(decision, selection_parent="f" * 64))
print("PASS A flow to B retrospective projection, ordered offsets, parents, feature exclusion and 48 refusals")
