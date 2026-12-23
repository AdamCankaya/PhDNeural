"""Agent C synthetic-only trust boundary. No disk cache, deserializer or research mode."""

from __future__ import annotations

import hashlib
import json
import weakref
from dataclasses import asdict, dataclass, is_dataclass

import numpy as np

A2_VERSION = "1.0.0"
A2_LABELS = ("pN0", "pN1-3")
A2_SPEC_SHA256 = "445bd88a88c0b5ac25428b1af1ba2127d885085844a73f1d66f0258b373e600d"
_LOCAL_POLICY_SHA256 = "6dedba8fb17d604eb29285f6cd007cce52a47fb81f61dc47ba4cb88a27a1f0e9"
A_COMPANION = "9118f550b8a0fff58fda26eb65e7ba94fa422c4cb942043d2af59ec69a839a47"
WARNING = "SYNTHETIC · DEVELOPMENT ONLY · INELIGIBLE FOR SCIENTIFIC EVIDENCE"


def shared_bytes(value) -> bytes:
    """A provenance v1.0.0. Includes exactly one LF, independent of host OS."""
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False)
            + "\n").encode("utf-8")


def shared_digest(value) -> str:
    return hashlib.sha256(shared_bytes(value)).hexdigest()


def verify_endpoint(spec: dict, declared: str) -> str:
    # Local policy equivalence is a separate check. Never return or store its hash.
    compact = json.dumps(spec, sort_keys=True, allow_nan=False, separators=(",", ":"))
    if hashlib.sha256(compact.encode()).hexdigest() != _LOCAL_POLICY_SHA256:
        raise ValueError("incomplete, changed or unsupported A2 specification")
    actual = shared_digest(spec)
    if type(declared) is not str or actual != declared or actual != A2_SPEC_SHA256:
        raise ValueError("invalid shared endpoint digest")
    return actual


def _encode(value):
    if is_dataclass(value):
        return asdict(value)
    if type(value) is np.ndarray:
        return {"dtype": value.dtype.str, "shape": value.shape, "data": value.tolist()}
    raise ValueError("unexpected artifact type")


def digest(value) -> str:
    """Private object content checksum, separate from the shared A2 encoding."""
    return hashlib.sha256(json.dumps(
        value, sort_keys=True, allow_nan=False, default=_encode, separators=(",", ":"),
    ).encode("utf-8")).hexdigest()


def restrictions() -> dict:
    return {
        "warning": WARNING, "data_origin": "synthetic", "is_synthetic": True,
        "measurement_origin": "synthetic", "run_purpose": "development_only",
        "fallback_used": False, "research_eligible": False, "scientific_evidence": False,
        "publication_eligible": False, "research_training_allowed": False,
    }


@dataclass(frozen=True)
class Parents:
    source: str
    label_origin: str
    snapshot_id: str
    source_checksums: tuple[str, ...]
    endpoint_version: str
    endpoint_sha256: str
    split_version: str
    partition_receipt: str
    preprocessing_sha256: str
    training_sha256: str
    validation_sha256: str
    feature_sha256: str
    fold_id: int
    synthetic_record_count: int
    parent_artifact_ids: tuple[str, ...]
    controls: dict


def parents(fold, *, source, label_origin, checksums, receipt, transform, mapping):
    """Construct lineage only after source replay, never from a supplied manifest alone."""
    training = digest((fold.train_participant_ids, fold.y_train))
    validation = digest((fold.valid_participant_ids, fold.y_valid))
    axis = digest(fold.feature_names)
    return Parents(
        source, label_origin, fold.snapshot_id, checksums, fold.endpoint_version,
        A2_SPEC_SHA256, fold.split_version, receipt, transform, training, validation, axis,
        fold.fold_id, len(fold.y_train) + len(fold.y_valid),
        (*checksums, digest(mapping), receipt, transform, training, validation, axis),
        restrictions(),
    )


# Only live instances issued by the reviewed constructors are usable. Never populate
# this table from a caller's checksum, file, pickle, cache or claimed approval.
_issued = weakref.WeakKeyDictionary()


class Private:
    """Private derivatives cannot be persisted or restored through pickle."""

    def __reduce_ex__(self, protocol):
        raise TypeError("no synthetic checkpoint or cache serialization")

    def __repr__(self):
        return f"<{type(self).__name__} | {WARNING}>"


def _issue(obj):
    _issued[obj] = digest(obj)
    return obj


def require_live(obj, kind):
    if type(obj) is not kind or obj not in _issued or _issued[obj] != digest(obj):
        raise ValueError(f"missing or altered verified {kind.__name__} evidence")


def reject_release(*args, **kwargs):
    """No public export, research use, cache import or checkpoint loader exists in C."""
    raise PermissionError(WARNING)
