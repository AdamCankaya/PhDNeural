"""A2 v1 synthetic bridge. These helpers cannot authorize a research run."""
from __future__ import annotations

import re
from types import MappingProxyType
from uuid import UUID

from ...splitting.brca import SplitPolicy, a2_proposal
from .b_provenance import ENDPOINT, REBUILD, _issue, shared_digest, verified_a
from .research_loader import Schema
from .validation import fields, identifier, names, value_for


# Pin the consumed scientific fields to A's reviewed provisional revision 2ba8906.
# A new mapping or split rule requires a versioned handoff and review.
V1_MAPPING = MappingProxyType({
    **dict.fromkeys(("N0", "N0 (i-)", "N0 (i+)", "N0 (mol+)"), "pN0"),
    **dict.fromkeys(("N1", "N1mi", "N1a", "N1b", "N1c", "N2", "N2a", "N2b",
                     "N3", "N3a", "N3b", "N3c"), "pN1-3"),
})


def _check(spec):
    if (spec["version"] != "1.0.0" or spec["research_training_allowed"] is not False
            or spec["label_mapping"] != V1_MAPPING
            or spec["feature_allowlist"] != ["tpm_unstranded"]
            or spec["label_field"] != "diagnoses.ajcc_pathologic_n"
            or spec["class_labels"] != ["pN0", "pN1-3"] or spec["edition"] != "7th"):
        raise ValueError("unsupported provisional A2 contract")


def synthetic_projection(spec: dict, example: dict, *, companion=REBUILD,
                         parent=REBUILD) -> tuple[Schema, tuple]:
    """Check the published synthetic example without fabricating clinical dates or joins."""
    origin = verified_a(spec, example, companion=companion, parent=parent)
    _check(spec)
    fields(example, {"is_synthetic", "endpoint_version", "class_labels", "feature_names", "examples"})
    if (example["is_synthetic"] is not True or example["endpoint_version"] != spec["version"]
            or example["class_labels"] != spec["class_labels"]):
        raise ValueError("incompatible synthetic example")
    axis = names(example["feature_names"])
    if any(not re.fullmatch(r"ENSG[0-9]{11}\.[0-9]+(?:_PAR_Y)?", gene) for gene in axis):
        raise ValueError("invalid versioned gene axis")
    labels = names(spec["class_labels"], 2)
    schema = Schema(origin.snapshot_id, spec["version"], True, labels,
                    tuple((gene, "numeric") for gene in axis), origin=origin)
    rows = {}
    for record in example["examples"]:
        fields(record, {"participant", "edition", "ajcc_pathologic_n", "label", "tpm_unstranded"})
        key = identifier(record["participant"])
        if key in rows or record["edition"] != spec["edition"]:
            raise ValueError("duplicate participant or wrong edition")
        label = spec["label_mapping"].get(identifier(record["ajcc_pathologic_n"]))
        if label not in labels or label != record["label"]:
            raise ValueError("unmapped or inconsistent label")
        values = record["tpm_unstranded"]
        if not isinstance(values, list) or len(values) != len(axis):
            raise ValueError("incompatible TPM axis")
        vector = tuple(value_for(v, "numeric") for v in values)
        if any(x is None or x < 0 for x in vector):
            raise ValueError("missing or negative TPM")
        rows[key] = (key, label, vector)
    if {row[1] for row in rows.values()} != set(labels):
        raise ValueError("incomplete synthetic example")
    return _issue(schema, origin), tuple(rows[key] for key in sorted(rows))


def select_uuid(eligible: list[tuple[str, str, str]]) -> tuple[str, str, str]:
    """Select before reading labels from one case's pre-verified sample/aliquot/file links."""
    if not isinstance(eligible, (list, tuple)) or not eligible:
        raise ValueError("expected a nonempty sequence of assay links")
    seen_files, parent = set(), {}
    for link in eligible:
        if not isinstance(link, tuple) or len(link) != 3:
            raise ValueError("expected a sample, aliquot and file tuple")
        sample, aliquot, file = link
        if any(str(UUID(identifier(key))) != key for key in (sample, aliquot, file)):
            raise ValueError("expected canonical UUID")
        if file in seen_files or parent.setdefault(aliquot, sample) != sample:
            raise ValueError("duplicate file or ambiguous aliquot")
        seen_files.add(file)
    return min(eligible)


def propose_split(spec: dict, counts: dict[str, int], *, seed: int) -> SplitPolicy:
    """Return a proposal for explicit review only. Never reserves data or retries a split."""
    # The small legacy planning fixture cannot be used for projection. Any
    # expanded contract must match Atlas's independently pinned endpoint in full.
    legacy = {"version", "research_training_allowed", "edition", "feature_allowlist",
              "class_labels", "label_field", "label_mapping", "split"}
    if not isinstance(spec, dict) or not isinstance(spec.get("split"), dict):
        raise ValueError("missing provisional split policy")
    split = spec["split"]
    if set(spec) == legacy:
        fields(split, {"version", "independent_test_fraction", "min_development_per_class",
                       "min_validation_per_class_per_fold", "allocation", "unit", "development_folds"})
    elif shared_digest(spec) != ENDPOINT:
        raise ValueError("unverified provisional contract")
    _check(spec)
    if (split["version"] != "a2-proposed-1"
            or split["independent_test_fraction"] != .20
            or type(split["min_development_per_class"]) is not int
            or type(split["min_validation_per_class_per_fold"]) is not int
            or split["min_development_per_class"] != 93
            or split["min_validation_per_class_per_fold"] != 20
            or split["allocation"] != "ceil per class to sealed test once after freeze"
            or split["unit"] != "case_id" or split["development_folds"] != [5, 4, 3, 2]
            or any(type(k) is not int for k in split["development_folds"])):
        raise ValueError("unrecognized split rule")
    fields(counts, set(spec["class_labels"]))
    return a2_proposal(counts, seed=seed)


def replay_a_cohort():
    """Rebuild the exact 20-row artificial C integration recipe from A's pinned source."""
    import json
    from .endpoint import EXPERIMENT, SPEC
    from .research_loader import Cohort, Flow, Observation

    example = json.loads((EXPERIMENT / "synthetic.json").read_bytes())
    schema, examples = synthetic_projection(SPEC, example)
    rows = tuple(Observation(f"fake-case-{i}", f"fake-person-{i}", f"fake-specimen-{i}",
                             f"fake-aliquot-{i}", *examples[i % 2][1:]) for i in range(20))
    return _issue(Cohort(schema, rows, Flow(20, 20, 20, {}, {}, {})), schema.origin)
