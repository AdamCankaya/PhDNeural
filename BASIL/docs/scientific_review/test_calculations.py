import math
import unittest

from calculations import effective_clusters, paired_plan, rank_diagnostic, support, width


class PlanningCalculationTests(unittest.TestCase):
    def test_wilson_precision_boundary_independently(self):
        self.assertAlmostEqual(width(93), 0.09956, places=4)
        self.assertGreater(width(92), .10)
        self.assertLessEqual(width(93), .10)

    def test_cohort_support_and_rounding(self):
        self.assertEqual(support((192, 209)), ((39, 42), (153, 167), 5))
        self.assertEqual(support((115, 125)), ((23, 25), (92, 100), None))
        self.assertIsNone(support((89, 117))[2])

    def test_paired_normal_null_mde_and_dependence(self):
        se, mde, _ = paired_plan(153, 167, .5)
        self.assertAlmostEqual(se, .02798, places=4)
        self.assertAlmostEqual(mde, .0784, places=4)
        self.assertAlmostEqual(paired_plan(153, 167, .5, delta=0)[2], .05, places=10)
        self.assertAlmostEqual(paired_plan(153, 167, .5, delta=mde)[2], .80, delta=0.0000015)
        self.assertGreater(paired_plan(153, 167, 0)[1], mde)
        self.assertLess(paired_plan(153, 167, .8)[1], mde)

    def test_tiny_holdout_has_low_precision_and_power(self):
        self.assertGreater(width(39), .14)
        self.assertLess(paired_plan(39, 42, .5)[2], .15)

    def test_cluster_design_effect_example(self):
        n, deff = effective_clusters(153, 20, .05)
        self.assertAlmostEqual(deff, 1.95)
        self.assertAlmostEqual(n, 78.46153846)

    def test_invalid_domains(self):
        for args in ((0, 20, .1), (100, 0, .1), (100, 5, 1.1), (100, 5, -.1)):
            with self.assertRaises(ValueError):
                effective_clusters(*args)
        for rho in (-1.01, 1, 1.01, math.nan):
            with self.assertRaises(ValueError):
                paired_plan(20, 20, rho)
        with self.assertRaises(ValueError):
            paired_plan(0, 20, .5)
        with self.assertRaises(ValueError):
            paired_plan(20, 20, .5, sd=-1)


    def test_independent_normal_crosscheck(self):
        # Bisection on the two-sided normal tail via erfc, independent of NormalDist.
        for a, b in ((153, 167), (39, 42), (115, 124)):
            for rho in (0, .5, .8):
                sigma = math.sqrt((1 - rho) * (a + b) / (8 * a * b))
                def power(delta):
                    return sum(math.erfc((1.95996398454 + sign * delta / sigma)
                                         / math.sqrt(2)) / 2 for sign in (-1, 1))
                lo, hi = 0., 1.
                for _ in range(60):
                    mid = (lo + hi) / 2
                    if power(mid) < .80:
                        lo = mid
                    else:
                        hi = mid
                se, estimate, prob = paired_plan(a, b, rho)
                self.assertAlmostEqual(se, sigma, places=12)
                self.assertAlmostEqual(prob, power(.05), places=10)
                self.assertAlmostEqual(estimate, hi, delta=0.0000004)

    def test_invalid_counts_and_singular_variance(self):
        for n in (0, -1, 3.5, True):
            with self.assertRaises(ValueError):
                width(n)
            with self.assertRaises(ValueError):
                support((n, 192))
        for kwargs in (dict(sd=0), dict(sd=math.nan), dict(delta=-1), dict(delta=math.inf)):
            with self.assertRaises(ValueError):
                paired_plan(30, 31, .5, **kwargs)
        self.assertGreater(paired_plan(30, 31, -.2)[0], paired_plan(30, 31, 0)[0])
        self.assertIsNone(support((1, 1))[2])
        self.assertEqual([support((n, 209))[2] for n in (116, 117, 124, 125)],
                         [None, 4, 4, 5])

    def test_ties_weighting_and_scale_shift(self):
        self.assertEqual(rank_diagnostic([([.1], [.2]), ([.7], [.8])]), (1, .75))
        self.assertEqual(rank_diagnostic([([.1], [.2]), ([.12], [.22])]), (1, 1))
        self.assertEqual(rank_diagnostic([([.2], [.2]), ([.7, .8], [.9])])[0], 2.5/3)
        for folds in ([], [([], [.1])], [([.4], [math.nan])], [([.4], [1.1])]):
            with self.assertRaises(ValueError):
                rank_diagnostic(folds)


if __name__ == "__main__":
    unittest.main()
