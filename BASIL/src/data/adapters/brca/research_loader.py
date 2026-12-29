"""Endpoint-independent BRCA adapter for already normalized, reviewed source tables."""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from .b_provenance import (
    Ephemeral, Origin, _issue, fingerprint, shared_digest, verify_normalized,
)
from .validation import (
    feature_schema, fields, identifier, instant, names, value_for,
)

SCHEMA = "brca-input/1"


@dataclass(frozen=True)
class Policy:
    endpoint_version: str
    endpoint_field: str
    class_labels: tuple[str, ...]
    label_map: dict[str, str]
    features: dict[str, str]
    forbidden_features: tuple[str, ...]
    required_descriptors: dict[str, str]
    selection: str
    time_unit: str
    allow_unmatched: bool = False
    exclude_invalid_labels: bool = False


@dataclass(frozen=True)
class Observation:
    case_id: str
    participant_id: str
    specimen_id: str
    aliquot_id: str
    label: str
    values: tuple[float | str | None, ...]


@dataclass(frozen=True)
class Schema:
    snapshot_id: str
    endpoint_version: str
    is_synthetic: bool
    class_labels: tuple[str, ...]
    columns: tuple[tuple[str, str], ...]
    version: str = SCHEMA
    origin: Origin | None = None


@dataclass(frozen=True)
class Flow:
    clinical_cases: int
    molecular_records: int
    included: int
    excluded_cases: dict[str, int]
    excluded_assays: dict[str, int]
    missing_per_feature: dict[str, int]


@dataclass(frozen=True)
class Cohort(Ephemeral):
    schema: Schema
    rows: tuple[Observation, ...]
    flow: Flow


def read_snapshot(path: Path) -> dict:
    """No path is an acquisition credential. Only verified in-memory inputs are enabled."""
    raise ValueError("untrusted snapshot I/O disabled")


def _schema(data: dict, policy: Policy, synthetic: bool) -> Schema:
    if synthetic is not True:
        raise ValueError("research loader disabled pending trusted acquisition and authorization")
    if not isinstance(policy, Policy):
        raise ValueError("invalid loader policy")
    fields(data, {"recipe", "warning", "schema_version", "snapshot_id", "is_synthetic", "time_unit", "clinical", "assays"})
    if type(synthetic) is not bool or data["is_synthetic"] is not synthetic:
        raise ValueError("wrong execution mode")
    if data["schema_version"] != SCHEMA or data["time_unit"] != policy.time_unit:
        raise ValueError("incompatible schema or time unit")
    if not all(isinstance(data[key], list) and data[key] for key in ("clinical", "assays")):
        raise ValueError("empty or malformed input table")
    if policy.selection not in ("earliest", "latest", "unique"):
        raise ValueError("unknown selection policy")
    if type(policy.allow_unmatched) is not bool or type(policy.exclude_invalid_labels) is not bool:
        raise ValueError("invalid exclusion policy")
    labels = names(policy.class_labels, 2)
    if not isinstance(policy.label_map, dict):
        raise ValueError("label mapping must cover declared classes exactly")
    for source, target in policy.label_map.items():
        identifier(source)
        identifier(target)
    if set(policy.label_map.values()) != set(labels):
        raise ValueError("label mapping must cover declared classes exactly")
    if not isinstance(policy.required_descriptors, dict):
        raise ValueError("missing specimen policy")
    for key, val in policy.required_descriptors.items():
        identifier(key)
        identifier(val)
    columns = feature_schema(policy.features, policy.endpoint_field, policy.forbidden_features)
    reference = verify_normalized(data, policy)
    checks = tuple(
        (row["origin"]["sha256"], shared_digest(row.get("features")),
         shared_digest(row.get("labels")))
        for table in ("clinical", "assays") for row in reference[table]
    )
    origin = Origin("B independent artificial generator/1", reference["snapshot_id"], "fabricated",
                    "fabricated", policy.endpoint_version, fingerprint(policy), len(data["clinical"]),
                    (shared_digest(reference), shared_digest(reference["recipe"])), checks)
    return Schema(origin.snapshot_id, policy.endpoint_version, True, labels, columns, origin=origin)


def load_cohort(data: dict, policy: Policy, *, synthetic: bool) -> Cohort:
    """Validate both axes and reconcile every input row before returning a cohort."""
    schema = _schema(data, policy, synthetic)
    participants = {}
    cases = {}
    clinical = {}
    candidates = {}
    seen_specimens, seen_aliquots = set(), set()
    case_counts, assay_counts = Counter(), Counter()

    def identity(row):
        if row["is_synthetic"] is not synthetic:
            raise ValueError("mixed execution modes")
        case = identifier(row["case_id"])
        person = identifier(row["participant_id"])
        if participants.setdefault(person, case) != case or cases.setdefault(case, person) != person:
            raise ValueError("ambiguous participant/case join")
        return case

    keys = {"origin", "case_id", "participant_id", "is_synthetic"}
    for row in data["clinical"]:
        fields(row, keys | {"index_time", "labels"})
        case = identity(row)
        if case in clinical:
            raise ValueError("duplicate clinical case")
        if not isinstance(row["labels"], dict):
            raise ValueError("invalid endpoint record")
        raw = row["labels"].get(policy.endpoint_field)
        label = policy.label_map.get(raw) if isinstance(raw, str) else None
        if label is None and not policy.exclude_invalid_labels:
            raise ValueError("missing or unsupported endpoint")
        clinical[case] = (instant(row["index_time"], policy.time_unit), label, raw is None)
        candidates[case] = []

    linked = set()
    allowed = set(policy.features)
    for row in data["assays"]:
        fields(row, keys | {"specimen_id", "aliquot_id", "collected", "available",
                             "descriptors", "features"})
        case = identity(row)
        specimen = identifier(row["specimen_id"])
        aliquot = identifier(row["aliquot_id"])
        if specimen in seen_specimens or aliquot in seen_aliquots:
            raise ValueError("duplicate specimen or aliquot")
        seen_specimens.add(specimen)
        seen_aliquots.add(aliquot)
        collected = instant(row["collected"], policy.time_unit)
        available = instant(row["available"], policy.time_unit)
        if collected > available:
            raise ValueError("availability precedes collection")
        descriptors = row["descriptors"]
        fields(descriptors, set(policy.required_descriptors))
        for value in descriptors.values():
            identifier(value)
        features = row["features"]
        fields(features, allowed)
        values = tuple(value_for(features[name], kind) for name, kind in schema.columns)
        if case not in clinical:
            if not policy.allow_unmatched:
                raise ValueError("unmatched assay")
            assay_counts["no_clinical"] += 1
            continue
        linked.add(case)
        index, label, missing = clinical[case]
        if label is None:
            assay_counts["missing_label" if missing else "unsupported_label"] += 1
        elif descriptors != policy.required_descriptors:
            assay_counts["ineligible_specimen"] += 1
        elif available > index:
            assay_counts["future"] += 1
        else:
            obs = Observation(case, cases[case], specimen, aliquot, label, values)
            candidates[case].append((collected, obs))

    selected = []
    for case in sorted(clinical):
        _, label, missing = clinical[case]
        matches = candidates[case]
        if case not in linked and not policy.allow_unmatched:
            raise ValueError("unmatched clinical record")
        if label is None:
            case_counts["missing_label" if missing else "unsupported_label"] += 1
        elif not matches:
            case_counts["no_eligible_assay" if case in linked else "no_assay"] += 1
        else:
            if len(matches) > 1 and policy.selection == "unique":
                raise ValueError("multiple eligible specimens")
            times = [time for time, _ in matches]
            chosen = max(times) if policy.selection == "latest" else min(times)
            if times.count(chosen) != 1:
                raise ValueError("ambiguous specimen selection")
            selected.append(matches[times.index(chosen)][1])
            if len(matches) > 1:
                assay_counts["not_selected"] += len(matches) - 1
    if not selected:
        raise ValueError("no eligible observations")
    missing_counts = {
        name: sum(row.values[i] is None for row in selected)
        for i, (name, _) in enumerate(schema.columns)
    }
    flow = Flow(len(clinical), len(data["assays"]), len(selected),
                dict(case_counts), dict(assay_counts), missing_counts)
    return _issue(Cohort(schema, tuple(selected), flow), schema.origin)
