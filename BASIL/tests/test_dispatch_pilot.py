"""Phase zero tests, fabricated continuity only."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from agent_dispatch.ledger import Denied
from agent_dispatch.pilot import rehearse


class PilotTests(unittest.TestCase):
    def test_read_only(self):
        result = rehearse()
        self.assertEqual((result["scope"], result["state"], result["ownership"]), ([], "complete", "released"))
        self.assertTrue(result["verified"])

    def test_local_custody(self):
        with self.assertRaises(Denied):
            rehearse(released=False)

    def test_emergency_stop_prevents_acceptance(self):
        result = rehearse(stop=True)
        self.assertEqual(result["state"], "blocked")
        self.assertFalse(result["verified"])

    def test_no_fallback(self):
        result = rehearse()
        for key in ("api_budget_usd", "remote_writes", "model_calls", "continuation"):
            self.assertFalse(result[key])

    def test_dissent(self):
        self.assertEqual(rehearse(decision="needs-review")["state"], "blocked")

    def test_invalid_output(self):
        with self.assertRaises((Denied, ValueError)):
            rehearse(decision="publish")
