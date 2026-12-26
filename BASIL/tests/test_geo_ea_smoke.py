"""GEO EA smoke tests — no live NCBI FTP."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXTURE = Path(__file__).resolve().parent / "fixtures" / "geo_ea_smoke"
sys.path.insert(0, str(ROOT / "scripts"))

from download_geo_ea_sample import age_to_label, parse_age_from_characteristic  # noqa: E402
from train_nas_demo import load_ea_cohort  # noqa: E402
from verify_geo_smoke import verify  # noqa: E402


class GeoEaSmokeTests(unittest.TestCase):
    def test_age_parsing_and_labels(self) -> None:
        self.assertEqual(parse_age_from_characteristic("age: 42"), 42)
        self.assertEqual(parse_age_from_characteristic("Age: 72"), 72)
        self.assertIsNone(parse_age_from_characteristic("gender: female"))
        self.assertEqual(age_to_label(49), 0)
        self.assertEqual(age_to_label(50), 1)

    def test_legacy_ea_trainer_denied(self) -> None:
        with self.assertRaisesRegex(PermissionError, "disabled"):
            load_ea_cohort(FIXTURE, n_cpgs=10)

    def test_verify_geo_smoke_fixture(self) -> None:
        expected = json.loads(
            (ROOT / "docs" / "data" / "smoke_expected_ea.json").read_text(encoding="utf-8")
        )
        errors = verify(FIXTURE, expected)
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
