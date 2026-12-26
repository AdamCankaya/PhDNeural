"""Run all governance modules. Treat omissions, skips and expected failures as errors."""
from pathlib import Path

import pytest


class Coverage:
    def __init__(self):
        self.omitted = False
        self.modules = set()

    def pytest_deselected(self, items):
        self.omitted |= bool(items)

    def pytest_runtest_logreport(self, report):
        self.omitted |= report.skipped or hasattr(report, "wasxfail")
        if report.when == "call" and report.passed:
            self.modules.add(Path(report.nodeid.split("::", 1)[0]).name)


def main():
    names = {"test_agent_continuity.py", "test_governance_dashboard.py",
             "test_governance_lifecycle.py", "test_governance_drift.py",
             "test_governance_adoption.py", "test_governance_transfer.py"}
    coverage = Coverage()
    result = pytest.main(["-q", "--tb=short", "--maxfail=3", "--disable-plugin-autoload",
                          "-p", "no:cacheprovider", *["BASIL/tests/" + n for n in sorted(names)]],
                         plugins=[coverage])
    return int(result != 0 or coverage.omitted or coverage.modules != names)


if __name__ == "__main__":
    raise SystemExit(main())
