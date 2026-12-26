"""Stream A guards for mandatory BASIL checks and pinned GitHub Actions."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[2]
WORKFLOWS = ROOT / ".github" / "workflows"
PINNED_ACTION = re.compile(r"^[^\s]+@[0-9a-f]{40}$")


def load_workflow(filename: str) -> dict:
    data = yaml.safe_load((WORKFLOWS / filename).read_text(encoding="utf-8"))
    # PyYAML treats an unquoted "on" key as boolean True.
    if True in data:
        data["on"] = data.pop(True)
    return data


class StreamACheckWorkflowTests(unittest.TestCase):
    def test_pull_request_and_merge_queue_events_are_unfiltered(self) -> None:
        for filename in ("basil-tests.yml", "basil-p0.yml"):
            with self.subTest(workflow=filename):
                events = load_workflow(filename).get("on", {})
                self.assertIn("main", events["push"]["branches"])
                self.assertIn("pull_request", events)
                self.assertIn("merge_group", events)
                for event in ("pull_request", "merge_group"):
                    self.assertIsNone(events[event])

    def test_required_job_names_and_no_soft_failure(self) -> None:
        expected = {
            "basil-p0.yml": {"Mandatory combined BASIL P0", "Synthetic container isolation"},
            "basil-tests.yml": {"BASIL unit tests", "BASIL continuity validation"},
        }
        for filename, names in expected.items():
            jobs = load_workflow(filename).get("jobs", {})
            with self.subTest(workflow=filename):
                self.assertTrue(names.issubset({job.get("name") for job in jobs.values()}))
                for job_id, job in jobs.items():
                    with self.subTest(job=job_id):
                        self.assertEqual(job.get("runs-on"), "ubuntu-24.04")
                        self.assertNotIn("if", job)
                        self.assertNotIn("continue-on-error", job)
                        self.assertNotIn("self-hosted", job.get("runs-on", []))

    def test_workflow_permissions_are_read_only_and_actions_pinned(self) -> None:
        for filename in ("basil-tests.yml", "basil-p0.yml"):
            workflow = load_workflow(filename)
            with self.subTest(workflow=filename):
                self.assertEqual(workflow.get("permissions"), {"contents": "read"})
                for job_id, job in workflow.get("jobs", {}).items():
                    for index, step in enumerate(job.get("steps", [])):
                        self.assertNotIn("if", step)
                        self.assertNotIn("continue-on-error", step)
                        if "uses" not in step:
                            continue
                        with self.subTest(job=job_id, step=index):
                            self.assertRegex(step["uses"], PINNED_ACTION)
                            if step["uses"].startswith("actions/checkout@"):
                                self.assertFalse(step.get("with", {}).get("persist-credentials", True))

    def test_required_test_commands_and_no_skip_policy(self) -> None:
        p0 = load_workflow("basil-p0.yml")
        tests = load_workflow("basil-tests.yml")
        p0_runs = "\n".join(
            step.get("run", "")
            for job in p0.get("jobs", {}).values()
            for step in job.get("steps", [])
        )
        test_runs = "\n".join(
            step.get("run", "")
            for job in tests.get("jobs", {}).values()
            for step in job.get("steps", [])
        )
        self.assertIn("BASIL/scripts/verify_candidate.py", p0_runs)
        self.assertIn("BASIL/scripts/validate_agent_continuity.py", test_runs)
        self.assertIn("required_suite", test_runs)
        self.assertIn("test_agent_continuity.py", test_runs)
        self.assertIn("test_stream_a_ci.py", test_runs)
        self.assertNotRegex(test_runs, r"pytest[^\n]*--allow-skips")


    def test_proposed_enforcement_targets_exact_producers(self):
        import json

        proposal = json.loads((ROOT / "BASIL/verification/proposed-main-ruleset.json").read_text())
        self.assertEqual(proposal["bypass_actors"], [])
        self.assertEqual(proposal["conditions"]["ref_name"], {"include": ["refs/heads/main"], "exclude": []})
        params = proposal["rules"][0]["parameters"]
        self.assertIs(params["strict_required_status_checks_policy"], True)
        checks = params["required_status_checks"]
        actual = {job["name"] for filename in ("basil-tests.yml", "basil-p0.yml")
                  for job in load_workflow(filename)["jobs"].values()}
        self.assertEqual({(c["context"], c["integration_id"]) for c in checks},
                         {(name, 15368) for name in actual})


if __name__ == "__main__":
    unittest.main()
