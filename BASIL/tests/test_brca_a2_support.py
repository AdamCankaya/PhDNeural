"""Independent planning arithmetic checks for the provisional A2 worksheet.

Tests use published aggregate planning counts and fabricated boundary values.
No participant partitions or assignments are generated.
"""
from __future__ import annotations

import json
import math
from pathlib import Path


WORKSHEET = Path(__file__).resolve().parents[1] / "experiments" / "brca" / "precision_worksheet.json"
Z_95 = 1.96
TARGET_HALF_WIDTH = 0.10
MIN_DEVELOPMENT_CLASS = 93
MIN_VALIDATION_CLASS_PER_FOLD = 20
MAX_FOLDS = 5


def planning_half_width(n: int) -> float:
    if type(n) is not int or n <= 0:
        raise ValueError("class support must be a positive integer")
    return Z_95 / (2 * math.sqrt(n + Z_95**2))


def class_plan(eligible: int) -> dict[str, int | None]:
    if type(eligible) is not int or eligible < 0:
        raise ValueError("eligible count must be a nonnegative integer")
    reserved = math.ceil(eligible / 5)
    development = eligible - reserved
    feasible = (
        [k for k in range(2, MAX_FOLDS + 1) if development // k >= MIN_VALIDATION_CLASS_PER_FOLD]
        if development >= MIN_DEVELOPMENT_CLASS else []
    )
    return {
        "eligible": eligible,
        "reserved": reserved,
        "development": development,
        "folds": max(feasible) if feasible else None,
    }


def balanced_fold_counts(n: int, folds: int) -> list[int]:
    quotient, remainder = divmod(n, folds)
    return [quotient + (index < remainder) for index in range(folds)]


def test_precision_worksheet_reconstructs_each_sensitivity_row():
    worksheet = json.loads(WORKSHEET.read_text(encoding="utf-8"))
    assert worksheet["minimum_development_count"] == MIN_DEVELOPMENT_CLASS
    assert worksheet["minimum_per_validation_fold"] == MIN_VALIDATION_CLASS_PER_FOLD
    for retention, key in (
        (1.00, "baseline"),
        (0.90, "retain_90_percent"),
        (0.75, "retain_75_percent"),
        (0.60, "retain_60_percent"),
    ):
        row = worksheet[key]
        retained = [math.floor(n * retention) for n in worksheet["baseline"]["eligible"]]
        assert row["eligible"] == retained
        plans = [class_plan(n) for n in retained]
        assert row["test"] == [p["reserved"] for p in plans]
        assert row["development"] == [p["development"] for p in plans]
        expected_k = min(p["folds"] for p in plans) if all(p["folds"] for p in plans) else None
        assert row["largest_k"] == expected_k
        if expected_k is None:
            assert row["validation"] is None
            continue
        for c, development in enumerate(row["development"]):
            counts = balanced_fold_counts(development, expected_k)
            assert row["validation"][c] == [min(counts), max(counts)]
            assert sum(counts) == development
            assert all(development - size > 0 for size in counts)
            assert max(counts) - min(counts) <= 1
            assert min(counts) >= worksheet["minimum_per_validation_fold"]


def test_classwise_ceiling_reserve_reconciles_for_fabricated_counts():
    for eligible in range(251):
        plan = class_plan(eligible)
        assert plan["reserved"] == math.ceil(eligible / 5)
        assert plan["development"] == eligible - plan["reserved"]
        assert plan["reserved"] + plan["development"] == eligible
        if plan["folds"] is not None:
            assert plan["development"] >= MIN_DEVELOPMENT_CLASS
            assert plan["development"] // plan["folds"] >= MIN_VALIDATION_CLASS_PER_FOLD


def test_wilson_recall_planning_floor_is_93():
    assert planning_half_width(92) > TARGET_HALF_WIDTH
    assert planning_half_width(93) <= TARGET_HALF_WIDTH
    assert math.isclose(planning_half_width(93), 0.09959, rel_tol=0, abs_tol=1e-5)


def test_r13_minority_boundaries_116_117_124_125():
    expected = {116: (92, None), 117: (93, 4), 124: (99, 4), 125: (100, 5)}
    for eligible, (development, folds) in expected.items():
        plan = class_plan(eligible)
        assert (plan["development"], plan["folds"]) == (development, folds)
    assert class_plan(209)["folds"] == 5
    assert class_plan(116)["folds"] is None


def test_invalid_counts_fail_closed():
    for count in (-1, True, 1.0):
        try:
            class_plan(count)
        except ValueError:
            pass
        else:
            raise AssertionError(f"accepted invalid count {count!r}")
    for count in (0, -1, True, 1.0):
        try:
            planning_half_width(count)
        except ValueError:
            pass
        else:
            raise AssertionError(f"accepted invalid support {count!r}")
