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

from src.models.brca_baselines import Fold, fit_pair, probabilities, validate_fold


def synthetic_fold(k=3):
    labels = ("zeta", "alpha", "delta", "beta")[:k]
    x = np.tile(np.eye(k), (4, 1))
    y = np.tile(labels, 4)
    return Fold(
        X_train=x, y_train=y, X_valid=np.eye(k), y_valid=np.array(labels),
        train_participant_ids=tuple(f"fake-train-{i}" for i in range(len(x))),
        valid_participant_ids=tuple(f"fake-valid-{i}" for i in range(k)),
        feature_names=tuple(f"gene-{i}" for i in range(k)),
        class_labels=labels, fold_id=0, seed=11,
        endpoint_version="fake-endpoint", split_version="fake-split",
        snapshot_id="fake-snapshot", is_synthetic=True,
    )


class BaselineTests(unittest.TestCase):
    def test_as_kwargs_non_alphabetic_binary_and_ordered(self):
        for k in (2, 3, 4):
            fold = Fold(**asdict(synthetic_fold(k)))
            with self.subTest(k=k):
                pair = fit_pair(fold, model_seed=31)
                for fit in (pair.elastic_net, pair.mlp):
                    self.assertEqual(fit.probabilities.shape, (k, k))
                    np.testing.assert_array_equal(fit.probabilities.argmax(axis=1), np.arange(k))
                    self.assertTrue(np.isfinite(fit.train_loss))
                    self.assertGreater(fit.iterations, 0)
                self.assertEqual(pair.mlp.iterations, 40)

    def test_rebuild_from_scratch_no_validation_feedback_or_rng_changes(self):
        fold = synthetic_fold()
        state = torch.get_rng_state()
        first = fit_pair(fold, model_seed=22)
        changed = replace(fold, X_valid=fold.X_valid * 17, y_valid=fold.y_valid[::-1])
        second = fit_pair(changed, model_seed=22)
        self.assertEqual(first.mlp.train_loss, second.mlp.train_loss)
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
            dict(is_synthetic=False), dict(is_synthetic=1), dict(seed=True),
            dict(fold_id=-1), dict(snapshot_id=" "), dict(split_version=""),
            dict(class_labels=("one",)), dict(class_labels=("a", "b", "b")),
            dict(valid_participant_ids=f.train_participant_ids[:3]),
            dict(valid_participant_ids=("duplicate",) * 3),
            dict(train_participant_ids=()), dict(feature_names=("a", "b")),
            dict(X_train=f.X_train.astype(np.float32)), dict(X_train=f.X_train.ravel()),
            dict(X_valid=f.X_valid[:-1]), dict(X_train=np.full_like(f.X_train, np.nan)),
            dict(X_valid=np.full_like(f.X_valid, np.inf)),
            dict(y_train=np.zeros(len(f.y_train))), dict(y_valid=f.y_valid[:, None]),
            dict(y_train=np.array(["alpha"] * len(f.y_train))),
            dict(y_valid=np.array(["alpha", "delta", "unknown"])),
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

    def test_convergence_warning_is_fatal(self):
        def fail(*args):
            warnings.warn("synthetic convergence failure", ConvergenceWarning)

        with patch("src.models.brca_baselines.LogisticRegression.fit", side_effect=fail):
            with self.assertRaises(ConvergenceWarning):
                fit_pair(synthetic_fold(), model_seed=42)
