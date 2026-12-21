"""A/B interoperability. Standalone B must deny the missing verification service."""
from __future__ import annotations

import json
import sys
import unittest
from copy import deepcopy
from importlib.util import find_spec
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data.adapters.brca.b_provenance import WARNING, evidence_for
from src.data.adapters.brca.provisional import synthetic_projection
from src.data.adapters.brca.retrospective import ASSESSMENT, project_retrospective, synthetic_decision


def verify_combined():
    """Mandatory callable for Integration. Missing A code or evidence fails this check."""
    from src.data.adapters.brca.endpoint import EXPERIMENT, SPEC
    from src.data.adapters.brca.fixture_parent import fixture_parent
    from src.data.adapters.brca.provenance import POLICY
    from src.data.preprocessing.brca import verify_payload
    from tests.test_brca_model_integration import fixture_inputs

    example = json.loads((EXPERIMENT / "synthetic.json").read_bytes())
    parent = fixture_parent(example, POLICY["fixture_policy"])
    schema, rows = synthetic_projection(SPEC, example, companion=POLICY, parent=parent)
    if schema.snapshot_id != parent["snapshot_id"] or schema.origin.warning != WARNING:
        raise ValueError("lost source identity")
    for record in fixture_inputs(EXPERIMENT):
        proof = verify_payload(record["development"], record["receipt"], record["fitted"],
                               record["payload"])
        if proof.origin != schema.origin:
            raise ValueError("lost fold parent")
    return schema, rows


class CombinedTests(unittest.TestCase):
    def test_projection_requires_verified_source(self):
        if find_spec("src.data.adapters.brca.fixture_parent") is None:
            with self.assertRaises(ValueError):
                synthetic_projection({}, {})
            with self.assertRaises(ValueError):
                synthetic_decision("missing")
            return
        from src.data.adapters.brca.endpoint import EXPERIMENT, SPEC
        from src.data.adapters.brca.fixture_parent import fixture_parent
        from src.data.adapters.brca.provenance import POLICY
        from src.data.adapters.brca.provisional import replay_a_cohort
        from src.data.splitting.brca import reserve_once
        from src.data.splitting.private_archive import SyntheticArchive
        from tests.test_brca_splitting import example_policy
        from dataclasses import replace

        example = json.loads((EXPERIMENT / "synthetic.json").read_bytes())
        parent = fixture_parent(example, POLICY["fixture_policy"])
        schema, _ = synthetic_projection(SPEC, example, companion=POLICY, parent=parent)
        self.assertEqual(schema.origin.warning, WARNING)
        self.assertEqual(schema.origin.endpoint_sha256, POLICY["endpoint_sha256"])
        for key, value in (("tpm_unstranded", [1., 2.]), ("label", "pN1-3"),
                           ("participant", "replacement"), ("edition", "6th")):
            altered = deepcopy(example)
            altered["examples"][0][key] = value
            with self.assertRaises(ValueError):
                synthetic_projection(SPEC, altered)
        for key, value in (("warning", ""), ("records", []), ("parent_artifact_ids", []),
                           ("research_training", True), ("fallback_used", True),
                           ("label_origin", "unknown"), ("snapshot_id", "replacement")):
            with self.assertRaises(ValueError):
                synthetic_projection(SPEC, example, companion=POLICY, parent=dict(parent, **{key: value}))
        with self.assertRaises(ValueError):
            synthetic_projection(SPEC, example, companion=dict(POLICY, endpoint_sha256="0"*64),
                                 parent=parent)
        with self.assertRaises(ValueError):
            synthetic_projection(SPEC, example, companion=POLICY, parent=None)
        with self.assertRaises(ValueError):
            synthetic_projection(SPEC, example, parent=parent)
        cohort = replay_a_cohort()
        for change in (dict(label="pN1-3"), dict(values=(5., 8.)), dict(participant_id="other")):
            first = replace(cohort.rows[0], **change)
            with self.assertRaises(ValueError):
                reserve_once(replace(cohort, rows=(first, *cohort.rows[1:])),
                             example_policy(), SyntheticArchive())
        if find_spec("src.models.brca_bridge") is not None:
            verify_combined()

    def test_verified_archived_timing_replay(self):
        if find_spec("src.data.adapters.brca.fixture_parent") is None:
            with self.assertRaises(ValueError):
                project_retrospective({"scenario": "missing"}, assessment=ASSESSMENT, synthetic=True)
            return
        for scenario, flags in (("missing", (True, False, True)), ("same_day", (False, True, False)),
                                ("unknown", (True, True, True)), ("observed", (False, False, False))):
            source = synthetic_decision(scenario)
            projection = project_retrospective(source, assessment=ASSESSMENT, synthetic=True)
            self.assertEqual(projection.timing.timing_flags, flags)
            self.assertEqual(evidence_for(projection).warning, WARNING)
            self.assertEqual(len(projection.values), len(projection.feature_names))
            self.assertTrue(all(key.startswith("ENSG") for key in projection.feature_names))
        source = synthetic_decision("missing")
        self.assertIsNone(source["timing"]["procurement_days"])
        self.assertEqual(source["timing"]["receipt_days"], 90)
        for key, value in (("procurement_days", 90), ("receipt_days", None),
                           ("treatment_start_days", [0]), ("timing_flags", [False]*3)):
            altered = deepcopy(source)
            altered["timing"][key] = value
            with self.assertRaises(ValueError):
                project_retrospective(altered, assessment=ASSESSMENT, synthetic=True)
        for key in ("source", "selection_parent", "timing", "decision"):
            altered = deepcopy(source)
            del altered[key]
            with self.assertRaises(ValueError):
                project_retrospective(altered, assessment=ASSESSMENT, synthetic=True)
        for change in (dict(available=90), dict(follow_up=1), dict(ajcc_pathologic_n="N0"),
                       dict(decision={"decision": "eligible"}), dict(assessment="prospective"),
                       dict(label="pN1-3"), dict(tpm_unstranded=[999., 999.])):
            with self.assertRaises(ValueError):
                project_retrospective(dict(source, **change), assessment=ASSESSMENT, synthetic=True)
