"""Independent Agent 4 synthetic replay against the C 1.0 verified-fold API.

All data originate from the committed fabricated endpoint fixtures. This module
cannot grant research eligibility or load external datasets.
"""
from pathlib import Path
import sys
from dataclasses import replace

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "BASIL"))
sys.path.insert(0, str(ROOT / "BASIL" / "tests"))

from src.data.adapters.brca.provenance import POLICY
from src.evaluation.brca import BinaryPolicy, evaluate, verify_summary, report_metadata, verify_metadata
from src.evaluation.brca_oof import Design, run_oof
from src.models.brca_bridge import verified_fold
from src.models.brca_baselines import validate_fold
from src.models.brca_provenance import WARNING, digest
from test_brca_model_integration import fixture_inputs, hostile_replay


def reject(name, fn):
    try:
        fn()
    except (ValueError, PermissionError):
        return
    raise AssertionError("accepted " + name)


def replay(endpoint_dir: Path, negative: bool = True):
    """Run a fresh verified synthetic candidate and independent hostile probes."""
    inputs = fixture_inputs(endpoint_dir)
    folds = tuple(verified_fold(**record) for record in inputs)
    dev = inputs[0]["development"]
    labels = tuple(dev.schema.class_labels)
    assert labels == ("pN0", "pN1-3")
    assert all(f.class_labels == labels for f in folds)
    assert all(f.is_synthetic for f in folds)

    roster = tuple(
        tuple((r.case_id, r.label) for r in dev.partition(i)[1])
        for i in range(dev.policy.folds)
    )
    axes = tuple(tuple(gene for gene, _ in dev.schema.columns) for _ in folds)
    design = Design(
        roster, axes, labels, (13, 29), dev.policy.seed,
        dev.schema.endpoint_version, dev.policy.split_version,
        dev.schema.snapshot_id, "agent4-independent-synthetic", True,
    )
    policy = BinaryPolicy.from_endpoint(inputs[0]["spec"])
    run = run_oof(design, folds)
    report = evaluate(run, policy)
    verify_summary(run, policy, report)

    assert report["is_synthetic"] is True
    assert tuple(report["class_labels"]) == labels
    assert report["positive_column"] == labels.index("pN1-3")
    assert report["endpoint_sha256"] == POLICY["endpoint_sha256"], (
        "C shared endpoint digest does not match A provenance policy"
    )
    assert len(report["by_seed"]) == 2
    assert all(s["pooled"]["n"] == len(dev.rows) for s in report["by_seed"])

    assert report["warning"] == WARNING and report["scientific_evidence"] is False
    assert report["synthetic_record_count"] == len(dev.rows) and not report["fallback_used"]
    assert report["source_checksums"] and report["parent_artifact_ids"]
    assert report["label_origin"] and report["data_origin"] == "synthetic"
    assert report["run_purpose"] == "development_only"
    for i, fold in enumerate(folds):
        training, validation = dev.partition(i)
        assert fold.train_participant_ids == tuple(r.case_id for r in training)
        assert fold.valid_participant_ids == tuple(r.case_id for r in validation)
        assert tuple(fold.y_valid) == tuple(r.label for r in validation)
        assert fold.feature_names == axes[i]
        assert fold.evidence.partition_receipt == dev.receipt
        assert fold.evidence.source_checksums and fold.evidence.parent_artifact_ids
        assert fold.evidence.endpoint_sha256 == POLICY["endpoint_sha256"]
    genes = axes[0]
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
    for key in ('endpoint_version','snapshot_id','split_version','revision'):
        assert report[key]==getattr(design,key)
    for s in report['by_seed']:
        blocks=sorted([b for b in run.blocks if b.model_seed==s['model_seed']],key=lambda b:b.fold_id)
        assert len(blocks)==4 and s['pooled']['n']==len(dev.rows)
        for b in blocks:
            assert b.participant_ids==folds[b.fold_id].valid_participant_ids
            assert tuple(b.lineage["parent_artifact_ids"]) == run.inputs
            assert b.lineage["input_id"] == run.inputs[b.fold_id] == digest(folds[b.fold_id])
            assert b.lineage["pair_id"] == digest(b.pair)
            for name in ("elastic_net", "mlp"):
                fitted = getattr(b.pair, name)
                proof = fitted.receipt
                assert proof["input_id"] == b.lineage["input_id"] and proof["model"] == name
                assert proof["model_seed"] == b.model_seed and np.isfinite(fitted.train_loss)
                assert fitted.probabilities.shape == (len(b.participant_ids), 2)
                assert proof["predictions_sha256"] == digest((proof["model_sha256"], fitted.probabilities))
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
            origin = result["provenance"]
            assert origin["run_id"] == run.run_id and origin["model_seed"] == s["model_seed"]
            assert tuple(origin["parent_artifact_ids"]) == tuple(digest(b) for b in blocks)
            assert not origin["scientific_evidence"] and origin["warning"] == WARNING
            assert abs(result['metrics']['auroc']-auc)<1e-12 and np.array_equal(matrix,result['confusion_counts'])
            assert abs(result['metrics']['brier_score']-float(np.mean((scores-y)**2)))<1e-12
    if negative:
        reject('incomplete-run',lambda:evaluate(replace(run,blocks=run.blocks[1:]),policy))
        reject('forged-input-digest',lambda:evaluate(replace(run,inputs=('invalid',*run.inputs[1:])),policy))
        reject('wrong-positive-column',lambda:evaluate(run,replace(policy,positive_column=0)))
        reject('foreign-model-run',lambda:evaluate(replace(run,design=replace(design,is_synthetic=False)),policy))
        assert hostile_replay(endpoint_dir) >= 15
        a, b = inputs[:2]
        for name, value in (
            ("fitted", b["fitted"]), ("payload", b["payload"]),
            ("receipt", "0" * 64),
            ("parent", dict(a["parent"], snapshot_id="stale-snapshot")),
            ("parent", dict(a["parent"], parent_artifact_ids=[])),
            ("payload", replace(a["payload"], X_valid=a["payload"].X_valid + 0.125)),
            ("payload", replace(a["payload"], split_version="changed")),
        ):
            reject("cross-fold or forged " + name, lambda: verified_fold(**{**a, name: value}))
        metadata = report_metadata(run, policy, report)
        verify_metadata(run, policy, report, metadata)
        assert metadata["warning"] == WARNING and metadata["publication_eligible"] is False
        for mutation in (dict(scientific_evidence=True), dict(parent_artifact_ids=[]),
                         dict(warning=""), dict(publication_eligible=True), dict(run_id="stale")):
            reject("altered metadata", lambda: verify_metadata(run, policy, report, {**metadata, **mutation}))
        reject("publication", lambda: report_metadata(run, policy, report, purpose="publication"))
        reject("research", lambda: evaluate(run, policy, purpose="research"))
    return run, policy, report


if __name__ == "__main__":
    endpoint = ROOT / "BASIL/experiments/brca"
    first, policy, summary = replay(endpoint)
    second, _, repeated = replay(endpoint, negative=False)
    assert summary == repeated and first.run_id == second.run_id
    reject("summary from a different live run", lambda: verify_summary(second, policy, summary))
    print("PASS two deterministic C 1.0 replays, class order, participants, probabilities, "
          "AUROC, Brier, threshold counts, lineage, tamper and promotion denials")
