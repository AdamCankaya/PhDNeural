"""Synthetic B1 contract and leakage regressions."""
from __future__ import annotations

import sys
import unittest
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data.adapters.brca.research_loader import load_cohort
from tests.fixtures.brca_data.synthetic import synthetic

from src.data.adapters.brca.research_loader import read_snapshot
from src.data.brca_dataset import BrcaMultiOmicDataset
from src.data.clinical_time import apply_zscore, clinical_time_vector, fit_zscore_stats


class LoaderTests(unittest.TestCase):
    def test_axis_join_and_missing(self):
        data, policy = synthetic((3, 3, 3))
        cohort = load_cohort(data, policy, synthetic=True)
        self.assertEqual(cohort.schema.class_labels, ("zeta", "alpha", "beta"))
        self.assertEqual(cohort.rows[3].values, (10., None, "art-a", None))
        self.assertEqual(cohort.rows[3].label, "alpha")
        self.assertEqual(cohort.rows[3].specimen_id, "art-spec-3")
        self.assertEqual(cohort.flow.missing_per_feature["noise"], 3)
        data["clinical"].reverse()
        data["assays"].reverse()
        self.assertEqual(load_cohort(data, policy, synthetic=True), cohort)

    def test_identity_cardinality_and_modes(self):
        for table in ("clinical", "assays"):
            for field, value in (("participant_id", ""), ("case_id", None),
                                 ("is_synthetic", False), ("participant_id", "art-person-004")):
                with self.subTest(table=table, field=field), self.assertRaises(ValueError):
                    data, policy = synthetic()
                    data[table][0][field] = value
                    load_cohort(data, policy, synthetic=True)
            for duplicate in (True, False):
                data, policy = synthetic()
                if duplicate:
                    data[table].append(data[table][0])
                else:
                    data[table].pop()
                with self.assertRaises(ValueError):
                    load_cohort(data, policy, synthetic=True)
        for key in ("specimen_id", "aliquot_id"):
            data, policy = synthetic()
            data["assays"][1][key] = data["assays"][0][key]
            with self.assertRaises(ValueError):
                load_cohort(data, policy, synthetic=True)

    def test_no_fallback(self):
        data, policy = synthetic()
        with self.assertRaises(ValueError):
            load_cohort(data, policy, synthetic=False)
        data["schema_version"] = "obsolete"
        with self.assertRaises(ValueError):
            load_cohort(data, policy, synthetic=True)
        with TemporaryDirectory() as directory:
            path = Path(directory) / "synthetic.json"
            with self.assertRaises(ValueError):
                read_snapshot(path)
            path.write_text('{"a": 1, "a": 2}', encoding="utf-8")
            with self.assertRaises(ValueError):
                read_snapshot(path)

    def test_dates_and_time_axis(self):
        for field, value in (("collected", "2020-02-30"), ("available", "2019-01-02"),
                             ("available", 3), ("collected", None)):
            data, policy = synthetic(calendar=True)
            load_cohort(data, policy, synthetic=True)
            data["assays"][0][field] = value
            with self.assertRaises(ValueError):
                load_cohort(data, policy, synthetic=True)
        data, policy = synthetic()
        data["time_unit"] = "months"
        with self.assertRaises(ValueError):
            load_cohort(data, policy, synthetic=True)

    def test_explicit_selection_and_flow(self):
        data, policy = synthetic()
        assays = data["assays"]
        repeat = dict(assays[0], specimen_id="art-extra", aliquot_id="art-repeat")
        assays.append(repeat)
        with self.assertRaises(ValueError):
            load_cohort(data, policy, synthetic=True)
        data, policy = synthetic(scenario="repeat")
        with self.assertRaises(ValueError):
            load_cohort(data, replace(policy, selection="unique"), synthetic=True)
        self.assertEqual(load_cohort(data, policy, synthetic=True).rows[-1].specimen_id, "art-extra")
        data, policy = synthetic(scenario="flow")
        result = load_cohort(data, replace(policy, allow_unmatched=True), synthetic=True)
        self.assertNotIn("art-extra", [row.specimen_id for row in result.rows])
        flow = result.flow
        self.assertEqual(flow.excluded_assays, {"future": 1, "ineligible_specimen": 1, "no_clinical": 1})
        self.assertEqual(flow.excluded_cases, {"no_eligible_assay": 1, "no_assay": 1})
        self.assertEqual(sum(flow.excluded_cases.values()) + flow.included, flow.clinical_cases)
        self.assertEqual(sum(flow.excluded_assays.values()) + flow.included, flow.molecular_records)

    def test_leakage_and_dimensions(self):
        data, policy = synthetic()
        before = load_cohort(data, policy, synthetic=True)
        data["clinical"][0]["labels"].update(follow_up=99, fixture_class="1")
        with self.assertRaises(ValueError):
            load_cohort(data, policy, synthetic=True)
        data, policy = synthetic(scenario="future")
        after = load_cohort(data, policy, synthetic=True)
        self.assertEqual(before.rows[0].values, after.rows[0].values)
        for key in ("fixture_class", "fixture_proxy", "diagnoses.ajcc_pathologic_stage",
                    "days_to_death", "Follow-Up", "sample_type", "treatment", "vital_status",
                    "file_id", "sample_id", "patient_id", "tissue_source_site"):
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, "unsafe"):
                load_cohort(data, replace(policy, features={key: "numeric"}), synthetic=True)
        for value in (np.inf, np.nan, True, [], "3"):
            data["assays"][0]["features"]["signal"] = value
            with self.assertRaises(ValueError):
                load_cohort(data, policy, synthetic=True)
        del data["assays"][0]["features"]["signal"]
        with self.assertRaises(ValueError):
            load_cohort(data, policy, synthetic=True)
        data["assays"][0]["features"].update(signal=1, extra=1)
        with self.assertRaises(ValueError):
            load_cohort(data, policy, synthetic=True)

    def test_unknown_and_missing_endpoint(self):
        data, policy = synthetic()
        for i, label in enumerate(("unknown", None)):
            data["clinical"][i]["labels"]["fixture_class"] = label
            with self.assertRaises(ValueError):
                load_cohort(data, policy, synthetic=True)
        data, policy = synthetic(scenario="labels")
        result = load_cohort(data, replace(policy, exclude_invalid_labels=True), synthetic=True)
        self.assertEqual(result.flow.excluded_cases, {"missing_label": 1, "unsupported_label": 1})

    def test_legacy_clinical_safeguards(self):
        dataset = BrcaMultiOmicDataset("unused")
        raw = {"age_at_sample": 44}
        expected = dataset._build_clinical_tensor(raw)
        raw.update(days_to_death=50, days_to_last_follow_up=301, ajcc_pathologic_stage="X",
                   event_observed=1, survival_days=302, days_to_collection=40)
        np.testing.assert_array_equal(expected, dataset._build_clinical_tensor(raw))
        with self.assertRaises(ValueError):
            clinical_time_vector(raw, {"days_to_death": "age_at_sample"})
        for key in ("days_to_treatment_start", "clinical.days_to_death", "ajcc_pathologic_n",
                    "follow_up", "age_at_index", "years_since_diagnosis"):
            with self.assertRaises(ValueError):
                clinical_time_vector({key: 10}, {key: "age_at_sample"})
        np.testing.assert_array_equal(clinical_time_vector(raw, {}), 0)
        self.assertEqual(clinical_time_vector(raw, {"age_at_sample": "age_at_sample"})[0], 44)
        with self.assertRaises(ValueError):
            fit_zscore_stats(np.array([[1., np.nan]]))
        with self.assertRaises(ValueError):
            apply_zscore(np.ones((2, 2)), [1], [1])
        mean, std = fit_zscore_stats(np.array([[1., 5.], [3., 5.]]))
        np.testing.assert_array_equal(apply_zscore(np.array([1., 5.]), mean, std), [-1, 0])
