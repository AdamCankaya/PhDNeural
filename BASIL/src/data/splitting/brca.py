"""One-time reservation and development-only participant folds."""
from __future__ import annotations

import json
import math
from collections import Counter
from dataclasses import asdict, dataclass
from decimal import Decimal
from pathlib import Path

from ..adapters.brca.research_loader import Cohort, Observation, Schema
from ..adapters.brca.validation import identifier, names, unique_object
from .private_archive import PRIVATE, digest, location, publish, verify

VERSION = "brca-split/1"


@dataclass(frozen=True)
class SplitPolicy:
    split_version: str
    seed: int
    folds: int
    test_fraction: float
    stratify: bool
    min_test: int
    min_train: int
    min_valid: int
    min_pooled: int
    allocation: str = "proportional"

    def __post_init__(self):
        identifier(self.split_version)
        if self.allocation not in ("proportional", "ceil_per_class"):
            raise ValueError("unsupported allocation")
        if self.allocation == "ceil_per_class" and not self.stratify:
            raise ValueError("class allocation requires stratification")
        if type(self.seed) is not int or not 0 <= self.seed < 2**32:
            raise ValueError("expected an explicit unsigned 32-bit seed")
        if type(self.folds) is not int or self.folds < 2 or type(self.stratify) is not bool:
            raise ValueError("invalid fold policy")
        if type(self.test_fraction) is not float or not 0 < self.test_fraction < 1:
            raise ValueError("expected a test fraction in (0, 1)")
        for minimum in (self.min_train, self.min_test, self.min_valid, self.min_pooled):
            if type(minimum) is not int or minimum < 1:
                raise ValueError("explicit positive class support required")


def _groups(rows: tuple[Observation, ...], schema: Schema) -> dict[str, str]:
    """Collapse repeated observations for assignment, never for estimation."""
    labels = names(schema.class_labels, 2)
    groups, people, cases = {}, {}, {}
    for row in rows:
        key, person = identifier(row.case_id), identifier(row.participant_id)
        if people.setdefault(person, key) != key or cases.setdefault(key, person) != person:
            raise ValueError("overlapping participant identities")
        if row.label not in labels or groups.setdefault(key, row.label) != row.label:
            raise ValueError("unknown or conflicting participant label")
    if set(groups.values()) != set(labels):
        raise ValueError("missing class")
    return groups


def _support(groups: dict[str, str], assignment: dict[str, int], policy: SplitPolicy,
             labels: tuple[str, ...], *, sealed: bool):
    valid = Counter((assignment[key], label) for key, label in groups.items())
    total = Counter(groups.values())
    for label in labels:
        test = valid[-1, label]
        dev = total[label] - test
        if (sealed and test < policy.min_test) or dev < policy.min_pooled:
            raise ValueError("insufficient test or pooled class support")
        for i in range(policy.folds):
            n = valid[i, label]
            if n < policy.min_valid or dev - n < policy.min_train:
                raise ValueError("infeasible fold class support")


def _assign(groups: dict[str, str], labels: tuple[str, ...], policy: SplitPolicy):
    """Seeded order within strata and bounded proportional holdout allocation."""
    n = len(groups)
    fraction = Decimal(str(policy.test_fraction))
    target = math.ceil(n * fraction)
    strata = labels if policy.stratify else ("all",)
    members = {key: [] for key in strata}
    for key, label in groups.items():
        members[label if policy.stratify else "all"].append(key)
    if policy.allocation == "ceil_per_class":
        sizes = {s: math.ceil(len(members[s]) * fraction) for s in strata}
        target = sum(sizes.values())
    else:
        sizes = {s: policy.min_test for s in strata}
    k = policy.folds
    min_dev = max(policy.min_pooled, k * policy.min_valid, math.ceil(k * policy.min_train / (k - 1)))
    if target < len(labels) * policy.min_test or n - target < len(labels) * min_dev:
        raise ValueError("infeasible holdout size")
    limits = {s: len(members[s]) - min_dev for s in strata}
    if any(limits[s] < sizes[s] for s in strata):
        raise ValueError("infeasible stratum")
    while sum(sizes.values()) < target:
        available = [s for s in strata if sizes[s] < limits[s]]
        if not available:
            raise ValueError("infeasible stratification")
        # Largest shortfall from proportional allocation. Declared order breaks ties.
        key = max(available, key=lambda s: len(members[s]) * target - sizes[s] * n)
        sizes[key] += 1
    assignment = {}
    offset = 0
    for s in strata:
        ordered = sorted(members[s], key=lambda key: (digest([policy.seed, key]), key))
        for key in ordered[:sizes[s]]:
            assignment[key] = -1
        for key in ordered[sizes[s]:]:
            assignment[key] = offset % k
            offset += 1
    _support(groups, assignment, policy, labels, sealed=True)
    return assignment


def _identity(schema, policy, rows, assignment):
    return digest([VERSION, asdict(schema), asdict(policy), assignment,
                   [(r.case_id, r.participant_id, r.specimen_id, r.aliquot_id, r.label)
                    for r in rows]])


@dataclass(frozen=True)
class Development:
    """A development-only projection. No independent IDs, outcomes or test accessor."""
    schema: Schema
    policy: SplitPolicy
    rows: tuple[Observation, ...]
    validation_folds: tuple[int, ...]
    membership: str

    def _manifest(self) -> dict:
        return {
            "version": VERSION, "membership": self.membership,
            "policy": asdict(self.policy), "schema": asdict(self.schema),
            "validation_folds": {r.case_id: i for r, i in zip(self.rows, self.validation_folds, strict=True)},
            "features_hash": digest([digest(r.values) for r in self.rows]),
        }

    @property
    def receipt(self) -> str:
        """Custodian-provided fingerprint for replay with restricted development inputs."""
        return digest(self._manifest())

    def partition(self, fold_id: int) -> tuple[tuple[Observation, ...], tuple[Observation, ...]]:
        if type(fold_id) is not int or not 0 <= fold_id < self.policy.folds:
            raise ValueError("invalid development fold")
        if self.membership != _identity(self.schema, self.policy, self.rows, self.validation_folds):
            raise ValueError("stale development membership")
        groups = _groups(self.rows, self.schema)
        if len(groups) != len(self.rows):
            raise ValueError("expected one selected row per person")
        assignment = {}
        for row, index in zip(self.rows, self.validation_folds, strict=True):
            if type(index) is not int or not 0 <= index < self.policy.folds:
                raise ValueError("non-development assignment")
            assignment[row.case_id] = index
        _support(groups, assignment, self.policy, self.schema.class_labels, sealed=False)
        train = tuple(row for row in self.rows if assignment[row.case_id] != fold_id)
        valid = tuple(row for row in self.rows if assignment[row.case_id] == fold_id)
        return train, valid


def open_development(directory: Path, schema: Schema, policy: SplitPolicy,
                     rows: tuple[Observation, ...], *, receipt: str) -> Development:
    """Reopen the development projection using only its file and approved row subset."""
    source = location(directory, schema.is_synthetic, "development.json")
    manifest = json.loads(source.read_bytes(), object_pairs_hook=unique_object)
    if not isinstance(manifest, dict) or digest(manifest) != receipt:
        raise ValueError("wrong development receipt")
    assignment = manifest["validation_folds"]
    ordered = tuple(sorted(rows, key=lambda r: r.case_id))
    if {r.case_id for r in ordered} != set(assignment):
        raise ValueError("rows outside or missing from development membership")
    indices = tuple(assignment[r.case_id] for r in ordered)
    dev = Development(schema, policy, ordered, indices, manifest["membership"])
    dev.partition(0)
    verify(source, dev._manifest())
    return dev


def reserve_once(cohort: Cohort, policy: SplitPolicy, directory: Path, *,
                 approval_id: str | None = None) -> Development:
    """Run only in the cohort preparation process, before model code receives data."""
    schema = cohort.schema
    if schema.is_synthetic is not True:
        if schema.is_synthetic is not False or not approval_id:
            raise ValueError("explicit endpoint, cohort and split approval required")
        identifier(approval_id)
        if Path(directory).resolve() != PRIVATE / digest(schema.snapshot_id):
            raise ValueError("use the unique private archive directory for this snapshot")
    groups = _groups(cohort.rows, schema)
    assignment = _assign(groups, schema.class_labels, policy)
    if len(groups) != len(cohort.rows):
        raise ValueError("apply approved specimen selection before reservation")
    ordered = sorted(cohort.rows, key=lambda row: row.case_id)
    # Bind to exact source values as well as the snapshot and axis. Stream one row at a time.
    manifest = dict(version=VERSION, schema=asdict(schema), policy=asdict(policy),
                    approval_id=approval_id, assignments=assignment,
                    source_hash=digest([digest(asdict(row)) for row in ordered]))
    rows = tuple(row for row in ordered if assignment[row.case_id] != -1)
    indices = tuple(assignment[row.case_id] for row in rows)
    membership = _identity(schema, policy, rows, indices)
    dev = Development(schema, policy, rows, indices, membership)
    dev.partition(0)
    publish(location(directory, schema.is_synthetic, "reservation.json"), manifest)
    publish(location(directory, schema.is_synthetic, "development.json"), dev._manifest())
    return dev
