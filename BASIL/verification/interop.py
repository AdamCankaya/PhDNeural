"""Independent P0 probes. Inputs are public schemas and fabricated rows only."""
import hashlib
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path("BASIL").resolve()))
from src.data.adapters.brca import provenance as a
from src.data.adapters.brca.feasibility import valid_time
from src.data.adapters.brca.research_loader import load_cohort
from src.evaluation.brca import BinaryPolicy
from src.models.brca_provenance import verify_endpoint
from tests.fixtures.brca_data.synthetic import synthetic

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
data, contract = synthetic()
data["assays"][0].update(collected=-1, available=-2)
try:
    load_cohort(data, contract, synthetic=True)
except ValueError:
    pass
else:
    raise AssertionError("accepted reversed acquisition and availability")
print("PASS A retrospective timing screen (12 cases) and B reversed-date rejection")
print("M1 pending separate review of B retrospective projection and verified timing parents")
