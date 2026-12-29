"""Independent arithmetic on invented score vectors only. No data or model API."""
from itertools import product
from math import isfinite


def check(y, *scores):
    if not y or any(len(p) != len(y) for p in scores):
        raise ValueError("unpaired inputs")
    if any(type(v) is not int or v not in (0, 1) for v in y):
        raise ValueError("expected binary labels")
    if any(not isfinite(x) or not 0 <= x <= 1 for p in scores for x in p):
        raise ValueError("invalid score")


def auc(y, p, folds=None):
    """Enumerate all positive-negative ordered pairs, optionally within fits."""
    check(y, p)
    if folds is None:
        folds = [0] * len(y)
    if len(folds) != len(y):
        raise ValueError("unpaired folds")
    wins = pairs = 0
    for fold in set(folds):
        pos = [x for f, t, x in zip(folds, y, p) if f == fold and t]
        neg = [x for f, t, x in zip(folds, y, p) if f == fold and not t]
        if not pos or not neg:
            raise ValueError("missing class")
        wins += sum((a > b) + 0.5 * (a == b) for a, b in product(pos, neg))
        pairs += len(pos) * len(neg)
    return wins / pairs


Y = (0, 1, 0, 1)
FOLDS = (0, 0, 1, 1)
EN = (.5, .5, .2, .8)
MLP = (.4, .5, .4, .5)
SHIFT = (.1, .2, .8, .9)


def paired_draws(y, en, mlp):
    """Exact tiny n-out-of-n replacement law. None marks undefined AUROC."""
    check(y, en, mlp)
    n = len(y)
    if n > 5:
        raise ValueError("tiny examples only")
    for ix in product(range(n), repeat=n):
        labels = [y[i] for i in ix]
        if len(set(labels)) < 2:
            yield None
        else:
            yield auc(labels, [mlp[i] for i in ix]) - auc(labels, [en[i] for i in ix])


def operating(y, p):
    check(y, p)
    if set(y) != {0, 1}:
        raise ValueError("missing class")
    ap = area = recall = 0.
    precision = 1.
    for cut in sorted(set(p), reverse=True):
        labels = [t for t, x in zip(y, p) if x >= cut]
        r, q = sum(labels) / sum(y), sum(labels) / len(labels)
        ap += (r - recall) * q
        area += (r - recall) * (q + precision) / 2
        recall, precision = r, q
    cells = tuple(sum(t == a and (x >= .5) == b for t, x in zip(y, p))
                  for a, b in product((0, 1), repeat=2))
    return ap, area, cells, sum((t - x)**2 for t, x in zip(y, p)) / len(y)


if __name__ == "__main__":
    for model in (EN, MLP, SHIFT):
        print("fabricated pooled and same-fit", auc(Y, model), auc(Y, model, FOLDS))
    draws = list(paired_draws(Y, EN, SHIFT))
    print("defined / total", len(draws) - draws.count(None), len(draws))
    print("AP, PR trapezoid, TN FP FN TP, Brier", operating((1, 0, 1, 0), (.9, .8, .5, .1)))
