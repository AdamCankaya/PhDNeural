"""Optional differential check against the reviewed public C3 source tree.

Run with the project interpreter and pass the path to a reviewed checkout.
No model construction, data access, training or sampling of study partitions.
"""
from itertools import product
from pathlib import Path
import sys

import numpy as np

from pair_examples import EN, FOLDS, MLP, SHIFT, Y, auc, operating, paired_draws


def main(root):
    sys.path.insert(0, str(Path(root).resolve() / "BASIL"))
    from src.evaluation import brca as c

    y = np.array(Y, dtype=bool)
    weights = np.array([np.bincount(ix, minlength=4)
                        for ix in product(range(4), repeat=4)])
    for rival in (SHIFT, MLP, EN):
        results = []
        for vector in (EN, rival):
            s = c._scores(y, np.array(vector), .5, weights)
            results.append(s["auroc"])
        ref = list(paired_draws(Y, EN, rival))
        np.testing.assert_allclose(results[1] - results[0], np.array(ref, dtype=float),
                                   atol=1e-14, equal_nan=True)
        def points(ix):
            return {name: c._point(y[ix], np.array(p)[ix], .5)
                    for name, p in (("elastic_net", EN), ("mlp", rival))}
        pooled = points(slice(None))
        pooled["provenance"] = {}
        delta = pooled["mlp"]["metrics"]["auroc"] - pooled["elastic_net"]["metrics"]["auroc"]
        pooled["mlp_minus_elastic_net"] = {"metrics": {"auroc": delta}}
        entry = {"folds": [points(slice(0, 2)), points(slice(2, 4))], "pooled": pooled}
        diag = c._within_fold(entry)
        assert diag["same_fold_pairs"] == 2
        assert diag["mlp_minus_elastic_net"] == auc(Y, rival, FOLDS) - auc(Y, EN, FOLDS)
        assert bool(diag["unstable"]) == (rival != MLP)
    for n in (1899, 1900):
        scores = np.r_[np.ones(n), np.full(2000 - n, np.nan)]
        assert (c._interval(scores, 1900)["bounds"] is None) == (n < 1900)
    for p in ((.8, .9, .1, .5), (.5,) * 4, (.25,) * 4):
        ap, _, cells, brier = operating(Y, p)
        point = c._point(y, np.array(p), .5)
        metrics = point["metrics"]
        np.testing.assert_array_equal(np.ravel(point["confusion_counts"]), cells)
        np.testing.assert_allclose([metrics["average_precision"], metrics["brier_score"]],
                                   [ap, brier])
        assert (metrics["positive_predictive_value"] is None) == (max(p) < .5)
    print("Fabricated C3 arithmetic agrees on 3 x 256 draws, flags, cutoffs and points.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable assertions")
    main(sys.argv[1])
