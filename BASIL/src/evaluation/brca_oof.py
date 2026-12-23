"""Paired out-of-fold inference on a separately specified synthetic development roster."""

from __future__ import annotations

import platform
import time
import tracemalloc
from dataclasses import asdict, dataclass, replace

import numpy as np
import sklearn
import torch

from src.models.brca_baselines import (
    Fold, Pair, check_seed, fit_pair, names, probabilities, validate_fold, validate_pair,
)


from src.models.brca_provenance import (
    A2_LABELS, A2_SPEC_SHA256, A2_VERSION, Private, _issue, digest, require_live, restrictions,
)


@dataclass(frozen=True)
class Design:
    """Private expectations supplied independently by B, in fold index order."""

    # Each fold lists its ordered validation (participant, class name) pairs.
    validation: tuple[tuple[tuple[str, str], ...], ...]
    feature_axes: tuple[tuple[str, ...], ...]
    class_labels: tuple[str, ...]
    model_seeds: tuple[int, ...]
    split_seed: int
    endpoint_version: str
    split_version: str
    snapshot_id: str
    revision: str
    is_synthetic: bool

    def roster(self) -> dict[str, str]:
        if self.is_synthetic is not True:
            raise ValueError("only synthetic development designs are supported")
        for v in (self.endpoint_version, self.split_version, self.snapshot_id, self.revision):
            names([v], "design provenance")
        check_seed(self.split_seed)
        for seed in self.model_seeds:
            check_seed(seed)
        if not self.model_seeds or len(set(self.model_seeds)) != len(self.model_seeds):
            raise ValueError("expected unique model seeds")
        if len(self.validation) < 2 or len(self.feature_axes) != len(self.validation):
            raise ValueError("missing folds or feature axes")
        labels = names(self.class_labels, "classes")
        if self.endpoint_version != A2_VERSION or labels != A2_LABELS:
            raise ValueError("expected provisional A2 version and binary class order")
        people = {}
        for rows, features in zip(self.validation, self.feature_axes):
            names(features, "features")
            if not isinstance(rows, tuple) or any(
                not isinstance(row, tuple) or len(row) != 2
                or not all(isinstance(v, str) for v in row) for row in rows
            ):
                raise ValueError("malformed validation roster")
            if set(y for _, y in rows) != set(labels):
                raise ValueError("missing validation class support")
            for key, label in rows:
                names([key], "participant")
                if key in people:
                    raise ValueError("repeated validation participant")
                people[key] = label
        return people


@dataclass(frozen=True, eq=False, repr=False)
class Block(Private):
    fold_id: int
    model_seed: int
    participant_ids: tuple[str, ...]
    pair: Pair
    lineage: dict


@dataclass(frozen=True, eq=False, repr=False)
class Run(Private):
    design: Design
    inputs: tuple[str, ...]
    blocks: tuple[Block, ...]
    run_id: str
    folds: tuple[Fold, ...]
    lineage: dict
    receipt: dict | None = None


def _check_folds(design: Design, folds: tuple[Fold, ...]) -> tuple[str, ...]:
    people = design.roster()
    if len(folds) != len(design.validation):
        raise ValueError("incomplete fold collection")
    hashes = []
    for i, fold in enumerate(folds):
        validate_fold(fold)
        if (
            fold.fold_id != i or fold.seed != design.split_seed
            or fold.feature_names != design.feature_axes[i]
            or fold.class_labels != design.class_labels
            or fold.endpoint_version != design.endpoint_version
            or fold.split_version != design.split_version
            or fold.snapshot_id != design.snapshot_id
        ):
            raise ValueError("incompatible fold provenance or axis")
        rows = tuple(zip(fold.valid_participant_ids, fold.y_valid))
        if rows != design.validation[i]:
            raise ValueError("misaligned validation roster")
        train = dict(zip(fold.train_participant_ids, fold.y_train))
        if set(train) != people.keys() - set(fold.valid_participant_ids) or any(
            people[key] != label for key, label in train.items()
        ):
            raise ValueError("misaligned training roster")
        hashes.append(digest(fold))
    _check_origins(tuple(f.evidence for f in folds))
    return tuple(hashes)


def _check_origins(evidence):
    identities = {
        digest((p.source, p.label_origin, p.snapshot_id, p.source_checksums, p.controls,
                p.endpoint_version, p.endpoint_sha256, p.split_version, p.partition_receipt,
                p.synthetic_record_count))
        for p in evidence
    }
    if len(identities) != 1 or any(
        p.endpoint_sha256 != A2_SPEC_SHA256 or p.endpoint_version != A2_VERSION
        or digest(p.controls) != digest(restrictions()) for p in evidence
    ):
        raise ValueError("mixed or incompatible development parents")


def _run_id(design, inputs, blocks):
    return digest((A2_SPEC_SHA256, design, inputs, blocks))


def validate_run(run: Run) -> None:
    """Verify every fold by seed against the private design before aggregation."""
    require_live(run, Run)
    design = run.design
    if _check_folds(design, run.folds) != run.inputs:
        raise ValueError("stale run inputs")
    design.roster()
    expected = {
        (i, seed) for i in range(len(design.validation)) for seed in design.model_seeds
    }
    if len(run.inputs) != len(design.validation) or len(run.blocks) != len(expected):
        raise ValueError("incomplete run")
    for b in run.blocks:
        key = (b.fold_id, b.model_seed)
        if key not in expected:
            raise ValueError("duplicate or unexpected fold and seed")
        expected.remove(key)
        require_live(b, Block)
        validate_pair(b.pair, run.folds[b.fold_id], b.model_seed)
        if b.participant_ids != tuple(p for p, _ in design.validation[b.fold_id]):
            raise ValueError("predictions out of order")
        for fit in (b.pair.elastic_net, b.pair.mlp):
            probabilities(fit.probabilities, len(b.participant_ids), len(design.class_labels))
            if not np.isfinite(fit.train_loss) or fit.train_loss < 0 or fit.iterations < 1:
                raise ValueError("invalid fit diagnostics")
    if run.run_id != _run_id(design, run.inputs, run.blocks):
        raise ValueError("run integrity mismatch")


def run_oof(design: Design, folds: tuple[Fold, ...]) -> Run:
    """Fit both baselines on all folds or raise. No partial results or caching."""
    inputs = _check_folds(design, folds)
    context = digest((design, inputs, A2_SPEC_SHA256))
    lineage = {
        **restrictions(), "endpoint_sha256": A2_SPEC_SHA256, "context_id": context,
        "parent_artifact_ids": inputs, "partition_receipt": folds[0].evidence.partition_receipt,
        "source": folds[0].evidence.source, "source_checksums": folds[0].evidence.source_checksums,
        "snapshot_id": design.snapshot_id, "endpoint_version": design.endpoint_version,
        "split_version": design.split_version, "label_origin": folds[0].evidence.label_origin,
        "synthetic_record_count": sum(len(r) for r in design.validation),
    }
    blocks = []
    for f in folds:
        for seed in design.model_seeds:
            pair = fit_pair(f, model_seed=seed)
            validate_pair(pair, f, seed)
            blocks.append(_issue(Block(
                f.fold_id, seed, f.valid_participant_ids, pair,
                {**lineage, "input_id": inputs[f.fold_id], "pair_id": digest(pair)},
            )))
    ordered = tuple(blocks)
    run = _issue(Run(design, inputs, ordered, _run_id(design, inputs, ordered), folds, lineage))
    validate_run(run)
    return run


def record_run(design: Design, folds: tuple[Fold, ...], *, attempt: int) -> Run:
    """Private in-memory diagnostics only. Never read or write a cache or checkpoint."""
    check_seed(attempt)
    verified_inputs = _check_folds(design, folds)
    if tracemalloc.is_tracing():
        raise RuntimeError("memory tracing already active")
    start = time.perf_counter()
    tracemalloc.start()
    try:
        run = run_oof(design, folds)
        receipt = {
            **run.lineage, "schema": "c-training/1", "attempt": attempt, "threads": 1,
            "run_id": run.run_id, "revision": design.revision,
            "python": platform.python_version(), "os": platform.platform(),
            "machine": platform.machine(), "processor": platform.processor(),
            "numpy": np.__version__, "sklearn": sklearn.__version__, "torch": torch.__version__,
            "fits": [
                {**fit.receipt, "loss": fit.train_loss, "iterations": fit.iterations}
                for block in run.blocks for fit in (block.pair.elastic_net, block.pair.mlp)
            ],
            "peak_python_bytes": tracemalloc.get_traced_memory()[1],
            "elapsed_seconds": time.perf_counter() - start,
        }
        return _issue(replace(run, receipt=receipt))
    except Exception as failure:
        # Only verified inputs reach this point. Preserve the original exception
        # and attach a private attempt record without exception text or predictions.
        failure.development_failure = {
            **restrictions(), "attempt": attempt, "failure": type(failure).__name__,
            "endpoint_sha256": A2_SPEC_SHA256, "design_sha256": digest(design),
            "parent_artifact_ids": verified_inputs, "elapsed_seconds": time.perf_counter() - start,
        }
        raise
    finally:
        tracemalloc.stop()
