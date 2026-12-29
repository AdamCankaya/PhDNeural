"""Synthetic archived specimen selection and reservation boundaries."""
from __future__ import annotations

import sys
import unittest
from copy import deepcopy
from dataclasses import replace
from pathlib import Path
from uuid import UUID

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data.adapters.brca.b_provenance import evidence_for
from src.data.adapters.brca.retrospective import (
    ASSESSMENT,
    ArchivedProjection,
    project_retrospective,
    synthetic_decision,
)
from src.data.splitting.brca import reserve_once
from src.data.splitting.private_archive import SyntheticArchive
from tests.test_brca_splitting import example_policy


class SpecimenSelectionTests(unittest.TestCase):
    def test_multiple_specimens_select_uuid_first_and_keep_ids(self):
        candidate = synthetic_decision("multiple")
        decision = candidate["decision"]
        self.assertEqual(decision["decision"], "eligible")
        self.assertEqual(decision["sample_id"], str(UUID(int=3)))
        self.assertEqual(candidate["timing"]["procurement_days"], 4)
        self.assertEqual(candidate["timing"]["receipt_days"], 6)
        self.assertEqual(candidate["timing"]["treatment_start_days"], (9,))
        projection = project_retrospective(candidate, assessment=ASSESSMENT, synthetic=True)
        self.assertIsInstance(projection, ArchivedProjection)
        for field in ("case_id", "diagnosis_id", "sample_id", "aliquot_id", "file_id"):
            self.assertEqual(getattr(projection, field), decision[field])
        proof = evidence_for(projection)
        for field in ("case_id", "diagnosis_id", "sample_id", "aliquot_id", "file_id"):
            with self.subTest(field=field), self.assertRaises(ValueError):
                evidence_for(replace(projection, **{field: "substituted"}))

    def test_timing_conflict_and_tampered_exclusion_are_rejected(self):
        excluded = synthetic_decision("timing_conflict")
        decision = excluded["decision"]
        self.assertEqual(decision["decision"], "timing_conflict")
        self.assertEqual(decision["sample_id"], str(UUID(int=3)))
        self.assertEqual(decision["aliquot_id"], str(UUID(int=4)))
        self.assertEqual(decision["file_id"], str(UUID(int=5)))
        self.assertNotIn("tpm_unstranded", excluded)
        self.assertNotIn("label", excluded)
        with self.assertRaises(ValueError):
            project_retrospective(excluded, assessment=ASSESSMENT, synthetic=True)
        tampered = deepcopy(excluded)
        tampered["decision"]["decision"] = "eligible"
        with self.assertRaises(ValueError):
            project_retrospective(tampered, assessment=ASSESSMENT, synthetic=True)

    def test_specimen_substitution_parent_mutation_and_reservation_fail(self):
        candidate = synthetic_decision("multiple")
        for change in (
            {"decision": {**candidate["decision"], "sample_id": str(UUID(int=6)),
                         "aliquot_id": str(UUID(int=7)), "file_id": str(UUID(int=8))}},
            {"label": "pN1-3"},
            {"timing": {**candidate["timing"], "treatment_start_days": (3,)}},
            {"timing": {**candidate["timing"], "receipt_days": 4}},
            {"timing": {k: v for k, v in candidate["timing"].items() if k != "receipt_days"}},
            {"selection_parent": "f" * 64},
        ):
            with self.subTest(change=change), self.assertRaises(ValueError):
                project_retrospective({**candidate, **change}, assessment=ASSESSMENT, synthetic=True)
        projection = project_retrospective(candidate, assessment=ASSESSMENT, synthetic=True)
        with self.assertRaises(ValueError):
            reserve_once(projection, example_policy(), SyntheticArchive())

    def test_archived_singleton_keeps_selected_ids(self):
        candidate = synthetic_decision("missing")
        projection = project_retrospective(candidate, assessment=ASSESSMENT, synthetic=True)
        for field in ("case_id", "diagnosis_id", "sample_id", "aliquot_id", "file_id"):
            self.assertEqual(getattr(projection, field), candidate["decision"][field])
