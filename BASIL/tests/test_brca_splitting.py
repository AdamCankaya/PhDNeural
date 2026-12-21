"""Synthetic participant partition and private reservation tests."""
from __future__ import annotations

import sys
import unittest
from dataclasses import replace
from pathlib import Path

import random

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data.adapters.brca.research_loader import load_cohort
from tests.fixtures.brca_data.synthetic import synthetic

from src.data.splitting.private_archive import SyntheticArchive
from src.data.splitting.brca import SplitPolicy, _groups, open_development, reserve_once


def example_policy():
    return SplitPolicy("synthetic-split-v1", 42, 4, 0.20, True, 1, 2, 1, 4)


def example_cohort(counts=(10, 10)):
    data, policy = synthetic(counts)
    return load_cohort(data, policy, synthetic=True)


class SplitTests(unittest.TestCase):
    def setUp(self):
        self.path = SyntheticArchive()
        self.policy = example_policy()
        self.cohort = example_cohort((11, 12, 7))

    def test_sealed_replay_and_grouping(self):
        dev = reserve_once(self.cohort, self.policy, self.path)
        rows = list(self.cohort.rows)
        random.Random(8).shuffle(rows)
        data, definition = synthetic((11, 12, 7))
        random.Random(8).shuffle(data["clinical"])
        random.Random(9).shuffle(data["assays"])
        shuffled = load_cohort(data, definition, synthetic=True)
        self.assertEqual(dev, reserve_once(shuffled, self.policy, self.path))
        self.assertEqual(dev, reserve_once(shuffled, self.policy, SyntheticArchive()))
        sealed = {r.case_id for r in rows} - {r.case_id for r in dev.rows}
        self.assertEqual(len(sealed), 6)
        restricted = dev._manifest()
        self.assertFalse(sealed.intersection(restricted["validation_folds"]))
        self.assertFalse(hasattr(dev, "test"))
        for index in (-1, 4, False):
            with self.assertRaises(ValueError):
                dev.partition(index)
        validated = set()
        universe = {r.case_id for r in rows}
        for i in range(self.policy.folds):
            train, valid = dev.partition(i)
            a, b = ({r.case_id for r in sample} for sample in (train, valid))
            self.assertFalse(a & b or sealed & (a | b) or validated & b)
            self.assertEqual(a | b | sealed, universe)
            validated.update(b)
            for sample in (train, valid):
                self.assertEqual({r.label for r in sample}, set(dev.schema.class_labels))
        self.assertEqual(validated, universe - sealed)
        self.assertEqual(set(restricted["validation_folds"]), validated)
        extra = replace(rows[0], specimen_id="art-another", aliquot_id="art-extra")
        self.assertEqual(_groups((*rows, extra), dev.schema), _groups(tuple(rows), dev.schema))
        for wrong in (replace(extra, case_id="art-other"), replace(extra, participant_id="other"),
                      replace(extra, label="unknown")):
            with self.assertRaises(ValueError):
                _groups((*rows, wrong), dev.schema)
        with self.assertRaises(ValueError):
            replace(dev, rows=dev.rows[::-1]).partition(0)
        with self.assertRaises(ValueError):
            replace(dev, validation_folds=(0,) * len(dev.rows)).partition(0)

    def test_independent_development_replay_requires_exact_projection(self):
        dev = reserve_once(self.cohort, self.policy, self.path)
        restricted = self.path
        replay = open_development(restricted, dev.schema, self.policy, dev.rows[::-1],
                                  receipt=dev.receipt)
        self.assertEqual(dev, replay)
        self.assertFalse(hasattr(restricted, "reservation"))
        changed = replace(dev.rows[0], values=(100., *dev.rows[0].values[1:]))
        for rows in (self.cohort.rows, dev.rows[1:], (changed, *dev.rows[1:])):
            with self.assertRaises(ValueError):
                open_development(restricted, dev.schema, self.policy, rows, receipt=dev.receipt)
        with self.assertRaises(ValueError):
            open_development(restricted, dev.schema, self.policy, dev.rows, receipt="obsolete")

    def test_policy_is_not_adapted_for_infeasible_distribution(self):
        cohort = example_cohort((120, 120))
        requested = replace(self.policy, folds=5, min_valid=20, min_pooled=93,
                            allocation="ceil_per_class")
        with self.assertRaises(ValueError):
            reserve_once(cohort, requested, self.path)
        self.assertIsNone(self.path._development)
        feasible = reserve_once(cohort, replace(requested, folds=4), self.path)
        self.assertEqual(len(feasible.rows), 192)

    def test_invalid_policy_and_infeasibility(self):
        for change in (dict(seed=True), dict(folds=1), dict(min_train=0), dict(min_test=-1),
                       dict(test_fraction=1.), dict(test_fraction=float("nan")), dict(stratify=1)):
            with self.assertRaises(ValueError):
                replace(self.policy, **change)
        for change in (dict(min_pooled=12), dict(min_train=9), dict(min_valid=3),
                       dict(min_test=3), dict(folds=9), dict(test_fraction=.01)):
            with self.assertRaises(ValueError):
                reserve_once(self.cohort, replace(self.policy, **change), self.path)
        for counts in ((20, 1), (10, 0), (2, 2), (9, 10, 4)):
            with self.assertRaises(ValueError):
                reserve_once(example_cohort(counts), self.policy, self.path)
        self.assertIsNone(self.path._development)

    def test_explicit_ceil_per_class_does_not_change_fold_count(self):
        policy = replace(self.policy, allocation="ceil_per_class")
        dev = reserve_once(self.cohort, policy, self.path)
        self.assertEqual(len(dev.rows), 30 - (3 + 3 + 2))
        with self.assertRaises(ValueError):
            replace(policy, stratify=False)
        with self.assertRaises(ValueError):
            reserve_once(example_cohort((11, 6)), replace(policy, folds=5), self.path)
        self.assertIs(self.path._development, dev)

    def test_unstratified_is_explicit_and_checked(self):
        cohort = example_cohort((60, 60))
        dev = reserve_once(cohort, replace(self.policy, stratify=False), self.path)
        self.assertEqual(len(dev.rows), 96)
        self.assertNotEqual(dev.validation_folds, reserve_once(
            cohort, replace(self.policy, seed=100), SyntheticArchive()).validation_folds)

    def test_seal_is_immutable(self):
        dev = reserve_once(self.cohort, self.policy, self.path)
        for value in (replace(self.policy, seed=1), replace(self.policy, split_version="new")):
            with self.assertRaises(ValueError):
                reserve_once(self.cohort, value, self.path)
        for schema in (replace(dev.schema, snapshot_id="other"), replace(dev.schema, columns=()),
                       replace(dev.schema, endpoint_version="next")):
            with self.assertRaises(ValueError):
                reserve_once(replace(self.cohort, schema=schema), self.policy, self.path)
        first, *rest = self.cohort.rows
        changed = replace(first, values=(0.01, *first.values[1:]))
        with self.assertRaises(ValueError):
            reserve_once(replace(self.cohort, rows=(changed, *rest)), self.policy, self.path)
        self.assertEqual(dev.receipt, self.path._development.receipt)

    def test_research_gate(self):
        mock = replace(self.cohort, schema=replace(self.cohort.schema, is_synthetic=False))
        with self.assertRaisesRegex(ValueError, "approval"):
            reserve_once(mock, self.policy, self.path)
        with self.assertRaisesRegex(ValueError, "approval"):
            reserve_once(mock, self.policy, self.path, approval_id="synthetic")
        self.assertIsNone(self.path._development)
