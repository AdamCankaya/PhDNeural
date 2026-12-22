"""Regression tests for the public-safe permanent agent overview."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import render_master_plan_html


class GovernanceDashboardTests(unittest.TestCase):
    def test_generated_pages_match_and_preserve_progress(self):
        for detailed, name in ((True, "master_plan"), (False, "timeline_dashboard")):
            page = render_master_plan_html.render(detailed)
            self.assertEqual((ROOT / f"phd_basil_{name}.html").read_text(encoding="utf-8"), page)
            self.assertIn("localStorage", page)
            self.assertNotIn('<article class="agent-card"', page)
            self.assertIn("Investigator guide", page)
            for number in render_master_plan_html.load_issue_map().values():
                self.assertIn(f"/issues/{number}", page)

    def test_registry_roles_render_as_escaped_linked_cards(self):
        roles = [{"id": f"{n:02d}", "title": f"{n:02d} — BASIL | Role {n}",
                  "identifier": f"ROLE_{n}", "divisions": ["Engineering"],
                  "summary": "<verified>", "charter": f"BASIL/docs/agents/agent_{n:02d}/ROLE.md",
                  "registration": "DOCUMENTED"} for n in range(1, 8)]
        with tempfile.TemporaryDirectory() as directory:
            registry_path = Path(directory) / "docs/agents/agent_registry.json"
            registry_path.parent.mkdir(parents=True)
            registry_path.write_text(json.dumps({"roles": roles}), encoding="utf-8")
            with patch.object(render_master_plan_html, "ROOT", Path(directory)):
                html = render_master_plan_html.render_agent_overview()
        self.assertIn("&lt;verified&gt;", html)
        self.assertEqual(html.count('class="agent-card"'), 7)
        self.assertIn("01 — BASIL | Role 1", html)
        self.assertIn('href="https://github.com/AdamCankaya/PhDNeural/blob/main/BASIL/docs/agents/agent_07/ROLE.md"', html)


if __name__ == "__main__":
    unittest.main()
