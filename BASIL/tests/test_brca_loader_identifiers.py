"""Synthetic dated cohort identity and archive separation boundaries."""
from __future__ import annotations

import sys
import unittest
from dataclasses import asdict
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data.adapters.brca import research_loader
from src.data.adapters.brca.research_loader import load_cohort
from src.data.adapters.brca.retrospective import ASSESSMENT, ArchivedProjection, project_retrospective, synthetic_decision
from tests.fixtures.brca_data.synthetic import synthetic


class DatedIdentifierBoundaryTests(unittest.TestCase):
    def test_selected_dated_observation_keeps_case_participant_specimen_and_aliquot(self):
        data, policy = synthetic(calendar=True)
        cohort = load_cohort(data, policy, synthetic=True)

        self.assertEqual(len(cohort.rows), len(data["clinical"]))
        for observation in cohort.rows:
            clinical = next(row for row in data["clinical"] if row["case_id"] == observation.case_id)
            assay = next(row for row in data["assays"] if row["specimen_id"] == observation.specimen_id)
            self.assertEqual(observation.participant_id, clinical["participant_id"])
            self.assertEqual(assay["case_id"], observation.case_id)
            self.assertEqual(assay["participant_id"], observation.participant_id)
            self.assertEqual(assay["aliquot_id"], observation.aliquot_id)
            self.assertLessEqual(assay["available"], clinical["index_time"])

    def test_dated_rows_reject_archival_identifiers_after_synthetic_verification(self):
        for table, field in (("clinical", "diagnosis_id"), ("assays", "file_id")):
            with self.subTest(table=table, field=field):
                data, policy = synthetic(calendar=True)
                # Isolate the strict dated-row field contract after generating valid fixture rows.
                data[table][0][field] = "art-plausible-archive-id"
                with self.assertRaisesRegex(ValueError, "unverified"):
                    load_cohort(data, policy, synthetic=True)
                with patch.object(research_loader, "verify_normalized", return_value=data):
                    with self.assertRaisesRegex(ValueError, "unexpected fields"):
                        load_cohort(data, policy, synthetic=True)

    def test_archived_five_identifier_projection_is_not_a_dated_cohort(self):
        candidate = synthetic_decision("multiple")
        projection = project_retrospective(candidate, assessment=ASSESSMENT, synthetic=True)
        self.assertIsInstance(projection, ArchivedProjection)
        for field in ("case_id", "diagnosis_id", "sample_id", "aliquot_id", "file_id"):
            self.assertEqual(getattr(projection, field), candidate["decision"][field])

        data, policy = synthetic(calendar=True)
        with self.assertRaises(ValueError):
            load_cohort(asdict(projection), policy, synthetic=True)
        with self.assertRaises(ValueError):
            load_cohort({**data, **asdict(projection)}, policy, synthetic=True)


if __name__ == "__main__":
    unittest.main()
