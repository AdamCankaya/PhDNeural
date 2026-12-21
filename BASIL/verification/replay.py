"""Agent 4 local verification only. Synthetic development, ineligible for evidence."""
from pathlib import Path
import sys, json, tempfile, copy
from dataclasses import fields as schema_fields, replace
import numpy as np
sys.path.insert(0, str(Path("BASIL").resolve()))
from src.data.adapters.brca.provenance import POLICY
from src.data.adapters.brca.endpoint import SPEC,validate_example,validate_contract,nodal_label
from src.data.adapters.brca.provisional import synthetic_projection
from src.data.adapters.brca.research_loader import load_cohort, Policy, SCHEMA
from src.data.splitting.brca import SplitPolicy, reserve_once, open_development
from src.data.preprocessing.brca import Options, fit, restore
from src.models.brca_baselines import Fold, validate_fold
from src.evaluation.brca_oof import Design, run_oof
from src.evaluation.brca import BinaryPolicy, evaluate
assert __debug__ and SPEC['research_training_allowed'] is False
fails=[]
def reject(name,fn):
    try:
        fn()
    except ValueError:
        fails.append(name)
        return
    raise AssertionError('accepted '+name)
labels=('pN0','pN1-3')
assert tuple(SPEC['class_labels'])==labels
policy=BinaryPolicy.from_endpoint(SPEC)
assert policy.positive_column==1 and policy.threshold==0.5
genes=['ENSG%011d.1'%i for i in (90000000003,90000000002,90000000001)]
rng=np.random.default_rng(42027)
ex=dict(is_synthetic=True,endpoint_version=SPEC['version'],class_labels=list(labels),feature_names=genes,examples=[])
data=dict(schema_version=SCHEMA,snapshot_id='qa-synthetic-only-v1',is_synthetic=True,time_unit='days',clinical=[],assays=[])
ep=SPEC['label_field']
bp=Policy(SPEC['version'],ep,labels,dict(SPEC['label_mapping']),dict.fromkeys(genes,'numeric'),('outcome','follow_up'),{'origin':'invented'},'unique','days')
for i in range(40):
    case=f'qa-case-{i:02}'
    keys=dict(case_id=case,participant_id=f'qa-person-{i:02}',is_synthetic=True)
    raw=('N0','N1a','N0 (i+)','N2b')[i%4]
    vals=rng.uniform(0.2,8.0,size=3).tolist()
    assert nodal_label(raw,'7th')==labels[i%2]
    ex['examples'].append(dict(participant=case,edition='7th',ajcc_pathologic_n=raw,label=labels[i%2],tpm_unstranded=vals))
    data['clinical'].append(dict(**keys,index_time=0,labels={ep:raw}))
    data['assays'].append(dict(**keys,specimen_id=f'qa-spec-{i}',aliquot_id=f'qa-aliquot-{i}',collected=-2,available=-1,descriptors={'origin':'invented'},features=dict(zip(genes,vals))))
rng.shuffle(data['clinical'])
rng.shuffle(data['assays'])
validate_contract(SPEC)
validate_example(ex)
schema,projected=synthetic_projection(SPEC,ex)
cohort=load_cohort(data,bp,synthetic=True)
assert tuple((r.case_id,r.label,r.values) for r in cohort.rows)==projected
expected={f'qa-case-{i:02}':('pN0' if i%2==0 else 'pN1-3') for i in range(40)}
assert len(cohort.rows)==40 and {r.case_id:r.label for r in cohort.rows}==expected
assert cohort.schema.columns==schema.columns and cohort.schema.is_synthetic
assert all(r.participant_id==r.case_id.replace('case','person') for r in cohort.rows)
reject('endpoint-change',lambda: BinaryPolicy.from_endpoint(dict(SPEC,research_training_allowed=True)))
reject('wrong-class-order',lambda: synthetic_projection(SPEC,dict(ex,class_labels=list(labels[::-1]))))
def invalid(table,key,value):
    d=copy.deepcopy(data)
    d[table][0][key]=value
    return load_cohort(d,bp,synthetic=True)
reject('missing-outcome',lambda: invalid('clinical','labels',{}))
reject('unknown-outcome',lambda: invalid('clinical','labels',{ep:'not-valid'}))
reject('nonfinite',lambda: invalid('assays','features',dict.fromkeys(genes,float('nan'))))
reject('duplicate-person',lambda: invalid('clinical','participant_id',data['clinical'][1]['participant_id']))
reject('target-feature',lambda: load_cohort(data,replace(bp,features={**bp.features,ep:'numeric'}),synthetic=True))
later=invalid('assays','available',1)
assert len(later.rows)==39 and data['assays'][0]['case_id'] not in {r.case_id for r in later.rows}
print('PASS independently generated A2/B1 labels, clinical-assay joins, feature axis, future exclusion')
sp=SplitPolicy('qa-split-v1',492,4,0.20,True,1,2,1,4,'ceil_per_class')
opts=Options(standardize=True)
def replay(directory,negative):
    dev=reserve_once(cohort,sp,directory)
    assert dev==open_development(directory,dev.schema,sp,dev.rows[::-1],receipt=dev.receipt)
    if negative:
        reject('bad-receipt',lambda:open_development(directory,dev.schema,sp,dev.rows,receipt='incorrect'))
        changed=replace(dev.rows[0],values=(20.,5.,4.))
        reject('tampered-replay',lambda:open_development(directory,dev.schema,sp,(changed,*dev.rows[1:]),receipt=dev.receipt))
    ids={r.case_id for r in dev.rows}
    assert len(ids)==32
    holdout={r.case_id for r in cohort.rows}-ids
    seen=set()
    folds=[]
    roster=[]
    for i in range(4):
        tr,va=dev.partition(i)
        t=tuple(r.case_id for r in tr)
        v=tuple(r.case_id for r in va)
        assert not (set(t)&set(v) or set(v)&seen or (set(t)|set(v))&holdout)
        assert (set(t)|set(v))==ids
        seen.update(v)
        state=fit(dev,i,opts,train_participant_ids=t)
        if negative:
            perturbed=replace(dev,rows=tuple(
                replace(r,values=tuple(x+1000 for x in r.values)) if r.case_id in v else r
                for r in dev.rows))
            refit=fit(perturbed,i,opts,train_participant_ids=t)
            assert state==refit
            np.testing.assert_array_equal(state.payload(dev).X_train,refit.payload(perturbed).X_train)
            assert not np.array_equal(state.payload(dev).X_valid,refit.payload(perturbed).X_valid)
            foreign=replace(dev,schema=replace(dev.schema,is_synthetic=False))
            reject(f'foreign-transform-{i}', lambda: state.transform(foreign,'valid'))
        state.save(directory)
        assert restore(directory,dev,i,opts)==state
        f=Fold(**state.payload(dev).as_kwargs())
        assert f.train_participant_ids==t and f.valid_participant_ids==v
        assert f.class_labels==labels and f.feature_names==tuple(genes)
        assert tuple(f.y_train)==tuple(r.label for r in tr) and tuple(f.y_valid)==tuple(r.label for r in va)
        raw=np.array([r.values for r in tr])
        valid=np.array([r.values for r in va])
        np.testing.assert_allclose(f.X_train,(raw-raw.mean(0))/raw.std(0),atol=1e-12)
        np.testing.assert_allclose(f.X_valid,(valid-raw.mean(0))/raw.std(0),atol=1e-12)
        folds.append(f)
        roster.append(tuple((r.case_id,r.label) for r in va))
    assert seen==ids
    design=Design(tuple(roster),tuple(tuple(genes) for _ in range(4)),labels,(13,29),sp.seed,SPEC['version'],sp.split_version,data['snapshot_id'],'agent4-synthetic-review',True)
    if negative:
        def bad(**kw):
            return run_oof(design,(replace(folds[0],**kw),*folds[1:]))
        for key in ('snapshot_id','endpoint_version','split_version'):
            reject(key,lambda:bad(**{key:'stale'}))
        reject('wrong-participant-order',lambda:bad(valid_participant_ids=folds[0].valid_participant_ids[::-1]))
        reject('wrong-axis',lambda:bad(feature_names=tuple(genes[::-1])))
        reject('reversed-classes',lambda:bad(class_labels=labels[::-1]))
        reject('wrong-train-labels',lambda:bad(y_train=np.roll(folds[0].y_train,1)))
        reject('duplicate-person-folds',lambda: replace(design,validation=(roster[0],roster[0],*roster[2:])).roster())
        reject('denied-mode-design',lambda: replace(design,is_synthetic=False).roster())
        reject('denied-mode-fold',lambda: validate_fold(replace(folds[0],is_synthetic=False)))
    run=run_oof(design,tuple(folds))
    report=evaluate(run,policy)
    assert report['is_synthetic'] is True and report['positive_column']==1
    assert report['class_labels']==list(labels) and len(run.blocks)==8
    for key in ('endpoint_version','snapshot_id','split_version','revision'):
        assert report[key]==getattr(design,key)
    for s in report['by_seed']:
        blocks=sorted([b for b in run.blocks if b.model_seed==s['model_seed']],key=lambda b:b.fold_id)
        assert len(blocks)==4 and s['pooled']['n']==32
        for b in blocks:
            assert b.participant_ids==folds[b.fold_id].valid_participant_ids
        y=np.concatenate([f.y_valid for f in folds])==labels[1]
        for model in ('elastic_net','mlp'):
            probs=np.vstack([getattr(b.pair,model).probabilities for b in blocks])
            assert np.isfinite(probs).all() and (probs>=0).all() and (probs<=1).all()
            np.testing.assert_allclose(probs.sum(1),1.)
            scores=probs[:,1]
            pos,neg=scores[y],scores[~y]
            delta=pos[:,None]-neg
            auc=float(np.mean((delta>0)+0.5*(delta==0)))
            matrix=[[int(np.sum((y==a)&((scores>=0.5)==b))) for b in (0,1)] for a in (0,1)]
            result=s['pooled'][model]
            assert abs(result['metrics']['auroc']-auc)<1e-12 and matrix==result['confusion_counts']
            assert abs(result['metrics']['brier_score']-float(np.mean((scores-y)**2)))<1e-12
    if negative:
        reject('incomplete-run',lambda:evaluate(replace(run,blocks=run.blocks[1:]),policy))
        reject('forged-input-digest',lambda:evaluate(replace(run,inputs=('invalid',*run.inputs[1:])),policy))
        reject('wrong-positive-column',lambda:evaluate(run,replace(policy,positive_column=0)))
        reject('foreign-model-run',lambda:evaluate(replace(run,design=replace(design,is_synthetic=False)),policy))
        if report.get('endpoint_sha256') != POLICY["endpoint_sha256"]:
            gaps.append('shared endpoint digest')
            print('P0 BLOCKED, C output does not use A shared endpoint digest')
        fields='data_origin source label_origin run_purpose synthetic_record_count fallback_used source_checksums parent_artifact_ids'.split()
        for stage,keys in [('fold',{f.name for f in schema_fields(folds[0])}),('report',set(report))]:
            missing=[k for k in fields if k not in keys]
            if missing:
                gaps.append(stage)
                print('P0 BLOCKED, absent top-level keys on',stage,','.join(missing))
    return json.dumps(report,sort_keys=True,allow_nan=False),dev.receipt
gaps=[]
with tempfile.TemporaryDirectory() as first,tempfile.TemporaryDirectory() as second:
    assert replay(Path(first),True)==replay(Path(second),False)
print('PASS two fresh synthetic replays, receipt, four folds, two models, two seeds, training-only scaling, paired outputs, column 1, AUROC, Brier and threshold counts')
print('REJECTED',len(fails),','.join(fails))
if gaps:
    print('Synthetic engineering checks passed. Incomplete P0 lineage. No research eligibility.')
    sys.exit(2)
