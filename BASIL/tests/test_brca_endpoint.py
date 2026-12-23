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


class EndpointLabelTests(unittest.TestCase):
    def test_hand_checked_labels(self):
        for code in ("N0", "N0 (i+)", "N0 (i-)", "N0 (mol+)"):
            self.assertEqual(nodal_label(code, "7th"), "pN0")
        for code in ("N1mi", "N1a", "N1", "N2a", "N3", "N3c"):
            self.assertEqual(nodal_label(code, "7th"), "pN1-3")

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
