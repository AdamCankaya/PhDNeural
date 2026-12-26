"""Offline, hand-checked A2 examples against the actual decision rules."""
import copy
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from data.adapters.brca.endpoint import (  # noqa: E402
    EXPERIMENT, SPEC, feature_fields, nodal_label, validate_contract, validate_example,
)
from data.adapters.brca.feasibility import index_diagnosis, precision, select, valid_time  # noqa: E402


class EndpointLabelTests(unittest.TestCase):
    def test_hand_checked_labels(self):
        for code in ("N0", "N0 (i+)", "N0 (i-)", "N0 (mol+)"):
            self.assertEqual(nodal_label(code, "7th"), "pN0")
        for code in ("N1mi", "N1a", "N1", "N2a", "N3", "N3c"):
            self.assertEqual(nodal_label(code, "7th"), "pN1-3")

    def test_every_curated_label_mapping(self):
        for raw, expected in SPEC["label_mapping"].items():
            with self.subTest(raw=raw):
                self.assertEqual(nodal_label(raw, "7th"), expected)
        for raw in ("ypN0", "ypN1mi", "N0 (mol-)", "N0 (mol- )", "N0 (mol)"):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                nodal_label(raw, "7th")

    def test_reject_ambiguous_labels(self):
        for raw in [None, "", "Unknown", "NX", "Stage I", "N4", "N0/N1", "T2", ["N0"]]:
            with self.assertRaises(ValueError):
                nodal_label(raw, "7th")

    def test_reject_unsupported_edition(self):
        for edition in [None, "", "6th", "8th", "unknown"]:
            with self.assertRaises(ValueError):
                nodal_label("N0", edition)

    def test_contract_changes(self):
        validate_contract(SPEC)
        for change in [{"research_training_allowed": 0}, {"class_labels": ["pN1-3", "pN0"]},
                       {"decision_rule": {}}, {"extra": "unknown"}, {"feature_allowlist": []}]:
            with self.assertRaises(ValueError):
                validate_contract({**SPEC, **change})
        with self.assertRaises(ValueError):
            validate_contract({})

    def test_allowlist(self):
        feature_fields(["tpm_unstranded"])
        for field in SPEC["prohibited_fields"] + ["arbitrary", "diagnoses.ajcc_pathologic_n"]:
            with self.assertRaises(ValueError):
                feature_fields(["tpm_unstranded", field])

    def test_synthetic_compatibility(self):
        example = json.loads((EXPERIMENT / "synthetic.json").read_bytes())
        validate_example(example)
        for change in [{"label": "pN1-3"}, {"vital_status": "Alive"},
                       {"tpm_unstranded": [float("nan"), 1]}, {"tpm_unstranded": [1]}]:
            broken = copy.deepcopy(example)
            broken["examples"][0].update(change)
            with self.assertRaises(ValueError):
                validate_example(broken)

    def test_contract_card_and_precision_alignment(self):
        card = (EXPERIMENT / "endpoint.md").read_text(encoding="utf-8")
        worksheet = json.loads((EXPERIMENT / "precision_worksheet.json").read_bytes())
        self.assertIn(f"v{SPEC['version']}", card)
        self.assertIn("pN0", card)
        self.assertIn("pN1-3", card)
        self.assertEqual(worksheet["class_order"], SPEC["class_labels"])
        self.assertEqual(worksheet["baseline"], precision([192, 209]))
        self.assertEqual(SPEC["split"]["independent_test_fraction"], 0.2)
        self.assertEqual(SPEC["split"]["development_folds"][0], worksheet["baseline"]["largest_k"])

    def test_missing_and_same_day_temporal_values(self):
        diagnosis = {"treatments": []}
        self.assertTrue(valid_time({}, diagnosis))
        self.assertTrue(valid_time({"days_to_sample_procurement": 0, "days_to_collection": 0}, diagnosis))
        self.assertTrue(valid_time({"days_to_sample_procurement": 4, "days_to_collection": 4}, diagnosis))
        self.assertFalse(valid_time({"days_to_sample_procurement": 4, "days_to_collection": 3}, diagnosis))
        self.assertFalse(valid_time({}, {"treatments": [{"days_to_treatment_start": -1}]}))
        self.assertFalse(valid_time({"days_to_sample_procurement": 0},
                                    {"treatments": [{"days_to_treatment_start": -1}]}))
        for invalid in (True, 1.0, "0"):
            with self.subTest(invalid=invalid):
                self.assertFalse(valid_time({"days_to_collection": invalid}, diagnosis))

    def test_multiple_primary_diagnoses_are_ambiguous(self):
        diagnosis = {"diagnosis_id": "00000000-0000-4000-8000-000000000001",
                     "diagnosis_is_primary_disease": True, "days_to_diagnosis": 0,
                     "classification_of_tumor": "primary", "tissue_or_organ_of_origin": "Breast, NOS",
                     "morphology": "8500/3", "treatments": []}
        case = {"index_date": "Diagnosis", "diagnoses": [diagnosis]}
        self.assertIs(index_diagnosis(case), diagnosis)
        for other in (copy.deepcopy(diagnosis), {**diagnosis, "days_to_diagnosis": 1}):
            with self.subTest(other_day=other["days_to_diagnosis"]):
                self.assertIsNone(index_diagnosis({"index_date": "Diagnosis", "diagnoses": [diagnosis, other]}))

    def test_specimen_selection_is_deterministic_and_outcome_blind(self):
        case = {"case_id": "case"}

        def linked(sample_id, aliquot_id, file_id, label):
            sample = {"sample_id": sample_id, "submitter_id": "TCGA-AB-1234-01A",
                      "sample_type": "Primary Tumor", "tissue_type": "Tumor",
                      "tumor_descriptor": "Primary", "preservation_method": "OCT"}
            return (case, sample, {"aliquot_id": aliquot_id}, {"file_id": file_id, "label": label})

        a = linked("00000000-0000-4000-8000-000000000002",
                   "00000000-0000-4000-8000-000000000003",
                   "00000000-0000-4000-8000-000000000004", "pN0")
        b = linked("00000000-0000-4000-8000-000000000001",
                   "00000000-0000-4000-8000-000000000003",
                   "00000000-0000-4000-8000-000000000004", "pN1-3")
        first = select([a, b])["case"]
        a_changed = (a[0], a[1], a[2], {**a[3], "label": "pN1-3"})
        b_changed = (b[0], b[1], b[2], {**b[3], "label": "pN0"})
        second = select([a_changed, b_changed])["case"]
        self.assertEqual(first[1]["sample_id"], b[1]["sample_id"])
        self.assertEqual(second[1]["sample_id"], first[1]["sample_id"])
