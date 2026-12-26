"""Training-only fold transformations and the B-to-C development adapter."""
from __future__ import annotations

from collections import Counter
from collections.abc import Mapping
from dataclasses import dataclass, fields
from typing import Literal

import numpy as np

from ..adapters.brca.research_loader import Observation, Schema
from ..adapters.brca.validation import identifier, names, value_for
from ..splitting.brca import Development
from ..adapters.brca.b_provenance import (
    Ephemeral, Lineage, _issue, evidence_for, fingerprint,
)
from ..splitting.private_archive import SyntheticArchive, digest, require_memory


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
class DevelopmentFold(Ephemeral):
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

    lineage: Lineage

    def as_kwargs(self) -> Mapping:
        """Read-only C argument view. Only the verified bridge can establish parentage."""
        evidence_for(self)
        return FoldInputs(self)


class FoldInputs(Ephemeral, Mapping):
    """Keep lineage on the view while preserving C's named model arguments."""

    def __init__(self, payload: DevelopmentFold):
        self._payload = payload

    @property
    def lineage(self):
        return evidence_for(self._payload)

    def __getitem__(self, key):
        evidence_for(self._payload)
        if key not in tuple(iter(self)):
            raise KeyError(key)
        return getattr(self._payload, key)

    def __iter__(self):
        return (f.name for f in fields(self._payload) if f.name != "lineage")

    def __len__(self):
        return len(fields(self._payload)) - 1

    def __repr__(self):
        return f"<B fold inputs · {self.lineage.warning}>"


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
class Fitted(Ephemeral):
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
    development_lineage: Lineage
    lineage: Lineage

    def transform(self, development: Development, part: Literal["train", "valid"]) -> np.ndarray:
        if (type(development) is not Development or evidence_for(self) != self.lineage
                or evidence_for(development) != self.development_lineage):
            raise ValueError("unverified training or transformation parent")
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
        return _array(result, self, rows, part)

    def payload(self, development: Development) -> DevelopmentFold:
        train, valid = development.partition(self.fold_id)
        arrays = (self.transform(development, "train"),
                  _array(np.asarray([r.label for r in train], dtype=str), self, train, "train-label"),
                  self.transform(development, "valid"),
                  _array(np.asarray([r.label for r in valid], dtype=str), self, valid, "valid-label"))
        parents = tuple(fingerprint(evidence_for(array)) for array in arrays)
        lineage = Lineage(self.schema.origin, self.split_version, len(train) + len(valid),
                          (development.receipt, fingerprint(self), *parents), "B-to-C/1.0.0")
        payload = DevelopmentFold(
            *arrays,
            self.train_participant_ids, tuple(r.case_id for r in valid), self.feature_names,
            self.schema.class_labels, self.fold_id, self.seed, self.schema.endpoint_version,
            self.split_version, self.schema.snapshot_id, self.schema.is_synthetic, lineage,
        )
        return _issue(payload, lineage)

    def save(self, directory: SyntheticArchive):
        """Record a verified state fingerprint for same-session deterministic replay."""
        require_memory(directory)._state(self, save=True)


def _array(values, fitted, rows, role):
    # Immutable backing storage prevents re-enabling NumPy writes on the array.
    result = np.frombuffer(values.tobytes(), dtype=values.dtype).reshape(values.shape)
    lineage = Lineage(fitted.schema.origin, fitted.split_version, len(rows),
                      (fingerprint(fitted), fingerprint(rows), fingerprint(result)), role)
    return _issue(result, lineage)


def fit(development: Development, fold_id: int, options: Options, *,
        train_participant_ids: tuple[str, ...]) -> Fitted:
    """Fit only the manifest-selected training rows. Require independent membership assertion."""
    if type(development) is not Development or type(options) is not Options:
        raise ValueError("trusted development projection and explicit options required")
    evidence_for(development)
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
    lineage = Lineage(schema.origin, development.policy.split_version, len(train),
                      (development.receipt, fingerprint(development.lineage), fingerprint(train),
                       fingerprint(options), fingerprint(fold_id)), "training-only-fit/1")
    state = Fitted(schema, development.membership, development.policy.split_version,
                  fold_id, development.policy.seed, options, expected, _training_hash(train),
                  columns, tuple(keep), tuple(axis[j] for j in keep),
                  tuple(means.tolist()), tuple(scales.tolist()), development.lineage, lineage)
    return _issue(state, lineage)


def restore(directory: SyntheticArchive, development: Development, fold_id: int, options: Options) -> Fitted:
    """Rebuild only from authenticated training rows and compare the original cache."""
    store = require_memory(directory)
    if type(development) is not Development or store._development is not development:
        raise ValueError("unverified development cache")
    train, _ = development.partition(fold_id)
    state = fit(development, fold_id, options, train_participant_ids=tuple(r.case_id for r in train))
    store._state(state, save=False)
    return state


def verify_payload(development: Development, receipt: str, fitted: Fitted,
                   payload: DevelopmentFold) -> Lineage:
    """Independent B replay entry point before handing verified inputs to C."""
    if (type(development) is not Development or type(fitted) is not Fitted
            or type(payload) is not DevelopmentFold or type(receipt) is not str
            or receipt != development.receipt):
        raise ValueError("unverified fold receipt or legacy inputs")
    evidence_for(payload)
    evidence_for(fitted)
    # A byte-identical copy has the same digest, but lacks the issued array evidence.
    arrays = (payload.X_train, payload.y_train, payload.X_valid, payload.y_valid)
    parents = tuple(fingerprint(evidence_for(array)) for array in arrays)
    if payload.lineage.parent_artifact_ids != (receipt, fingerprint(fitted), *parents):
        raise ValueError("incompatible fold parents")
    train, _ = development.partition(payload.fold_id)
    fresh = fit(development, payload.fold_id, fitted.options,
                train_participant_ids=tuple(row.case_id for row in train))
    if (fingerprint(fresh) != fingerprint(fitted)
            or fingerprint(fresh.payload(development)) != fingerprint(payload)):
        raise ValueError("incompatible payload or transformation")
    return payload.lineage
