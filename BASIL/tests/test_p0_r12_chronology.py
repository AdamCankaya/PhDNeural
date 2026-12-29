"""Runtime R12 controls using synthetic-only BRCA fixtures."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path
from unittest.mock import patch
from uuid import UUID

BASIL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASIL / "src"))

from data.adapters.brca import assay, retrospective
from data.adapters.brca.b_provenance import evidence_for, fingerprint, shared_digest
from data.adapters.brca.feasibility import flow, select, specimen_order


def uid(number: int) -> str:
    return str(UUID(int=number))


def specimen(case, number, procurement, receipt):
    sample = {
        "sample_id": uid(number), "submitter_id": "TCGA-ZZ-0001-01A",
        "sample_type": "Primary Tumor", "tissue_type": "Tumor",
        "tumor_descriptor": "Primary", "preservation_method": "OCT",
        "days_to_sample_procurement": procurement, "days_to_collection": receipt,
    }
    aliquot = {"aliquot_id": uid(number + 1000)}
    file = {"file_id": uid(number + 2000), "analysis": {"workflow_version": "synthetic"}}
    return case, sample, aliquot, file


def eligible_case():
    diagnosis = {
        "diagnosis_id": uid(10), "diagnosis_is_primary_disease": True,
        "days_to_diagnosis": 0, "classification_of_tumor": "primary",
        "tissue_or_organ_of_origin": "Breast, NOS", "morphology": "8500/3",
        "prior_treatment": "No", "ajcc_staging_system_edition": "7th",
        "ajcc_pathologic_n": "N0", "treatments": [],
    }
    return {
        "case_id": uid(20), "index_date": "Diagnosis", "diagnoses": [diagnosis],
        "tissue_source_site": {"code": "ZZ"},
    }


class R12RuntimeTests(unittest.TestCase):
    def test_uuid_order_wins_over_earliest_specimen_and_input_order(self):
        case = {"case_id": uid(1)}
        earliest = specimen(case, 200, 1, 1)
        uuid_first = specimen(case, 100, 8, 8)
        for rows in ((earliest, uuid_first), (uuid_first, earliest)):
            chosen = select(rows)[case["case_id"]]
            self.assertEqual(
                (chosen[1]["sample_id"], chosen[2]["aliquot_id"], chosen[3]["file_id"]),
                (uuid_first[1]["sample_id"], uuid_first[2]["aliquot_id"], uuid_first[3]["file_id"]),
            )

    def test_timing_exclusion_does_not_substitute_earlier_specimen(self):
        case = eligible_case()
        earliest = specimen(case, 200, 1, 1)
        uuid_first_but_invalid = specimen(case, 100, 8, 7)
        result = flow([case], [earliest, uuid_first_but_invalid])
        decision, = result["decisions"]
        self.assertEqual(decision["decision"], "timing_conflict")
        self.assertEqual(
            (decision["sample_id"], decision["aliquot_id"], decision["file_id"]),
            (uuid_first_but_invalid[1]["sample_id"],
             uuid_first_but_invalid[2]["aliquot_id"],
             uuid_first_but_invalid[3]["file_id"]),
        )

    def test_ambiguous_aliquot_ancestry_is_rejected(self):
        participant = "TCGA-ZZ-0001"
        case_id = uid(30)
        shared_aliquot = {"aliquot_id": uid(31), "submitter_id": participant + "-01A-X"}
        samples = []
        for sample_id in (uid(32), uid(33)):
            samples.append({
                "sample_id": sample_id, "submitter_id": participant + "-01A",
                "portions": [{"analytes": [{"aliquots": [dict(shared_aliquot)]}]}],
            })
        case = {"case_id": case_id, "submitter_id": participant, "samples": samples}
        with self.assertRaisesRegex(ValueError, "Ambiguous aliquot"):
            assay.link([case], [])

    def test_selected_tuple_survives_archived_projection(self):
        candidate = retrospective.synthetic_decision("observed")
        result = retrospective.project_retrospective(
            candidate, assessment=retrospective.ASSESSMENT, synthetic=True,
        )
        decision = candidate["decision"]
        self.assertEqual(
            (decision["sample_id"], decision["aliquot_id"], decision["file_id"]),
            (uid(3), uid(4), uid(5)),
        )
        self.assertEqual(result.lineage.parent_artifact_ids[0], candidate["selection_parent"])
        self.assertEqual(result.label, candidate["label"])
        self.assertEqual(result.feature_names, candidate["features"])

    def test_complete_candidate_and_provenance_are_bound_and_mutations_fail(self):
        candidate = retrospective.synthetic_decision("observed")
        result = retrospective.project_retrospective(
            candidate, assessment=retrospective.ASSESSMENT, synthetic=True,
        )
        evidence = evidence_for(result)
        self.assertEqual(
            evidence.parent_artifact_ids,
            (candidate["selection_parent"], fingerprint(candidate["decision"]),
             shared_digest(candidate)),
        )
        altered = dict(candidate)
        altered["selection_parent"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "altered retrospective evidence"):
            retrospective.project_retrospective(
                altered, assessment=retrospective.ASSESSMENT, synthetic=True,
            )


# The standalone integration branch precedes B. The assembled gate requires
# this named test in JUnit, so a missing scenario cannot silently pass.
if "multiple" in retrospective.SCENARIOS:
    class CombinedChronology(unittest.TestCase):
        def test_r12_complete_upstream_binding(self):
            original = retrospective._fixture_links
            captured = []

            def reversed_links(*args):
                captured[:] = original(*args)
                return list(reversed(captured))

            def changed_alternate(*args):
                rows = original(*args)
                case, sample, aliquot, file = rows[0]
                self.assertEqual(file["file_id"], uid(8))
                rows[0] = case, dict(sample, days_to_sample_procurement=1), aliquot, file
                return rows

            def project(candidate):
                return retrospective.project_retrospective(
                    candidate, assessment=retrospective.ASSESSMENT, synthetic=True,
                )

            for index in (0, 1):
                def replay(scenario, index=index):
                    return retrospective.synthetic_decision(scenario, example_index=index)

                candidate = replay("multiple")
                with patch.object(retrospective, "_fixture_links", reversed_links):
                    self.assertEqual(candidate, replay("multiple"))
                    result = project(candidate)
                    ordered = sorted(captured, key=specimen_order)
                    self.assertEqual([row[1]["days_to_sample_procurement"] for row in ordered], [4, 2])
                    self.assertEqual((result.sample_id, result.aliquot_id, result.file_id),
                                     (uid(3), uid(4), uid(5)))
                    self.assertEqual(result.values, candidate["tpm_unstranded"])
                    self.assertEqual(evidence_for(result).parent_artifact_ids, (
                        shared_digest(ordered), fingerprint(candidate["decision"]), shared_digest(candidate),
                    ))
                    denied = replay("timing_conflict")
                    self.assertEqual(denied["decision"]["decision"], "timing_conflict")
                    with self.assertRaisesRegex(ValueError, "upstream exclusion"):
                        project(denied)
                with patch.object(retrospective, "_fixture_links", changed_alternate):
                    changed = replay("multiple")
                    self.assertEqual(candidate["decision"], changed["decision"])
                    self.assertNotEqual(candidate["selection_parent"], changed["selection_parent"])
                    with self.assertRaisesRegex(ValueError, "altered retrospective"):
                        project(candidate)
