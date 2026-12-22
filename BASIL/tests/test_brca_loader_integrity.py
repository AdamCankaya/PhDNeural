"""P0 hostile checks. All observations are generated independently in memory."""
from __future__ import annotations

import pickle
import sys
import unittest
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data.adapters.brca.b_provenance import WARNING, evidence_for, shared_digest
from src.data.adapters.brca.research_loader import load_cohort, read_snapshot
from src.data.adapters.brca.validation import instant
from src.data.adapters.brca.retrospective import ASSESSMENT, project_retrospective, timing
from src.data.preprocessing.brca import Options, fit, restore, verify_payload
from src.data.splitting import private_archive
from src.data.splitting.brca import open_development, reserve_once
from src.data.splitting.private_archive import SyntheticArchive
from tests.fixtures.brca_data.synthetic import synthetic
from tests.test_brca_splitting import example_cohort, example_policy


class IntegrityTests(unittest.TestCase):
    def test_h1_relabelled_fixtures_are_never_research(self):
        data, policy = synthetic()
        data["is_synthetic"] = False
        for record in data["clinical"] + data["assays"]:
            record["is_synthetic"] = False
            record["origin"].update(data_origin="real_patient", label_origin="clinical",
                                    measurement_origin="real_patient")
        data["snapshot_id"] = shared_digest(data)
        for mode in (True, False):
            with self.assertRaises(ValueError):
                load_cohort(data, policy, synthetic=mode)
        source = example_cohort()
        mock = replace(source, schema=replace(source.schema, is_synthetic=False))
        for candidate in (mock, source):
            with self.assertRaises(ValueError):
                reserve_once(candidate, example_policy(), SyntheticArchive(), approval_id="asserted")

    def test_h1_record_measurement_and_label_substitutions(self):
        for table in ("clinical", "assays"):
            for field in ("data_origin", "label_origin", "measurement_origin", "sha256", "snapshot_id"):
                data, definition = synthetic()
                data[table][0]["origin"][field] = "foreign"
                with self.subTest(table=table, field=field), self.assertRaises(ValueError):
                    load_cohort(data, definition, synthetic=True)
            data, definition = synthetic()
            del data[table][0]["origin"]
            with self.assertRaises(ValueError):
                load_cohort(data, definition, synthetic=True)
        for table in ("clinical", "assays"):
            data, definition = synthetic()
            row = data[table][0]
            if table == "clinical":
                row["labels"]["fixture_class"] = "1"
            else:
                row["features"]["signal"] = 9000
            # An attacker can recalculate a checksum but cannot change the generator.
            origin = row.pop("origin")
            origin["sha256"] = shared_digest(["clinical" if table == "clinical" else "assay", row])
            row["origin"] = origin
            with self.assertRaises(ValueError):
                load_cohort(data, definition, synthetic=True)

    def setUp(self):
        self.cohort = example_cohort()
        self.policy = example_policy()
        self.memory = SyntheticArchive()
        self.dev = reserve_once(self.cohort, self.policy, self.memory)
        self.options = Options(impute="mean", all_missing="drop")
        keys = tuple(row.case_id for row in self.dev.partition(0)[0])
        self.state = fit(self.dev, 0, self.options, train_participant_ids=keys)

    def test_h2_no_filesystem_route(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            foreign = root / "research"
            foreign.mkdir()
            with patch.object(private_archive, "PRIVATE", foreign):
                for path in (root, foreign, foreign / "nested", foreign / ".." / "research",
                             root / "synthetic", root / "alias"):
                    for mode in (True, False):
                        with self.assertRaises(ValueError):
                            private_archive.location(path, mode, "development.json")
                    with self.assertRaises(ValueError):
                        reserve_once(self.cohort, self.policy, path)
                    with self.assertRaises(ValueError):
                        open_development(path, self.dev.schema, self.policy, self.dev.rows,
                                         receipt=self.dev.receipt)
                    with self.assertRaises(ValueError):
                        self.state.save(path)
                    with self.assertRaises(ValueError):
                        restore(path, self.dev, 0, self.options)
                    with self.assertRaises(ValueError):
                        read_snapshot(path / "synthetic.json")
                with patch.object(private_archive, "PRIVATE", root), self.assertRaises(ValueError):
                    private_archive.check_c_sandbox(root)
                with patch.object(Path, "is_symlink", return_value=True), self.assertRaises(ValueError):
                    private_archive.check_c_sandbox(root)
                with patch.object(Path, "resolve", return_value=foreign), self.assertRaises(ValueError):
                    private_archive.check_c_sandbox(root)
                self.assertEqual(list(root.iterdir()), [foreign])
                self.assertFalse(list(foreign.iterdir()))

    def test_h2_reverse_contamination_and_cache(self):
        for obj in (self.dev, self.state, self.memory, self.state.payload(self.dev)):
            with self.assertRaises(ValueError):
                pickle.dumps(obj)
        promoted = replace(self.dev.schema, is_synthetic=False)
        with self.assertRaises(ValueError):
            open_development(self.memory, promoted, self.policy, self.dev.rows, receipt=self.dev.receipt)
        with self.assertRaises(ValueError):
            replace(self.state, schema=promoted).save(self.memory)
        with self.assertRaises(ValueError):
            self.state.save(SyntheticArchive())
        with self.assertRaises(ValueError):
            reserve_once(replace(self.cohort, schema=promoted), self.policy, self.memory)
        self.state.save(self.memory)
        other = reserve_once(example_cohort((11, 11)), self.policy, SyntheticArchive())
        with self.assertRaises(ValueError):
            restore(self.memory, other, 0, self.options)
        with self.assertRaises(ValueError):
            self.state.transform(other, "valid")

    def test_h4_replay_rejects_missing_lineage_and_mutations(self):
        payload = self.state.payload(self.dev)
        lineage = verify_payload(self.dev, self.dev.receipt, self.state, payload)
        self.assertEqual(lineage.warning, WARNING)
        self.assertEqual(payload.as_kwargs().lineage, lineage)
        self.assertIn(WARNING, repr(payload.as_kwargs()))
        self.assertFalse(lineage.origin.research_eligible)
        self.assertEqual(lineage.origin, self.dev.schema.origin)
        self.assertEqual(lineage.origin.snapshot_id, self.cohort.schema.snapshot_id)
        self.assertTrue(lineage.origin.source_checksums)
        for array in (payload.X_train, payload.X_valid, payload.y_train, payload.y_valid):
            self.assertEqual(evidence_for(array).warning, WARNING)
            self.assertFalse(array.flags.writeable)
            with self.assertRaises(ValueError):
                evidence_for(array.copy())
        with self.assertRaises(ValueError):
            verify_payload(self.dev, "0" * 64, self.state, payload)
        for candidate in (replace(payload, lineage=None), replace(payload, is_synthetic=False),
                          replace(payload, y_train=payload.y_train[::-1]),
                          replace(payload, X_train=payload.X_train + 1),
                          replace(payload, endpoint_version="obsolete")):
            with self.assertRaises(ValueError):
                verify_payload(self.dev, self.dev.receipt, self.state, candidate)
            with self.assertRaises(ValueError):
                candidate.as_kwargs()
        with self.assertRaises(ValueError):
            replace(self.state, means=(999.,)).transform(self.dev, "train")
        with self.assertRaises(ValueError):
            reserve_once(replace(self.cohort, schema=replace(self.cohort.schema, origin=None)),
                         self.policy, self.memory)
        with self.assertRaises(ValueError):
            replace(self.dev, lineage=replace(self.dev.lineage, parent_artifact_ids=())).partition(0)

    def test_m1_timing_rules_and_research_denial(self):
        for value, unit in ((None, "days"), (False, "days"), ("2026-02-30", "iso_date"),
                            (4, "months"), (None, "iso_date")):
            with self.assertRaises(ValueError):
                instant(value, unit)
        self.assertEqual(timing(None, 90, []).timing_flags, (True, False, True))
        self.assertEqual(timing(5, None, [5, None]).treatment_start_days, (5, None))
        self.assertEqual(timing(None, None, [None]).timing_flags, (True, True, True))
        for values in ((6, 5, []), (6, 9, [3]), (None, 9, [-1]), (False, 9, []),
                       (0, None, [True]), (0, -2, []), (1.5, 2, []), (0, 2, None)):
            with self.assertRaises(ValueError):
                timing(*values)
        for assessment, mode in ((ASSESSMENT, False), ("prospective", True)):
            with self.assertRaises(ValueError):
                project_retrospective({}, assessment=assessment, synthetic=mode)
