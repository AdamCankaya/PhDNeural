"""Private synthetic binary evaluation under the provisional A2 v1 rules."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass

import numpy as np
from sklearn.metrics import precision_recall_curve, roc_curve

from src.evaluation.brca_oof import A2_LABELS, A2_SPEC_SHA256, A2_VERSION, Run, validate_run


@dataclass(frozen=True)
class BinaryPolicy:
    endpoint_version: str
    class_labels: tuple[str, str]
    positive_column: int
    threshold: float
    resamples: int
    bootstrap_seed: int
    min_valid: int

    @classmethod
    def from_endpoint(cls, spec: dict) -> BinaryPolicy:
        """Read only supported A2 rules. Refuse silent changes to methods."""
        canonical = json.dumps(spec, sort_keys=True, separators=(",", ":"), allow_nan=False)
        if hashlib.sha256(canonical.encode()).hexdigest() != A2_SPEC_SHA256:
            raise ValueError("incomplete, changed or unsupported A2 specification")
        decision = spec["decision_rule"]
        ci = spec["confidence_interval"]
        policy = cls(spec["version"], tuple(spec["class_labels"]), decision["probability_column"],
                     decision["threshold"], ci["resamples"], ci["seed"], 1900)
        policy.check()
        return policy

    def check(self) -> None:
        if (
            self != BinaryPolicy(A2_VERSION, A2_LABELS, 1, 0.5, 2000, 492, 1900)
            or any(type(value) is not int for value in (
                self.positive_column, self.resamples, self.bootstrap_seed, self.min_valid
            ))
        ):
            raise ValueError("policy differs from the supported A2 specification")


DIRECTIONS = {
    "auroc": "maximize", "average_precision": "maximize", "sensitivity": "maximize",
    "specificity": "maximize", "positive_predictive_value": "maximize",
    "balanced_accuracy": "maximize", "brier_score": "minimize",
}


def _ratio(a, b):
    return np.divide(a, b, out=np.full_like(a, np.nan, dtype=float), where=b != 0)


def _scores(y, p, threshold, weights):
    """Vectorized participant multiplicities. Equal scores enter ROC and PR together."""
    hits = p >= threshold
    tp = weights[:, y & hits].sum(axis=1)
    tn = weights[:, ~y & ~hits].sum(axis=1)
    pos = weights[:, y].sum(axis=1)
    neg = weights.sum(axis=1) - pos
    sensitivity = _ratio(tp, pos)
    specificity = _ratio(tn, neg)
    order = np.argsort(-p)
    ends = np.r_[np.diff(p[order]) != 0, True]
    sorted_weights = weights[:, order]
    cum_pos = np.cumsum(sorted_weights * y[order], axis=1)[:, ends]
    cum_total = np.cumsum(sorted_weights, axis=1)[:, ends]
    # AUROC counts positive-negative pairs with half credit for ties.
    dneg = np.diff(cum_total - cum_pos, axis=1, prepend=0)
    dpos = np.diff(cum_pos, axis=1, prepend=0)
    concordance = (dneg * (cum_pos - 0.5 * dpos)).sum(axis=1)
    precision = np.nan_to_num(_ratio(cum_pos, cum_total), nan=0.0)
    return {
        "auroc": _ratio(concordance, pos * neg),
        "average_precision": _ratio((precision * dpos).sum(axis=1), pos),
        "sensitivity": sensitivity,
        "specificity": specificity,
        "positive_predictive_value": _ratio(tp, tp + neg - tn),
        "balanced_accuracy": (sensitivity + specificity) / 2,
        "brier_score": (weights * (p - y) ** 2).sum(axis=1) / len(y),
    }


def _number(x):
    return float(x) if np.isfinite(x) else None


def _point(y, p, threshold):
    scores = _scores(y, p, threshold, np.ones((1, len(y)), dtype=int))
    predicted = p >= threshold
    counts = np.bincount(2 * y.astype(int) + predicted, minlength=4).reshape(2, 2)
    if counts.sum() != len(y) or not counts.sum(axis=1).all():
        raise ValueError("unreconciled matrix or missing class")
    return {
        "metrics": {key: _number(v[0]) for key, v in scores.items()},
        "confusion_counts": counts.tolist(),
        "confusion_row_fractions": (counts / counts.sum(axis=1, keepdims=True)).tolist(),
    }


def _plots(y, p):
    fpr, tpr, _ = roc_curve(y, p, drop_intermediate=False)
    precision, recall, _ = precision_recall_curve(y, p)
    bins = np.minimum((p * 10).astype(int), 9)
    calibration = []
    for i in range(10):
        mask = bins == i
        if mask.any():
            calibration.append({
                "bin": i, "n": int(mask.sum()), "mean_probability": float(p[mask].mean()),
                "observed_fraction": float(y[mask].mean()),
            })
    return {"roc": {"fpr": fpr.tolist(), "tpr": tpr.tolist()},
            "precision_recall": {"precision": precision.tolist(), "recall": recall.tolist()},
            "calibration": calibration}


def _interval(samples, minimum):
    valid = samples[np.isfinite(samples)]
    return {
        "valid": len(valid), "undefined": len(samples) - len(valid),
        "bounds": np.quantile(valid, [0.025, 0.975]).tolist() if len(valid) >= minimum else None,
    }


def _bootstrap(y, probabilities, policy):
    rng = np.random.default_rng(policy.bootstrap_seed)
    draws = {model: {k: [] for k in DIRECTIONS}
             for model in ("elastic_net", "mlp", "mlp_minus_elastic_net")}
    for start in range(0, policy.resamples, 128):
        size = min(128, policy.resamples - start)
        indices = rng.integers(len(y), size=(size, len(y)))
        weights = np.zeros((size, len(y)), dtype=np.int64)
        np.add.at(weights, (np.arange(size)[:, None], indices), 1)
        scores = {
            name: _scores(y, p, policy.threshold, weights) for name, p in probabilities.items()
        }
        scores["mlp_minus_elastic_net"] = {
            key: scores["mlp"][key] - scores["elastic_net"][key] for key in DIRECTIONS
        }
        for model, metrics in scores.items():
            for key, values in metrics.items():
                draws[model][key].append(values)
    return {
        model: {k: _interval(np.concatenate(v), policy.min_valid) for k, v in metrics.items()}
        for model, metrics in draws.items()
    }


def _summary(y, probabilities, policy, pooled):
    result = {"n": len(y), "prevalence": float(y.mean())}
    for name, p in probabilities.items():
        result[name] = _point(y, p, policy.threshold)
        if pooled:
            result[name]["plots"] = _plots(y, p)
    delta = {}
    for key in DIRECTIONS:
        a = result["elastic_net"]["metrics"][key]
        b = result["mlp"]["metrics"][key]
        delta[key] = None if a is None or b is None else b - a
    result["mlp_minus_elastic_net"] = {"metrics": delta}
    if pooled:
        for name, intervals in _bootstrap(y, probabilities, policy).items():
            result[name]["intervals"] = intervals
    return result


def evaluate(run: Run, policy: BinaryPolicy) -> dict:
    """Return private, JSON-safe summaries without pooling model seeds."""
    validate_run(run)
    policy.check()
    design = run.design
    if (design.endpoint_version, design.class_labels) != (
        policy.endpoint_version, policy.class_labels
    ):
        raise ValueError("incompatible evaluation endpoint or class order")
    result = {
        "schema": "brca-c/0.2.0", "endpoint_sha256": A2_SPEC_SHA256, "run_id": run.run_id, "is_synthetic": True,
        "endpoint_version": design.endpoint_version, "split_version": design.split_version,
        "snapshot_id": design.snapshot_id, "revision": design.revision,
        "class_labels": list(policy.class_labels), "positive_column": policy.positive_column,
        "threshold": policy.threshold, "operator": ">=", "primary": "auroc",
        "directions": dict(DIRECTIONS), "split_seed": design.split_seed,
        "bootstrap": {"seed": policy.bootstrap_seed, "resamples": policy.resamples,
                      "min_valid": policy.min_valid, "level": 0.95, "unit": "participant",
                      "method": "paired conditional percentile"},
        "by_seed": [],
    }
    positive = policy.class_labels[policy.positive_column]
    for seed in design.model_seeds:
        entry = {"model_seed": seed, "folds": []}
        targets = []
        pooled = {"elastic_net": [], "mlp": []}
        blocks = sorted((b for b in run.blocks if b.model_seed == seed), key=lambda b: b.fold_id)
        for block in blocks:
            y = np.array([label == positive for _, label in design.validation[block.fold_id]])
            targets.append(y)
            predictions = {}
            for name in pooled:
                p = getattr(block.pair, name).probabilities[:, policy.positive_column]
                pooled[name].append(p)
                predictions[name] = p
            entry["folds"].append({"fold_id": block.fold_id, **_summary(y, predictions, policy, False)})
        entry["pooled"] = _summary(
            np.concatenate(targets), {k: np.concatenate(v) for k, v in pooled.items()}, policy, True
        )
        result["by_seed"].append(entry)
    return result
