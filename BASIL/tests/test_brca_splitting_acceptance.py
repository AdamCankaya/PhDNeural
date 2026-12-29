"""Acceptance regressions for the named A2 split rule, using synthetic cohorts."""
from __future__ import annotations

import sys
import unittest
from collections import Counter
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data.adapters.brca.endpoint import SPEC
from src.data.adapters.brca.provisional import propose_split
from src.data.adapters.brca.research_loader import load_cohort
from src.data.splitting.brca import _groups, reserve_once
from src.data.splitting.private_archive import SyntheticArchive
from tests.fixtures.brca_data.synthetic import synthetic


def cohort(counts):
    data, policy = synthetic(counts)
    return load_cohort(data, policy, synthetic=True)


class A2ReservationAcceptance(unittest.TestCase):
    def test_grouping_rejects_duplicate_specimen_or_aliquot_across_people(self):
        rows = cohort((4, 4)).rows
        first, second = rows[:2]
        schema = cohort((4, 4)).schema
        for duplicate in (
            replace(second, specimen_id=first.specimen_id),
            replace(second, aliquot_id=first.aliquot_id),
        ):
            with self.subTest(duplicate=duplicate.specimen_id, aliquot=duplicate.aliquot_id):
                with self.assertRaisesRegex(ValueError, "duplicate|overlapping"):
                    _groups((first, duplicate, *rows[2:]), schema)

    def test_reservation_rejects_manually_lowered_feasible_fold_count(self):
        proposed = propose_split(SPEC, dict.fromkeys(SPEC["class_labels"], 125), seed=71)
        self.assertEqual(proposed.folds, 5)
        lowered = replace(proposed, folds=4)
        with self.assertRaisesRegex(ValueError, "proposal|roster|fold"):
            reserve_once(cohort((125, 125)), lowered, SyntheticArchive())

    def test_named_policy_unequal_support_and_exact_ceiling(self):
        for minority, k, remaining in ((117, 4, 93), (124, 4, 99), (125, 5, 100)):
            with self.subTest(minority=minority):
                sizes = (minority, 131)
                counts = dict(zip(SPEC["class_labels"], sizes, strict=True))
                proposed = propose_split(SPEC, counts, seed=72)
                self.assertEqual(proposed.folds, k)
                dev = reserve_once(cohort(sizes), proposed, SyntheticArchive())
                self.assertEqual(sorted(Counter(r.label for r in dev.rows).values()), [remaining, 104])
                for i in range(k):
                    train, valid = dev.partition(i)
                    self.assertEqual({r.label for r in train}, set(dev.schema.class_labels))
                    self.assertTrue(all(sum(r.label == c for r in valid) >= 20
                                        for c in dev.schema.class_labels))

    def test_binary_proposal_rejects_multiclass_even_with_support(self):
        proposed = propose_split(SPEC, dict.fromkeys(SPEC["class_labels"], 125), seed=71)
        with self.assertRaises(ValueError):
            reserve_once(cohort((125, 125, 125)), proposed, SyntheticArchive())

    def test_reservation_rejects_proposal_for_different_roster(self):
        proposed = propose_split(SPEC, dict.fromkeys(SPEC["class_labels"], 125), seed=72)
        # 124/class selects K=4 under the named largest-feasible rule.
        with self.assertRaisesRegex(ValueError, "proposal|roster|fold"):
            reserve_once(cohort((124, 124)), proposed, SyntheticArchive())


if __name__ == "__main__":
    unittest.main()
