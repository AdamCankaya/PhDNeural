"""Synthetic fold isolation, preprocessing and adapter contract tests."""
from __future__ import annotations

import sys
import unittest
from dataclasses import replace
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data.adapters.brca.research_loader import load_cohort
from tests.fixtures.brca_data.synthetic import synthetic

from src.data.preprocessing.brca import Options, fit, restore
from src.data.splitting.private_archive import SyntheticArchive
from src.data.splitting.brca import reserve_once
from tests.test_brca_splitting import example_policy


class PreprocessingTests(unittest.TestCase):
    def setUp(self):
        self.path = SyntheticArchive()
        data, policy = synthetic((10, 10, 10))
        self.dev = reserve_once(load_cohort(data, policy, synthetic=True),
                                example_policy(), self.path)
        self.train, self.valid = self.dev.partition(0)
        self.ids = tuple(r.case_id for r in self.train)
        self.options = Options(impute="median", all_missing="drop", standardize=True)

    def learn(self, dev=None, **changes):
        return fit(dev or self.dev, 0, replace(self.options, **changes),
                   train_participant_ids=self.ids)

    def perturbed(self, change, *, train=False):
        rows = tuple(replace(r, values=change(r.values)) if (r.case_id in self.ids) == train else r
                     for r in self.dev.rows)
        return replace(self.dev, rows=rows)

    def replay_variant(self, scenario, rows):
        indices = [int(row.case_id.rsplit("-", 1)[1]) for row in rows]
        data, definition = synthetic((10, 10, 10), scenario=scenario, stress=indices)
        return reserve_once(load_cohort(data, definition, synthetic=True), example_policy(),
                            SyntheticArchive())

    def test_development_contract(self):
        for i in range(self.dev.policy.folds):
            train, valid = self.dev.partition(i)
            result = fit(self.dev, i, self.options, train_participant_ids=tuple(
                r.case_id for r in train)).payload(self.dev)
            self.assertEqual(set(result.as_kwargs()), {
                "X_train", "y_train", "X_valid", "y_valid", "train_participant_ids",
                "valid_participant_ids", "feature_names", "class_labels", "fold_id", "seed",
                "endpoint_version", "split_version", "snapshot_id", "is_synthetic"})
            self.assertEqual(result.class_labels, ("zeta", "alpha", "beta"))
            self.assertTrue(result.is_synthetic)
            self.assertEqual(result.seed, self.dev.policy.seed)
            self.assertEqual(result.fold_id, i)
            self.assertEqual(result.feature_names, ("signal", "noise", "channel=art-a", "channel=art-b"))
            for part, rows in (("train", train), ("valid", valid)):
                x, y = getattr(result, f"X_{part}"), getattr(result, f"y_{part}")
                self.assertEqual(x.shape, (len(rows), len(result.feature_names)))
                self.assertTrue(np.isfinite(x).all())
                self.assertEqual(x.dtype, np.float64)
                self.assertEqual(y.dtype.kind, "U")
                self.assertEqual(y.shape, (len(rows),))
                self.assertEqual(y.tolist(), [r.label for r in rows])
                self.assertEqual(getattr(result, f"{part}_participant_ids"),
                                 tuple(r.case_id for r in rows))
            values = np.array([r.values[0] for r in train])
            expected = (np.array([r.values[0] for r in valid]) - values.mean()) / values.std()
            np.testing.assert_allclose(result.X_valid[:, 0], expected)
            np.testing.assert_allclose(result.X_train.mean(axis=0), 0, atol=1e-12)

    def test_perturbation_cannot_influence_training(self):
        dev = self.replay_variant("stress", self.valid)
        for method in ("mean", "median"):
            args = dict(top_k=1, impute=method, unknown="ignore")
            state = self.learn(**args)
            other = self.learn(dev, **args)
            for key in ("means", "scales", "selected", "feature_names", "columns", "training_hash"):
                self.assertEqual(getattr(state, key), getattr(other, key))
            self.assertNotEqual(state.lineage, other.lineage)
            self.assertEqual(state.feature_names, ("signal",))
            self.assertEqual(state.means[0], np.mean([r.values[0] for r in self.train]))
            a, b = state.payload(self.dev), other.payload(dev)
            np.testing.assert_array_equal(a.X_train, b.X_train)
            self.assertFalse(np.array_equal(a.X_valid, b.X_valid))
        with self.assertRaisesRegex(ValueError, "unseen category"):
            self.learn(dev).transform(dev, "valid")
        encoded = self.learn(dev, unknown="ignore", standardize=False).transform(dev, "valid")
        np.testing.assert_array_equal(encoded[:, 2:], 0)

    def test_invalid_shape_state_membership_and_test_access(self):
        for ids in (self.ids[::-1], self.ids[:-1], (*self.ids, self.valid[0].case_id)):
            with self.assertRaises(ValueError):
                fit(self.dev, 0, self.options, train_participant_ids=ids)
        state = self.learn()
        with self.assertRaises(ValueError):
            state.transform(self.dev, "test")
        with self.assertRaises(ValueError):
            state.payload(replace(self.dev, rows=self.dev.rows[:-1]))
        dev = self.perturbed(lambda v: (0., *v[1:]), train=True)
        with self.assertRaises(ValueError):
            state.payload(dev)
        for change in (lambda v: (np.inf, *v[1:]), lambda v: v[:-1], lambda v: ("str", *v[1:])):
            with self.assertRaises(ValueError):
                state.transform(self.perturbed(change), "valid")
        altered = replace(self.dev.schema, columns=self.dev.schema.columns[::-1])
        with self.assertRaises(ValueError):
            state.transform(replace(self.dev, schema=altered), "train")

    def test_missing_filter_and_ranking(self):
        with self.assertRaisesRegex(ValueError, "all-missing"):
            self.learn(all_missing="error")
        with self.assertRaisesRegex(ValueError, "missing"):
            self.learn(impute="error")
        for bad in ({"min_variance": 1e9}, {"top_k": 5}, {"top_k": 0}, {"max_missing": -1},
                    {"impute": "other"}, {"min_variance": np.nan}, {"batch_column": "signal"}):
            with self.assertRaises(ValueError):
                self.learn(**bad)
        self.assertNotIn("noise", self.learn(max_missing=0).feature_names)
        filled = self.learn(standardize=False, impute="mean").payload(self.dev)
        expected = np.mean([r.values[1] for r in self.train if r.values[1] is not None])
        missing = [i for i, r in enumerate(self.train) if r.values[1] is None]
        self.assertTrue(missing)
        np.testing.assert_allclose(filled.X_train[missing, 1], expected)
        dev = self.replay_variant("tie", self.train)
        self.assertEqual(self.learn(dev, top_k=1).feature_names, ("signal",))

    def test_batch_and_normalization(self):
        state = self.learn(batch_column="channel", standardize=False)
        x = state.transform(self.dev, "train")
        self.assertEqual(state.feature_names, ("signal", "noise"))
        for level in ("art-a", "art-b"):
            mask = [r.values[2] == level for r in self.train]
            np.testing.assert_allclose(x[mask].mean(axis=0), x.mean(axis=0))
        altered = self.replay_variant("stress", self.valid)
        refitted = self.learn(altered, batch_column="channel", standardize=False)
        self.assertEqual(refitted.columns, state.columns)
        with self.assertRaisesRegex(ValueError, "unseen batch"):
            refitted.transform(altered, "valid")
        x = self.learn(normalize_l2=True).transform(self.dev, "valid")
        np.testing.assert_allclose(np.linalg.norm(x, axis=1), 1)

    def test_memory_replay_and_corruption(self):
        state = self.learn()
        state.save(self.path)
        state.save(self.path)
        self.assertEqual(restore(self.path, self.dev, 0, self.options), state)
        with self.assertRaises(ValueError):
            restore(self.path, self.dev, 0, replace(self.options, top_k=1))
        with self.assertRaises(ValueError):
            self.learn(top_k=1).save(self.path)
        self.path._fits[0] = "damaged"
        with self.assertRaises(ValueError):
            restore(self.path, self.dev, 0, self.options)
        self.assertEqual(self.path._fits[0], "damaged")
