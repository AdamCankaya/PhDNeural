"""Synthetic counterfactuals at the source, fold and verified array boundaries."""
from __future__ import annotations

import sys
import unittest
from dataclasses import replace
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data.adapters.brca.research_loader import load_cohort
from src.data.preprocessing.brca import Options, fit, restore, verify_payload
from src.data.splitting.brca import reserve_once
from src.data.splitting.private_archive import SyntheticArchive
from tests.fixtures.brca_data.synthetic import synthetic
from tests.test_brca_splitting import example_policy


OPTIONS = Options(impute="median", all_missing="drop", unknown="ignore",
                  standardize=True, top_k=2)


def reservation(indices=()):
    data, policy = synthetic((10, 10, 10), scenario="stress" if indices else "base",
                             stress=tuple(indices))
    archive = SyntheticArchive()
    cohort = load_cohort(data, policy, synthetic=True)
    return reserve_once(cohort, example_policy(), archive), archive


def learn(dev, fold=0, options=OPTIONS):
    train, _ = dev.partition(fold)
    return fit(dev, fold, options, train_participant_ids=tuple(r.case_id for r in train))


class ReplayTests(unittest.TestCase):
    def test_changed_sealed_or_validation_source_never_changes_training(self):
        baseline, archive = reservation()
        state = learn(baseline)
        state.save(archive)
        expected = state.payload(baseline)
        # Only the artificial generator knows the source universe. No holdout API.
        dev_ids = {r.case_id for r in baseline.rows}
        for sealed in (True, False):
            with self.subTest(sealed=sealed):
                indices = [i for i in range(30) if
                           (f"art-case-{i:03}" not in dev_ids if sealed else
                            f"art-case-{i:03}" in expected.valid_participant_ids)]
                self.assertTrue(indices)
                changed, _ = reservation(indices)
                self.assertNotEqual(changed.receipt, baseline.receipt)
                self.assertEqual(baseline.partition(0)[0], changed.partition(0)[0])
                actual = learn(changed)
                for field in ("train_participant_ids", "training_hash", "columns", "selected",
                              "feature_names", "means", "scales"):
                    self.assertEqual(getattr(state, field), getattr(actual, field))
                payload = actual.payload(changed)
                np.testing.assert_array_equal(expected.X_train, payload.X_train)
                np.testing.assert_array_equal(expected.y_train, payload.y_train)
                self.assertEqual(np.array_equal(expected.X_valid, payload.X_valid), sealed)
                with self.assertRaises(ValueError):
                    state.transform(changed, "train")
                with self.assertRaises(ValueError):
                    restore(archive, changed, 0, OPTIONS)

    def test_validation_label_rotation_at_fixed_membership(self):
        # This synthetic control uses label-independent assignment so a new label
        # cannot move a person. The A2 proposal still requires stratification.
        policy = replace(example_policy(), stratify=False)

        def build(**recipe):
            data, definition = synthetic((20, 20), **recipe)
            return reserve_once(load_cohort(data, definition, synthetic=True), policy,
                                SyntheticArchive())

        baseline = build()
        train, valid = baseline.partition(0)
        indices = [int(r.case_id.rsplit("-", 1)[1]) for r in valid]
        other = build(scenario="permute_labels", stress=indices)
        self.assertEqual(train, other.partition(0)[0])
        self.assertEqual(baseline.validation_folds, other.validation_folds)
        self.assertNotEqual(baseline.receipt, other.receipt)
        a, b = learn(baseline), learn(other)
        for field in ("training_hash", "columns", "selected", "feature_names", "means", "scales"):
            self.assertEqual(getattr(a, field), getattr(b, field))
        before, after = a.payload(baseline), b.payload(other)
        self.assertEqual(before.valid_participant_ids, after.valid_participant_ids)
        self.assertFalse(np.array_equal(before.y_valid, after.y_valid))
        for key in ("X_train", "X_valid", "y_train"):
            np.testing.assert_array_equal(getattr(before, key), getattr(after, key))

    def test_class_aligned_batch_centering_can_erase_class_separation(self):
        # The stress recipe assigns a unique channel to class zero. Both other
        # channels belong exclusively to class one. This is a confounding probe.
        data, definition = synthetic((20, 20), scenario="stress", stress=tuple(range(20)))
        dev = reserve_once(load_cohort(data, definition, synthetic=True), example_policy(),
                           SyntheticArchive())
        train, _ = dev.partition(0)
        channel = dev.schema.columns.index(("channel", "categorical"))
        label_sets = {}
        for row in train:
            label_sets.setdefault(row.values[channel], set()).add(row.label)
        self.assertTrue(all(len(labels) == 1 for labels in label_sets.values()))
        plain = replace(OPTIONS, standardize=False, top_k=None)

        def separation(options):
            state = learn(dev, options=options)
            signal = state.transform(dev, "train")[:, state.feature_names.index("signal")]
            means = [signal[[row.label == label for row in train]].mean()
                     for label in dev.schema.class_labels]
            return abs(means[0] - means[1])

        self.assertGreater(separation(plain), 1.0)
        self.assertAlmostEqual(separation(replace(plain, batch_column="channel")), 0.0)

    def test_constant_column_policy_is_explicit(self):
        dev, _ = reservation(range(30))
        keep = learn(dev, options=replace(OPTIONS, top_k=None))
        index = keep.feature_names.index("empty")
        self.assertEqual(keep.scales[index], 1.0)
        np.testing.assert_array_equal(keep.transform(dev, "valid")[:, index], 0.0)
        drop = learn(dev, options=replace(OPTIONS, top_k=None, min_variance=1e-8))
        self.assertNotIn("empty", drop.feature_names)

    def test_each_fold_replays_only_its_own_state(self):
        dev, archive = reservation()
        previous = None
        for fold in range(dev.policy.folds):
            state = learn(dev, fold)
            state.save(archive)
            payload = state.payload(dev)
            rebuilt = restore(archive, dev, fold, OPTIONS)
            self.assertIsNot(state, rebuilt)
            self.assertEqual(verify_payload(dev, dev.receipt, rebuilt, payload), payload.lineage)
            if previous is not None:
                with self.assertRaises(ValueError):
                    verify_payload(dev, dev.receipt, previous, payload)
            previous = state

    def test_equal_contents_cannot_substitute_for_issued_array_or_string_receipt(self):
        dev, _ = reservation()
        state = learn(dev)
        payload = state.payload(dev)
        with self.assertRaises(ValueError):
            verify_payload(dev, np.array(dev.receipt), state, payload)
        for key in ("X_train", "y_train", "X_valid", "y_valid"):
            payload = state.payload(dev)
            object.__setattr__(payload, key, getattr(payload, key).copy())
            with self.subTest(key=key), self.assertRaises(ValueError):
                verify_payload(dev, dev.receipt, state, payload)
