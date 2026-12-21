"""Offline synthetic-only boundary test of the A2 companion handoff."""
from pathlib import Path
import copy, json, sys
sys.path.insert(0,str(Path("BASIL").resolve()))
from src.data.adapters.brca import provenance as a
from src.data.adapters.brca.provisional import synthetic_projection
from src.evaluation.brca import BinaryPolicy
assert __debug__
a.policy_check()
fixture=a.POLICY["fixture_policy"]
sample=json.loads((a.EXPERIMENT/"synthetic.json").read_bytes())
assert a.POLICY["authorization"]["research_training"] is False
assert a.verify_fixture(sample,fixture)==fixture['warning']
from src.data.adapters.brca.fixture_parent import fixture_parent, verify_fixture_parent
parent = fixture_parent(sample, fixture)
assert verify_fixture_parent(sample, fixture, parent) == parent
for mutation in (
    {"parent_artifact_ids": []}, {"warning": ""}, {"scientific_release": True},
    {"records": list(reversed(parent["records"]))}, {"fallback_used": True},
    {"records": [dict(r, label_sha256="0"*64) for r in parent["records"]]},
):
    try:
        verify_fixture_parent(sample, fixture, dict(parent, **mutation))
    except ValueError:
        continue
    raise AssertionError("Accepted altered or incomplete source parent")
print("PASS 6 independent A parent substitutions rejected")
schema,rows=synthetic_projection(a.SPEC,sample)
assert schema.is_synthetic and len(rows)==fixture["synthetic_record_count"]
assert BinaryPolicy.from_endpoint(a.SPEC).class_labels==schema.class_labels
print("PASS reviewed independent A2 fixture -> B projection, C order and training denial")
def must_reject(example,decl):
    try: a.verify_fixture(example,decl)
    except ValueError: return
    raise AssertionError("A accepted a mutated example or declaration")
altered=copy.deepcopy(sample)
altered["examples"][0]["tpm_unstranded"][0]+=1
must_reject(altered,fixture)
must_reject(sample,dict(fixture,label_origin="simulated-other"))
must_reject(sample,dict(fixture,fallback_used=True))
must_reject(sample,dict(fixture,scientific_evidence=True))
must_reject(sample,dict(fixture,snapshot_id="forged"))
must_reject(sample,{k:v for k,v in fixture.items() if k!="source"})
print("PASS 6 A2 companion negative cases, no source replay or real data")
gaps=[]
try: synthetic_projection(a.SPEC,altered)
except ValueError: pass
else: gaps.append("standalone B projection accepts altered fixture without A verification")
if schema.snapshot_id != fixture['snapshot_id']: gaps.append("B snapshot does not preserve A fixture identity")
if not hasattr(schema,'warning'): gaps.append("B projection does not carry A warning")
if gaps:
    for gap in gaps: print('P0 BLOCKED:',gap)
    sys.exit(2)
