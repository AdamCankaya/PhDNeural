"""Private synthetic binary evaluation under the provisional A2 v1 rules."""

from __future__ import annotations

import sys
import time
from dataclasses import dataclass
from types import MappingProxyType

import numpy as np
from sklearn.metrics import precision_recall_curve, roc_curve
from src.evaluation.brca_oof import Run, record_run, validate_run
from src.models.brca_provenance import (
    A2_LABELS,
    A2_SPEC_SHA256,
    A2_VERSION,
    Private,
    _issue,
    digest,
    reject_release,
    require_live,
    restrictions,
    verify_endpoint,
)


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
        verify_endpoint(spec, A2_SPEC_SHA256)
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
        # Full support is mandatory for observed folds. Only PPV can lack a denominator.
        "undefined_reasons": ({} if predicted.any() else {
            "positive_predictive_value": "no positive calls",
        }),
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
    result["mlp_minus_elastic_net"] = {
        "metrics": delta,
        "undefined_reasons": {
            key: "undefined paired model estimate" for key, value in delta.items() if value is None
        },
    }
    if pooled:
        for name, intervals in _bootstrap(y, probabilities, policy).items():
            result[name]["intervals"] = intervals
    return result


def _freeze(value):
    if type(value) is dict:
        return MappingProxyType({key: _freeze(v) for key, v in value.items()})
    if type(value) in (list, tuple):
        return tuple(_freeze(v) for v in value)
    return value


class PrivateSummary(Private):
    """Read-only development view. No bulk export, serialization or cache import."""

    def __init__(self, run, values):
        self.__run = run
        self.__values = _freeze(values)
        self.__digest = digest(values)

    def __getitem__(self, key):
        validate_run(self.__run)
        return self.__values[key]

    def __eq__(self, other):
        if type(other) is not PrivateSummary:
            return False
        validate_run(self.__run)
        validate_run(other.__run)
        return self.__values == other.__values and self.__digest == other.__digest

    def _verified_id(self, run, policy):
        if self.__run is not run or self != evaluate(run, policy):
            raise ValueError("altered summary or incompatible live run")
        return self.__digest


def evaluate(run: Run, policy: BinaryPolicy, *, purpose="development_only") -> PrivateSummary:
    """Score development only. All release and research paths fail closed."""
    if purpose != "development_only":
        reject_release()
    validate_run(run)
    policy.check()
    design = run.design
    if (design.endpoint_version, design.class_labels) != (
        policy.endpoint_version, policy.class_labels
    ):
        raise ValueError("incompatible evaluation endpoint or class order")
    result = {
        **run.lineage, "schema": "brca-c/1.0.0", "endpoint_sha256": A2_SPEC_SHA256, "run_id": run.run_id, "is_synthetic": True,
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
            for name, chunks in pooled.items():
                p = getattr(block.pair, name).probabilities[:, policy.positive_column]
                chunks.append(p)
                predictions[name] = p
            summary = _summary(y, predictions, policy, False)
            _mark(summary, run, seed, [digest(block)])
            entry["folds"].append({"fold_id": block.fold_id, **summary})
        entry["pooled"] = _summary(
            np.concatenate(targets), {k: np.concatenate(v) for k, v in pooled.items()}, policy, True
        )
        _mark(entry["pooled"], run, seed, [digest(b) for b in blocks])
        result["by_seed"].append(entry)
    return PrivateSummary(run, result)


def _mark(summary, run, seed, parents):
    tag = {**restrictions(), "run_id": run.run_id, "model_seed": seed,
           "parent_artifact_ids": parents, "endpoint_sha256": A2_SPEC_SHA256}
    summary["provenance"] = tag
    for name in ("elastic_net", "mlp", "mlp_minus_elastic_net"):
        item = summary[name]
        item["provenance"] = tag
        if "plots" in item:
            item["plots"]["provenance"] = tag
        for interval in item.get("intervals", {}).values():
            interval["provenance"] = tag
            if interval["bounds"] is None:
                interval["withheld_reason"] = "fewer than 1900 valid paired participant draws"


def verify_summary(run: Run, policy: BinaryPolicy, summary: PrivateSummary) -> None:
    """Recompute against the live private run. No dictionary or cache import."""
    if type(summary) is not PrivateSummary:
        raise ValueError("unverified development summary")
    summary._verified_id(run, policy)


def report_metadata(run: Run, policy: BinaryPolicy, summary: PrivateSummary, *,
                    purpose="development_only") -> dict:
    """The only exportable projection. No scores, plots or participant identifiers."""
    if purpose != "development_only":
        reject_release()
    if type(summary) is not PrivateSummary:
        raise ValueError("unverified development summary")
    identity = summary._verified_id(run, policy)
    return {**restrictions(), "run_id": run.run_id, "endpoint_sha256": A2_SPEC_SHA256,
            "parent_artifact_ids": [identity], "schema": "c-development-metadata/1"}


def verify_metadata(run, policy, summary, candidate):
    if type(candidate) is not dict or digest(candidate) != digest(report_metadata(run, policy, summary)):
        raise ValueError("incompatible or promoted metadata")


def _within_fold(entry):
    """Descriptive only. Weight each same-fit positive-negative pair equally."""
    pairs = 0
    twice_correct = {"elastic_net": 0, "mlp": 0}
    if not entry["folds"]:
        raise ValueError("missing diagnostic folds")
    for fold in entry["folds"]:
        negatives, positives = map(sum, fold["elastic_net"]["confusion_counts"])
        if (negatives, positives) != tuple(map(sum, fold["mlp"]["confusion_counts"])):
            raise ValueError("inconsistent paired class support")
        weight = positives * negatives
        if min(negatives, positives) <= 0:
            raise ValueError("missing diagnostic class support")
        pairs += weight
        for name in twice_correct:
            # AUROC awards half credit for ties. Recover integer half-pair counts
            # before summing so an exact tie cannot become a directional change.
            auroc = fold[name]["metrics"]["auroc"]
            if auroc is None or not 0 <= auroc <= 1:
                raise ValueError("invalid diagnostic AUROC")
            twice_correct[name] += round(2 * weight * auroc)
    weighted = {k: v / (2 * pairs) for k, v in twice_correct.items()}
    contrast = (twice_correct["mlp"] - twice_correct["elastic_net"]) / (2 * pairs)
    pooled = entry["pooled"]["mlp_minus_elastic_net"]["metrics"]["auroc"]
    if pooled is None or not -1 <= pooled <= 1:
        raise ValueError("missing pooled diagnostic support")
    if pooled == 0 and contrast == 0:
        relationship = "double_tie"
    elif pooled == 0:
        relationship = "pooled_only_tie"
    elif contrast == 0:
        relationship = "within_fold_only_tie"
    elif (pooled < 0) != (contrast < 0):
        relationship = "reversal"
    else:
        relationship = "agreement"
    return {
        **dict(entry["pooled"]["provenance"]), "same_fold_pairs": pairs, **weighted,
        "mlp_minus_elastic_net": contrast, "pooled_contrast": pooled,
        "relationship": relationship,
        "unstable": pooled * contrast <= 0, "diagnostic_only": True,
    }


@dataclass(frozen=True, eq=False, repr=False)
class Completion(Private):
    """Live, private evidence. A training receipt alone cannot satisfy this type."""

    lineage: dict
    training_sha256: str
    summary_sha256: str
    within_fold_auroc: tuple[dict, ...]
    elapsed_seconds: float
    peak_process_bytes: int


def _process_peak():
    """Process lifetime working set high-water mark, including native libraries."""
    if sys.platform == "win32":
        import ctypes
        from ctypes import wintypes

        class Counters(ctypes.Structure):
            _fields_ = [
                ("cb", wintypes.DWORD), ("page_faults", wintypes.DWORD),
                ("peak_working_set", ctypes.c_size_t), ("remaining", ctypes.c_size_t * 7),
            ]

        counters = Counters()
        counters.cb = ctypes.sizeof(counters)
        current = ctypes.windll.kernel32.GetCurrentProcess
        current.restype = wintypes.HANDLE
        read = ctypes.windll.psapi.GetProcessMemoryInfo
        read.argtypes = [wintypes.HANDLE, ctypes.POINTER(Counters), wintypes.DWORD]
        if not read(current(), ctypes.byref(counters), counters.cb):
            raise ctypes.WinError()
        return counters.peak_working_set

    import resource

    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return int(peak if sys.platform == "darwin" else peak * 1024)


def _completion_lineage(run):
    if run.receipt is None or run.receipt.get("stage") != "training_only":
        raise ValueError("missing training receipt")
    return {
        **run.lineage, "schema": "c-completion/1", "run_id": run.run_id,
        "attempt": run.receipt["attempt"], "stage": "verified_evaluation", "completed": True,
    }


def record_experiment(design, folds, policy, *, attempt: int):
    """Run a complete synthetic development attempt. No files, cache or retry."""
    start = time.perf_counter()
    stage = "preflight"
    run = None
    try:
        if type(policy) is not BinaryPolicy:
            raise ValueError("unsupported evaluation policy")
        policy.check()
        stage = "training"
        run = record_run(design, folds, attempt=attempt)
        stage = "evaluation"
        summary = evaluate(run, policy)
        identity = report_metadata(run, policy, summary)["parent_artifact_ids"][0]
        diagnostics = tuple(_within_fold(entry) for entry in summary["by_seed"])
        peak = _process_peak()
        if peak <= 0:
            raise RuntimeError("missing process memory evidence")
        receipt = Completion(
            _completion_lineage(run), digest(run.receipt), identity, diagnostics,
            time.perf_counter() - start, peak,
        )
        return run, summary, _issue(receipt)
    except BaseException as failure:
        # Preserve interruption semantics. Never store exception text, arrays or labels.
        if not hasattr(failure, "development_failure"):
            failure.development_failure = {
                **restrictions(), "stage": stage, "completed": False,
                "attempt": attempt if type(attempt) is int else None,
                "failure": type(failure).__name__, "elapsed_seconds": time.perf_counter() - start,
                "run_id": None if run is None else run.run_id,
                "endpoint_sha256": A2_SPEC_SHA256,
            }
        raise


def verify_completion(run, policy, summary, receipt):
    """Reject copied, incomplete, mixed-attempt or modified experiment evidence."""
    require_live(receipt, Completion)
    identity = report_metadata(run, policy, summary)["parent_artifact_ids"][0]
    if (digest(receipt.lineage) != digest(_completion_lineage(run))
            or receipt.training_sha256 != digest(run.receipt) or receipt.summary_sha256 != identity
            or receipt.within_fold_auroc != tuple(_within_fold(e) for e in summary["by_seed"])):
        raise ValueError("incompatible completion evidence")
