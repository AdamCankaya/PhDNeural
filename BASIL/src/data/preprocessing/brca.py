"""Training-only fold transformations and the B-to-C development adapter."""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, fields
from pathlib import Path
from typing import Literal

import numpy as np

from ..adapters.brca.research_loader import Observation, Schema
from ..adapters.brca.validation import identifier, names, value_for
from ..splitting.brca import Development
from ..splitting.private_archive import digest, location, publish, verify


@dataclass(frozen=True)
class Options:
    impute: str = "error"
    all_missing: str = "error"
    unknown: str = "error"
    max_missing: float = 1.0
    min_variance: float = 0.0
    top_k: int | None = None
    standardize: bool = False
    normalize_l2: bool = False
    batch_column: str | None = None

    def __post_init__(self):
        if (self.impute not in ("error", "mean", "median")
                or self.all_missing not in ("error", "drop")
                or self.unknown not in ("error", "ignore")):
            raise ValueError("unsupported missing or unknown policy")
        if self.top_k is not None and (type(self.top_k) is not int or self.top_k < 1):
            raise ValueError("invalid feature limit")
        if type(self.standardize) is not bool or type(self.normalize_l2) is not bool:
            raise ValueError("invalid scaling option")
        for x in (self.max_missing, self.min_variance):
            if type(x) not in (int, float) or not np.isfinite(x) or x < 0:
                raise ValueError("invalid filter threshold")
        if self.max_missing > 1:
            raise ValueError("expected a missing fraction")
        if self.batch_column is not None:
            identifier(self.batch_column)


@dataclass(frozen=True)
class Column:
    index: int
    fill: float | str | None
    # A nonempty tuple denotes a categorical input with one column per level.
    levels: tuple[str, ...]
    offsets: tuple[tuple[str, float], ...]


@dataclass(frozen=True)
class DevelopmentFold:
    X_train: np.ndarray
    y_train: np.ndarray
    X_valid: np.ndarray
    y_valid: np.ndarray
    train_participant_ids: tuple[str, ...]
    valid_participant_ids: tuple[str, ...]
    feature_names: tuple[str, ...]
    class_labels: tuple[str, ...]
    fold_id: int
    seed: int
    endpoint_version: str
    split_version: str
    snapshot_id: str
    is_synthetic: bool

    def as_kwargs(self) -> dict:
        return {f.name: getattr(self, f.name) for f in fields(self)}


def _check_rows(rows, schema):
    if not rows:
        raise ValueError("empty partition")
    for row in rows:
        if len(row.values) != len(schema.columns):
            raise ValueError("incompatible feature dimensions")
        for value, (_, kind) in zip(row.values, schema.columns):
            value_for(value, kind)


def _batches(rows, schema, options):
    if options.batch_column is None:
        return ()
    try:
        index = schema.columns.index((options.batch_column, "categorical"))
    except ValueError:
        raise ValueError("batch must be a declared categorical column") from None
    return tuple(identifier(row.values[index]) for row in rows)


def _learn_columns(rows, schema, options):
    columns, axis = [], []
    batches = _batches(rows, schema, options)
    for index, (name, kind) in enumerate(schema.columns):
        if name == options.batch_column:
            continue
        values = [row.values[index] for row in rows]
        present = [x for x in values if x is not None]
        if not present:
            if options.all_missing == "error":
                raise ValueError("all-missing training feature")
            continue
        if (len(values) - len(present)) / len(values) > options.max_missing:
            continue
        fill, levels, offsets = None, (), ()
        if kind == "numeric":
            if options.impute != "error":
                stat = np.mean if options.impute == "mean" else np.median
                fill = float(stat(present))
            if batches:
                numbers = _filled(values, fill)
                center = float(np.mean(numbers))
                offsets = tuple((b, float(np.mean([x for x, key in zip(numbers, batches)
                                                   if key == b])) - center)
                                for b in sorted(set(batches)))
            axis.append(name)
        else:
            frequencies = Counter(present)
            levels = tuple(sorted(frequencies))
            if options.impute != "error":
                fill = max(levels, key=frequencies.get)
            axis.extend(f"{name}={level}" for level in levels)
        columns.append(Column(index, fill, levels, offsets))
    return tuple(columns), names(axis)


def _filled(values, fill):
    if fill is None and None in values:
        raise ValueError("missing retained value without fitted imputation")
    return [fill if value is None else value for value in values]


def _matrix(rows, schema, options, columns):
    batches = _batches(rows, schema, options)
    parts = []
    for column in columns:
        values = _filled([r.values[column.index] for r in rows], column.fill)
        if column.levels:
            if options.unknown == "error" and set(values).difference(column.levels):
                raise ValueError("unseen category")
            for level in column.levels:
                parts.append(np.asarray([v == level for v in values], dtype=np.float64))
        else:
            numbers = np.asarray(values, dtype=np.float64)
            if batches:
                offsets = dict(column.offsets)
                if set(batches).difference(offsets):
                    raise ValueError("unseen batch")
                numbers -= np.asarray([offsets[key] for key in batches])
            parts.append(numbers)
    matrix = np.column_stack(parts)
    if not np.isfinite(matrix).all():
        raise ValueError("non-finite features")
    return matrix


def _training_hash(rows: tuple[Observation, ...]):
    return digest([digest(row.values) for row in rows])


@dataclass(frozen=True)
class Fitted:
    schema: Schema
    membership: str
    split_version: str
    fold_id: int
    seed: int
    options: Options
    train_participant_ids: tuple[str, ...]
    training_hash: str
    columns: tuple[Column, ...]
    selected: tuple[int, ...]
    feature_names: tuple[str, ...]
    means: tuple[float, ...]
    scales: tuple[float, ...]

    def transform(self, development: Development, part: Literal["train", "valid"]) -> np.ndarray:
        if part not in ("train", "valid"):
            raise ValueError("only training and validation transformations are permitted")
        if self.membership != development.membership or self.schema != development.schema:
            raise ValueError("incompatible development split")
        train, valid = development.partition(self.fold_id)
        if (self.train_participant_ids != tuple(row.case_id for row in train)
                or self.training_hash != _training_hash(train)):
            raise ValueError("incompatible training rows")
        rows = train if part == "train" else valid
        _check_rows(rows, self.schema)
        with np.errstate(over="raise", invalid="raise", divide="raise"):
            matrix = _matrix(rows, self.schema, self.options, self.columns)[:, self.selected]
            result = (matrix - self.means) / self.scales
            if self.options.normalize_l2:
                norms = np.linalg.norm(result, axis=1, keepdims=True)
                result /= np.where(norms == 0, 1., norms)
        if result.shape != (len(rows), len(self.feature_names)) or not np.isfinite(result).all():
            raise ValueError("invalid transformed matrix")
        return result

    def payload(self, development: Development) -> DevelopmentFold:
        train, valid = development.partition(self.fold_id)
        return DevelopmentFold(
            self.transform(development, "train"), np.asarray([r.label for r in train], dtype=str),
            self.transform(development, "valid"), np.asarray([r.label for r in valid], dtype=str),
            self.train_participant_ids, tuple(r.case_id for r in valid), self.feature_names,
            self.schema.class_labels, self.fold_id, self.seed, self.schema.endpoint_version,
            self.split_version, self.schema.snapshot_id, self.schema.is_synthetic,
        )

    def _artifact(self):
        state = asdict(self)
        return {"version": "brca-fitted/1", "state": state, "sha256": digest(state)}

    def save(self, directory: Path):
        path = location(directory, self.schema.is_synthetic, f"fit-{self.fold_id}.json")
        publish(path, self._artifact())


def fit(development: Development, fold_id: int, options: Options, *,
        train_participant_ids: tuple[str, ...]) -> Fitted:
    """Fit only the manifest-selected training rows. Require independent membership assertion."""
    train, _ = development.partition(fold_id)
    expected = tuple(r.case_id for r in train)
    if names(train_participant_ids) != expected:
        raise ValueError("training membership or order mismatch")
    schema = development.schema
    _check_rows(train, schema)
    with np.errstate(over="raise", invalid="raise", divide="raise"):
        columns, axis = _learn_columns(train, schema, options)
        matrix = _matrix(train, schema, options, columns)
        variances = matrix.var(axis=0)
        keep = [j for j, variance in enumerate(variances) if variance >= options.min_variance]
        if options.top_k is not None:
            if len(keep) < options.top_k:
                raise ValueError("requested feature count exceeds eligible axis")
            keep = sorted(keep, key=lambda j: (-variances[j], j))[:options.top_k]
        if not keep:
            raise ValueError("no eligible features")
        selected = matrix[:, keep]
        means, scales = np.zeros(len(keep)), np.ones(len(keep))
        if options.standardize:
            means = selected.mean(axis=0)
            scales = selected.std(axis=0)
            scales[scales == 0] = 1.
    return Fitted(schema, development.membership, development.policy.split_version,
                  fold_id, development.policy.seed, options, expected, _training_hash(train),
                  columns, tuple(keep), tuple(axis[j] for j in keep),
                  tuple(means.tolist()), tuple(scales.tolist()))


def restore(directory: Path, development: Development, fold_id: int, options: Options) -> Fitted:
    """Rebuild from training data and require byte-identical state before reuse."""
    path = location(directory, development.schema.is_synthetic, f"fit-{fold_id}.json")
    train, _ = development.partition(fold_id)
    state = fit(development, fold_id, options, train_participant_ids=tuple(r.case_id for r in train))
    verify(path, state._artifact())
    return state
