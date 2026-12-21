"""Paired out-of-fold inference on a separately specified synthetic development roster."""

from __future__ import annotations

import hashlib
import json
import platform
import time
import tracemalloc
from dataclasses import asdict, dataclass
from pathlib import Path
from tempfile import NamedTemporaryFile

import numpy as np
import sklearn
import torch

from src.models.brca_baselines import (
    Fold, Pair, check_seed, fit_pair, names, probabilities, validate_fold,
)


# Canonical JSON of A's complete 2ba8906 endpoint.schema.json (sorted, compact).
A2_SPEC_SHA256 = "6dedba8fb17d604eb29285f6cd007cce52a47fb81f61dc47ba4cb88a27a1f0e9"
A2_LABELS = ("pN0", "pN1-3")
A2_VERSION = "1.0.0"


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


@dataclass(frozen=True)
class Block:
    fold_id: int
    model_seed: int
    participant_ids: tuple[str, ...]
    pair: Pair


@dataclass(frozen=True)
class Run:
    design: Design
    inputs: tuple[str, ...]
    blocks: tuple[Block, ...]
    run_id: str


def _digest(value) -> str:
    return hashlib.sha256(json.dumps(
        value, sort_keys=True, allow_nan=False, separators=(",", ":"),
        default=lambda a: a.tolist(),
    ).encode()).hexdigest()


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
        h = hashlib.sha256(_digest((
            fold.train_participant_ids, fold.y_train.tolist(),
            fold.valid_participant_ids, fold.y_valid.tolist(),
            fold.feature_names, fold.class_labels,
        )).encode())
        for x in (fold.X_train, fold.X_valid):
            h.update(np.ascontiguousarray(x).data)
        hashes.append(h.hexdigest())
    return tuple(hashes)


def _run_id(design, inputs, blocks):
    return _digest((A2_SPEC_SHA256, asdict(design), inputs, [asdict(b) for b in blocks]))


def validate_run(run: Run) -> None:
    """Verify every fold by seed against the private design before aggregation."""
    design = run.design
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
    blocks = tuple(
        Block(f.fold_id, seed, f.valid_participant_ids, fit_pair(f, model_seed=seed))
        for f in folds for seed in design.model_seeds
    )
    run = Run(design, inputs, blocks, _run_id(design, inputs, blocks))
    validate_run(run)
    return run


def _write_new(path: Path, record: dict) -> None:
    """Publish a complete JSON file without replacing an existing artifact."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        pending = Path(tmp.name)
    try:
        pending.write_text(json.dumps(record, allow_nan=False, sort_keys=True), encoding="utf8")
        path.hardlink_to(pending)
    finally:
        pending.unlink(missing_ok=True)


def record_run(design: Design, folds: tuple[Fold, ...], *, attempt: int) -> Run:
    """Write a private resource and diagnostics receipt. Run in a dedicated process."""
    check_seed(attempt)
    design.roster()
    if tracemalloc.is_tracing():
        raise RuntimeError("memory tracing already active")
    key = _digest(asdict(design))
    path = (Path(__file__).resolve().parents[2] / "data/tcga/brca-c/synthetic-v1"
            / key / f"{attempt}.json")
    if path.exists():
        raise FileExistsError("attempt already recorded")
    receipt = {
        "schema": 1, "endpoint_sha256": A2_SPEC_SHA256, "attempt": attempt, "design": asdict(design), "threads": 1,
        "python": platform.python_version(), "os": platform.platform(),
        "machine": platform.machine(), "processor": platform.processor(),
        "numpy": np.__version__, "sklearn": sklearn.__version__, "torch": torch.__version__,
    }
    start = time.perf_counter()
    failure = None
    tracemalloc.start()
    try:
        run = run_oof(design, folds)
        receipt.update(
            status="complete", run_id=run.run_id, inputs=run.inputs,
            fits=[
                dict(fold=b.fold_id, seed=b.model_seed, model=model,
                     loss=fit.train_loss, iterations=fit.iterations,
                     prediction_hash=_digest(fit.probabilities))
                for b in run.blocks
                for model, fit in (("elastic_net", b.pair.elastic_net), ("mlp", b.pair.mlp))
            ],
        )
        return run
    except Exception as exc:
        failure = exc
        receipt.update(status="failed", failure=type(exc).__name__)
        raise
    finally:
        receipt["peak_python_bytes"] = tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()
        receipt["elapsed_seconds"] = time.perf_counter() - start
        try:
            _write_new(path, receipt)
        except Exception as write_error:
            if failure is not None:
                raise failure from write_error
            raise
