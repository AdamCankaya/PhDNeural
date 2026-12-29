"""Focused malformed-input acceptance checks using the approved synthetic fixture."""
from __future__ import annotations

import sys
import unittest
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data.adapters.brca.research_loader import load_cohort
from tests.fixtures.brca_data.synthetic import synthetic


class LoaderAcceptanceTests(unittest.TestCase):
    def test_feature_map_order_preserves_axis_and_verified_lineage(self):
        data, policy = synthetic(scenario="repeat")
        base = load_cohort(data, policy, synthetic=True)
        for row in data["assays"]:
            row["features"] = dict(reversed(row["features"].items()))
        data["clinical"].reverse()
        data["assays"].reverse()
        replay = load_cohort(data, policy, synthetic=True)
        self.assertEqual(base, replay)
        self.assertIsNotNone(base.schema.origin)
        self.assertEqual(base.schema.origin, replay.schema.origin)
        reordered = replace(policy, features=dict(reversed(policy.features.items())))
        with self.assertRaises(ValueError):
            load_cohort(data, reordered, synthetic=True)

    def test_malformed_tables_and_many_to_many_join(self):
        for table in ("clinical", "assays"):
            for malformed in ([], None, {}, [None], [{}]):
                with self.subTest(table=table, kind=type(malformed)), self.assertRaises(ValueError):
                    data, policy = synthetic()
                    data[table] = malformed
                    load_cohort(data, policy, synthetic=True)
        data, policy = synthetic(scenario="repeat")
        repeated = data["assays"][-1]["case_id"]
        data["clinical"].append(next(row for row in data["clinical"] if row["case_id"] == repeated))
        with self.assertRaises(ValueError):
            load_cohort(data, policy, synthetic=True)

    def test_unserializable_and_nonfinite_measurements(self):
        for value in (b"invalid", {"invalid"}, True, "0", float("inf"), float("-inf"), float("nan")):
            with self.subTest(kind=type(value)), self.assertRaises(ValueError):
                data, policy = synthetic()
                data["assays"][0]["features"]["signal"] = value
                load_cohort(data, policy, synthetic=True)

    def test_malformed_policy_is_rejected_as_input_error(self):
        data, policy = synthetic()
        malformed = replace(policy, label_map={"fixture-a": []})
        with self.assertRaises(ValueError):
            load_cohort(data, malformed, synthetic=True)

    def test_non_policy_object_is_rejected_as_input_error(self):
        data, _ = synthetic()
        with self.assertRaises(ValueError):
            load_cohort(data, None, synthetic=True)
