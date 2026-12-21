"""Fixed CPU classifiers for synthetic, preprocessed BRCA development folds."""

from __future__ import annotations

import re
import warnings
from dataclasses import dataclass
from typing import Sequence

import numpy as np
import sklearn
import torch
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import log_loss
from threadpoolctl import threadpool_limits
from torch import nn


@dataclass(frozen=True)
class Fold:
    """Structural input from B. Use Fold(**development_fold.as_kwargs())."""

    X_train: np.ndarray
    X_valid: np.ndarray
    y_train: np.ndarray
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


@dataclass(frozen=True)
class Fit:
    """Private validation probabilities in the supplied row and class order."""

    probabilities: np.ndarray
    train_loss: float
    iterations: int


@dataclass(frozen=True)
class Pair:
    elastic_net: Fit
    mlp: Fit


def names(values: Sequence[str], field: str) -> tuple[str, ...]:
    if isinstance(values, (str, bytes)):
        raise ValueError(f"{field} must be a sequence")
    items = tuple(values)
    if not items or any(not isinstance(v, str) or not v.strip() or v != v.strip() for v in items):
        raise ValueError(f"invalid {field}")
    if len(items) != len(set(items)):
        raise ValueError(f"duplicate {field}")
    return items


def check_seed(seed: int) -> None:
    if type(seed) is not int or not 0 <= seed < 2**32:
        raise ValueError("expected explicit uint32 seed")


def validate_fold(fold: Fold) -> None:
    """Reject unsupported contracts before either model sees data."""
    if fold.is_synthetic is not True:
        raise ValueError("research execution disabled pending A2 and B acceptance")
    check_seed(fold.seed)
    if type(fold.fold_id) is not int or fold.fold_id < 0:
        raise ValueError("invalid fold index")
    for value in (fold.snapshot_id, fold.endpoint_version, fold.split_version):
        names([value], "fold provenance")
    labels = names(fold.class_labels, "class labels")
    features = names(fold.feature_names, "features")
    if len(labels) < 2:
        raise ValueError("need two or more classes")
    for feature in features:
        token = re.sub("[^a-z0-9]", "", feature.lower())
        if any(key in token for key in (
            "stage", "ajcc", "diagnosis", "outcome", "eventobserved", "treatment",
            "survival", "followup", "death", "vitalstatus", "sampletype", "target",
            "label", "participantid", "patientid", "caseid", "aliquotid",
        )):
            raise ValueError("forbidden feature")
    train = names(fold.train_participant_ids, "training participants")
    valid = names(fold.valid_participant_ids, "validation participants")
    if set(train).intersection(valid):
        raise ValueError("participant overlap")
    for x, y, participants in (
        (fold.X_train, fold.y_train, train),
        (fold.X_valid, fold.y_valid, valid),
    ):
        if not isinstance(x, np.ndarray) or x.dtype != np.float64 or x.shape != (
            len(participants), len(features)
        ) or not np.isfinite(x).all():
            raise ValueError("expected aligned finite numeric feature matrix")
        if not isinstance(y, np.ndarray) or y.dtype.kind != "U" or y.shape != (
            len(participants),
        ) or set(y.tolist()) != set(labels):
            raise ValueError("expected aligned Unicode labels with full class support")


def probabilities(values: np.ndarray, n: int, k: int) -> np.ndarray:
    p = np.asarray(values)
    if (
        p.shape != (n, k) or p.dtype.kind != "f" or not np.isfinite(p).all()
        or np.any((p < 0) | (p > 1))
        or not np.allclose(p.sum(axis=1), 1, atol=1e-8, rtol=0)
    ):
        raise ValueError("invalid class probabilities")
    return p


def _elastic_net(x: np.ndarray, y: np.ndarray, valid: np.ndarray, seed: int, k: int) -> Fit:
    # From sklearn 1.8 l1_ratio selects the penalty and penalty is deprecated.
    version = tuple(int(v) for v in sklearn.__version__.split(".")[:2])
    kwargs = {"penalty": "elasticnet"} if version < (1, 8) else {}
    kwargs.update({"alpha": 1.0} if version >= (1, 10) else {"C": 1.0})
    model = LogisticRegression(
        solver="saga", l1_ratio=0.5, tol=1e-4, max_iter=2000, random_state=seed,
        **kwargs,
    )
    with warnings.catch_warnings():
        warnings.simplefilter("error", ConvergenceWarning)
        model.fit(x, y)
    if not np.array_equal(model.classes_, np.arange(k)):
        raise ValueError("unexpected probability column order")
    loss = log_loss(y, probabilities(model.predict_proba(x), len(x), k))
    p = probabilities(model.predict_proba(valid), len(valid), k)
    return Fit(p, float(loss), int(model.n_iter_.max()))


def _mlp(x: np.ndarray, y: np.ndarray, valid: np.ndarray, seed: int, k: int) -> Fit:
    with torch.random.fork_rng(devices=[]):
        torch.random.default_generator.manual_seed(seed)
        model = nn.Sequential(
            nn.Linear(x.shape[1], 32, dtype=torch.float64, device="cpu"),
            nn.ReLU(),
            nn.Linear(32, k, dtype=torch.float64, device="cpu"),
        )
    optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
    inputs, target = torch.from_numpy(x), torch.from_numpy(y)
    epochs = 40
    for _ in range(epochs):
        optimizer.zero_grad()
        loss = nn.functional.cross_entropy(model(inputs), target)
        if not torch.isfinite(loss):
            raise ValueError("non-finite MLP loss")
        loss.backward()
        optimizer.step()
    model.eval()
    with torch.no_grad():
        loss = nn.functional.cross_entropy(model(inputs), target).item()
        p = torch.softmax(model(torch.from_numpy(valid)), dim=1).numpy()
    return Fit(probabilities(p, len(valid), k), loss, epochs)


def fit_pair(fold: Fold, *, model_seed: int) -> Pair:
    """Fresh fits. No early stopping, validation-dependent choices or test inputs."""
    validate_fold(fold)
    check_seed(model_seed)
    x = np.array(fold.X_train, dtype=np.float64, order="C", copy=True)
    index = {label: i for i, label in enumerate(fold.class_labels)}
    y = np.array([index[v] for v in fold.y_train], dtype=np.int64)
    valid = np.array(fold.X_valid, dtype=np.float64, order="C", copy=True)
    k = len(fold.class_labels)
    if not np.isfinite(x).all() or not np.isfinite(valid).all():
        raise ValueError("float64 conversion overflow")
    with threadpool_limits(limits=1):
        pair = Pair(
            _elastic_net(x, y, valid, model_seed, k),
            _mlp(x, y, valid, model_seed, k),
        )
    if not np.isfinite([pair.elastic_net.train_loss, pair.mlp.train_loss]).all():
        raise ValueError("non-finite training loss")
    return pair
