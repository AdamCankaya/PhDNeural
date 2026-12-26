"""Focused synthetic denial checks for the provisional BRCA loader boundary."""
from __future__ import annotations

import json
import sys
import unittest
from dataclasses import replace
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data.adapters.brca.endpoint import EXPERIMENT, SPEC
from src.data.adapters.brca.provisional import synthetic_projection
from src.data.adapters.brca.research_loader import load_cohort, read_snapshot
from src.data.clinical_time import clinical_time_vector
from tests.fixtures.brca_data.synthetic import synthetic


class LoaderReadinessTests(unittest.TestCase):
    def test_rejects_non_boolean_execution_mode_and_schema_mode(self):
        data, policy = synthetic()
        for mode in (1, "true", None, False):
            with self.subTest(mode=mode), self.assertRaises(ValueError):
                load_cohort(data, policy, synthetic=mode)
        data["is_synthetic"] = 1
        with self.assertRaises(ValueError):
            load_cohort(data, policy, synthetic=True)

    def test_rejects_identity_time_and_descriptor_mutations(self):
        for table, field, value in (
            ("clinical", "participant_id", "art-person-other"),
            ("assays", "participant_id", "art-person-other"),
            ("assays", "available", 1),
            ("assays", "descriptors", {"kind": "other"}),
        ):
            data, policy = synthetic()
            data[table][0][field] = value
            with self.subTest(table=table, field=field), self.assertRaises(ValueError):
                load_cohort(data, policy, synthetic=True)

    def test_feature_aliases_and_policy_weakening_do_not_pass_source_check(self):
        data, policy = synthetic()
        with self.assertRaisesRegex(ValueError, "unsafe"):
            load_cohort(data, replace(policy, features={"Signal": "numeric", "signal": "numeric"}),
                        synthetic=True)
        with self.assertRaises(ValueError):
            load_cohort(data, replace(policy, features={"signal": "numeric"}), synthetic=True)

    def test_hidden_target_in_an_allowed_feature_fails_source_replay(self):
        data, policy = synthetic()
        labels = {r["case_id"]: r["labels"]["fixture_class"] for r in data["clinical"]}
        for row in data["assays"]:
            row["features"]["noise"] = float(labels[row["case_id"]])
        with self.assertRaisesRegex(ValueError, "unverified"):
            load_cohort(data, policy, synthetic=True)

    def test_legacy_time_path_rejects_boolean_and_prohibited_columns(self):
        for value in (True, False, np.bool_(True), np.inf):
            with self.subTest(value=value), self.assertRaises(ValueError):
                clinical_time_vector({"age_at_sample": value})
        with self.assertRaises(ValueError):
            clinical_time_vector({"age_at_index": 42}, {"age_at_index": "age_at_sample"})
        np.testing.assert_array_equal(clinical_time_vector({"days_to_death": 90}), np.zeros(4))

    def test_pinned_a2_contract_requires_review_on_change(self):
        example = json.loads((EXPERIMENT / "synthetic.json").read_bytes())
        schema, rows = synthetic_projection(SPEC, example)
        self.assertTrue(rows)
        self.assertEqual(tuple(name for name, _ in schema.columns), tuple(example["feature_names"]))
        self.assertEqual(schema.class_labels, tuple(SPEC["class_labels"]))
        self.assertFalse(schema.origin.research_eligible)
        for change in ({"version": "2.0.0"}, {"class_labels": SPEC["class_labels"][::-1]},
                       {"feature_allowlist": ["tpm_unstranded", SPEC["label_field"]]},
                       {"label_field": "future_follow_up"}, {"research_training_allowed": True}):
            with self.subTest(fields=tuple(change)), self.assertRaises(ValueError):
                synthetic_projection({**SPEC, **change}, example)

    def test_snapshot_io_stays_disabled(self):
        with self.assertRaisesRegex(ValueError, "disabled"):
            read_snapshot(Path("synthetic.json"))


if __name__ == "__main__":
    unittest.main()
