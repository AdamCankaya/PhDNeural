"""P0 independent demo fixture and legacy quarantine regressions."""
from __future__ import annotations

import sys
import os
import subprocess
import tempfile
import unittest
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.integrity.demo import COUNT, SEED, WARNING, smoke_report


class SyntheticDemoTests(unittest.TestCase):
    def test_report_is_deterministic_and_explicitly_ineligible(self):
        first = smoke_report()
        self.assertEqual(first, smoke_report())
        self.assertEqual(first["warning"], WARNING)
        self.assertEqual(first["records"][0]["seed"], SEED)
        self.assertTrue(first["is_synthetic"])
        self.assertFalse(first["research_eligible"])
        self.assertFalse(first["scientific_evidence"])
        self.assertEqual(first["synthetic_record_count"], COUNT)
        self.assertEqual(len(first["records"]), COUNT)
        for record in first["records"]:
            self.assertTrue(record["is_synthetic"])
            self.assertEqual(record["label_origin"], "deterministic_software_fixture")
            self.assertEqual(record["source"], first["source"])
            self.assertEqual(record["synthetic_record_count"], COUNT)

    def test_no_publication_or_patient_paths_in_report(self):
        report = smoke_report()
        self.assertNotIn("prediction", report)
        self.assertNotIn("clinical_result", report)
        self.assertNotIn("publication_path", report)


class LegacyQuarantineTests(unittest.TestCase):
    SCRIPTS = (
        "train_nas_ad_demo.py",
        "train_nas_demo.py",
        "train_nas_mock_demo.py",
        "train_toy_nas_cpu.py",
        "docker_entrypoint.py",
        "build_dashboard.py",
        "download_mock_sample.py",
    )

    def test_all_legacy_clis_reject_default_and_hostile_inputs_without_writes(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = root / "fabricated"
            data.mkdir()
            fixture = data / "fixture.json"
            fixture.write_text(
                json.dumps({"is_synthetic": True, "label_origin": "fabricated"}),
                encoding="utf-8",
            )
            ready = data / ".ready"
            ready.write_text("fabricated marker", encoding="utf-8")
            manifest = data / "manifest.json"
            manifest.write_text(
                json.dumps({"is_synthetic": True, "source": "fabricated"}),
                encoding="utf-8",
            )

            def snapshot():
                return {
                    p.relative_to(root).as_posix(): p.read_bytes()
                    for p in root.rglob("*")
                    if p.is_file()
                }

            original = snapshot()
            hostile = os.environ.copy()
            hostile.update({
                "BRCA_DIR": str(data),
                "BRCA_DATA_DIR": str(data),
                "TCGA_SAMPLE_OUT": str(data),
                "DATA_DIR": str(data),
                "BASIL_RUN_MODE": "research",
                "BASIL_ALLOW_RESEARCH": "1",
                "SKIP_BRCA_NAS": "0",
                "SKIP_NAS_DEMO": "0",
                "BRCA_MANIFEST": str(manifest),
            })
            for name in self.SCRIPTS:
                script = ROOT / "scripts" / name
                commands = (
                    [sys.executable, str(script)],
                    [sys.executable, str(script), "--data-dir", str(data), "--brca"],
                    [sys.executable, str(script), "--data-dir", str(data),
                     "--manifest", str(manifest), "--out-dir", str(root / "output")],
                )
                for command in commands:
                    with self.subTest(script=name, args=command[2:]):
                        for environment in (None, hostile):
                            result = subprocess.run(
                                command, cwd=ROOT, env=environment,
                                capture_output=True, text=True, timeout=10,
                            )
                            self.assertNotEqual(result.returncode, 0)
                            message = (result.stderr + result.stdout).lower()
                            self.assertTrue(
                                any(word in message for word in
                                    ("disabled", "refused", "quarantined")),
                                message,
                            )
                            self.assertEqual(snapshot(), original)


if __name__ == "__main__":
    unittest.main()
