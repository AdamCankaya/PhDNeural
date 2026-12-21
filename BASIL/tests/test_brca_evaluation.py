"""Synthetic development-only integration and hand-calculated metric checks."""

import json
import sys
import unittest
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import numpy as np
from sklearn.metrics import average_precision_score, roc_auc_score

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.evaluation.brca import BinaryPolicy, _interval, _scores, evaluate
from src.evaluation.brca_oof import Design, _write_new, record_run, run_oof, validate_run
from src.models.brca_baselines import Fit, Fold, Pair


def synthetic_inputs():
    """Artificial paired development folds. No source data or real partition."""
    classes = ("pN0", "pN1-3")
    y = np.array(classes * 2)
    x = np.tile([[2.25, 0.0], [0.5, 1.5]], (2, 1))
    groups = [tuple(f"synthetic-{i}-{j}" for j in range(4)) for i in range(2)]
    axes = (("ENSG00000000001.1", "ENSG00000000002.1"), ("ENSG00000000001.1",))
    design = Design(
        validation=tuple(tuple(zip(ids, y.tolist())) for ids in groups),
        feature_axes=axes, class_labels=classes, model_seeds=(13, 29), split_seed=42,
        endpoint_version="1.0.0", split_version="synthetic-split",
        snapshot_id="fixture", revision="fixture-revision", is_synthetic=True,
    )
    folds = tuple(
        Fold(
            x[:, :2-i], x[:, :2-i], y.copy(), y.copy(), groups[1-i], groups[i],
            axes[i], classes, i, 42, "1.0.0", "synthetic-split", "fixture", True,
        )
        for i in range(2)
    )
    return design, folds


def synthetic_policy():
    return BinaryPolicy("1.0.0", ("pN0", "pN1-3"), 1, 0.5, 2000, 492, 1900)


def synthetic_fit(values):
    p = np.array(values)
    return Fit(np.column_stack([1 - p, p]), 0.3, 1)


class RunTests(unittest.TestCase):
    def test_end_to_end_repeatable_two_models_two_seeds(self):
        design, folds = synthetic_inputs()
        run = run_oof(design, folds)
        self.assertEqual(run.run_id, run_oof(design, folds).run_id)
        self.assertEqual(len(run.blocks), 4)
        policy = synthetic_policy()
        result = evaluate(run, policy)
        self.assertEqual([s["model_seed"] for s in result["by_seed"]], [13, 29])
        text = json.dumps(result, allow_nan=False)
        self.assertNotIn("synthetic-0-", text)
        self.assertNotIn("ENSG", text)
        for seed in result["by_seed"]:
            self.assertEqual(seed["pooled"]["n"], 8)
            self.assertEqual([f["n"] for f in seed["folds"]], [4, 4])
            for name in ("elastic_net", "mlp"):
                model = seed["pooled"][name]
                self.assertEqual(np.sum(model["confusion_counts"]), 8)
                self.assertEqual(sum(b["n"] for b in model["plots"]["calibration"]), 8)
                self.assertEqual(model["metrics"]["auroc"], 1.0)

    def test_validate_all_before_fitting(self):
        design, folds = synthetic_inputs()
        a, b = folds
        with patch("src.evaluation.brca_oof.fit_pair") as fit:
            for changed in (
                (a,), (a, a), (b, a), (a, replace(b, seed=0)),
                (a, replace(b, snapshot_id="other")), (a, replace(b, split_version="other")),
                (a, replace(b, endpoint_version="other")), (a, replace(b, is_synthetic=False)),
                (a, replace(b, class_labels=b.class_labels[::-1])),
                (a, replace(b, feature_names=("different",))),
                (a, replace(b, y_valid=b.y_valid[::-1])), (a, replace(b, y_train=b.y_train[::-1])),
                (a, replace(b, valid_participant_ids=b.valid_participant_ids[::-1])),
                (a, replace(b, train_participant_ids=("unapproved", *b.train_participant_ids[1:]))),
            ):
                with self.assertRaises(ValueError):
                    run_oof(design, changed)
            for updates in (
                dict(model_seeds=()), dict(model_seeds=(1, 1)), dict(is_synthetic=False),
                dict(validation=(design.validation[0],) * 2),
                dict(class_labels=design.class_labels[::-1]),
                dict(class_labels=(*design.class_labels, "unapproved")),
                dict(validation=((("bad",),), design.validation[1])),
                dict(validation=(("ab",), design.validation[1])),
            ):
                with self.assertRaises(ValueError):
                    run_oof(replace(design, **updates), folds)
            fit.assert_not_called()

    def test_input_hash_includes_aligned_training_labels(self):
        design, folds = synthetic_inputs()
        first = run_oof(design, folds)
        # Validation fold 1 provides the training roster of fold 0.
        altered = replace(design, validation=(
            design.validation[0],
            tuple(zip(folds[1].valid_participant_ids, folds[1].y_valid[::-1].tolist())),
        ))
        replay = run_oof(altered, (
            replace(folds[0], y_train=folds[0].y_train[::-1]),
            replace(folds[1], y_valid=folds[1].y_valid[::-1]),
        ))
        self.assertNotEqual(first.inputs[0], replay.inputs[0])
        self.assertNotEqual(first.inputs[1], replay.inputs[1])

    def test_incomplete_duplicate_mixed_or_tampered_predictions(self):
        design, folds = synthetic_inputs()
        run = run_oof(design, folds)
        a, *rest = run.blocks
        for change in (
            dict(blocks=tuple(rest)), dict(blocks=(a,) * 4),
            dict(blocks=(replace(a, participant_ids=a.participant_ids[::-1]), *rest)),
            dict(design=replace(design, revision="other")), dict(inputs=run.inputs[::-1]),
        ):
            with self.assertRaises(ValueError):
                validate_run(replace(run, **change))
        a.pair.mlp.probabilities[0] = [0.7, 0.3]
        with self.assertRaisesRegex(ValueError, "integrity"):
            validate_run(run)

    def test_private_receipt_success_failure_and_atomic_no_replace(self):
        design, folds = synthetic_inputs()
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "receipt.json"
            _write_new(path, {"attempt": 1})
            with self.assertRaises(FileExistsError):
                _write_new(path, {"attempt": 2})
            self.assertEqual(json.loads(path.read_text()), {"attempt": 1})
            self.assertEqual(list(Path(tmp).iterdir()), [path])
        with patch("src.evaluation.brca_oof._write_new") as save:
            run = record_run(design, folds, attempt=42)
            receipt = save.call_args.args[1]
            self.assertEqual(receipt["run_id"], run.run_id)
            self.assertEqual(len(receipt["fits"]), 8)
            self.assertGreater(receipt["peak_python_bytes"], 0)
            self.assertGreater(receipt["elapsed_seconds"], 0)
            json.dumps(receipt, allow_nan=False)
            with self.assertRaises(ValueError):
                record_run(design, folds[:1], attempt=43)
            failure = save.call_args.args[1]
            self.assertEqual(failure["failure"], "ValueError")
            self.assertNotIn("fits", failure)


    def test_receipt_failure_preserves_original_error(self):
        design, folds = synthetic_inputs()
        with patch("src.evaluation.brca_oof._write_new", side_effect=OSError("write failed")):
            with self.assertRaisesRegex(ValueError, "incomplete") as failure:
                record_run(design, folds[:1], attempt=100)
            self.assertIsInstance(failure.exception.__cause__, OSError)
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "receipt.json"
            with self.assertRaises(ValueError):
                _write_new(path, {"bad": float("nan")})
            self.assertEqual(list(Path(tmp).iterdir()), [])


class EvaluationTests(unittest.TestCase):
    def test_hand_calculation_inclusive_ties_and_paired_bootstrap(self):
        # Actual 0,1,0,1. Elastic ranks positives first and third. MLP is perfect.
        pair = Pair(synthetic_fit([0.1, 0.5, 0.6, 0.8]), synthetic_fit([0., 0.5, 0.4, 1.]))
        with patch("src.evaluation.brca_oof.fit_pair", return_value=pair):
            run = run_oof(*synthetic_inputs())
        policy = synthetic_policy()
        report = evaluate(run, policy)
        self.assertEqual(report, evaluate(run, policy))
        result = report["by_seed"][0]["pooled"]
        elastic = result["elastic_net"]
        self.assertEqual(elastic["confusion_counts"], [[2, 2], [0, 4]])
        self.assertEqual(elastic["confusion_row_fractions"], [[0.5, 0.5], [0., 1.]])
        expected = {
            "auroc": 3/4, "average_precision": (1 + 2/3)/2, "sensitivity": 1,
            "specificity": 1/2, "positive_predictive_value": 2/3,
            "balanced_accuracy": 3/4, "brier_score": (0.01 + 0.25 + 0.36 + 0.04)/4,
        }
        for key, value in expected.items():
            self.assertAlmostEqual(elastic["metrics"][key], value)
        delta = result["mlp_minus_elastic_net"]
        self.assertEqual(delta["metrics"]["auroc"], 0.25)
        self.assertLess(delta["metrics"]["brier_score"], 0)
        # Independent scalar replay, with seed draws paired by participant.
        indices = np.random.default_rng(492).integers(8, size=(2000, 8))
        y = np.tile([0, 1, 0, 1], 2)
        a = np.tile(pair.elastic_net.probabilities[:, 1], 2)
        b = np.tile(pair.mlp.probabilities[:, 1], 2)
        diff = np.mean(((b - y)**2 - (a - y)**2)[indices], axis=1)
        np.testing.assert_allclose(delta["intervals"]["brier_score"]["bounds"],
                                   np.quantile(diff, [0.025, 0.975]))
        single = np.sum(np.ptp(y[indices], axis=1) == 0)
        self.assertEqual(delta["intervals"]["auroc"]["undefined"], single)

    def test_tied_scores_agree_with_independent_reference(self):
        p = np.array([0.3, 0.1, 0.3, 0.1, 0.4])
        y = np.array([1, 1, 0, 0, 1], dtype=bool)
        weights = np.array([[1, 1, 1, 1, 1], [2, 0, 1, 2, 0]])
        scores = _scores(y, p, 0.5, weights)
        for i, w in enumerate(weights):
            self.assertAlmostEqual(scores["auroc"][i], roc_auc_score(y, p, sample_weight=w))
            self.assertAlmostEqual(scores["average_precision"][i],
                                   average_precision_score(y, p, sample_weight=w))

    def test_no_positive_predictions_and_interval_cutoff(self):
        low = synthetic_fit([0.2] * 4)
        with patch("src.evaluation.brca_oof.fit_pair", return_value=Pair(low, low)):
            run = run_oof(*synthetic_inputs())
        report = evaluate(run, synthetic_policy())
        pooled = report["by_seed"][0]["pooled"]
        key = "positive_predictive_value"
        self.assertIsNone(pooled["elastic_net"]["metrics"][key])
        self.assertEqual(pooled["mlp_minus_elastic_net"]["intervals"][key],
                         {"bounds": None, "undefined": 2000, "valid": 0})
        self.assertEqual(pooled["mlp_minus_elastic_net"]["intervals"]["auroc"]["bounds"],
                         [0., 0.])
        self.assertIsNone(_interval(np.ones(1899), 1900)["bounds"])
        self.assertEqual(_interval(np.ones(1900), 1900)["bounds"], [1., 1.])

    def test_policy_mismatch(self):
        partial = {
            "endpoint_id": "tcga-brca-ajcc7-pn", "version": "1.0.0",
            "class_labels": ["pN0", "pN1-3"], "primary_metric": "AUROC",
            "decision_rule": {"threshold": 0.5, "operator": ">=", "probability_column": 1},
        }
        for spec in (partial, {**partial, "label_field": "other"}):
            with self.assertRaisesRegex(ValueError, "incomplete"):
                BinaryPolicy.from_endpoint(spec)
        for bad in (dict(class_labels=("pN1-3", "pN0")), dict(threshold=0.4),
                    dict(resamples=100), dict(positive_column=0), dict(bootstrap_seed=0)):
            with self.assertRaises(ValueError):
                replace(synthetic_policy(), **bad).check()
