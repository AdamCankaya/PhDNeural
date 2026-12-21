"""A2 v1 synthetic bridge. These helpers cannot authorize a research run."""
from __future__ import annotations

import re
from decimal import Decimal
from math import ceil
from uuid import UUID

from ...splitting.brca import SplitPolicy
from .research_loader import Schema
from .validation import fields, identifier, names, value_for


def _check(spec):
    if (spec["version"] != "1.0.0" or spec["research_training_allowed"] is not False
            or spec["feature_allowlist"] != ["tpm_unstranded"]
            or spec["label_field"] != "diagnoses.ajcc_pathologic_n"
            or spec["class_labels"] != ["pN0", "pN1-3"] or spec["edition"] != "7th"):
        raise ValueError("unsupported provisional A2 contract")


def synthetic_projection(spec: dict, example: dict) -> tuple[Schema, tuple]:
    """Check the published synthetic example without fabricating clinical dates or joins."""
    _check(spec)
    fields(example, {"is_synthetic", "endpoint_version", "class_labels", "feature_names", "examples"})
    if (example["is_synthetic"] is not True or example["endpoint_version"] != spec["version"]
            or example["class_labels"] != spec["class_labels"]):
        raise ValueError("incompatible synthetic example")
    axis = names(example["feature_names"])
    if any(not re.fullmatch(r"ENSG[0-9]{11}\.[0-9]+(?:_PAR_Y)?", gene) for gene in axis):
        raise ValueError("invalid versioned gene axis")
    labels = names(spec["class_labels"], 2)
    schema = Schema("synthetic-a2-example", spec["version"], True, labels,
                    tuple((gene, "numeric") for gene in axis))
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
    return schema, tuple(rows[key] for key in sorted(rows))


def select_uuid(eligible: list[tuple[str, str, str]]) -> tuple[str, str, str]:
    """Select before reading labels from one case's pre-verified sample/aliquot/file links."""
    seen_files, parent = set(), {}
    for sample, aliquot, file in eligible:
        if any(str(UUID(identifier(key))) != key for key in (sample, aliquot, file)):
            raise ValueError("expected canonical UUID")
        if file in seen_files or parent.setdefault(aliquot, sample) != sample:
            raise ValueError("duplicate file or ambiguous aliquot")
        seen_files.add(file)
    if not eligible:
        raise ValueError("no eligible assay")
    return min(eligible)


def propose_split(spec: dict, counts: dict[str, int], *, seed: int) -> SplitPolicy:
    """Return a proposal for explicit review only. Never reserves data or retries a split."""
    _check(spec)
    split = spec["split"]
    if (split["allocation"] != "ceil per class to sealed test once after freeze"
            or split["unit"] != "case_id" or split["development_folds"] != [5, 4, 3, 2]):
        raise ValueError("unrecognized split rule")
    fields(counts, set(spec["class_labels"]))
    if any(type(n) is not int or n < 1 for n in counts.values()):
        raise ValueError("invalid participant counts")
    fraction = split["independent_test_fraction"]
    minimum = min(n - ceil(n * Decimal(str(fraction))) for n in counts.values())
    valid = split["min_validation_per_class_per_fold"]
    pooled = split["min_development_per_class"]
    for k in split["development_folds"]:
        if minimum >= max(pooled, valid * k):
            return SplitPolicy(split["version"], seed, k, fraction, True, 1, 1, valid,
                               pooled, "ceil_per_class")
    raise ValueError("no feasible approved candidate")
