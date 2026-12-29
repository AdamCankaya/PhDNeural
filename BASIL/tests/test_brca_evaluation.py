"""Synthetic development-only integration and hand-calculated metric checks."""

import json
import sys
import unittest
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch

import numpy as np
from sklearn.metrics import average_precision_score, roc_auc_score

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.evaluation.brca import (
    BinaryPolicy,
    _interval,
    _scores,
    _summary,
    _within_fold,
    evaluate,
    record_experiment,
    verify_completion,
)
from src.evaluation.brca_oof import Design, record_run, run_oof, validate_run
from src.models.brca_baselines import synthetic_controls


def endpoint():
    root = Path(__file__).resolve().parents[1]
    if (root / "src/data/adapters/brca/fixture_parent.py").is_file():
        # Integrated candidates must contain A's published specification.
        path = root / "experiments/brca/endpoint.schema.json"
    else:
        path = root / "tests/fixtures/brca_c/a2_v1_policy.json"
    return json.loads(path.read_bytes())


def synthetic_inputs():
    folds = synthetic_controls(endpoint())
    design = Design(
        validation=tuple(tuple(zip(f.valid_participant_ids, f.y_valid.tolist())) for f in folds),
        feature_axes=tuple(f.feature_names for f in folds), class_labels=folds[0].class_labels,
        model_seeds=(13, 29), split_seed=42, endpoint_version="1.0.0",
        split_version="synthetic-split", snapshot_id=folds[0].snapshot_id,
        revision="fixture-revision", is_synthetic=True,
    )
    return design, folds


def synthetic_policy():
    return BinaryPolicy.from_endpoint(endpoint())


class RunTests(unittest.TestCase):
    def test_end_to_end_repeatable_two_models_two_seeds(self):
        design, folds = synthetic_inputs()
        run = run_oof(design, folds)
        self.assertEqual(run.run_id, run_oof(design, folds).run_id)
        self.assertEqual(len(run.blocks), 4)
        policy = synthetic_policy()
        result = evaluate(run, policy)
        self.assertEqual([s["model_seed"] for s in result["by_seed"]], [13, 29])
        with self.assertRaises(TypeError):
            json.dumps(result, allow_nan=False)
        for seed in result["by_seed"]:
            self.assertEqual(seed["pooled"]["n"], 8)
            self.assertEqual([f["n"] for f in seed["folds"]], [4, 4])
            for name in ("elastic_net", "mlp"):
                model = seed["pooled"][name]
                self.assertEqual(np.sum(model["confusion_counts"]), 8)
                self.assertEqual(sum(b["n"] for b in model["plots"]["calibration"]), 8)
                self.assertEqual(model["metrics"]["auroc"], 1.0)

    def test_completion_requires_same_attempt_and_unaltered_evidence(self):
        design, folds = synthetic_inputs()
        policy = synthetic_policy()
        run, report, receipt = record_experiment(design, folds, policy, attempt=3)
        verify_completion(run, policy, report, receipt)
        self.assertEqual(run.receipt["stage"], "training_only")
        self.assertTrue(receipt.lineage["completed"])
        self.assertGreater(receipt.peak_process_bytes, 0)
        self.assertGreater(receipt.elapsed_seconds, 0)
        self.assertEqual(tuple(d["model_seed"] for d in receipt.within_fold_auroc), (13, 29))
        for diagnostic in receipt.within_fold_auroc:
            self.assertFalse(diagnostic["research_eligible"])
            self.assertEqual(diagnostic["run_id"], run.run_id)
            self.assertNotIn("intervals", diagnostic)
        other, scores, repeated = record_experiment(design, folds, policy, attempt=4)
        self.assertEqual(run.run_id, other.run_id)
        self.assertEqual(receipt.summary_sha256, repeated.summary_sha256)
        with self.assertRaises(ValueError):
            verify_completion(other, policy, scores, receipt)
        for invalid in (None, run.receipt, replace(receipt)):
            with self.assertRaises(ValueError):
                verify_completion(run, policy, report, invalid)
        # Mutation is rejected by the live stamp. Even independently stamped
        # internal errors must fail the comparison to the verified training parent.
        from src.models.brca_provenance import _issue

        for key, invalid in (("schema", "unknown"), ("attempt", 4), ("completed", False),
                             ("stage", "training_only"), ("warning", ""), ("research_eligible", True)):
            with self.subTest(key=key):
                original = receipt.lineage[key]
                receipt.lineage[key] = invalid
                with self.assertRaisesRegex(ValueError, "altered"):
                    verify_completion(run, policy, report, receipt)
                receipt.lineage[key] = original
                inconsistent = _issue(replace(receipt, lineage={**receipt.lineage, key: invalid}))
                with self.assertRaisesRegex(ValueError, "incompatible completion"):
                    verify_completion(run, policy, report, inconsistent)
        receipt.within_fold_auroc[0]["publication_eligible"] = True
        with self.assertRaises(ValueError):
            verify_completion(run, policy, report, receipt)

    def test_failed_or_interrupted_attempt_has_no_completion(self):
        design, folds = synthetic_inputs()
        for target, error, stage in (
            ("brca_oof.fit_pair", KeyboardInterrupt(), "training"),
            ("brca.evaluate", ValueError("private detail"), "evaluation"),
            ("brca._process_peak", RuntimeError("private detail"), "evaluation"),
        ):
            with self.subTest(target=target), patch(
                "src.evaluation." + target, side_effect=error
            ), self.assertRaises(type(error)) as caught:
                record_experiment(design, folds, synthetic_policy(), attempt=5)
            failed = caught.exception.development_failure
            self.assertFalse(failed["completed"])
            self.assertFalse(failed["research_eligible"])
            self.assertEqual(failed["stage"], stage)
            self.assertNotIn("private detail", json.dumps(failed))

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
                {"model_seeds": ()}, {"model_seeds": (1, 1)}, {"is_synthetic": False},
                {"validation": (design.validation[0],) * 2},
                {"class_labels": design.class_labels[::-1]},
                {"class_labels": (*design.class_labels, "unapproved")},
                {"validation": ((("bad",),), design.validation[1])},
                {"validation": (("ab",), design.validation[1])},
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
        with self.assertRaises(ValueError):
            run_oof(altered, (
                replace(folds[0], y_train=folds[0].y_train[::-1]),
                replace(folds[1], y_valid=folds[1].y_valid[::-1]),
            ))
        self.assertEqual(first.inputs, run_oof(design, folds).inputs)

    def test_incomplete_duplicate_mixed_or_tampered_predictions(self):
        design, folds = synthetic_inputs()
        run = run_oof(design, folds)
        a, *rest = run.blocks
        for change in (
            {"blocks": tuple(rest)}, {"blocks": (a,) * 4},
            {"blocks": (replace(a, participant_ids=a.participant_ids[::-1]), *rest)},
            {"design": replace(design, revision="other")}, {"inputs": run.inputs[::-1]},
        ):
            with self.assertRaises(ValueError):
                validate_run(replace(run, **change))
        a.pair.mlp.probabilities[0] = [0.7, 0.3]
        with self.assertRaisesRegex(ValueError, "evidence"):
            validate_run(run)

    def test_private_receipt_in_memory_and_failed_fold(self):
        design, folds = synthetic_inputs()
        with patch("pathlib.Path.write_text", side_effect=AssertionError):
            run = record_run(design, folds, attempt=42)
        receipt = run.receipt
        self.assertEqual(receipt["run_id"], run.run_id)
        self.assertEqual(len(receipt["fits"]), 8)
        self.assertGreater(receipt["peak_python_bytes"], 0)
        self.assertGreater(receipt["elapsed_seconds"], 0)
        json.dumps(receipt, allow_nan=False)
        with patch("src.evaluation.brca_oof.fit_pair", side_effect=ValueError("fit failed")):
            with self.assertRaisesRegex(ValueError, "fit failed") as failed:
                record_run(design, folds, attempt=43)
            failure = failed.exception.development_failure
            self.assertEqual(failure["failure"], "ValueError")
            self.assertFalse(failure["publication_eligible"])
            self.assertEqual(failure["parent_artifact_ids"], run.inputs)


class EvaluationTests(unittest.TestCase):
    def test_hand_calculation_inclusive_ties_and_paired_bootstrap(self):
        # Actual 0,1,0,1. Elastic ranks positives first and third. MLP is perfect.
        y = np.tile([False, True, False, True], 2)
        a = np.tile([0.1, 0.5, 0.6, 0.8], 2)
        b = np.tile([0., 0.5, 0.4, 1.], 2)
        result = _summary(y, {"elastic_net": a, "mlp": b}, synthetic_policy(), True)
        elastic = result["elastic_net"]
        self.assertEqual(result["prevalence"], 0.5)
        self.assertEqual(elastic["plots"]["roc"], {
            "fpr": [0., 0., 0.5, 0.5, 1.], "tpr": [0., 0.5, 0.5, 1., 1.],
        })
        self.assertEqual(elastic["plots"]["precision_recall"], {
            "precision": [0.5, 2/3, 0.5, 1., 1.], "recall": [1., 1., 0.5, 0.5, 0.],
        })
        bins = result["mlp"]["plots"]["calibration"]
        self.assertEqual([r["bin"] for r in bins], [0, 4, 5, 9])
        self.assertEqual([r["n"] for r in bins], [2, 2, 2, 2])
        self.assertEqual([r["mean_probability"] for r in bins], [0., 0.4, 0.5, 1.])
        self.assertEqual([r["observed_fraction"] for r in bins], [0., 0., 1., 1.])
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
        low = np.full(8, 0.2)
        pooled = _summary(np.tile([False, True], 4), {"elastic_net": low, "mlp": low},
                          synthetic_policy(), True)
        key = "positive_predictive_value"
        self.assertIsNone(pooled["elastic_net"]["metrics"][key])
        self.assertEqual(pooled["elastic_net"]["undefined_reasons"][key], "no positive calls")
        self.assertEqual(pooled["mlp_minus_elastic_net"]["intervals"][key],
                         {"bounds": None, "undefined": 2000, "valid": 0})
        self.assertEqual(pooled["mlp_minus_elastic_net"]["intervals"]["auroc"]["bounds"],
                         [0., 0.])
        self.assertIsNone(_interval(np.ones(1899), 1900)["bounds"])
        self.assertEqual(_interval(np.ones(1900), 1900)["bounds"], [1., 1.])

    def test_same_fold_pair_weighting_and_direction_change(self):
        def diagnostic(groups):
            folds = []
            for y, a, b in groups:
                folds.append(_summary(np.array(y, bool), {
                    "elastic_net": np.array(a), "mlp": np.array(b)
                }, synthetic_policy(), False))
            labels, elastic, mlp = (np.concatenate(v) for v in zip(*groups))
            pooled = _summary(labels.astype(bool), {"elastic_net": elastic, "mlp": mlp},
                              synthetic_policy(), False)
            pooled["provenance"] = {"is_synthetic": True}
            return _within_fold({"folds": folds, "pooled": pooled})

        # Elastic net wins 8/9 pooled pairs but 2/3 same-fold pairs.
        # Fold-specific offsets give MLP 6/9 pooled pairs despite 3/3 within.
        changed = diagnostic([
            ([0, 1], [0.1, 0.95], [0.1, 0.2]),
            ([0, 1], [0.1, 0.95], [0.3, 0.4]),
            ([0, 1], [0.6, 0.5], [0.5, 0.6]),
        ])
        self.assertAlmostEqual(changed["pooled_contrast"], -2 / 9)
        self.assertAlmostEqual(changed["mlp_minus_elastic_net"], 1 / 3)
        self.assertTrue(changed["unstable"])
        # One tied pair and two concordant pairs. Equal fold weights would give .75.
        tied = diagnostic([
            ([0, 1], [0.4, 0.4], [0.5, 0.5]),
            ([0, 0, 1], [0.1, 0.2, 0.9], [0.1, 0.2, 0.9]),
        ])
        self.assertEqual(tied["same_fold_pairs"], 3)
        self.assertAlmostEqual(tied["elastic_net"], 2.5 / 3)
        self.assertTrue(tied["unstable"])

    def test_within_fold_contrast_relationship_labels_and_missing_support(self):
        def diagnostic(pooled, elastic_auc, mlp_auc, counts=((2, 2), (2, 2)), mlp_counts=None):
            fold = {
                name: {"confusion_counts": counts, "metrics": {"auroc": auc}}
                for name, auc in (("elastic_net", elastic_auc), ("mlp", mlp_auc))
            }
            if mlp_counts is not None:
                fold["mlp"]["confusion_counts"] = mlp_counts
            return _within_fold({
                "folds": [fold],
                "pooled": {
                    "provenance": {"is_synthetic": True},
                    "mlp_minus_elastic_net": {"metrics": {"auroc": pooled}},
                },
            })

        cases = (
            (0.0, 0.25, "pooled_only_tie"),
            (0.25, 0.0, "within_fold_only_tie"),
            (0.0, 0.0, "double_tie"),
            (0.25, -0.25, "reversal"),
            (0.25, 0.25, "agreement"),
        )
        for pooled, within, expected in cases:
            with self.subTest(expected=expected):
                result = diagnostic(pooled, 0.5, 0.5 + within)
                self.assertEqual(result["relationship"], expected)
                self.assertTrue(result["diagnostic_only"])
                self.assertEqual(result["unstable"], expected != "agreement")
        with self.assertRaisesRegex(ValueError, "missing diagnostic class support"):
            diagnostic(0.0, 0.5, 0.5, counts=((0, 0), (2, 2)))
        with self.assertRaisesRegex(ValueError, "inconsistent paired class support"):
            diagnostic(0.0, 0.5, 0.5, mlp_counts=((1, 2), (2, 3)))
        with self.assertRaisesRegex(ValueError, "missing diagnostic folds"):
            _within_fold({"folds": []})
        for unsupported in (None, np.nan, np.inf):
            with self.assertRaisesRegex(ValueError, "invalid diagnostic AUROC"):
                diagnostic(0.0, 0.5, unsupported)
            with self.assertRaisesRegex(ValueError, "missing pooled diagnostic support"):
                diagnostic(unsupported, 0.5, 0.5)

    def test_paired_ppv_requires_joint_support_even_when_marginals_pass(self):
        # Each model calls three different positions positive. A draw must
        # include a positive call from both sets to define the PPV difference.
        y = np.tile([False, True], 8)
        a, b = np.zeros(16), np.zeros(16)
        a[:3], b[3:6] = 1.0, 1.0
        policy = synthetic_policy()
        scores = _summary(y, {"elastic_net": a, "mlp": b}, policy, True)
        indices = np.random.default_rng(492).integers(16, size=(2000, 16))
        first = (indices < 3).any(axis=1)
        second = ((indices >= 3) & (indices < 6)).any(axis=1)
        for name, mask in (("elastic_net", first), ("mlp", second),
                           ("mlp_minus_elastic_net", first & second)):
            interval = scores[name]["intervals"]["positive_predictive_value"]
            self.assertEqual(interval["valid"], mask.sum())
            self.assertEqual(interval["undefined"], (~mask).sum())
            if name == "mlp_minus_elastic_net":
                self.assertLess(mask.sum(), 1900)
                self.assertIsNone(interval["bounds"])
            else:
                self.assertGreaterEqual(mask.sum(), 1900)
                self.assertIsNotNone(interval["bounds"])

    def test_paired_draws_against_direct_participant_resampling(self):
        y = np.array([False, True, False, True, False, True, False, True])
        a = np.array([0.1, 0.7, 0.7, 0.4, 0.6, 0.5, 0.8, 0.9])
        b = np.array([0.1, 0.3, 0.6, 0.8, 0.5, 0.5, 0.2, 0.4])
        # Independent pair enumeration, including ties and repeated people.
        def auc(values, positives, negatives):
            d = values[positives, None] - values[negatives]
            return ((d > 0) + 0.5 * (d == 0)).mean()

        contrasts = []
        for ix in np.random.default_rng(492).integers(8, size=(2000, 8)):
            pos, neg = ix[y[ix]], ix[~y[ix]]
            if len(pos) and len(neg):
                contrasts.append(auc(b, pos, neg) - auc(a, pos, neg))
        stats = _summary(y, {"elastic_net": a, "mlp": b}, synthetic_policy(), True)
        interval = stats["mlp_minus_elastic_net"]["intervals"]["auroc"]
        self.assertEqual(interval["valid"], len(contrasts))
        self.assertEqual(interval["undefined"], 2000 - len(contrasts))
        self.assertGreater(interval["undefined"], 0)
        np.testing.assert_allclose(interval["bounds"], np.percentile(contrasts, [2.5, 97.5]))

    def test_policy_mismatch(self):
        partial = {
            "endpoint_id": "tcga-brca-ajcc7-pn", "version": "1.0.0",
            "class_labels": ["pN0", "pN1-3"], "primary_metric": "AUROC",
            "decision_rule": {"threshold": 0.5, "operator": ">=", "probability_column": 1},
        }
        for spec in (partial, {**partial, "label_field": "other"}):
            with self.assertRaisesRegex(ValueError, "incomplete"):
                BinaryPolicy.from_endpoint(spec)
        for bad in ({"class_labels": ("pN1-3", "pN0")}, {"threshold": 0.4},
                    {"resamples": 100}, {"positive_column": 0}, {"bootstrap_seed": 0}):
            with self.assertRaises(ValueError):
                replace(synthetic_policy(), **bad).check()
