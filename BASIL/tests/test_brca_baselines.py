"""Synthetic tests for the B-to-C fold and fixed baseline interfaces."""

import sys
import unittest
import warnings
from dataclasses import asdict, replace
from pathlib import Path
from unittest.mock import patch

import numpy as np
import torch
from sklearn.exceptions import ConvergenceWarning

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.models.brca_baselines import (
    Fold,
    fit_pair,
    probabilities,
    synthetic_controls,
    validate_fold,
)

from tests.test_brca_evaluation import endpoint


def synthetic_fold(k=3, perturb=False):
    return synthetic_controls(endpoint(), baseline_classes=k, perturb_validation=perturb)[0]


class BaselineTests(unittest.TestCase):
    def test_as_kwargs_non_alphabetic_binary_and_ordered(self):
        for k in (2, 3, 4):
            fold = synthetic_fold(k)
            with self.assertRaises(ValueError):
                validate_fold(Fold(**asdict(fold)))
            with self.subTest(k=k):
                pair = fit_pair(fold, model_seed=31)
                for fit in (pair.elastic_net, pair.mlp):
                    self.assertEqual(fit.probabilities.shape, (k, k))
                    np.testing.assert_array_equal(fit.probabilities.argmax(axis=1), np.arange(k))
                    self.assertTrue(np.isfinite(fit.train_loss))
                    self.assertGreater(fit.iterations, 0)
                self.assertEqual(pair.mlp.iterations, 40)
                elastic = pair.elastic_net.receipt["configuration"]
                self.assertEqual(elastic["recipe"], "elastic-net/1")
                self.assertEqual((elastic["solver"], elastic["C"], elastic["l1_ratio"]),
                                 ("saga", 1.0, 0.5))
                mlp = pair.mlp.receipt["configuration"]
                self.assertEqual(mlp["recipe"], "fixed-mlp/1")
                self.assertEqual(mlp["batch_size"], len(fold.y_train))
                self.assertEqual((mlp["hidden"], mlp["optimizer"], mlp["lr"], mlp["epochs"]),
                                 (32, "Adam", 0.01, 40))

    def test_rebuild_from_scratch_no_validation_feedback_or_rng_changes(self):
        fold = synthetic_fold()
        state = torch.get_rng_state()
        first = fit_pair(fold, model_seed=22)
        changed = synthetic_fold(perturb=True)
        second = fit_pair(changed, model_seed=22)
        self.assertEqual(first.mlp.train_loss, second.mlp.train_loss)
        for initial, repeated in ((first.mlp, second.mlp), (first.elastic_net, second.elastic_net)):
            self.assertEqual(initial.receipt["configuration"], repeated.receipt["configuration"])
        self.assertEqual(first.elastic_net.train_loss, second.elastic_net.train_loss)
        other = fit_pair(fold, model_seed=19)
        self.assertFalse(np.array_equal(other.mlp.probabilities, first.mlp.probabilities))
        replay = fit_pair(fold, model_seed=22)
        for a, b in ((first.elastic_net, replay.elastic_net), (first.mlp, replay.mlp)):
            np.testing.assert_array_equal(a.probabilities, b.probabilities)
        self.assertTrue(torch.equal(state, torch.get_rng_state()))

    def test_bad_inputs_fail_closed(self):
        f = synthetic_fold()
        for change in (
            {"is_synthetic": False}, {"is_synthetic": 1}, {"seed": True},
            {"fold_id": -1}, {"snapshot_id": " "}, {"split_version": ""},
            {"class_labels": ("one",)}, {"class_labels": ("a", "b", "b")},
            {"valid_participant_ids": f.train_participant_ids[:3]},
            {"valid_participant_ids": ("duplicate",) * 3},
            {"train_participant_ids": ()}, {"feature_names": ("a", "b")},
            {"X_train": f.X_train.astype(np.float32)}, {"X_train": f.X_train.ravel()},
            {"X_valid": f.X_valid[:-1]}, {"X_train": np.full_like(f.X_train, np.nan)},
            {"X_valid": np.full_like(f.X_valid, np.inf)},
            {"y_train": np.zeros(len(f.y_train))}, {"y_valid": f.y_valid[:, None]},
            {"y_train": np.array(["alpha"] * len(f.y_train))},
            {"y_valid": np.array(["alpha", "delta", "unknown"])},
        ):
            with self.subTest(fields=list(change)), self.assertRaises(ValueError):
                validate_fold(replace(f, **change))
        for name in ("ajcc_pathologic_stage", "sample_type", "days_to_last_follow_up",
                     "days_to_death", "vital_status", "target", "case_id", "treatment"):
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, "forbidden"):
                validate_fold(replace(f, feature_names=("gene-a", "gene-b", name)))

    def test_reject_invalid_probabilities(self):
        for p in ([[0.6, 0.5]], [[-0.1, 1.1]], [[np.nan, 0.5]], [[np.inf, 0]], [0.5, 0.5]):
            with self.assertRaises(ValueError):
                probabilities(np.asarray(p), 1, 2)

    def test_invalid_fit_diagnostics_stop_the_pair(self):
        fold = synthetic_fold()
        for loss in (-0.01, float("inf"), float("nan")):
            with self.subTest(loss=loss), patch(
                "src.models.brca_baselines.log_loss", return_value=loss
            ), patch("src.models.brca_baselines._mlp") as other:
                with self.assertRaisesRegex(ValueError, "training loss"):
                    fit_pair(fold, model_seed=42)
                other.assert_not_called()

    def test_convergence_warning_is_fatal(self):
        def fail(*args):
            warnings.warn("synthetic convergence failure", ConvergenceWarning)

        with (
            patch("src.models.brca_baselines.LogisticRegression.fit", side_effect=fail),
            self.assertRaises(ConvergenceWarning),
        ):
            fit_pair(synthetic_fold(), model_seed=42)
