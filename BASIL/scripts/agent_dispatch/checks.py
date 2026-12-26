"""Require a nonempty, zero-skip dispatch suite. Standard library only."""
import sys
import unittest
from pathlib import Path


def main():
    folder = Path(__file__).resolve().parents[2] / "tests"
    suite = unittest.TestSuite()
    for name in ("test_dispatch_policy", "test_dispatch_patch", "test_agent_dispatch",
                 "test_dispatch_governance", "test_dispatch_admission", "test_dispatch_schema",
                 "test_dispatch_pilot", "test_dispatch_ledger_safety"):
        tests = unittest.defaultTestLoader.discover(str(folder), name + ".py")
        if tests.countTestCases() < (3 if name == "test_dispatch_ledger_safety" else 5):
            raise SystemExit("missing mandatory dispatch tests")
        suite.addTests(tests)
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    return int(not result.wasSuccessful() or bool(result.skipped))


if __name__ == "__main__":
    sys.exit(main())
