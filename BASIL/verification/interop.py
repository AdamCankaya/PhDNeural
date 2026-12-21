"""Independent P0 probes. Inputs are public schemas and fabricated rows only."""
import hashlib
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path("BASIL").resolve()))
from src.data.adapters.brca import provenance as a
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
