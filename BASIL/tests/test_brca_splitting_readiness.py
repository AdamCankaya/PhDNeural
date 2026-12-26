"""Adversarial synthetic checks for the sealed BRCA participant split."""
from __future__ import annotations

import random
import sys
import unittest
from dataclasses import replace
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data.adapters.brca.endpoint import SPEC
from src.data.adapters.brca.provisional import propose_split
from src.data.adapters.brca.research_loader import load_cohort
from src.data.splitting.brca import SplitPolicy, _groups, open_development, reserve_once
from src.data.splitting.private_archive import SyntheticArchive
from tests.fixtures.brca_data.synthetic import synthetic


def cohort(counts=(20, 20)):
    data, policy = synthetic(counts)
    return load_cohort(data, policy, synthetic=True)


class ReadinessTests(unittest.TestCase):
    def setUp(self):
        self.cohort = cohort()
        self.policy = SplitPolicy("synthetic-ready-v1", 71, 4, 0.2, True, 1, 2, 1, 4)

    def test_replay_is_invariant_to_full_input_shuffle_and_seed_sensitive(self):
        first = reserve_once(self.cohort, self.policy, SyntheticArchive())
        data, loader_policy = synthetic((20, 20))
        random.Random(913).shuffle(data["clinical"])
        random.Random(1729).shuffle(data["assays"])
        replay = load_cohort(data, loader_policy, synthetic=True)
        second = reserve_once(replay, self.policy, SyntheticArchive())
        other = reserve_once(replay, replace(self.policy, seed=72), SyntheticArchive())
        self.assertEqual(first, second)
        self.assertNotEqual({r.case_id for r in first.rows}, {r.case_id for r in other.rows})
        self.assertEqual(first.receipt, second.receipt)
        archive = SyntheticArchive()
        dev = reserve_once(self.cohort, self.policy, archive)
        with self.assertRaises(ValueError):
            open_development(archive, dev.schema, self.policy, dev.rows, receipt=np.array(dev.receipt))
        sealed = next(r for r in self.cohort.rows if r.case_id not in {s.case_id for s in dev.rows})
        with self.assertRaises(ValueError):
            open_development(archive, dev.schema, self.policy, (sealed, *dev.rows[1:]), receipt=dev.receipt)

    def test_changed_parent_ids_labels_and_values_are_rejected(self):
        original = reserve_once(self.cohort, self.policy, SyntheticArchive())
        development = {r.case_id for r in original.rows}
        row = next(r for r in self.cohort.rows if r.case_id not in development)
        tail = [r for r in self.cohort.rows if r != row]
        mutations = (
            replace(row, case_id="synthetic-replaced-case"),
            replace(row, label=self.cohort.schema.class_labels[1]
                    if row.label == self.cohort.schema.class_labels[0]
                    else self.cohort.schema.class_labels[0]),
            replace(row, values=(987.0, *row.values[1:])),
        )
        for changed in mutations:
            with self.subTest(changed=changed.case_id):
                with self.assertRaises(ValueError):
                    reserve_once(replace(self.cohort, rows=(changed, *tail)),
                                 self.policy, SyntheticArchive())
        changed_development = replace(original.rows[0], values=(987.0, *original.rows[0].values[1:]))
        tampered = replace(original, rows=(changed_development, *original.rows[1:]))
        with self.assertRaises(ValueError):
            tampered.partition(0)

    def test_case_conflicts_duplicates_and_repeated_observations(self):
        row = self.cohort.rows[0]
        with self.assertRaisesRegex(ValueError, "overlapping"):
            _groups((row, replace(row, participant_id="different-person")), self.cohort.schema)
        with self.assertRaisesRegex(ValueError, "overlapping"):
            _groups((row, replace(row, case_id="different-case")), self.cohort.schema)
        with self.assertRaisesRegex(ValueError, "conflicting"):
            _groups((row, replace(row, label=self.cohort.schema.class_labels[1]
                                  if row.label == self.cohort.schema.class_labels[0]
                                  else self.cohort.schema.class_labels[0])), self.cohort.schema)
        repeated = replace(row, specimen_id="repeat-specimen", aliquot_id="repeat-aliquot")
        self.assertEqual(_groups((*self.cohort.rows, repeated), self.cohort.schema),
                         _groups(self.cohort.rows, self.cohort.schema))
        with self.assertRaises(ValueError):
            reserve_once(replace(self.cohort, rows=(row, repeated, *self.cohort.rows[1:])),
                         self.policy, SyntheticArchive())

    def test_proposal_boundaries_do_not_change_a_fixed_policy(self):
        # Fabricated aggregate counts only. At 125 per class the development
        # remainder is exactly five times the minimum validation support.
        def propose(n):
            return propose_split(SPEC, dict.fromkeys(SPEC["class_labels"], n), seed=71)

        proposed = propose(125)
        self.assertEqual((proposed.folds, proposed.allocation), (5, "ceil_per_class"))
        self.assertEqual(propose(124).folds, 4)
        for change in (dict(allocation="proportional"), dict(test_fraction=0.19),
                       dict(min_pooled=92), dict(min_valid=19), dict(folds=6)):
            with self.subTest(change=change), self.assertRaises(ValueError):
                replace(proposed, **change)
        with self.assertRaises(ValueError):
            propose(116)
        with self.assertRaises(ValueError):
            reserve_once(cohort((124, 124)), proposed, SyntheticArchive())

    def test_fold_overlap_support_and_holdout_denial(self):
        dev = reserve_once(self.cohort, self.policy, SyntheticArchive())
        all_valid = set()
        for fold in range(self.policy.folds):
            train, valid = dev.partition(fold)
            train_ids, valid_ids = {r.case_id for r in train}, {r.case_id for r in valid}
            self.assertFalse(train_ids & valid_ids)
            self.assertGreaterEqual(len(valid_ids), self.policy.min_valid * len(dev.schema.class_labels))
            self.assertEqual({r.label for r in train}, set(dev.schema.class_labels))
            self.assertTrue(all_valid.isdisjoint(valid_ids))
            all_valid.update(valid_ids)
        self.assertEqual(all_valid, {r.case_id for r in dev.rows})
        self.assertFalse(hasattr(dev, "test"))
        self.assertFalse(set(dev._manifest()["validation_folds"]) - all_valid)
        with self.assertRaises(ValueError):
            open_development(SyntheticArchive(), dev.schema, self.policy, dev.rows, receipt=dev.receipt)


if __name__ == "__main__":
    unittest.main()
