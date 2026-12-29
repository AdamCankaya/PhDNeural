"""Synthetic arithmetic references for the provisional A2 estimands.

These tests exercise review examples only. They do not call fitted models or
assert empirical performance.
"""
from __future__ import annotations

import unittest


def auc_from_vector(vector: str) -> float:
    """Pooled AUROC for alternating negative, positive scores by fold."""
    if not vector or len(vector) % 2 or not vector.isascii() or not vector.isdigit():
        raise ValueError("expected complete negative/positive decimal pairs")
    negatives = [int(vector[i]) for i in range(0, len(vector), 2)]
    positives = [int(vector[i]) for i in range(1, len(vector), 2)]
    credit = sum((positive > negative) + 0.5 * (positive == negative)
                 for positive in positives for negative in negatives)
    return credit / (len(positives) * len(negatives))


def within_fold_auc(vector: str) -> float:
    """Pair-weighted within-fit AUROC for one positive and negative per fold."""
    if not vector or len(vector) % 2 or not vector.isascii() or not vector.isdigit():
        raise ValueError("expected complete negative/positive decimal pairs")
    credit = sum((int(vector[i + 1]) > int(vector[i])) +
                 0.5 * (vector[i + 1] == vector[i]) for i in range(0, len(vector), 2))
    return credit / (len(vector) // 2)


def paired_valid_counts(draws: int, en_invalid: set[int], mlp_invalid: set[int]) -> tuple[int, int, int]:
    """Return each model's valid count and the count on common paired draws."""
    universe = set(range(1, draws + 1))
    if not en_invalid <= universe or not mlp_invalid <= universe:
        raise ValueError("invalid draw index")
    return (len(universe - en_invalid), len(universe - mlp_invalid),
            len(universe - (en_invalid | mlp_invalid)))


class ReviewEstimandArithmeticTests(unittest.TestCase):
    def test_sage_r19_pooled_and_same_fit_reference_values(self):
        elastic_net = "143265"
        self.assertAlmostEqual(auc_from_vector(elastic_net), 5 / 9)
        self.assertAlmostEqual(within_fold_auc(elastic_net), 1 / 3)
        # MLP vectors and paired differences from Sage's fabricated examples.
        references = {
            "146532": (0, 0),
            "123465": (0, 1 / 3),
            "124365": (-1 / 9, 0),
            "124563": (-1 / 9, 1 / 3),
            "123654": (1 / 9, 1 / 3),
        }
        for mlp, (pooled_delta, within_delta) in references.items():
            with self.subTest(mlp=mlp):
                self.assertAlmostEqual(auc_from_vector(mlp) - auc_from_vector(elastic_net),
                                       pooled_delta)
                self.assertAlmostEqual(within_fold_auc(mlp) - within_fold_auc(elastic_net),
                                       within_delta)

    def test_auc_awards_half_credit_for_ties(self):
        self.assertAlmostEqual(auc_from_vector("1122"), 0.5)
        self.assertAlmostEqual(within_fold_auc("1122"), 0.5)
        self.assertAlmostEqual(auc_from_vector("11"), 0.5)
        self.assertAlmostEqual(within_fold_auc("11"), 0.5)

    def test_pair_weighting_uses_each_fold_positive_negative_count(self):
        fold_aucs = (1.0, 0.0)
        pair_counts = (1, 9)
        weighted = sum(auc * pairs for auc, pairs in zip(fold_aucs, pair_counts)) / sum(pair_counts)
        unweighted = sum(fold_aucs) / len(fold_aucs)
        self.assertEqual(weighted, 0.1)
        self.assertEqual(unweighted, 0.5)

    def test_r20_common_support_suppresses_1899_and_allows_1900(self):
        en_invalid = set(range(1, 52))
        mlp_invalid_1899 = set(range(51, 102))
        self.assertEqual(paired_valid_counts(2000, en_invalid, mlp_invalid_1899),
                         (1949, 1949, 1899))
        mlp_invalid_1900 = set(range(50, 101))
        self.assertEqual(paired_valid_counts(2000, en_invalid, mlp_invalid_1900),
                         (1949, 1949, 1900))

        for failures, expected in ((mlp_invalid_1899, False), (mlp_invalid_1900, True)):
            en, mlp, joint = paired_valid_counts(2000, en_invalid, failures)
            self.assertGreaterEqual(min(en, mlp), 1900)
            self.assertEqual(joint >= 1900, expected)

    def test_paired_support_requires_both_models_valid_on_same_draw(self):
        self.assertEqual(paired_valid_counts(3, {1}, {2}), (2, 2, 1))
        for invalid in ({0}, {4}):
            with self.assertRaises(ValueError):
                paired_valid_counts(3, invalid, set())

    def test_rank_vectors_require_complete_decimal_pairs(self):
        for vector in ("", "123", "1x22"):
            with self.subTest(vector=vector), self.assertRaises(ValueError):
                auc_from_vector(vector)


if __name__ == "__main__":
    unittest.main()
