"""Synthetic A2 boundaries for labels, patient identity and clinical timing."""
import copy
import json
import sys
import unittest
from pathlib import Path

BASIL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASIL / "src"))
from data.adapters.brca import assay  # noqa: E402
from data.adapters.brca.endpoint import (  # noqa: E402
    EXPERIMENT, SPEC, feature_fields, nodal_label, validate_example,
)
from data.adapters.brca.feasibility import candidates, index_diagnosis, valid_time  # noqa: E402


def uid(number):
    return f"00000000-0000-4000-8000-{number:012d}"


def case(participant, case_number, sample_number, aliquot_number):
    sample_name = participant + "-01A"
    aliquot = {"aliquot_id": uid(aliquot_number), "submitter_id": sample_name + "-fixture"}
    sample = {
        "sample_id": uid(sample_number), "submitter_id": sample_name,
        "sample_type": "Primary Tumor", "tissue_type": "Tumor",
        "tumor_descriptor": "Primary", "preservation_method": "OCT",
        "portions": [{"analytes": [{"aliquots": [aliquot]}]}],
    }
    return {
        "case_id": uid(case_number), "submitter_id": participant, "samples": [sample],
    }


class A2BoundaryTests(unittest.TestCase):
    def test_synthetic_participant_identity_is_present_unique_and_exact(self):
        example = json.loads((EXPERIMENT / "synthetic.json").read_bytes())
        validate_example(example)
        first = example["examples"][0]["participant"]
        for participant in ("", " ", " fixture-b", "fixture-b ", None, first, first.upper()):
            with self.subTest(participant=participant):
                broken = copy.deepcopy(example)
                broken["examples"][1]["participant"] = participant
                with self.assertRaisesRegex(ValueError, "synthetic participant"):
                    validate_example(broken)

        missing = copy.deepcopy(example)
        del missing["examples"][0]["participant"]
        with self.assertRaisesRegex(ValueError, "synthetic participant"):
            validate_example(missing)

    def test_bad_fixture_shapes_raise_validation_errors(self):
        example = json.loads((EXPERIMENT / "synthetic.json").read_bytes())
        for field, value in (("feature_names", "ab"), ("feature_names", [[]]),
                             ("examples", None), ("examples", [None])):
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                validate_example(dict(example, **{field: value}))
        for values in (None, 1, [True, 1], [float("nan"), 1], [float("inf"), 0]):
            broken = copy.deepcopy(example)
            broken["examples"][0]["tpm_unstranded"] = values
            with self.subTest(values=values), self.assertRaises(ValueError):
                validate_example(broken)

    def test_loader_rejects_duplicate_participant_or_case_identity(self):
        a = case("TCGA-ZZ-0001", 1, 11, 21)
        duplicate_person = case("TCGA-ZZ-0001", 2, 12, 22)
        with self.assertRaises(ValueError):
            assay.link([a, duplicate_person], [])

        b = case("TCGA-ZZ-0002", 3, 13, 23)
        duplicate_case = case("TCGA-ZZ-0003", 3, 14, 24)
        with self.assertRaises(ValueError):
            assay.link([b, duplicate_case], [])

    def test_nodal_candidates_preserve_edition_and_unknown_boundaries(self):
        self.assertEqual(nodal_label("N0 (i+)", "7th"), "pN0")
        self.assertEqual(nodal_label("N1mi", "7th"), "pN1-3")
        for value in (None, "", "Unknown", "NX", "N0/N1", "N4"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                nodal_label(value, "7th")
        for edition in ("6th", "8th", None):
            with self.subTest(edition=edition), self.assertRaises(ValueError):
                nodal_label("N0", edition)

        dx = {
            "ajcc_staging_system_edition": "6th", "ajcc_pathologic_n": "N0",
            "ajcc_pathologic_stage": "Stage II",
        }
        observed = dict(candidates(dx))
        self.assertNotIn("nodal7", observed)
        self.assertEqual(observed["nodal67"], "pN0")

    def test_missing_timing_is_retrospective_unknown_not_inferred(self):
        diagnosis = {"treatments": []}
        self.assertTrue(valid_time({}, diagnosis))
        self.assertTrue(valid_time({"days_to_collection": 148}, diagnosis))
        self.assertFalse(valid_time(
            {"days_to_collection": 3, "days_to_sample_procurement": 4}, diagnosis
        ))
        self.assertFalse(valid_time({}, {"treatments": [{"days_to_treatment_start": -1}]}))
        self.assertFalse(valid_time(
            {"days_to_sample_procurement": 2},
            {"treatments": [{"days_to_treatment_start": 1}]},
        ))
        self.assertFalse(valid_time(
            {"days_to_sample_procurement": True}, diagnosis
        ))

    def test_index_and_allowlist_boundaries(self):
        primary = {
            "diagnosis_id": uid(31), "diagnosis_is_primary_disease": True,
            "days_to_diagnosis": 0, "classification_of_tumor": "primary",
            "tissue_or_organ_of_origin": "Breast, NOS", "morphology": "8500/3",
            "treatments": [],
        }
        case_record = {"index_date": "Diagnosis", "diagnoses": [primary]}
        self.assertIs(index_diagnosis(case_record), primary)
        for altered in (
            dict(days_to_diagnosis=None), dict(days_to_diagnosis=1),
            dict(classification_of_tumor="recurrence"), dict(morphology="8500/2"),
        ):
            invalid = copy.deepcopy(primary)
            invalid.update(altered)
            self.assertIsNone(index_diagnosis({"index_date": "Diagnosis", "diagnoses": [invalid]}))
        self.assertIsNone(index_diagnosis({
            "index_date": "Diagnosis", "diagnoses": [primary, copy.deepcopy(primary)]
        }))
        feature_fields(["tpm_unstranded"])
        for fields in (["tpm_unstranded", "ajcc_pathologic_n"], ["tpm_unstranded", "days_to_death"]):
            with self.assertRaises(ValueError):
                feature_fields(fields)


if __name__ == "__main__":
    unittest.main()
