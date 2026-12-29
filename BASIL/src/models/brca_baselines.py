"""Fixed CPU classifiers for synthetic, preprocessed BRCA development folds."""

from __future__ import annotations

import re
import warnings
from collections.abc import Sequence
from dataclasses import asdict, dataclass, replace

import numpy as np
import sklearn
import torch
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import log_loss
from threadpoolctl import threadpool_limits
from torch import nn

from src.models.brca_provenance import (
    A2_LABELS,
    A2_SPEC_SHA256,
    A2_VERSION,
    Parents,
    Private,
    _issue,
    digest,
    parents,
    require_live,
    restrictions,
    verify_endpoint,
)


@dataclass(frozen=True, eq=False, repr=False)
class Fold(Private):
    """Only verified adapters or closed unit controls may issue a usable fold."""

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
    evidence: Parents | None = None


@dataclass(frozen=True, eq=False, repr=False)
class Fit(Private):
    """Private validation probabilities in the supplied row and class order."""

    probabilities: np.ndarray
    train_loss: float
    iterations: int
    receipt: dict


@dataclass(frozen=True, eq=False, repr=False)
class Pair(Private):
    elastic_net: Fit
    mlp: Fit


def synthetic_controls(spec: dict, *, baseline_classes: int | None = None,
                       perturb_validation: bool = False) -> tuple[Fold, ...]:
    """Generate closed, independent unit controls. There is no data argument or fallback."""
    verify_endpoint(spec, A2_SPEC_SHA256)
    if type(perturb_validation) is not bool:
        raise ValueError("invalid control")
    if baseline_classes is not None:
        if type(baseline_classes) is not int or baseline_classes not in (2, 3, 4):
            raise ValueError("invalid control classes")
        k = baseline_classes
        labels = ("zeta", "alpha", "delta", "beta")[:k]
        groups = (tuple(f"fake-valid-{i}" for i in range(k)),
                  tuple(f"fake-train-{i}" for i in range(4 * k)))
        values = (np.eye(k) * (17 if perturb_validation else 1), np.tile(np.eye(k), (4, 1)))
        targets = (np.array(labels[::-1] if perturb_validation else labels), np.tile(labels, 4))
        axes = (tuple(f"gene-{i}" for i in range(k)),)
    else:
        if perturb_validation:
            raise ValueError("validation perturbation is a C1-only control")
        labels = A2_LABELS
        groups = tuple(tuple(f"synthetic-{i}-{j}" for j in range(4)) for i in range(2))
        values = tuple(np.tile([[3., 0.], [0., 2.]], (2, 1)) for _ in groups)
        targets = tuple(np.array([labels[0], labels[1], labels[0], labels[1]]) for _ in groups)
        axes = (("toy-a", "toy-b"), ("toy-a",))
    mapping = tuple((key, f"fixture-person-{key}") for group in groups for key in group)
    snapshot = digest(("c-controls/1", mapping, targets, values))
    receipt = digest(("synthetic-split", 42, snapshot, groups))
    result = []
    for i, features in enumerate(axes):
        fold = Fold(
            values[1-i][:, :len(features)].copy(), values[i][:, :len(features)].copy(),
            targets[1-i], targets[i], groups[1-i], groups[i], features, labels,
            i, 42, A2_VERSION, "synthetic-split", snapshot, True,
        )
        evidence = parents(
            fold, source="independent C unit controls/1", label_origin="hand-authored fixture",
            checksums=(snapshot,), receipt=receipt, mapping=mapping,
            transform=digest(("fixed column projection/1", features, groups[1-i])),
        )
        result.append(_issue(replace(fold, evidence=evidence)))
    return tuple(result)


def _training(fold, model_seed, name, configuration):
    return {
        **restrictions(), "model": name, "configuration": configuration,
        "model_seed": model_seed, "parents": asdict(fold.evidence),
        "input_id": digest(fold), "participant_order": digest(fold.valid_participant_ids),
        "class_labels": fold.class_labels,
    }


def _prediction(model, parameters, p, loss, iterations):
    if (not np.isfinite(loss) or loss < 0 or isinstance(iterations, bool)
            or not isinstance(iterations, (int, np.integer)) or iterations < 1):
        raise ValueError("invalid training loss or iteration count")
    receipt = model.brca_training
    receipt["model_sha256"] = digest((receipt, parameters))
    receipt["predictions_sha256"] = digest((receipt["model_sha256"], p))
    return _issue(Fit(p, float(loss), int(iterations), receipt))


def validate_pair(pair: Pair, fold: Fold, model_seed: int) -> None:
    validate_fold(fold)
    require_live(pair, Pair)
    for name in ("elastic_net", "mlp"):
        fit = getattr(pair, name)
        require_live(fit, Fit)
        if (fit.receipt["input_id"] != digest(fold) or fit.receipt["model"] != name
                or fit.receipt["model_seed"] != model_seed):
            raise ValueError("prediction from another fold, model or seed")
        probabilities(fit.probabilities, len(fold.y_valid), len(fold.class_labels))
        if (not np.isfinite(fit.train_loss) or fit.train_loss < 0
                or type(fit.iterations) is not int or fit.iterations < 1):
            raise ValueError("invalid fit diagnostics")


def names(values: Sequence[str], field: str) -> tuple[str, ...]:
    if isinstance(values, (str, bytes)):
        raise ValueError(f"{field} must be a sequence")  # noqa: TRY004 - contract violation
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
    if type(fold) is not Fold or fold.is_synthetic is not True:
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
    require_live(fold, Fold)


def probabilities(values: np.ndarray, n: int, k: int) -> np.ndarray:
    p = np.asarray(values)
    if (
        p.shape != (n, k) or p.dtype.kind != "f" or not np.isfinite(p).all()
        or np.any((p < 0) | (p > 1))
        or not np.allclose(p.sum(axis=1), 1, atol=1e-8, rtol=0)
    ):
        raise ValueError("invalid class probabilities")
    return p


def _elastic_net(x: np.ndarray, y: np.ndarray, valid: np.ndarray, seed: int, k: int, fold: Fold) -> Fit:
    # From sklearn 1.8 l1_ratio selects the penalty and penalty is deprecated.
    version = tuple(int(v) for v in sklearn.__version__.split(".")[:2])
    kwargs = {"penalty": "elasticnet"} if version < (1, 8) else {}
    kwargs.update({"alpha": 1.0} if version >= (1, 10) else {"C": 1.0})
    model = LogisticRegression(
        solver="saga", l1_ratio=0.5, tol=1e-4, max_iter=2000, random_state=seed,
        **kwargs,
    )
    model.brca_training = _training(fold, seed, "elastic_net", {
        "recipe": "elastic-net/1", "solver": model.solver, "l1_ratio": model.l1_ratio,
        "C": 1.0, "tol": model.tol, "max_iter": model.max_iter,
        "regularization_argument": "alpha" if "alpha" in kwargs else "C",
        "fit_intercept": model.fit_intercept,
    })
    with warnings.catch_warnings():
        warnings.simplefilter("error", ConvergenceWarning)
        model.fit(x, y)
    if not np.array_equal(model.classes_, np.arange(k)):
        raise ValueError("unexpected probability column order")
    loss = log_loss(y, probabilities(model.predict_proba(x), len(x), k))
    p = probabilities(model.predict_proba(valid), len(valid), k)
    return _prediction(model, (model.coef_, model.intercept_), p, loss, model.n_iter_.max())


def _mlp(x: np.ndarray, y: np.ndarray, valid: np.ndarray, seed: int, k: int, fold: Fold) -> Fit:
    with torch.random.fork_rng(devices=[]):
        torch.random.default_generator.manual_seed(seed)
        model = nn.Sequential(
            nn.Linear(x.shape[1], 32, dtype=torch.float64, device="cpu"),
            nn.ReLU(),
            nn.Linear(32, k, dtype=torch.float64, device="cpu"),
        )
    epochs = 40
    optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
    model.brca_training = _training(fold, seed, "mlp", {
        "recipe": "fixed-mlp/1", "hidden": model[0].out_features, "activation": "relu",
        "epochs": epochs, "optimizer": "Adam", "lr": optimizer.defaults["lr"],
        "batch_size": len(y), "loss": "cross_entropy", "initialization": "torch.nn.Linear",
    })
    inputs, target = torch.from_numpy(x), torch.from_numpy(y)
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
    state = {key: v.numpy() for key, v in model.state_dict().items()}
    return _prediction(model, state, probabilities(p, len(valid), k), loss, epochs)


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
            _elastic_net(x, y, valid, model_seed, k, fold),
            _mlp(x, y, valid, model_seed, k, fold),
        )
    _issue(pair)
    validate_pair(pair, fold, model_seed)
    return pair
