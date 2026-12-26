"""GEO RA smoke tests — no live NCBI FTP."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXTURE = Path(__file__).resolve().parent / "fixtures" / "geo_ra_smoke"
sys.path.insert(0, str(ROOT / "scripts"))

from download_geo_ra_sample import sample_type_to_label  # noqa: E402
from train_nas_demo import load_ra_cohort  # noqa: E402
from verify_geo_smoke import verify  # noqa: E402


class GeoRaSmokeTests(unittest.TestCase):
    def test_sample_type_labels(self) -> None:
        self.assertEqual(sample_type_to_label("sample type: Control"), 0)
        self.assertEqual(sample_type_to_label("sample type: Case"), 1)

    def test_legacy_ra_trainer_denied(self) -> None:
        with self.assertRaisesRegex(PermissionError, "disabled"):
            load_ra_cohort(FIXTURE, n_cpgs=10)

    def test_verify_geo_smoke_fixture(self) -> None:
        expected = json.loads(
            (ROOT / "docs" / "data" / "smoke_expected_ra.json").read_text(encoding="utf-8")
        )
        errors = verify(FIXTURE, expected)
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
