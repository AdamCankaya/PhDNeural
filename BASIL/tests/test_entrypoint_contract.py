"""Deployment contract checks. Actual mount and uid tests run in the Linux job."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]


class EntrypointTests(unittest.TestCase):
    def test_only_input_free_synthetic_service(self):
        services = yaml.safe_load((ROOT / "docker-compose.yml").read_text())["services"]
        self.assertEqual(set(services), {"synthetic"})
        spec = services["synthetic"]
        self.assertTrue(spec["read_only"])
        self.assertEqual(spec["user"], "10001:10001")
        self.assertEqual(spec["network_mode"], "none")
        self.assertEqual(spec["cap_drop"], ["ALL"])
        self.assertEqual(spec["security_opt"], ["no-new-privileges:true"])
        self.assertFalse(set(spec) & {"volumes", "volumes_from", "env_file", "secrets",
                                      "privileged", "devices", "entrypoint", "command"})
        self.assertEqual(len(spec["tmpfs"]), 1)
        self.assertTrue(spec["tmpfs"][0].startswith("/basil/synthetic:"))
        for flag in ("noexec", "nosuid", "nodev", "uid=10001", "gid=10001", "mode=0700"):
            self.assertIn(flag, spec["tmpfs"][0])

    def test_no_acquisition_or_training_in_image(self):
        entry = (ROOT / "docker/entrypoint.sh").read_text()
        self.assertIn("run_integrity.py synthetic", entry)
        dockerfile = (ROOT / "docker/Dockerfile").read_text()
        for word in ("download_", "train_", "build_dashboard", "SKIP_", "TCGA", ".ready"):
            self.assertNotIn(word, entry + dockerfile)
        context = (ROOT / ".dockerignore").read_text().splitlines()
        self.assertIn("**", context)
        self.assertEqual({s for s in context if s.startswith("!") and not s.endswith("/")},
                         {"!docker/entrypoint.sh", "!docker/Dockerfile", "!scripts/run_integrity.py",
                          "!src/integrity/__init__.py", "!src/integrity/demo.py",
                          "!src/integrity/gate.py", "!src/integrity/storage.py"})

    def test_preflight_denies_before_reading_any_input(self):
        for mode in ("research", "publish"):
            result = subprocess.run([sys.executable, "-IB", str(ROOT / "scripts/run_integrity.py"), mode],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 2, result.stderr)
            report = json.loads(result.stdout)
            self.assertIs(report["authorized"], False)
            self.assertIn("provisional_endpoint_not_frozen", report["reasons"])
