"""R13 synthetic development folds. Never accept supplied data, grants or receipts."""
from __future__ import annotations

import re
from collections import Counter

from ..adapters.brca.b_provenance import COMPANION, ENDPOINT, Origin, _issue, shared_digest
from ..adapters.brca.endpoint import SPEC, validate_contract
from ..adapters.brca.provisional import propose_split
from ..adapters.brca.research_loader import Cohort, Flow, Observation, Schema
from ..adapters.brca.validation import fields, identifier, names, value_for
from .brca import Development, reserve_once
from .private_archive import SyntheticArchive

# Only these artificial rosters are in scope. Seed 72 is for fixture replay only.
_COUNTS = {"k4": (117, 131), "k5": (125, 131)}
# A brca-r13-source/1.0.0. Neither the generic generator nor the C 20-row
# recipe can supply these parents. Changes require coordinated review.
_PINS = {
    "k4": "ee61a20b691997baa5c991a195a3193331ad6f01a3f9adbda60d5ad33c4bc4b2",
    "k5": "b9fd97ec41146dd704b327f8c833fb32bf4d8b75ed256a9544822f85f5f97161",
}
# Independent full-parent pins from Atlas #603 at 4786950, in addition to
# reconstructing and comparing the parent from the source below.
_PARENT_PINS = {
    "k4": "e14b3dfa0bbd263cd20399264c81ff87235daec5412df509e6994f91685f528e",
    "k5": "ec15ae9e56bd2cc93c09c1952a01806960d48bcec12678082a19a55efdd849f2",
}
_IDS = ("case_id", "participant_id", "diagnosis_id", "specimen_id", "aliquot_id", "file_id")
_FIELDS = {*_IDS, "edition", "ajcc_pathologic_n", "label", "tpm_unstranded"}


def _records(source, counts):
    """Validate the proposed extension separately from the dated and archival routes."""
    axis = names(source["feature_names"])
    if any(not re.fullmatch(r"ENSG[0-9]{11}\.[0-9]+(?:_PAR_Y)?", gene) for gene in axis):
        raise ValueError("invalid R13 feature axis")
    records = source["records"]
    if type(records) is not list or len(records) != sum(counts):
        raise ValueError("incorrect R13 roster size")
    seen = {key: set() for key in _IDS}
    rows, checks = [], []
    for record in records:
        fields(record, _FIELDS)
        for key in _IDS:
            value = identifier(record[key])
            if value in seen[key]:
                raise ValueError("duplicate R13 identity")
            seen[key].add(value)
        raw = identifier(record["ajcc_pathologic_n"])
        label = SPEC["label_mapping"].get(raw)
        if (record["edition"] != SPEC["edition"] or label not in SPEC["class_labels"]
                or record["label"] != label):
            raise ValueError("inconsistent R13 label")
        tpm = record["tpm_unstranded"]
        if type(tpm) is not list or len(tpm) != len(axis):
            raise ValueError("incompatible R13 feature dimensions")
        values = tuple(value_for(x, "numeric") for x in tpm)
        if any(x is None or x < 0 for x in values):
            raise ValueError("missing or negative R13 TPM")
        rows.append(Observation(record["case_id"], record["participant_id"],
                                record["specimen_id"], record["aliquot_id"], label, values))
        checks.append((shared_digest(record), shared_digest([axis, tpm]),
                       shared_digest([record["edition"], raw, label])))
    observed = Counter(row.label for row in rows)
    if observed != dict(zip(SPEC["class_labels"], counts, strict=True)):
        raise ValueError("incorrect R13 class support")
    return axis, tuple(rows), tuple(checks)


def r13_development(scenario: str) -> Development:
    """Rebuild one verified, synthetic, in-memory development set for B-to-C 1.0.0."""
    if type(scenario) is not str or scenario not in _COUNTS:
        raise ValueError("unknown R13 scenario")
    if shared_digest(SPEC) != ENDPOINT:
        raise ValueError("unverified R13 endpoint")
    validate_contract(SPEC)
    try:
        from ..adapters.brca.r13_source import r13_parent, r13_source, verify_r13_parent
    except ImportError as error:
        raise ValueError("R13 source verifier unavailable") from error

    try:
        source = r13_source(scenario)
        parent = r13_parent(source)
        checked = verify_r13_parent(source, parent)
    except Exception as error:
        # External provider boundary only. Preserve the cause and never issue on failure.
        raise ValueError("R13 source verification failed") from error
    snapshot = _PINS[scenario]
    if shared_digest(source) != snapshot:
        raise ValueError("unverified R13 scenario or source")
    counts = _COUNTS[scenario]
    axis, rows, checks = _records(source, counts)
    # Reconcile A's three checksums for every record in original source order.
    # The record checksum includes diagnosis and file IDs even though the
    # downstream Observation uses the four identities needed for grouping.
    origin_name = f"brca-r13-{scenario}/1.0.0"
    parents = (snapshot, ENDPOINT, COMPANION)
    expected = {k: v for k, v in source.items()
                if k not in {"schema", "records", "class_labels", "feature_names"}}
    expected.update(
        schema="brca-r13-parent/1.0.0", source=origin_name,
        label_origin=origin_name, measurement_origin=origin_name,
        snapshot_id=snapshot, parent_artifact_ids=list(parents), synthetic_record_count=len(rows),
        records=[dict(record_sha256=r, measurement_sha256=m, label_sha256=y) for r, m, y in checks],
    )
    parent_digest = _PARENT_PINS[scenario]
    if (type(checked) is not dict or shared_digest(checked) != parent_digest
            or shared_digest(parent) != parent_digest or shared_digest(expected) != parent_digest):
        raise ValueError("inconsistent R13 parent")
    origin = Origin(
        checked["source"], snapshot, checked["label_origin"], checked["measurement_origin"],
        SPEC["version"], ENDPOINT, len(rows), (*parents, parent_digest), checks,
    )
    schema = Schema(origin.snapshot_id, origin.endpoint_version, True, tuple(SPEC["class_labels"]),
                    tuple((gene, "numeric") for gene in axis), origin=origin)
    flow = Flow(len(rows), len(rows), len(rows), {}, {}, dict.fromkeys(axis, 0))
    cohort = _issue(Cohort(schema, rows, flow), origin)
    policy = propose_split(SPEC, dict(zip(schema.class_labels, counts, strict=True)), seed=72)
    return reserve_once(cohort, policy, SyntheticArchive())
