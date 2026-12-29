"""B provenance 1.0.0. Reconstruct independent fixtures. No research grant exists."""
from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass, is_dataclass
from weakref import ref

import numpy as np

WARNING = "SYNTHETIC · DEVELOPMENT ONLY · INELIGIBLE FOR SCIENTIFIC EVIDENCE"
ENDPOINT = "445bd88a88c0b5ac25428b1af1ba2127d885085844a73f1d66f0258b373e600d"
COMPANION = "9118f550b8a0fff58fda26eb65e7ba94fa422c4cb942043d2af59ec69a839a47"
FIXTURE_PARENT = "c0745dbce7310463c9c8b8601cedc1760325ff0b27d4b3c83885e680f10cf61b"


def shared_digest(value) -> str:
    """A's shared encoding includes default separators and one terminal LF."""
    try:
        encoded = json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False) + "\n"
    except (TypeError, ValueError, OverflowError, RecursionError):
        raise ValueError("invalid canonical provenance input") from None
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _plain(value):
    if type(value) is np.ndarray:
        return [value.dtype.str, value.shape, value.tolist()]
    if is_dataclass(value):
        return asdict(value)
    raise ValueError("unsupported derivative")


def fingerprint(value):
    return shared_digest(json.loads(json.dumps(value, allow_nan=False, default=_plain)))


@dataclass(frozen=True)
class Origin:
    source: str
    snapshot_id: str
    label_origin: str
    measurement_origin: str
    endpoint_version: str
    endpoint_sha256: str
    synthetic_record_count: int
    parent_artifact_ids: tuple[str, ...]
    # Ordered record, measurement and label checksums.
    source_checksums: tuple[tuple[str, str, str], ...]
    warning: str = WARNING
    data_origin: str = "synthetic"
    is_synthetic: bool = True
    run_purpose: str = "development_only"
    fallback_used: bool = False
    research_eligible: bool = False
    scientific_release: bool = False
    split_version: None = None


@dataclass(frozen=True)
class Lineage:
    origin: Origin
    split_version: str
    synthetic_record_count: int
    parent_artifact_ids: tuple[str, ...]
    operation: str
    warning: str = WARNING


REBUILD = object()


def verified_a(spec, example, *, companion=REBUILD, parent=REBUILD):
    """Require A's installed source verifier, even for the compatibility signature."""
    try:
        from .endpoint import validate_contract
        from .fixture_parent import fixture_parent, verify_fixture_parent
        from .provenance import POLICY
    except ImportError as error:
        raise ValueError("verified A fixture service unavailable") from error
    if (companion is REBUILD) != (parent is REBUILD):
        raise ValueError("supply the complete verified fixture declaration and parent")
    if companion is REBUILD:
        companion = POLICY
    if shared_digest(spec) != ENDPOINT or shared_digest(companion) != COMPANION:
        raise ValueError("unverified endpoint or provenance policy")
    validate_contract(spec)
    declaration = companion["fixture_policy"]
    if parent is REBUILD:
        parent = fixture_parent(example, declaration)
    checked = verify_fixture_parent(example, declaration, parent)
    if shared_digest(checked) != FIXTURE_PARENT or checked["warning"] != WARNING:
        raise ValueError("unverified fixture lineage")
    return Origin(checked["source"], checked["snapshot_id"], checked["label_origin"],
                  checked["source"], checked["endpoint_version"], ENDPOINT,
                  checked["synthetic_record_count"], (*checked["parent_artifact_ids"], FIXTURE_PARENT),
                  tuple((r["record_sha256"], r["measurement_sha256"], r["label_sha256"])
                        for r in checked["records"]))


def verify_normalized(data, policy):
    """Rebuild the supplied recipe independently and compare all bytes modulo row order."""
    from .development_fixtures import synthetic
    try:
        counts, calendar, scenario, stress = data["recipe"]
        reference, definition = synthetic(counts, calendar=calendar, scenario=scenario, stress=stress)
        canonical = dict(data)
        for table in ("clinical", "assays"):
            key = "case_id" if table == "clinical" else "aliquot_id"
            canonical[table] = sorted(data[table], key=lambda r: r[key])
            reference[table].sort(key=lambda r: r[key])
    except (KeyError, TypeError, IndexError, AttributeError) as error:
        raise ValueError("missing or invalid synthetic source") from error
    if (shared_digest(canonical) != shared_digest(reference)
            or policy.endpoint_version != definition.endpoint_version
            or policy.endpoint_field != definition.endpoint_field
            or policy.label_map != definition.label_map
            or tuple(policy.class_labels) != definition.class_labels
            or policy.time_unit != definition.time_unit
            or tuple(policy.features.items()) != tuple(definition.features.items())):
        raise ValueError("unverified record, measurement, label or policy")
    return reference


# Bind live objects by identity AND content. No deserialization or externally supplied
# receipt can recreate verification. The isolated interpreter is the trust boundary.
_issued = {}


def _issue(value, evidence):
    key = id(value)
    _issued[key] = (ref(value, lambda _: _issued.pop(key, None)), fingerprint(value), evidence)
    return value


def evidence_for(value):
    entry = _issued.get(id(value))
    if entry is None or entry[0]() is not value or entry[1] != fingerprint(value):
        raise ValueError("unverified or modified synthetic derivative")
    return entry[2]


class Ephemeral:
    def __reduce_ex__(self, protocol):
        raise ValueError("private development objects cannot be serialized")
