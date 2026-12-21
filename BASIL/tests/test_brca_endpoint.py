"""Hand checked endpoint-label contract cases for the BRCA preview."""

import unittest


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


class EndpointLabelTests(unittest.TestCase):
    def test_hand_checked_stage_labels_are_normalized(self):
        for raw, expected in [("Stage IA", "I"), (" stage iib ", "II"),
                              ("STAGE IIIA", "III"), ("Stage IV", "IV")]:
            self.assertEqual(normalize_stage_label(raw, edition="7th"), expected)

    def test_missing_non_overall_or_ambiguous_labels_are_rejected(self):
        for raw in [None, "", "Unknown", "Stage X", "Stage 0", "Stage IIIC1", "T2", "Stage I/II"]:
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    normalize_stage_label(raw, edition="7th")

    def test_missing_or_unsupported_staging_edition_is_rejected(self):
        for edition in [None, "", "6th", "unknown"]:
            with self.subTest(edition=edition):
                with self.assertRaises(ValueError):
                    normalize_stage_label("Stage I", edition=edition)
