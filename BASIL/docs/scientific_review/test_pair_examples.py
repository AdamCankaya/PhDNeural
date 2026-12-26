"""Invented examples only. No training, participant records or partition creation."""
from itertools import permutations

import pytest

from pair_examples import EN, FOLDS, MLP, SHIFT, Y, auc, operating, paired_draws


def test_rank_reversal_and_tie():
    assert [auc(Y, p) for p in (EN, MLP, SHIFT)] == [.875, 1, .75]
    assert [auc(Y, p, FOLDS) for p in (EN, MLP, SHIFT)] == [.75, 1, 1]
    for rows in permutations(zip(Y, EN)):
        y, p = zip(*rows)
        assert auc(y, p) == .875
    assert auc((0, 1, 0, 0, 1), (.1, .9, .8, .7, .3), (0, 0, 1, 1, 1)) == 1 / 3


def test_exact_law_and_pairing():
    draws = list(paired_draws(Y, EN, SHIFT))
    assert len(draws) == 4**4
    assert draws.count(None) == 2 * 2**4
    assert 224 / 256 < 1900 / 2000
    assert set(paired_draws(Y, EN, EN)) == {None, 0}
    reverse = list(paired_draws(Y, SHIFT, EN))
    assert all(b == (None if a is None else -a) for a, b in zip(draws, reverse))


def test_threshold_and_pr():
    ap, area, cells, brier = operating((1, 0, 1, 0), (.9, .8, .5, .1))
    assert (ap, area, brier) == pytest.approx((5 / 6, 19 / 24, .2275))
    assert cells == (1, 1, 0, 2)
    assert operating(Y, (.5,) * 4)[:3] == (.5, .75, (0, 2, 0, 2))


def test_malformed():
    for p in [(0,), (0, 2), (0, float("nan")), (.2, float("inf"))]:
        with pytest.raises(ValueError):
            auc((0, 1), p)
    with pytest.raises(ValueError):
        auc(Y, EN, Y)
    with pytest.raises(ValueError):
        list(paired_draws(Y, EN, MLP[:-1]))
    with pytest.raises(ValueError):
        list(paired_draws(Y * 2, EN * 2, MLP * 2))
    with pytest.raises(ValueError):
        auc((0, 2), (.4, .5))
