"""Hand checked endpoint-label contract cases for the BRCA preview."""

import pytest


_CANONICAL = {
    "Stage I": "I",
    "Stage IA": "I",
    "Stage IB": "I",
    "Stage II": "II",
    "Stage IIA": "II",
    "Stage IIB": "II",
    "Stage III": "III",
    "Stage IIIA": "III",
    "Stage IIIB": "III",
    "Stage IIIC": "III",
    "Stage IV": "IV",
}


def normalize_stage_label(value, *, edition=None):
    """Return a frozen broad stage class or reject ambiguous input.

    This mapping is only a software fixture contract; the endpoint card remains
    blocked until the observed staging editions and domain review justify it.
    """
    if edition not in {"7th", "8th"}:
        raise ValueError("unsupported or missing staging edition")
    if not isinstance(value, str):
        raise ValueError("stage must be a string")
    normalized = " ".join(value.strip().upper().split())
    if normalized in {"STAGE X", "X", "UNKNOWN", "NOT REPORTED", ""}:
        raise ValueError("missing or unknown stage")
    if normalized.startswith("STAGE "):
        normalized = normalized[6:]
    if normalized not in {key.removeprefix("Stage ").upper() for key in _CANONICAL}:
        raise ValueError("unsupported or ambiguous stage label")
    # Fixture grouping only: retain edition externally; never infer it here.
    return _CANONICAL["Stage " + normalized]


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("Stage IA", "I"),
        (" stage iib ", "II"),
        ("STAGE IIIA", "III"),
        ("Stage IV", "IV"),
    ],
)
def test_hand_checked_stage_labels_are_normalized(raw, expected):
    assert normalize_stage_label(raw, edition="7th") == expected


@pytest.mark.parametrize(
    "raw",
    [None, "", "Unknown", "Stage X", "Stage 0", "Stage IIIC1", "T2", "Stage I/II"],
)
def test_missing_non_overall_or_ambiguous_labels_are_rejected(raw):
    with pytest.raises(ValueError):
        normalize_stage_label(raw, edition="7th")


@pytest.mark.parametrize("edition", [None, "", "6th", "unknown"])
def test_missing_or_unsupported_staging_edition_is_rejected(edition):
    with pytest.raises(ValueError):
        normalize_stage_label("Stage I", edition=edition)
