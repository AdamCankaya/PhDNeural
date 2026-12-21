"""Synthetic A2 to B3 to C3 replay and hostile parent mutations."""

from __future__ import annotations

import json
import sys
import unittest
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.evaluation.brca import BinaryPolicy, evaluate, report_metadata, verify_summary
from src.evaluation.brca_oof import Design, run_oof
from src.models.brca_bridge import DEVELOPMENT_RECEIPT, verified_fold, verify_source
from src.models.brca_provenance import WARNING


def fixture_inputs(endpoint_dir: Path) -> tuple[dict, ...]:
    """Return private synthetic inputs for Agent 4's mutation checks in a combined tree."""
    from src.data.adapters.brca.fixture_parent import fixture_parent
    from src.data.adapters.brca.provisional import synthetic_projection
    from src.data.adapters.brca.research_loader import Cohort, Flow, Observation
    from src.data.preprocessing.brca import Options, fit
    from src.data.splitting.brca import SplitPolicy, open_development, reserve_once

    spec = json.loads((endpoint_dir / "endpoint.schema.json").read_bytes())
    example = json.loads((endpoint_dir / "synthetic.json").read_bytes())
    companion = json.loads((endpoint_dir / "provenance.json").read_bytes())
    parent = fixture_parent(example, companion["fixture_policy"])
    verified = verify_source(spec, companion, example, parent)
    schema, examples = synthetic_projection(spec, example)
    # Bind the generic legacy projection to A's verified snapshot before partitioning.
    schema = replace(schema, snapshot_id=verified["snapshot_id"])
    # Duplicate only the two artificial vectors under distinct artificial keys.
    # Every label is carried with its own measurement, never derived from a feature.
    rows = tuple(
        Observation(f"fake-case-{i}", f"fake-person-{i}", f"fake-specimen-{i}",
                    f"fake-aliquot-{i}", *examples[i % 2][1:])
        for i in range(20)
    )
    cohort = Cohort(schema, rows, Flow(20, 20, 20, {}, {}, {}))
    split = SplitPolicy("synthetic-split-v1", 42, 4, 0.2, True, 1, 2, 1, 4)
    with TemporaryDirectory() as tmp:
        initial = reserve_once(cohort, split, Path(tmp))
        dev = open_development(Path(tmp), schema, split, initial.rows, receipt=DEVELOPMENT_RECEIPT)
        inputs = []
        for i in range(split.folds):
            train, _ = dev.partition(i)
            fitted = fit(dev, i, Options(standardize=True),
                         train_participant_ids=tuple(r.case_id for r in train))
            inputs.append(dict(spec=spec, companion=companion, example=example, parent=parent,
                               development=dev, receipt=dev.receipt, fitted=fitted,
                               payload=fitted.payload(dev)))
    return tuple(inputs)


def replay(endpoint_dir: Path):
    """Execute explicitly in combined CI. Missing dependencies must fail here."""
    inputs = fixture_inputs(endpoint_dir)
    folds = tuple(verified_fold(**record) for record in inputs)
    dev = inputs[0]["development"]
    policy = BinaryPolicy.from_endpoint(inputs[0]["spec"])
    roster = tuple(tuple((r.case_id, r.label) for r in dev.partition(i)[1])
                   for i in range(dev.policy.folds))
    axes = tuple(tuple(gene for gene, _ in dev.schema.columns) for _ in folds)
    design = Design(roster, axes, dev.schema.class_labels, (13, 29), dev.policy.seed,
                    dev.schema.endpoint_version, dev.policy.split_version, dev.schema.snapshot_id,
                    "synthetic-integration", True)
    run = run_oof(design, folds)
    report = evaluate(run, policy)
    verify_summary(run, policy, report)
    if (len(report["by_seed"]) != 2
            or any(s["pooled"]["n"] != len(dev.rows) for s in report["by_seed"])
            or report != evaluate(run_oof(design, folds), policy)
            or report_metadata(run, policy, report)["warning"] != WARNING):
        raise AssertionError("synthetic replay mismatch")
    return run, policy, report


def hostile_replay(endpoint_dir: Path):
    item = fixture_inputs(endpoint_dir)[0]
    dev, fitted, payload = (item[k] for k in ("development", "fitted", "payload"))
    parent = item["parent"]
    altered = json.loads(json.dumps(item["example"]))
    altered["examples"][0]["tpm_unstranded"][0] += 1
    mutated = replace(dev.rows[0], values=dev.rows[1].values[::-1])
    cases = (
        dict(example=altered), dict(parent={}), dict(parent={**parent, "warning": ""}),
        dict(parent={**parent, "label_origin": "clinical"}),
        dict(parent={**parent, "research_training": True}),
        dict(parent={**parent, "fallback_used": True}),
        dict(companion={**item["companion"], "endpoint_sha256": "0" * 64}),
        dict(receipt="fake"), dict(development=replace(dev, rows=(mutated, *dev.rows[1:]))),
        dict(fitted=replace(fitted, training_hash="fake")),
        dict(fitted=replace(fitted, means=tuple(m + 1 for m in fitted.means))),
        dict(payload=replace(payload, is_synthetic=False)),
        dict(payload=replace(payload, y_valid=payload.y_valid[::-1].copy(), seed=0)),
        dict(payload=replace(payload, X_train=payload.X_train + 1)),
        dict(payload=replace(payload, feature_names=payload.feature_names[::-1])),
    )
    for change in cases:
        try:
            verified_fold(**{**item, **change})
        except ValueError:
            continue
        raise AssertionError(f"accepted incompatible synthetic evidence in {tuple(change)}")
    return len(cases)


class IntegrationTests(unittest.TestCase):
    def test_dependency_boundary(self):
        # Standalone C tests prove fail-closed behavior. The integrated candidate
        # must execute replay and hostile_replay explicitly, including in Actions.
        if (ROOT / "src/data/preprocessing/brca.py").is_file() and (
            ROOT / "src/data/adapters/brca/fixture_parent.py"
        ).is_file():
            replay(ROOT / "experiments/brca")
            self.assertGreaterEqual(hostile_replay(ROOT / "experiments/brca"), 15)
        else:
            with patch.dict(sys.modules, {"src.data.adapters.brca.fixture_parent": None}):
                with self.assertRaises(ImportError):
                    fixture_inputs(ROOT / "experiments/brca")
