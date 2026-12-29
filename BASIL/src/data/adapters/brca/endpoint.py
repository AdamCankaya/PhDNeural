"""A2 provisional policy. This module cannot authorize model fitting."""
import json
import math
from pathlib import Path

EXPERIMENT = Path(__file__).resolve().parents[4] / "experiments" / "brca"


def validate_contract(spec):
    """Validate every keyword of our fixed, closed JSON Schema subset offline."""
    schema = json.loads((EXPERIMENT / "endpoint.validation.schema.json").read_bytes())
    if (schema["type"] != "object" or schema["additionalProperties"] is not False
            or not isinstance(spec, dict) or set(spec) != set(schema["required"])
            or set(spec) != set(schema["properties"])):
        raise ValueError("Unexpected A2 contract fields")
    for key, rule in schema["properties"].items():
        if set(rule) != {"const"} or json.dumps(spec[key], sort_keys=True) != json.dumps(
                rule["const"], sort_keys=True):
            raise ValueError(f"Unversioned change to {key}")
    if spec["research_training_allowed"] is not False or spec["version"] != "1.0.0":
        raise ValueError("Only provisional A2 v1.0.0 is supported")


SPEC = json.loads((EXPERIMENT / "endpoint.schema.json").read_bytes())
validate_contract(SPEC)


def nodal_label(value, edition):
    if (edition != SPEC["edition"] or not isinstance(value, str)
            or value not in SPEC["label_mapping"]):
        raise ValueError("Missing or unsupported pathologic N or edition")
    return SPEC["label_mapping"][value]


def feature_fields(columns):
    if list(columns) != SPEC["feature_allowlist"]:
        raise ValueError("Only tpm_unstranded is eligible")


def validate_example(example):
    if (example["is_synthetic"] is not True or example["endpoint_version"] != SPEC["version"]
            or example["class_labels"] != SPEC["class_labels"]):
        raise ValueError("Incompatible example")
    names = example["feature_names"]
    if (not isinstance(names, list) or not names or not isinstance(example["examples"], list)
            or any(not isinstance(name, str) or not name.strip() for name in names)
            or len(set(names)) != len(names)):
        raise ValueError("Invalid feature names")
    participants = set()
    observed = set()
    for row in example["examples"]:
        if not isinstance(row, dict):
            raise ValueError("Invalid synthetic row")
        participant = row.get("participant")
        if (not isinstance(participant, str) or not participant
                or participant != participant.strip() or participant.casefold() in participants):
            raise ValueError("Missing or duplicate synthetic participant")
        participants.add(participant.casefold())
        feature_fields(k for k in row if k not in {"participant", "edition", "ajcc_pathologic_n", "label"})
        if row["label"] != nodal_label(row["ajcc_pathologic_n"], row["edition"]):
            raise ValueError("Label mismatch")
        values = row["tpm_unstranded"]
        if (not isinstance(values, list) or len(values) != len(names)
                or any(type(x) not in (int, float) or not math.isfinite(x) or x < 0 for x in values)):
            raise ValueError("Invalid synthetic expression")
        observed.add(row["label"])
    if observed != set(SPEC["class_labels"]):
        raise ValueError("Missing example class")
