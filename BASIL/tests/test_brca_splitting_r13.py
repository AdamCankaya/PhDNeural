"""Named B split receipt and fold-boundary regressions on synthetic controls."""
from __future__ import annotations

import random
import sys
import unittest
from collections import Counter
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data.adapters.brca.endpoint import SPEC
from src.data.adapters.brca.provisional import propose_split
from src.data.adapters.brca.research_loader import load_cohort
from src.data.preprocessing.brca import Options, fit
from src.data.splitting.brca import open_development, reserve_once
from src.data.splitting.private_archive import SyntheticArchive
from tests.fixtures.brca_data.synthetic import synthetic


SEED = 72
OPTIONS = Options(impute="median", all_missing="drop", standardize=True)


def build(counts, *, shuffle=False):
    data, definition = synthetic(counts)
    if shuffle:
        random.Random(SEED).shuffle(data["clinical"])
        random.Random(SEED + 1).shuffle(data["assays"])
    cohort = load_cohort(data, definition, synthetic=True)
    proposal = propose_split(
        SPEC, dict(zip(SPEC["class_labels"], counts, strict=True)), seed=SEED
    )
    return cohort, proposal


class NamedProposalBoundaryTests(unittest.TestCase):
    def test_named_receipts_bind_rosters_and_replay_shuffled_input(self):
        reservations = {}
        for minority in (117, 125):
            counts = (minority, 131)
            cohort, proposal = build(counts)
            archive = SyntheticArchive()
            development = reserve_once(cohort, proposal, archive)
            shuffled, replay_proposal = build(counts, shuffle=True)
            replay_archive = SyntheticArchive()
            replay = reserve_once(shuffled, replay_proposal, replay_archive)
            self.assertEqual(development, replay)
            self.assertEqual(development.receipt, replay.receipt)
            self.assertEqual(proposal, replay_proposal)
            reservations[minority] = (development, archive, proposal)

        left, left_archive, left_policy = reservations[117]
        right, right_archive, right_policy = reservations[125]
        with self.assertRaisesRegex(ValueError, "receipt|projection|incompatible"):
            open_development(left_archive, left.schema, left_policy, left.rows,
                             receipt=right.receipt)
        with self.assertRaisesRegex(ValueError, "receipt|projection|incompatible"):
            open_development(right_archive, right.schema, right_policy, right.rows,
                             receipt=left.receipt)

    def test_named_proposal_rejects_stale_seed_and_fold_receipts(self):
        cohort, proposal = build((125, 131))
        archive = SyntheticArchive()
        development = reserve_once(cohort, proposal, archive)
        self.assertIs(open_development(
            archive, development.schema, proposal, development.rows, receipt=development.receipt,
        ), development)
        changed_seed = replace(proposal, seed=proposal.seed + 1)
        # A changed seed remains valid for a fresh synthetic reservation.
        fresh = reserve_once(cohort, changed_seed, SyntheticArchive())
        self.assertNotEqual(development.receipt, fresh.receipt)
        for changed in (changed_seed, replace(proposal, folds=4)):
            with self.subTest(seed=changed.seed, folds=changed.folds):
                with self.assertRaisesRegex(ValueError, "receipt|projection|incompatible"):
                    open_development(
                        archive, development.schema, changed, development.rows,
                        receipt=development.receipt,
                    )
        with self.assertRaisesRegex(ValueError, "proposal|fold"):
            reserve_once(cohort, replace(proposal, folds=4), SyntheticArchive())

    def test_each_development_person_validates_once_and_all_folds_fit_on_train(self):
        for minority, expected_folds in ((117, 4), (125, 5)):
            cohort, proposal = build((minority, 131))
            development = reserve_once(cohort, proposal, SyntheticArchive())
            self.assertEqual(proposal.folds, expected_folds)
            validation_ids = []
            for fold_id in range(expected_folds):
                train, valid = development.partition(fold_id)
                validation_ids.extend(row.case_id for row in valid)
                state = fit(
                    development, fold_id, OPTIONS,
                    train_participant_ids=tuple(row.case_id for row in train),
                )
                self.assertEqual(state.train_participant_ids,
                                 tuple(row.case_id for row in train))
                self.assertEqual(state.options, OPTIONS)
                self.assertEqual(state.transform(development, "train").shape[0], len(train))
                self.assertEqual(state.transform(development, "valid").shape[0], len(valid))
            counts = Counter(validation_ids)
            self.assertEqual(set(counts), {row.case_id for row in development.rows})
            self.assertTrue(all(count == 1 for count in counts.values()))

    def test_twenty_row_recipe_is_infeasible_for_named_policy(self):
        from src.data.adapters.brca.provisional import replay_a_cohort

        cohort = replay_a_cohort()
        self.assertEqual(len(cohort.rows), 20)
        counts = Counter(row.label for row in cohort.rows)
        self.assertEqual(set(counts), set(SPEC["class_labels"]))
        with self.assertRaisesRegex(ValueError, "feasible|candidate"):
            propose_split(SPEC, dict(counts), seed=SEED)


if __name__ == "__main__":
    unittest.main()
