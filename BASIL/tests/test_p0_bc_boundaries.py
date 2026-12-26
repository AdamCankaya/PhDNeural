"""Independent synthetic B3-to-C3 boundary probes for the P0 candidate."""

from __future__ import annotations

import sys
import unittest
from dataclasses import replace
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.evaluation.brca import BinaryPolicy, evaluate, verify_summary
from src.evaluation.brca_oof import Design, run_oof, validate_run
from src.models.brca_baselines import fit_pair, synthetic_controls, validate_pair
from src.models.brca_provenance import digest
from tests.test_brca_evaluation import endpoint


def paired_fixture():
    """Two binary validation folds for the provisional endpoint."""
    folds = synthetic_controls(endpoint())
    design = Design(
        validation=tuple(
            tuple(zip(f.valid_participant_ids, f.y_valid.tolist())) for f in folds
        ),
        feature_axes=tuple(f.feature_names for f in folds),
        class_labels=folds[0].class_labels,
        model_seeds=(17, 43),
        split_seed=42,
        endpoint_version=folds[0].endpoint_version,
        split_version=folds[0].split_version,
        snapshot_id=folds[0].snapshot_id,
        revision="independent-fabricated-boundary-v1",
        is_synthetic=True,
    )
    return design, folds


class SyntheticBCBoundaryTests(unittest.TestCase):
    def test_model_configuration_and_rng_isolation_are_bound_to_each_fit(self):
        folds = synthetic_controls(endpoint(), baseline_classes=4)
        fold = folds[0]
        torch_state = torch.get_rng_state().clone()
        pair = fit_pair(fold, model_seed=71)
        self.assertTrue(torch.equal(torch_state, torch.get_rng_state()))

        self.assertEqual(pair.elastic_net.receipt["configuration"]["solver"], "saga")
        self.assertEqual(pair.mlp.receipt["configuration"]["hidden"], 32)
        self.assertEqual(pair.mlp.receipt["configuration"]["epochs"], 40)
        for model_name, fit in (("elastic_net", pair.elastic_net), ("mlp", pair.mlp)):
            self.assertEqual(fit.receipt["model"], model_name)
            self.assertEqual(fit.receipt["model_seed"], 71)
            self.assertEqual(fit.receipt["input_id"], digest(fold))
            self.assertEqual(fit.probabilities.shape, (len(fold.y_valid), 4))

        tampered = replace(
            pair,
            mlp=replace(
                pair.mlp,
                receipt={**pair.mlp.receipt, "configuration": {"hidden": 64}},
            ),
        )
        with self.assertRaises(ValueError):
            validate_pair(tampered, fold, 71)

    def test_design_rejects_axis_or_fold_revision_mismatch_before_any_fit(self):
        design, folds = paired_fixture()
        validate_run(run_oof(design, folds))  # Positive control before either mutation.
        wrong_axis = replace(
            design,
            feature_axes=(design.feature_axes[0][::-1], *design.feature_axes[1:]),
        )
        with self.assertRaises(ValueError):
            run_oof(wrong_axis, folds)

        stale = replace(folds[0], split_version="fabricated-stale-split-v0")
        with self.assertRaises(ValueError):
            run_oof(design, (stale, *folds[1:]))

    def test_prediction_completeness_and_paired_population_are_required_downstream(self):
        design, folds = paired_fixture()
        run = run_oof(design, folds)
        policy = BinaryPolicy.from_endpoint(endpoint())
        report = evaluate(run, policy)
        verify_summary(run, policy, report)

        # Remove exactly one model/fold output while retaining a valid-looking run shell.
        incomplete = replace(run, blocks=run.blocks[:-1])
        with self.assertRaises(ValueError):
            evaluate(incomplete, policy)

        # A participant-order substitution must be rejected before paired metrics.
        first = run.blocks[0]
        reordered = replace(first, participant_ids=first.participant_ids[::-1])
        mismatched = replace(run, blocks=(reordered, *run.blocks[1:]))
        with self.assertRaises(ValueError):
            evaluate(mismatched, policy)

    def test_revision_change_invalidates_downstream_report_parent(self):
        design, folds = paired_fixture()
        run = run_oof(design, folds)
        policy = BinaryPolicy.from_endpoint(endpoint())
        report = evaluate(run, policy)
        other_design = replace(design, revision="independent-fabricated-boundary-v2")
        other_run = run_oof(other_design, folds)
        with self.assertRaises(ValueError):
            verify_summary(other_run, policy, report)


if __name__ == "__main__":
    unittest.main()
