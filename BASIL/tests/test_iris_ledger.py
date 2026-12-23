from concurrent.futures import ThreadPoolExecutor

import pytest

from BASIL.scripts.iris_gateway.ledger import Ledger


def test_suspended_dedupe_and_reconciliation(tmp_path):
    ledger = Ledger(tmp_path / "private.sqlite")
    with pytest.raises(PermissionError):
        ledger.reserve("a" * 64)
    ledger.enable()
    ledger.reserve("a" * 64)
    reopened = Ledger(ledger.path)
    for key in ("a", "b"):
        with pytest.raises(PermissionError):
            reopened.reserve(key * 64)
    reopened.complete("a" * 64, "D_kwDOS_kKc84AsZEx")
    with pytest.raises(PermissionError):
        ledger.complete("a" * 64, "D_kwDOS_kKc84AsZEx")
    with pytest.raises(PermissionError):
        ledger.reserve("a" * 64)
    reopened.suspend()
    with pytest.raises(PermissionError):
        ledger.check()


def test_limits_are_atomic_and_persistent(tmp_path):
    ledger = Ledger(tmp_path / "private.sqlite", max_per_hour=1, max_per_day=2)
    ledger.enable()

    def attempt(key):
        try:
            ledger.reserve(key * 64)
            return True
        except PermissionError:
            return False

    with ThreadPoolExecutor(2) as pool:
        outcomes = list(pool.map(attempt, "ab"))
    assert sum(outcomes) == 1
    ledger.complete("ab"[outcomes.index(True)] * 64, "DC_12345678")
    assert not attempt("c")


@pytest.mark.parametrize("value", ["x", "A" * 64, "a" * 63])
def test_digest_validation(tmp_path, value):
    ledger = Ledger(tmp_path / "private.sqlite")
    with pytest.raises(ValueError):
        ledger.reserve(value)
    with pytest.raises(ValueError):
        ledger.complete("a" * 64, "not-a-node")
