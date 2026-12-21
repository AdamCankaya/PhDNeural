"""Synthetic subset of the provisional A2 interface. No data access."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path
from uuid import UUID

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data.adapters.brca.provisional import V1_MAPPING, propose_split, select_uuid, synthetic_projection


class ProvisionalTests(unittest.TestCase):
    def setUp(self):
        self.spec = dict(
            version="1.0.0", research_training_allowed=False, edition="7th",
            feature_allowlist=["tpm_unstranded"], class_labels=["pN0", "pN1-3"],
            label_field="diagnoses.ajcc_pathologic_n", label_mapping=V1_MAPPING.copy(),
            split=dict(version="a2-proposed-1", unit="case_id", independent_test_fraction=.2,
                       allocation="ceil per class to sealed test once after freeze",
                       development_folds=[5, 4, 3, 2], min_validation_per_class_per_fold=20,
                       min_development_per_class=93),
        )
        self.example = dict(
            is_synthetic=True, endpoint_version="1.0.0", class_labels=["pN0", "pN1-3"],
            feature_names=["ENSG00000000099.1"], examples=[
                dict(participant="synthetic-a", edition="7th", ajcc_pathologic_n="N0",
                     label="pN0", tpm_unstranded=[0]),
                dict(participant="synthetic-b", edition="7th", ajcc_pathologic_n="N1",
                     label="pN1-3", tpm_unstranded=[1.5]),
            ])

    def test_provisional_synthetic_only(self):
        # Locally asserted labels and example metadata no longer establish eligibility.
        with self.assertRaises(ValueError):
            synthetic_projection(self.spec, self.example)
        with self.assertRaises(ValueError):
            synthetic_projection(self.spec, dict(self.example, is_synthetic=False))
        for change in (dict(edition="6th"), dict(ajcc_pathologic_n="NX"), dict(label="pN1-3"),
                       dict(tpm_unstranded=[-1]), dict(tpm_unstranded=[None]),
                       dict(tpm_unstranded=[1, 2]), dict(participant="synthetic-b"),
                       dict(gene_name="extra")):
            a, b = self.example["examples"]
            with self.assertRaises(ValueError):
                synthetic_projection(self.spec, dict(self.example, examples=[dict(a, **change), b]))

    def test_unversioned_scientific_change_is_rejected(self):
        self.spec["label_mapping"]["NX"] = "pN0"
        self.example["examples"][0]["ajcc_pathologic_n"] = "NX"
        with self.assertRaises(ValueError):
            synthetic_projection(self.spec, self.example)
        self.spec["label_mapping"] = V1_MAPPING.copy()
        self.spec["split"]["min_development_per_class"] = 10
        with self.assertRaises(ValueError):
            propose_split(self.spec, {"pN0": 110, "pN1-3": 130}, seed=5)

    def test_eligible_order_and_ambiguous_link(self):
        a, b, c, d = (str(UUID(int=i)) for i in range(1, 5))
        self.assertEqual(select_uuid([(a, b, d), (a, b, c)]), (a, b, c))
        for rows in ([], [(a, b, c), (d, b, a)], [(a, b, c), (a, d, c)], [("x", b, c)]):
            with self.assertRaises(ValueError):
                select_uuid(rows)

    def test_proposal_never_reserves(self):
        for n, k in ((125, 5), (117, 4)):
            proposal = propose_split(self.spec, {"pN0": n, "pN1-3": 130}, seed=19)
            self.assertEqual(proposal.folds, k)
            self.assertEqual(proposal.allocation, "ceil_per_class")
        with self.assertRaises(ValueError):
            propose_split(self.spec, {"pN0": 116, "pN1-3": 180}, seed=19)
