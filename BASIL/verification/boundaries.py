"""Independent Agent 4 QA. Generated rows only, simulated storage, no research fit."""
import sys
from dataclasses import replace
from tempfile import TemporaryDirectory
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path('BASIL').resolve()))
from tests.fixtures.brca_data.synthetic import synthetic
from src.data.adapters.brca.research_loader import load_cohort
from src.data.splitting import brca as splits, private_archive as archive

accepted=[]
def attempt(name, fn):
    try:
        item=fn()
    except (ValueError,PermissionError) as e:
        print(name,'REJECTED',type(e).__name__)
        return None
    print(name,'ACCEPTED')
    accepted.append(name)
    return item
def designated(mode):
    d,p=synthetic()
    d['is_synthetic']=mode
    for row in d['clinical']+d['assays']:
        row['is_synthetic']=mode
    return d,p
for mode in (True,False):
    for table in ('clinical','assays'):
        d,p=designated(mode)
        d[table][0]['is_synthetic']=not mode
        attempt('single-mixed-'+table+'-mode-'+str(mode),lambda: load_cohort(d,p,synthetic=mode))
d,p=designated(False)
cohort=attempt('fabricated-uniformly-redesignated-no-source-or-checksums', lambda:load_cohort(d,p,synthetic=False))
split=splits.SplitPolicy('qa-only',42,4,0.2,True,1,2,1,4)
with TemporaryDirectory() as root:
    mock=Path(root).resolve()/'mock'
    with patch.object(splits,'PRIVATE',mock),patch.object(archive,'PRIVATE',mock):
        syn=load_cohort(*synthetic(),synthetic=True)
        # The splitter must defend itself even when a loader blocks the first attack.
        forged=replace(syn, schema=replace(syn.schema, is_synthetic=False))
        folder=mock/archive.digest(forged.schema.snapshot_id)
        attempt('no-approval',lambda:splits.reserve_once(forged,split,folder))
        attempt('invented-approval-in-mock-root',lambda:splits.reserve_once(forged,split,folder,approval_id='fabricated-qa-only'))
        attempt('synthetic-reservation-inside-mock-research-root',lambda:splits.reserve_once(syn,split,mock/'misplaced'))
        attempt('research-write-to-mock-synthetic-root',lambda:archive.location(Path(root)/'dev',False,'test.json'))
if accepted:
    print('P0 BLOCKED, prohibited cases accepted:',len(accepted))
    sys.exit(2)
