"""Synthetic A2 to B3 to C3 replay and hostile parent mutations."""

from __future__ import annotations

import json
import sys
import unittest
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.evaluation.brca import (
    BinaryPolicy,
    evaluate,
    record_experiment,
    report_metadata,
    verify_completion,
)
from src.evaluation.brca_oof import Design, run_oof
from src.models.brca_bridge import DEVELOPMENT_RECEIPT, verified_fold, verify_source
from src.models.brca_provenance import WARNING


def fixture_inputs(endpoint_dir: Path) -> tuple[dict, ...]:
    """Return private synthetic inputs for Agent 4's mutation checks in a combined tree."""
    from src.data.adapters.brca.fixture_parent import fixture_parent
    from src.data.adapters.brca.provisional import replay_a_cohort
    from src.data.preprocessing.brca import Options, fit
    from src.data.splitting.brca import SplitPolicy, open_development, reserve_once
    from src.data.splitting.private_archive import SyntheticArchive

    spec = json.loads((endpoint_dir / "endpoint.schema.json").read_bytes())
    example = json.loads((endpoint_dir / "synthetic.json").read_bytes())
    companion = json.loads((endpoint_dir / "provenance.json").read_bytes())
    parent = fixture_parent(example, companion["fixture_policy"])
    verified = verify_source(spec, companion, example, parent)
    # Use B's actual replay and live reservation. Never recreate fake membership here.
    cohort = replay_a_cohort()
    if cohort.schema.snapshot_id != verified["snapshot_id"]:
        raise ValueError("incompatible fixture snapshot")
    split = SplitPolicy("synthetic-split-v1", 42, 4, 0.2, True, 1, 2, 1, 4)
    archive = SyntheticArchive()
    initial = reserve_once(cohort, split, archive)
    dev = open_development(
        archive, cohort.schema, split, initial.rows, receipt=DEVELOPMENT_RECEIPT,
    )
    inputs = []
    for i in range(split.folds):
        train, _ = dev.partition(i)
        fitted = fit(dev, i, Options(standardize=True),
                     train_participant_ids=tuple(r.case_id for r in train))
        inputs.append({"spec": spec, "companion": companion, "example": example, "parent": parent,
                           "development": dev, "receipt": dev.receipt, "fitted": fitted,
                           "payload": fitted.payload(dev)})
    return tuple(inputs)


def replay(endpoint_dir: Path):
    """Execute explicitly in combined CI. Missing dependencies must fail here."""
    inputs = fixture_inputs(endpoint_dir)
    folds = tuple(verified_fold(**record) for record in inputs)
    dev = inputs[0]["development"]
    policy = BinaryPolicy.from_endpoint(inputs[0]["spec"])
    roster = tuple(tuple((r.case_id, r.label) for r in dev.partition(i)[1])
                   for i in range(dev.policy.folds))
    axes = tuple(tuple(gene for gene, _ in dev.schema.columns) for _ in folds)
    design = Design(roster, axes, dev.schema.class_labels, (13, 29), dev.policy.seed,
                    dev.schema.endpoint_version, dev.policy.split_version, dev.schema.snapshot_id,
                    "synthetic-integration", True)
    run, report, completion = record_experiment(design, folds, policy, attempt=1)
    verify_completion(run, policy, report, completion)
    expected = {r.case_id: r.label for r in dev.rows}
    if design.roster() != expected:
        raise AssertionError("unexpected development population")
    for seed in design.model_seeds:
        observed = [key for b in run.blocks if b.model_seed == seed for key in b.participant_ids]
        if len(observed) != len(expected) or set(observed) != expected.keys():
            raise AssertionError("incomplete or repeated participant")
    if (len(report["by_seed"]) != 2
            or any(s["pooled"]["n"] != len(dev.rows) for s in report["by_seed"])
            or report != evaluate(run_oof(design, folds), policy)
            or report_metadata(run, policy, report)["warning"] != WARNING):
        raise AssertionError("synthetic replay mismatch")
    return run, policy, report


def hostile_replay(endpoint_dir: Path):
    item, other, *_ = fixture_inputs(endpoint_dir)
    dev, fitted, payload = (item[k] for k in ("development", "fitted", "payload"))
    parent = item["parent"]
    altered = json.loads(json.dumps(item["example"]))
    altered["examples"][0]["tpm_unstranded"][0] += 1
    mutated = replace(dev.rows[0], values=dev.rows[1].values[::-1])
    cases = (
        {"example": altered}, {"parent": {}}, {"parent": {**parent, "warning": ""}},
        {"parent": {**parent, "label_origin": "clinical"}},
        {"parent": {**parent, "research_training": True}},
        {"parent": {**parent, "fallback_used": True}},
        {"companion": {**item["companion"], "endpoint_sha256": "0" * 64}},
        {"fitted": other["fitted"]}, {"payload": other["payload"]},
        {"payload": replace(payload, X_train=payload.X_valid, X_valid=payload.X_train)},
        {"payload": replace(payload, y_train=payload.y_valid, y_valid=payload.y_train)},
        {"payload": replace(payload, y_train=payload.y_train[::-1])},
        {"payload": replace(payload, y_valid=payload.y_valid[::-1])},
        {"payload": replace(payload, train_participant_ids=payload.train_participant_ids[::-1])},
        {"payload": replace(payload, valid_participant_ids=("foreign-case", *payload.valid_participant_ids[1:]))},
        {"payload": replace(payload, feature_names=payload.feature_names[:-1],
                            X_train=payload.X_train[:, :-1], X_valid=payload.X_valid[:, :-1])},
        {"payload": replace(payload, lineage=other["payload"].lineage)},
        # A non-development assignment must never enter the model projection.
        {"development": replace(dev, validation_folds=(-1, *dev.validation_folds[1:]))},
        {"payload": replace(payload, valid_participant_ids=payload.valid_participant_ids[::-1])},
        {"payload": replace(payload, train_participant_ids=payload.valid_participant_ids)},
        {"payload": replace(payload, y_train=payload.y_train[:1].copy())},
        {"receipt": "fake"}, {"development": replace(dev, rows=(mutated, *dev.rows[1:]))},
        {"fitted": replace(fitted, training_hash="fake")},
        {"fitted": replace(fitted, means=tuple(m + 1 for m in fitted.means))},
        {"fitted": replace(fitted, selected=fitted.selected[::-1])},
        {"fitted": replace(fitted, options=replace(fitted.options, standardize=False))},
        {"payload": replace(payload, is_synthetic=False)},
        {"payload": replace(payload, y_valid=payload.y_valid[::-1].copy(), seed=0)},
        {"payload": replace(payload, X_train=payload.X_train + 1)},
        {"payload": replace(payload, feature_names=payload.feature_names[::-1])},
        {"payload": replace(payload, class_labels=payload.class_labels[::-1])},
        {"payload": replace(payload, snapshot_id="counterfeit-snapshot")},
        {"development": replace(dev, validation_folds=dev.validation_folds[::-1])},
        {"development": replace(dev, policy=replace(dev.policy, seed=dev.policy.seed + 1))},
    )
    for change in cases:
        try:
            verified_fold(**{**item, **change})
        except ValueError:
            continue
        raise AssertionError(f"accepted incompatible synthetic evidence in {tuple(change)}")
    return len(cases)


class IntegrationTests(unittest.TestCase):
    def test_dependency_boundary(self):
        with (
            patch.dict(sys.modules, {"src.data.adapters.brca.fixture_parent": None}),
            self.assertRaises(ImportError),
        ):
            fixture_inputs(ROOT / "experiments/brca")

    # Integration requires this exact positive test in the candidate JUnit file.
    # Standalone C has neither peer. A partially assembled candidate must fail.
    if (ROOT / "src/data/preprocessing/brca.py").is_file() or (
        ROOT / "src/data/adapters/brca/fixture_parent.py"
    ).is_file():
        def test_loader_groups_repeated_observations_without_endpoint_substitution(self):
            from src.data.adapters.brca.development_fixtures import synthetic
            from src.data.adapters.brca.research_loader import load_cohort

            data, policy = synthetic(scenario="repeat")
            cohort = load_cohort(data, policy, synthetic=True)
            self.assertGreater(len(data["assays"]), len(cohort.rows))
            self.assertEqual(len({r.participant_id for r in cohort.rows}), len(data["clinical"]))
            with self.assertRaises(ValueError):
                load_cohort(data, policy, synthetic=False)
            # B's independent fixture is not a substitute for A's approved example.
            item = fixture_inputs(ROOT / "experiments/brca")[0]
            with self.assertRaises(ValueError):
                verified_fold(**{**item, "development": cohort})

        def _assert_foreign_issuance_refused(self, original, dev, options):
            from src.data.preprocessing.brca import fit, verify_payload

            self.assertNotEqual(dev.receipt, original["receipt"])
            for i in range(dev.policy.folds):
                train, _ = dev.partition(i)
                fitted = fit(dev, i, options,
                             train_participant_ids=tuple(row.case_id for row in train))
                payload = fitted.payload(dev)
                self.assertIs(verify_payload(dev, dev.receipt, fitted, payload), payload.lineage)
                foreign = dict(original, development=dev, fitted=fitted, payload=payload)
                # Both authentic receipts must fail here. Neither can authorize
                # the foreign bundle under C's pinned source and split recipe.
                for receipt in (dev.receipt, original["receipt"]):
                    with (
                        self.subTest(fold=i, borrowed=receipt == original["receipt"]),
                        patch("src.data.preprocessing.brca.verify_payload") as verify,
                        patch("src.data.preprocessing.brca.fit") as refit,
                    ):
                        with self.assertRaisesRegex(ValueError, "unverified development or partition receipt"):
                            verified_fold(**dict(foreign, receipt=receipt))
                        verify.assert_not_called()
                        refit.assert_not_called()

        def test_r13_same_source_different_split_is_not_authorized(self):
            from src.data.adapters.brca.provisional import replay_a_cohort
            from src.data.splitting.brca import reserve_once
            from src.data.splitting.private_archive import SyntheticArchive

            item = fixture_inputs(ROOT / "experiments/brca")[0]
            verified_fold(**item)
            policy = item["development"].policy
            with self.assertRaisesRegex(ValueError, "unsupported C fixture recipe or split"):
                reserve_once(replay_a_cohort(), replace(policy, seed=policy.seed + 1),
                             SyntheticArchive())

        def test_r13_support_does_not_authorize_generic_fixture(self):
            from src.data.adapters.brca.development_fixtures import synthetic
            from src.data.adapters.brca.endpoint import SPEC
            from src.data.adapters.brca.provisional import propose_split
            from src.data.adapters.brca.research_loader import load_cohort
            from src.data.preprocessing.brca import Options
            from src.data.splitting.brca import reserve_once
            from src.data.splitting.private_archive import SyntheticArchive

            item = fixture_inputs(ROOT / "experiments/brca")[0]
            verified_fold(**item)

            # Count-only proposal. Never relabel the generic cohort as A2.
            def proposal(n):
                counts = dict(zip(SPEC["class_labels"], (n, 131), strict=True))
                return propose_split(SPEC, counts, seed=72)

            with self.assertRaises(ValueError):
                proposal(116)
            for n, k in ((117, 4), (124, 4), (125, 5)):
                with self.subTest(smaller_class=n):
                    policy = proposal(n)
                    self.assertEqual(policy.folds, k)
                    data, rules = synthetic((n, 131))
                    cohort = load_cohort(data, rules, synthetic=True)
                    dev = reserve_once(cohort, policy, SyntheticArchive())
                    self.assertNotEqual(dev.schema.snapshot_id, item["development"].schema.snapshot_id)
                    self.assertNotEqual(dev.schema.class_labels, item["payload"].class_labels)
                    # Isolate a borrowed receipt on the otherwise unchanged C bundle.
                    with patch("src.data.preprocessing.brca.verify_payload") as verify:
                        with self.assertRaisesRegex(ValueError, "unverified development or partition receipt"):
                            verified_fold(**dict(item, receipt=dev.receipt))
                        verify.assert_not_called()
                    # This missingness recipe belongs only to B's generic fixture.
                    options = Options(impute="median", all_missing="drop", standardize=True)
                    self._assert_foreign_issuance_refused(item, dev, options)

        def test_refuses_unissued_copies_before_reconstruction(self):
            from src.data.preprocessing.brca import fit, verify_payload

            for item in fixture_inputs(ROOT / "experiments/brca"):
                state = item["fitted"]
                original = item["payload"]
                with self.subTest(fold=original.fold_id):
                    fold = verified_fold(**item)
                    self.assertIs(verify_payload(item["development"], item["receipt"],
                                                 state, original), original.lineage)
                    self.assertEqual(fold.feature_names, original.feature_names)
                    self.assertEqual(fold.valid_participant_ids, original.valid_participant_ids)

                copies = {
                    "fitted": {"fitted": replace(state)},
                    "payload": {"payload": replace(original)},
                }
                for field in ("X_train", "y_train", "X_valid", "y_valid"):
                    # Keep the issued wrapper so only the array loses its identity.
                    payload = state.payload(item["development"])
                    object.__setattr__(payload, field, getattr(payload, field).copy())
                    copies[field] = {"payload": payload}

                for field, change in copies.items():
                    with self.subTest(fold=original.fold_id, copied=field), patch(
                        "src.data.preprocessing.brca.fit", wraps=fit
                    ) as refit:
                        with self.assertRaises(ValueError):
                            verify_payload(item["development"], item["receipt"],
                                           change.get("fitted", state),
                                           change.get("payload", original))
                        refit.assert_not_called()
                        with self.assertRaises(ValueError):
                            verified_fold(**{**item, **change})
                        refit.assert_not_called()

        def test_upstream_denial_is_final_even_for_a_matching_replay(self):
            item = fixture_inputs(ROOT / "experiments/brca")[0]
            with (
                patch("src.data.preprocessing.brca.verify_payload",
                      side_effect=ValueError("upstream denial")) as verify,
                patch("src.data.preprocessing.brca.fit") as refit,
                patch("src.data.preprocessing.brca.Fitted.transform") as transform,
                patch("src.evaluation.brca_oof.fit_pair") as train,
                patch("src.evaluation.brca.evaluate") as evaluate_run,
            ):
                with self.assertRaisesRegex(ValueError, "upstream denial"):
                    verified_fold(**item)
                verify.assert_called_once_with(item["development"], item["receipt"],
                                               item["fitted"], item["payload"])
                for operation in (refit, transform, train, evaluate_run):
                    operation.assert_not_called()

        def test_issued_alternate_transformation_still_fails_c_policy(self):
            from src.data.preprocessing.brca import Options, fit, verify_payload

            item = fixture_inputs(ROOT / "experiments/brca")[0]
            dev = item["development"]
            state = fit(dev, 0, Options(standardize=False),
                        train_participant_ids=item["payload"].train_participant_ids)
            alternate = state.payload(dev)
            verify_payload(dev, item["receipt"], state, alternate)
            with self.assertRaisesRegex(ValueError, "unverified preprocessing state"):
                verified_fold(**{**item, "fitted": state, "payload": alternate})

        def test_verified_fold_is_detached_from_later_payload_mutation(self):
            item = fixture_inputs(ROOT / "experiments/brca")[0]
            fold = verified_fold(**item)
            before = fold.X_train.copy()
            object.__setattr__(item["payload"], "X_train", item["payload"].X_train.copy())
            item["payload"].X_train[:] = -999
            self.assertEqual(fold.X_train.tolist(), before.tolist())
            with self.assertRaises(ValueError):
                verified_fold(**item)

        def test_synthetic_replay(self):
            replay(ROOT / "experiments/brca")
            self.assertGreaterEqual(hostile_replay(ROOT / "experiments/brca"), 15)
