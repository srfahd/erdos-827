"""Exact bookkeeping and rational examples for the two-pivot results.

The power checks and the example do not prove any incidence estimate.
Run with python3 -B -O experiments/pivot_powers.py.
"""

from fractions import Fraction as F
from itertools import combinations
from math import comb

from cube import check, radius2, certify_position


def powers():
    # At m comparable to alpha^3, beta = log_m(alpha) is at most 1/3.
    beta = F(1, 3)
    energy = 6-5*beta
    dirty = F(43, 10)+F(1, 60)
    check(energy-dirty == F(1, 60), "unclean conflicts")
    check(energy-F(121, 28) == F(1, 84), "alternative curve bound")
    check(energy/2-F(17, 8) == F(1, 24), "false pivot")
    check(4-4*beta == F(8, 3), "heavy diagonal threshold")
    for f in (4, 5):
        losses = [f*(1-beta)-max(f-1-j, 0)-j*(1-beta)
                  for j in range(f-3, f+1)]
        check(losses == [0, F(1, 3), F(2, 3), 0], "fresh sample")
    check(4*beta-F(3, 2) < 0 and 5*beta-F(101, 60) < 0, "dirty ratios")
    print("cubic reduction margins", energy-dirty, energy-F(121, 28),
          energy/2-F(17, 8))
    # The earlier, weaker sampling scale in the git history used 19/7.
    e = F(19, 7)
    a = F(9, 35)
    p = F(19, 28)
    check(F(8, 3) < e == 1 + F(12, 7), "one changed pivot")
    check(2 + e == 6 - 5*a and 1 - p == F(9, 28), "sample scales")
    margins = [e - u - j*p for j, u in enumerate((2, 1, 0, 0), 1)]
    check(min(margins[:-1]) == F(1, 28) and margins[-1] == 0,
          "fixed-pair overlap margins")
    costs = [t-j*(1-a) for j, t in enumerate((3, 1+e, 2+e), 4)]
    check(costs == [F(1, 35), 0, a], "rainbow deletion costs")
    check(F(1, 4)/a == F(35, 36), "exception size")
    print("sample overlap margins", *margins)
    print("deletion exponents", *costs)
    check(F("0.746")*47/140 > F("0.2501"), "all ties curve")
    check(F("0.748")*47/140 > F("0.251"), "marked curve")
    check(1-F("2.748")/4 == F("0.313"), "common sample")
    check(1-F("0.748")/2 == F("0.626"), "opposite sample")

    for gamma, lam in [(F(1, 98), F(1, 3000)), (F(1, 300), F(1, 1200))]:
        w = F(7, 8)+gamma
        qmax = 2*gamma+lam
        b = F(23, 8)-2*lam-3*gamma
        kappa = 1-2*lam-4*gamma
        check(qmax < F(".021") and b > F("2.84"), "marked groups")
        check(kappa == b-1-w and kappa > F(".95"), "packing")
        check(3*b/4 > 1+w and b/2 > 1, "marked sampling")
        gap = F(19, 4)-lam-F("4.749")
        check(gap >= F(1, 6000), "marked energy")
        check(1-F(".73") < 1-(2+w)/4, "fresh sample")
        check(2+F(".73") < F("2.749") and 1+2*F(".73") < F("2.749"),
              "overlap terms")
        check(F("2.26") < 3-qmax, "discarding rare endpoints")
        print("gamma", gamma, "lambda", lam, "field exponent <=", qmax,
              "energy margin", gap)

    # Unequal inputs, m = n^s. All comparisons are affine on this interval.
    for s in [F(1, 3), F(1)]:
        target = (1+s)*5/4
        check(max(2*s+F(1, 2), 1+(1+s)/2, 1+3*s/2) <= target,
              "unbalanced errors")
        split = (1+s)*3/4
        check((1+s)*8/7+split/7 == 2*(1+s)-split == target,
              "rank split")
    print("unbalanced exponents OK")


def example():
    # A full set on the rectangular hyperbola. Opposite pivots always agree.
    parameters = [F(i) for i in range(-9, -1)] + [F(i) for i in range(2, 10)]
    points = [(t, 1/t) for t in parameters]
    certify_position(points)
    pivot, other = parameters.index(2), parameters.index(-2)
    eligible = [i for i in range(len(points)) if i not in (pivot, other)]
    labels = set()
    for i, j in combinations(eligible, 2):
        a, b = points[i], points[j]
        r = 4*radius2(points[pivot], a, b)
        check(r == 4*radius2(points[other], a, b), "opposite pivots")
        u, v = parameters[i]**2, parameters[j]**2
        check(r == (1+4*u)*(1+4*v)*(1+u*v)/(4*u*v), "hyperbola formula")
        labels.add(r)
    print("equal entries on", comb(len(eligible), 2), "bases with",
          len(labels), "different labels")


if __name__ == "__main__":
    powers()
    example()
