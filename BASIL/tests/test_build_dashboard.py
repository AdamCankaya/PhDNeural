"""A legacy report cannot make smoke, stale or untrusted outputs eligible."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_dashboard


class ReportQuarantineTests(unittest.TestCase):
    def test_legacy_inputs_refused_before_any_read(self):
        for name in ("build_html", "disease_row", "load_matching_summary", "main"):
            for payload in ({"is_synthetic": True}, {"is_synthetic": False},
                            {"run_purpose": "research", "ready": True}, {"predictions": []}):
                with self.subTest(name=name, payload=payload), patch("builtins.open") as read:
                    with self.assertRaisesRegex(PermissionError, "disabled"):
                        getattr(build_dashboard, name)(payload)
                    read.assert_not_called()
