"""Independent synthetic A-to-B boundary probes using fabricated records only."""
from __future__ import annotations

import sys
import unittest
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data.adapters.brca.research_loader import load_cohort
from src.data.preprocessing.brca import Options, fit
from src.data.splitting.brca import reserve_once
from src.data.splitting.private_archive import SyntheticArchive
from tests.fixtures.brca_data.synthetic import synthetic


def policy():
    from tests.test_brca_splitting import example_policy
    return example_policy()


class ABBoundaryProbes(unittest.TestCase):
    def test_loader_eligibility_and_selection_are_input_order_independent(self):
        data, endpoint = synthetic(scenario="flow")
        endpoint = replace(endpoint, allow_unmatched=True)
        original = load_cohort(data, endpoint, synthetic=True)
        self.assertEqual(original.flow.excluded_assays.get("future"), 1)
        self.assertEqual(original.flow.excluded_assays.get("ineligible_specimen"), 1)
        self.assertEqual(original.flow.excluded_cases.get("no_eligible_assay"), 1)

        # Reverse both fabricated source tables independently. The selected eligible
        # specimen and its participant order must be identical after reconciliation.
        data["clinical"].reverse()
        data["assays"].reverse()
        replay = load_cohort(data, endpoint, synthetic=True)
        self.assertEqual(replay, original)
        self.assertEqual(tuple(row.case_id for row in replay.rows),
                         tuple(sorted(row.case_id for row in replay.rows)))

    def test_grouped_fold_assignments_are_deterministic_and_disjoint(self):
        data, endpoint = synthetic((11, 12, 7))
        cohort = load_cohort(data, endpoint, synthetic=True)
        split_policy = policy()
        first = reserve_once(cohort, split_policy, SyntheticArchive())
        data["clinical"].reverse()
        data["assays"].reverse()
        second = reserve_once(load_cohort(data, endpoint, synthetic=True), split_policy,
                              SyntheticArchive())
        self.assertEqual(first, second)

        all_ids = {row.case_id for row in cohort.rows}
        validation_seen = set()
        sealed = all_ids - {row.case_id for row in first.rows}
        for fold in range(split_policy.folds):
            train, valid = first.partition(fold)
            train_ids = {row.participant_id for row in train}
            valid_ids = {row.participant_id for row in valid}
            valid_cases = {row.case_id for row in valid}
            self.assertFalse(train_ids & valid_ids)
            self.assertFalse(sealed & valid_cases)
            self.assertFalse(validation_seen & valid_cases)
            validation_seen |= valid_cases
        self.assertEqual(validation_seen, all_ids - sealed)

    def test_preprocessing_rejects_holdout_and_incompatible_versions(self):
        data, endpoint = synthetic((12, 12, 12))
        cohort = load_cohort(data, endpoint, synthetic=True)
        dev = reserve_once(cohort, policy(), SyntheticArchive())
        train, _ = dev.partition(0)
        ids = tuple(row.case_id for row in train)
        state = fit(dev, 0, Options(impute="median", all_missing="drop", standardize=True),
                    train_participant_ids=ids)

        # The public transformation API has development fold names only; callers
        # cannot request the sealed holdout as a convenient third partition.
        for name in ("test", "holdout", "independent_test"):
            with self.subTest(partition=name), self.assertRaises(ValueError):
                state.transform(dev, name)

        for changed in (
            replace(dev.schema, endpoint_version="fabricated-next-endpoint"),
            replace(dev.schema, snapshot_id="fabricated-other-snapshot"),
            replace(dev.policy, split_version="fabricated-next-split"),
        ):
            with self.subTest(changed=changed), self.assertRaises(ValueError):
                state.transform(replace(dev, schema=changed) if hasattr(changed, "class_labels")
                                else replace(dev, policy=changed), "valid")

    def test_fit_requires_exact_ordered_training_membership(self):
        data, endpoint = synthetic((12, 12, 12))
        dev = reserve_once(load_cohort(data, endpoint, synthetic=True), policy(), SyntheticArchive())
        train, valid = dev.partition(0)
        expected = tuple(row.case_id for row in train)
        options = Options(impute="median", all_missing="drop", standardize=True)
        with self.assertRaises(ValueError):
            fit(dev, 0, options, train_participant_ids=expected[::-1])
        with self.assertRaises(ValueError):
            fit(dev, 0, options, train_participant_ids=(*expected, valid[0].case_id))


if __name__ == "__main__":
    unittest.main()
