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

    def test_raw_ancestry_rejected_in_either_order(self):
        from src.data.adapters.brca.assay import link
        from tests.test_brca_research_audit import pair

        case, file = pair(1)
        sample, = case["samples"]
        other = dict(sample, sample_id=str(UUID(int=6)), submitter_id=sample["submitter_id"][:-1] + "B")
        # Both samples claim the same aliquot. A should never emit either link.
        for samples in ([sample, other], [other, sample]):
            with self.assertRaisesRegex(ValueError, "Ambiguous aliquot"):
                link([dict(case, samples=samples)], [file])
        parent, = file["cases"]
        with self.assertRaises(ValueError):
            link([case], [dict(file, cases=[dict(parent, case_id=str(UUID(int=9)))])])

    def test_reject_broken_ancestry_even_when_selected_tuple_still_matches(self):
        from unittest.mock import patch

        from src.data.adapters.brca import retrospective

        links = retrospective._fixture_links

        def damaged(*args):
            alternate, chosen = links(*args)
            case, sample, aliquot, file = alternate
            if defect == "missing":
                return [chosen]
            if defect == "duplicate":
                return [chosen, alternate, alternate]
            if defect == "case":
                case = dict(case, case_id=str(UUID(int=9)))
            if defect == "aliquot":
                aliquot = chosen[2]
            if defect == "file":
                file = chosen[3]
            pair = [(case, sample, aliquot, file), chosen]
            return pair[::-1] if reverse else pair

        for defect in ("missing", "case", "aliquot", "file", "duplicate"):
            for reverse in (False, True):
                with self.subTest(defect=defect, reverse=reverse), patch.object(
                    retrospective, "_fixture_links", side_effect=damaged,
                ), self.assertRaises(ValueError):
                    synthetic_decision("multiple")

    def test_parent_cannot_change_during_eligibility(self):
        from unittest.mock import patch

        from src.data.adapters.brca import feasibility

        flow = feasibility.flow

        def mutate(cases, links):
            result = flow(cases, links)
            links[0][1]["days_to_sample_procurement"] = 1
            return result

        with patch.object(feasibility, "flow", side_effect=mutate):
            with self.assertRaisesRegex(ValueError, "changed during selection"):
                synthetic_decision("multiple")

    def test_full_parent_differs_from_singleton_and_binds_even_the_unused_sample(self):
        from unittest.mock import patch

        from src.data.adapters.brca.b_provenance import fingerprint, shared_digest
        from src.data.adapters.brca.feasibility import flow, specimen_order

        with patch("src.data.adapters.brca.feasibility.flow", wraps=flow) as checked:
            candidate = synthetic_decision("multiple")
            _, links = checked.call_args.args
        selected, alternate = sorted(links, key=specimen_order)
        issued = project_retrospective(candidate, assessment=ASSESSMENT, synthetic=True)
        lineage = evidence_for(issued)
        self.assertEqual(lineage.operation, "archived-characterization/2")
        self.assertEqual(lineage.parent_artifact_ids, (
            shared_digest([selected, alternate]), fingerprint(candidate["decision"]),
            shared_digest(candidate),
        ))
        changed = deepcopy(alternate)
        changed[1]["days_to_sample_procurement"] = 1
        for replacement in ([selected], [selected, changed]):
            with self.assertRaises(ValueError):
                project_retrospective(dict(candidate, selection_parent=shared_digest(replacement)),
                                      assessment=ASSESSMENT, synthetic=True)
        # Keep the same issued object so the fingerprint check must detect the edit.
        object.__setattr__(issued, "sample_id", alternate[1]["sample_id"])
        with self.assertRaises(ValueError):
            evidence_for(issued)

    def test_archived_singleton_keeps_selected_ids(self):
        candidate = synthetic_decision("missing")
        projection = project_retrospective(candidate, assessment=ASSESSMENT, synthetic=True)
        for field in ("case_id", "diagnosis_id", "sample_id", "aliquot_id", "file_id"):
            self.assertEqual(getattr(projection, field), candidate["decision"][field])
