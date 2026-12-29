"""One-time reservation and development-only participant folds."""
from __future__ import annotations

import math
from collections import Counter
from dataclasses import asdict, dataclass
from decimal import Decimal
from pathlib import Path

from ..adapters.brca.research_loader import Cohort, Observation, Schema
from ..adapters.brca.validation import identifier, names
from ..adapters.brca.b_provenance import (
    Ephemeral, FIXTURE_PARENT, Lineage, _issue, evidence_for, fingerprint,
)
from .private_archive import SyntheticArchive, check_c_sandbox, digest, require_memory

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
        # Reserve the named A2 proposal for the exact rule emitted by propose_split.
        if self.split_version == "a2-proposed-1" and (
            not self.stratify or self.allocation != "ceil_per_class"
            or self.test_fraction != 0.2 or self.folds not in (5, 4, 3, 2)
            or (self.min_test, self.min_train, self.min_valid, self.min_pooled) != (1, 1, 20, 93)
        ):
            raise ValueError("incompatible provisional A2 split policy")


def a2_proposal(counts: dict[str, int], *, seed: int) -> SplitPolicy:
    """Evaluate the pinned binary synthetic proposal. Never reduce an existing policy."""
    if len(counts) != 2 or any(type(n) is not int or n < 1 for n in counts.values()):
        raise ValueError("invalid participant counts")
    fraction, pooled, valid = Decimal("0.2"), 93, 20
    minimum = min(n - math.ceil(n * fraction) for n in counts.values())
    for k in (5, 4, 3, 2):
        if minimum >= max(pooled, valid * k):
            return SplitPolicy("a2-proposed-1", seed, k, float(fraction), True,
                               1, 1, valid, pooled, "ceil_per_class")
    raise ValueError("no feasible provisional candidate")


def _groups(rows: tuple[Observation, ...], schema: Schema) -> dict[str, str]:
    """Collapse repeated observations for assignment, never for estimation."""
    labels = names(schema.class_labels, 2)
    groups, people, cases = {}, {}, {}
    specimens, aliquots = set(), set()
    for row in rows:
        key, person = identifier(row.case_id), identifier(row.participant_id)
        if people.setdefault(person, key) != key or cases.setdefault(key, person) != person:
            raise ValueError("overlapping participant identities")
        if row.label not in labels or groups.setdefault(key, row.label) != row.label:
            raise ValueError("unknown or conflicting participant label")
        specimen, aliquot = identifier(row.specimen_id), identifier(row.aliquot_id)
        if specimen in specimens or aliquot in aliquots:
            raise ValueError("duplicate specimen or aliquot")
        specimens.add(specimen)
        aliquots.add(aliquot)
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
class Development(Ephemeral):
    """A development-only projection. No independent IDs, outcomes or test accessor."""
    schema: Schema
    policy: SplitPolicy
    rows: tuple[Observation, ...]
    validation_folds: tuple[int, ...]
    membership: str
    lineage: Lineage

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
        evidence_for(self)
        return _receipt(self)

    def partition(self, fold_id: int) -> tuple[tuple[Observation, ...], tuple[Observation, ...]]:
        evidence_for(self)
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


def _is_a(schema):
    return (type(schema) is Schema and schema.origin is not None
            and FIXTURE_PARENT in schema.origin.parent_artifact_ids)


def _receipt(dev):
    manifest = dev._manifest()
    if not _is_a(dev.schema):
        return digest([manifest, asdict(dev.lineage)])
    # C 1.0 pins this fingerprint for exactly one independently reconstructed A recipe.
    # It is never accepted as authentication. The full B lineage is checked separately.
    legacy = manifest["schema"]
    del legacy["origin"]
    manifest["membership"] = digest([
        VERSION, legacy, asdict(dev.policy), dev.validation_folds,
        [(r.case_id, r.participant_id, r.specimen_id, r.aliquot_id, r.label) for r in dev.rows],
    ])
    result = digest(manifest)
    if result != "03964c1526abf7e26a6390b2ad133c865832b8b1ec6ca505b029246f1f1f1ff6":
        raise ValueError("unsupported C fixture recipe or split")
    return result


def _replay_a():
    try:
        from ..adapters.brca.provisional import replay_a_cohort
        return replay_a_cohort()
    except (ImportError, OSError) as error:
        raise ValueError("trusted A replay unavailable") from error


def open_development(directory: SyntheticArchive | Path, schema: Schema, policy: SplitPolicy,
                     rows: tuple[Observation, ...], *, receipt: str) -> Development:
    """Verify the live reservation and all rows. Never import a caller manifest."""
    if type(schema) is not Schema or schema.is_synthetic is not True or not schema.origin:
        raise ValueError("research or unverified replay disabled")
    if type(receipt) is not str or type(policy) is not SplitPolicy:
        raise ValueError("invalid receipt or split policy type")
    if _is_a(schema) and type(directory) is not SyntheticArchive:
        check_c_sandbox(directory)
        dev = reserve_once(_replay_a(), policy, directory)
    else:
        dev = require_memory(directory)._development
    if type(dev) is not Development or dev.receipt != receipt:
        raise ValueError("missing or stale development receipt")
    if (type(rows) is not tuple or any(type(row) is not Observation for row in rows)
            or fingerprint((schema, policy, sorted(rows, key=lambda r: r.case_id))) !=
            fingerprint((dev.schema, dev.policy, dev.rows))):
        raise ValueError("incompatible development projection")
    dev.partition(0)
    return dev


def reserve_once(cohort: Cohort, policy: SplitPolicy, directory: SyntheticArchive | Path, *,
                 approval_id: str | None = None) -> Development:
    """Synthetic only. No approval string, manifest, path or research service grants access."""
    if type(cohort) is not Cohort or type(policy) is not SplitPolicy or approval_id is not None:
        raise ValueError("untrusted reservation or approval")
    schema = cohort.schema
    if type(schema) is not Schema or schema.is_synthetic is not True or schema.origin is None:
        raise ValueError("research reservation disabled pending independent approval")
    if _is_a(schema):
        if type(directory) is not SyntheticArchive:
            check_c_sandbox(directory)
        trusted = _replay_a()
        if fingerprint(cohort) != fingerprint(trusted):
            raise ValueError("unverified A membership or measurements")
        cohort = trusted
        schema = cohort.schema
    else:
        require_memory(directory)
    if evidence_for(cohort) != schema.origin:
        raise ValueError("invalid source lineage")
    groups = _groups(cohort.rows, schema)
    if policy.split_version == "a2-proposed-1":
        expected = a2_proposal(Counter(groups.values()), seed=policy.seed)
        if policy != expected:
            raise ValueError("A2 proposal does not match the frozen roster's largest feasible fold count")
    assignment = _assign(groups, schema.class_labels, policy)
    if len(groups) != len(cohort.rows):
        raise ValueError("apply approved specimen selection before reservation")
    ordered = sorted(cohort.rows, key=lambda row: row.case_id)
    rows = tuple(row for row in ordered if assignment[row.case_id] != -1)
    indices = tuple(assignment[row.case_id] for row in rows)
    membership = _identity(schema, policy, rows, indices)
    lineage = Lineage(schema.origin, policy.split_version, len(rows),
                      (fingerprint(cohort), fingerprint(policy), digest(assignment), membership),
                      "synthetic-development/1")
    dev = Development(schema, policy, rows, indices, membership, lineage)
    _receipt(dev)
    _issue(dev, lineage)
    dev.partition(0)
    if type(directory) is SyntheticArchive:
        directory._bind(dev)
    return dev
