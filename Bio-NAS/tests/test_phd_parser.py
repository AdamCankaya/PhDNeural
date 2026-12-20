#!/usr/bin/env python3
"""Unit tests for phd_parser master-plan → task/issue shaping."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from phd_parser import build_dashboard_plan, load_tasks, parse_master_plan, parse_plan_metadata


SAMPLE_PLAN = """# Sample Plan

## Core Objective
Ship a consistent Bio-NAS timeline.

---

## Year 1: Foundations

### Q1 Spring 2026: Cohort Sourcing
**Phases:** 1 | **Goal:** Secure datasets.
#### Step 1: Data Acquisition
* Identify multi-disease datasets.
  * Deliverables: inventory table.
  * Acceptance: five diseases listed.
* Source longitudinal match points.
  * Deliverables: matching strategy note.
"""


class PhdParserTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.plan_path = Path(self.tmp.name) / "plan.md"
        self.plan_path.write_text(SAMPLE_PLAN, encoding="utf-8")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_parses_nested_requirements_into_single_tasks(self) -> None:
        tasks = parse_master_plan(self.plan_path)
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].summary(), "Identify multi-disease datasets.")
        self.assertEqual(
            tasks[0].requirements(),
            [
                "Deliverables: inventory table.",
                "Acceptance: five diseases listed.",
            ],
        )
        self.assertEqual(tasks[0].goal, "Secure datasets.")
        self.assertIn("Spring 2026", tasks[0].quarter_label)

    def test_issue_body_includes_requirements_section(self) -> None:
        task = parse_master_plan(self.plan_path)[0]
        body = task.issue_body()
        self.assertIn("<!-- phd-sync-id:", body)
        self.assertIn("## Summary", body)
        self.assertIn("## Implementation requirements", body)
        self.assertIn("- Deliverables: inventory table.", body)
        self.assertIn("Bio-NAS/phd_bio-nas_timeline_dashboard.html", body)

    def test_dashboard_plan_exposes_requirements(self) -> None:
        tasks = parse_master_plan(self.plan_path)
        title, objective = parse_plan_metadata(self.plan_path)
        plan = build_dashboard_plan(tasks, title, objective)
        task0 = plan["years"][0]["quarters"][0]["steps"][0]["tasks"][0]
        self.assertEqual(task0["text"], "Identify multi-disease datasets.")
        self.assertEqual(len(task0["requirements"]), 2)

    def test_live_master_plan_has_six_semesters(self) -> None:
        live = ROOT / "phd_bio-nas_master_plan.md"
        tasks = load_tasks(live)
        self.assertEqual(len(tasks), 24)
        self.assertEqual(len({t.task_id for t in tasks}), 24)
        for i in range(6):
            term = tasks[i * 4:(i + 1) * 4]
            season = ("Spring", "Summer", "Fall")[i % 3]
            self.assertEqual([t.step_title for t in term],
                             ["Research", "Code development", "Decision", "Publication and writing"])
            self.assertTrue(all(t.issue_title().startswith(
                f"[S{i + 1} {season} {2027 + i // 3}]") for t in term))
            self.assertTrue(all(t.requirements()[-1].startswith("Deliverable") for t in term))
        for task in tasks:
            self.assertGreaterEqual(
                len(task.requirements()),
                1,
                msg=f"{task.task_id} missing nested requirements",
            )
            self.assertTrue(task.goal, msg=f"{task.task_id} missing goal")


    def test_offline_sync_recognizes_published_issues_without_private_state(self):
        from unittest.mock import patch
        import sync_phd_to_github as sync
        with tempfile.TemporaryDirectory() as temp:
            state = Path(temp) / "missing.json"
            with patch.object(sync, "DEFAULT_STATE_PATH", state), patch("builtins.print"):
                summary = sync.offline_dry_run(load_tasks(), state)
                self.assertEqual(summary["created"], 0)
                self.assertEqual(summary["skipped"], 24)
                other = sync.offline_dry_run(load_tasks(), state.with_name("other.json"))
                self.assertEqual(other["created"], 24)

    def test_published_pages_match_plan_and_issue_links(self):
        from render_master_plan_html import load_issue_map, render
        mapping = load_issue_map()
        self.assertEqual(set(mapping), {t.task_id for t in load_tasks()})
        self.assertEqual(len(set(mapping.values())), 24)
        for detailed, filename in [(True, "phd_bio-nas_master_plan.html"),
                                   (False, "phd_bio-nas_timeline_dashboard.html")]:
            page = (ROOT / filename).read_text(encoding="utf-8")
            self.assertTrue(page == render(detailed), "Regenerate the timeline and master plan")
            for phrase in ("C Random sparse NAS", "D Hard biological NAS",
                           "E Adaptive biological NAS", "Parkinson\u2019s (provisional)",
                           "Epigenetic aging is auxiliary", "Longitudinal work is optional"):
                self.assertIn(phrase, page)
            for number in mapping.values():
                self.assertIn(f"/issues/{number}\"", page)
            for date in ("2027-11-15", "2028-04-15", "2028-08-15"):
                self.assertIn(date, page)


if __name__ == "__main__":
    unittest.main()
