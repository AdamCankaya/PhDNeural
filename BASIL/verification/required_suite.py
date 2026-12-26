"""Mandatory synthetic CI rejects skipped subtests even if JUnit drops them."""

omissions = []


def pytest_deselected(items):
    if items:
        omissions.append("deselected")


def pytest_runtest_logreport(report):
    if report.skipped or getattr(report, "wasxfail", None) not in (None, False):
        omissions.append("skipped or expected failure")


def pytest_sessionfinish(session, exitstatus):
    if omissions:
        print("P0 requires every test and subtest to run without skips or expected failures")
        session.exitstatus = 1
