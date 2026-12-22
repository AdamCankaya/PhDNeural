"""Strict normalized input checks. Error messages omit record values and identifiers."""
from __future__ import annotations

import math
import re
from datetime import date
from typing import Any

_FORBIDDEN = re.compile(
    r"ajcc|stage|diagnos|death|deceas|survival|followup|censor|recurr|progression|"
    r"outcome|target|phenotype|severity|treatment|therapy|vitalstatus|eventobserved|"
    r"sampletype|tumordescriptor|tissuetype|participantid|caseid|specimenid|aliquotid|"
    r"submitterid|sampleid|fileid|patientid|diagnosisid|therapy|label|postindex|metastasis|"
    r"^tnm$|^days(to|since)|tissuesourcesite|workflowversion|^event$|^status$"
)


def identifier(value: Any) -> str:
    if not isinstance(value, str) or not value or value.strip() != value or not value.isprintable():
        raise ValueError("expected a nonempty, canonical string")
    return value


def names(values: Any, minimum: int = 1) -> tuple[str, ...]:
    if not isinstance(values, (list, tuple)) or len(values) < minimum:
        raise ValueError("too few or unordered identifiers")
    result = tuple(identifier(value) for value in values)
    if len(set(result)) != len(result):
        raise ValueError("duplicate identifier")
    return result


def fields(record: Any, required: set[str]) -> None:
    if not isinstance(record, dict) or set(record) != required:
        raise ValueError("missing or unexpected fields")


def unique_object(pairs: list[tuple[str, Any]]) -> dict:
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate JSON key")
    return result


def feature_schema(columns: dict, endpoint: str, excluded: tuple[str, ...]):
    if not isinstance(columns, dict) or not columns:
        raise ValueError("empty feature allowlist")
    if not isinstance(excluded, (tuple, list)):
        raise ValueError("expected a list of forbidden feature names")
    forbidden = {canonical(key) for key in (endpoint, *excluded)}
    seen = set()
    for name, kind in columns.items():
        key = canonical(name)
        if not key or key in seen or key in forbidden or _FORBIDDEN.search(key):
            raise ValueError("ambiguous or unsafe baseline feature")
        if kind not in ("numeric", "categorical"):
            raise ValueError("unsupported feature type")
        seen.add(key)
    return tuple(columns.items())


def canonical(name: str) -> str:
    return re.sub("[^a-z0-9]", "", identifier(name).casefold())


def value_for(value: Any, kind: str) -> float | str | None:
    if value is None:
        return None
    if kind == "categorical":
        return identifier(value)
    if type(value) not in (float, int):
        raise ValueError("numeric feature must be a number or null")
    try:
        number = float(value)
    except OverflowError:
        raise ValueError("out of range numeric feature") from None
    if not math.isfinite(number):
        raise ValueError("non-finite feature")
    return number


def instant(value: Any, unit: str) -> int:
    """Use one supplied time axis. Calendar dates are validated before conversion."""
    if unit == "days" and type(value) is int:
        return value
    if unit == "iso_date" and isinstance(value, str) and re.fullmatch(r"\d{4}-\d\d-\d\d", value):
        try:
            return date.fromisoformat(value).toordinal()
        except ValueError:
            pass
    raise ValueError("invalid date or time unit")
