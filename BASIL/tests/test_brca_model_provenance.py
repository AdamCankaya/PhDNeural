"""P0 H4 and M2 regression tests. All records and measurements are artificial."""

import hashlib
import json
import pickle
import sys
import unittest
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.evaluation.brca import BinaryPolicy, evaluate, report_metadata, verify_metadata, verify_summary
from src.evaluation.brca_oof import _check_origins, run_oof, validate_run
from src.models.brca_baselines import fit_pair, validate_pair
from src.models.brca_provenance import (
    A2_SPEC_SHA256, WARNING, digest, reject_release, shared_bytes, verify_endpoint,
)
from tests.test_brca_evaluation import endpoint, synthetic_inputs, synthetic_policy


class SharedIdentityTests(unittest.TestCase):
    def test_a_identity_and_wire_bytes(self):
        spec = endpoint()
        wire = (json.dumps(spec, sort_keys=True, allow_nan=False) + "\n").encode("utf8")
        expected = "445bd88a88c0b5ac25428b1af1ba2127d885085844a73f1d66f0258b373e600d"
        self.assertEqual(shared_bytes(spec), wire)
        self.assertEqual(hashlib.sha256(wire).hexdigest(), expected)
        self.assertEqual(verify_endpoint(dict(reversed(list(spec.items()))), expected), expected)
        self.assertEqual(shared_bytes({"z": "é", "a": 1}), b'{"a": 1, "z": "\\u00e9"}\n')
        with self.assertRaises(ValueError):
            shared_bytes({"nonfinite": float("nan")})

    def test_digest_substitution_and_newlines(self):
        spec = endpoint()
        wire = shared_bytes(spec)
        compact = json.dumps(spec, sort_keys=True, separators=(",", ":")).encode()
        self.assertEqual(hashlib.sha256(compact).hexdigest(),
                         "6dedba8fb17d604eb29285f6cd007cce52a47fb81f61dc47ba4cb88a27a1f0e9")
        for wrong in (compact, compact + b"\n", wire[:-1], wire + b"\n",
                      wire[:-1] + b"\r\n", json.dumps(spec, indent=2).encode()):
            with self.assertRaises(ValueError):
                verify_endpoint(spec, hashlib.sha256(wrong).hexdigest())

    def test_self_consistent_changed_policy_is_not_authority(self):
        for changed in (
            {"class_labels": ["pN1-3", "pN0"]}, {"version": "2.0.0"},
            {"positive_class": "pN0"}, {"label_field": "alternate"},
            {"research_training_allowed": True}, {"decision_rule": {"threshold": 0.4}},
        ):
            spec = {**endpoint(), **changed}
            with self.assertRaises(ValueError):
                verify_endpoint(spec, hashlib.sha256(shared_bytes(spec)).hexdigest())
            with self.assertRaises(ValueError):
                BinaryPolicy.from_endpoint(spec)


class ProvenanceTests(unittest.TestCase):
    def test_missing_or_relabelled_fold_stops_before_fit(self):
        design, (fold, other) = synthetic_inputs()
        p = fold.evidence
        with patch("src.evaluation.brca_oof.fit_pair") as train:
            for change in (
                dict(evidence=None), dict(is_synthetic=False), dict(snapshot_id="invented"),
                dict(evidence=replace(p, controls={**p.controls, "measurement_origin": "real_patient"})),
                dict(evidence=replace(p, controls={**p.controls, "warning": ""})),
                dict(evidence=replace(p, label_origin="clinical")),
                dict(evidence=replace(p, parent_artifact_ids=())),
                dict(evidence=replace(p, source_checksums=("unknown",))),
                dict(evidence=replace(p, preprocessing_sha256="other")),
                dict(evidence=replace(p, partition_receipt="invented")),
                dict(evidence=replace(p, endpoint_sha256="6dedba8f")),
                dict(feature_names=fold.feature_names[::-1]),
                dict(valid_participant_ids=fold.valid_participant_ids[::-1]),
                dict(y_train=fold.y_train[::-1]), dict(X_train=fold.X_train + 1),
                dict(split_version="other"), dict(class_labels=fold.class_labels[::-1]),
            ):
                with self.assertRaises(ValueError):
                    run_oof(design, (replace(fold, **change), other))
            train.assert_not_called()

    def test_live_fold_mutations_and_recomputed_checksums(self):
        _, (fold, _) = synthetic_inputs()
        fold.X_train[0, 0] += 1
        with self.assertRaises(ValueError):
            fit_pair(fold, model_seed=13)
        _, (fold, _) = synthetic_inputs()
        fold.evidence.controls["research_eligible"] = True
        with self.assertRaises(ValueError):
            fit_pair(fold, model_seed=13)
        _, (fold, _) = synthetic_inputs()
        fold.y_valid[0] = fold.y_valid[1]
        with self.assertRaises(ValueError):
            fit_pair(fold, model_seed=13)

    def test_fit_cannot_be_reloaded_or_promoted(self):
        _, (fold, _) = synthetic_inputs()
        pair = fit_pair(fold, model_seed=13)
        self.assertIn(WARNING, repr(pair))
        for fit in (pair.elastic_net, pair.mlp):
            self.assertEqual(fit.receipt["warning"], WARNING)
            self.assertFalse(fit.receipt["research_eligible"])
            self.assertEqual(fit.receipt["parents"]["endpoint_sha256"], A2_SPEC_SHA256)
            with self.assertRaises(TypeError):
                pickle.dumps(fit)
            with self.assertRaises(PermissionError):
                reject_release(fit)
        with self.assertRaises(ValueError):
            validate_pair(pair, fold, 29)
        pair.mlp.receipt["parents"]["controls"]["run_purpose"] = "research"
        with self.assertRaises(ValueError):
            validate_pair(pair, fold, 13)

    def test_no_cross_run_or_mixed_origin(self):
        design, folds = synthetic_inputs()
        a = run_oof(design, folds)
        b = run_oof(replace(design, revision="different"), folds)
        self.assertNotEqual(a.run_id, b.run_id)
        with self.assertRaises(ValueError):
            validate_run(replace(a, blocks=(b.blocks[0], *a.blocks[1:])))
        with self.assertRaises(ValueError):
            validate_run(replace(a, run_id=digest(b.blocks)))
        with self.assertRaises(ValueError):
            verify_summary(b, synthetic_policy(), evaluate(a, synthetic_policy()))
        b.blocks[0].pair.mlp.receipt["data_origin"] = "real_patient"
        with self.assertRaises(ValueError):
            evaluate(b, synthetic_policy())
        a.blocks[0].lineage.pop("warning")
        with self.assertRaises(ValueError):
            evaluate(a, synthetic_policy())

    def test_mixed_origins_with_matching_partition_and_source_checksums(self):
        _, folds = synthetic_inputs()
        a, b = (f.evidence for f in folds)
        _check_origins((a, b))
        for key in ("source", "label_origin", "snapshot_id", "endpoint_sha256",
                    "split_version", "endpoint_version", "partition_receipt"):
            with self.assertRaises(ValueError):
                _check_origins((a, replace(b, **{key: "other"})))

    def test_private_summary_and_disclosure_denials(self):
        run = run_oof(*synthetic_inputs())
        policy = synthetic_policy()
        report = evaluate(run, policy)
        verify_summary(run, policy, report)
        for obj in (report, report["by_seed"][0]["pooled"]):
            with self.assertRaises(TypeError):
                json.dumps(obj)
            with self.assertRaises(TypeError):
                pickle.dumps(obj)
        with self.assertRaises(TypeError):
            report["warning"] = ""
        interval = report["by_seed"][0]["pooled"]["mlp"]["intervals"]["auroc"]
        self.assertEqual(interval["provenance"]["warning"], WARNING)
        with self.assertRaises(TypeError):
            interval["provenance"]["warning"] = ""
        for purpose in ("research", "publication", "scientific_evidence", "demo"):
            with self.assertRaises(PermissionError):
                evaluate(run, policy, purpose=purpose)
            with self.assertRaises(PermissionError):
                report_metadata(run, policy, report, purpose=purpose)
        metadata = report_metadata(run, policy, report)
        cached = json.loads(json.dumps(metadata))
        verify_metadata(run, policy, report, cached)
        self.assertNotIn("by_seed", metadata)
        self.assertNotIn("participant", json.dumps(metadata))
        for field, bad in (("data_origin", "real_patient"), ("scientific_evidence", True),
                           ("publication_eligible", True), ("research_eligible", True),
                           ("is_synthetic", False), ("warning", None), ("endpoint_sha256", "wrong")):
            with self.assertRaises(ValueError):
                verify_metadata(run, policy, report, {**cached, field: bad})
        with self.assertRaises(ValueError):
            verify_summary(run, policy, cached)
        with self.assertRaises(ValueError):
            verify_summary(replace(run), policy, report)
        run.blocks[0].lineage["is_synthetic"] = False
        with self.assertRaises(ValueError):
            report["by_seed"]
