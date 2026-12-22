"""Aggregate planning only. No file inputs, patient assignments or fitted models."""

from math import ceil, isclose, sqrt
from statistics import NormalDist

NORMAL = NormalDist()
Z = 1.96  # Use the worksheet's rounded quantile only for Wilson calculations.


def width(n):
    """Continuous maximum of the Wilson score half-width over proportions."""
    return Z / (2 * sqrt(n + Z**2))


def support(counts):
    test = tuple(ceil(n / 5) for n in counts)
    dev = tuple(n - t for n, t in zip(counts, test))
    k = next((k for k in range(5, 1, -1)
              if min(dev) // k >= 20 and width(min(dev)) <= 0.10), None)
    return test, dev, k


def paired_plan(n0, n1, rho, sd=0.25, delta=0.05):
    """Illustrative common placement SD and within-class pairing correlation."""
    se = sqrt(2 * sd**2 * (1 - rho) * (1 / n0 + 1 / n1))
    z = NORMAL.inv_cdf(0.975)
    power = NORMAL.cdf(-z - delta / se) + NORMAL.cdf(delta / se - z)
    mde = (z + NORMAL.inv_cdf(0.80)) * se
    return se, mde, power


def main():
    assert width(92) > 0.10 >= width(93)
    assert [support((n, 209))[2] for n in (116, 117, 124, 125)] == [None, 4, 4, 5]
    assert support((89, 117)) == ((18, 24), (71, 93), None)
    for pct in (100, 90, 75, 60):
        eligible = tuple(n * pct // 100 for n in (192, 209))
        test, dev, k = support(eligible)
        widths = tuple(round(width(n), 4) for n in dev + test)
        print(pct, eligible, test, dev, k, "half-widths dev then test", widths)
        if pct == 100:
            assert (test, dev, k) == ((39, 42), (153, 167), 5)
            assert widths == (0.0783, 0.0750, 0.1497, 0.1447)
    within = 3 * 31 * 33 + 2 * 30 * 34
    print("within pairs", within, "cross fraction", 1 - within / (153 * 167))
    print("negative positive rho SE MDE80 power_at_0.05")
    for n0, n1 in ((153, 167), (39, 42), (115, 124)):
        for rho in (0.0, 0.5, 0.8):
            estimates = paired_plan(n0, n1, rho)
            print(n0, n1, rho, *(round(x, 4) for x in estimates))
            assert isclose(paired_plan(n0, n1, rho, delta=0)[2], 0.05)
            assert abs(paired_plan(n0, n1, rho, delta=estimates[1])[2] - 0.80) < 1e-5
    assert round(paired_plan(39, 42, 0.5)[2], 4) == 0.1466


if __name__ == "__main__":
    main()
