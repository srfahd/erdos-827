#!/usr/bin/env python3
"""Check the exact balances and degree bounds in tangent.md and paths.md.

All exponents are rational. Each dependence on an interval parameter is
affine, so testing endpoints suffices. Log exponents are multiples of kappa.
The geometric theorems are hypotheses of this arithmetic check.
"""
from fractions import Fraction as F
from itertools import product

from mixed import check, components, filtering

delta = F(1, 400)
gamma = (70 + 3*delta)/68
A = F(9, 34)


def paths():
    projected = 2
    second = projected + 1
    back = second*2**3
    first = back + 1
    check((second, back, first) == (3, 24, 25), "open projection")
    check(2*2+1 == 5, "boundary cuts")
    check((first*5+1)*delta == F(".315") < F(".643")/2, "path degree")
    check(-F(4, 9)+7*(1-F(17, 18)) == -F(1, 18), "chamber saving")
    for q, tau in product((F(1), F("1.01")), (F(".643"), F(".667"))):
        w = 4-2*tau
        check(F(".997") < q-delta <= q < F("1.011"), "pivots")
        check(F("2.648") < w-7*delta < w-delta < w < F("2.73"), "padding")
        check(F("2.65") < w, "small components")
        check(4*q/9+17*w/18-delta/18 > w, "complete bands")
    print("Projection degrees, padding and Holder saving verified.")


def partition():
    for q, w in product((F(".997"), F("1.011")), (F("2.648"), F("2.73"))):
        d = 5*w/36 - q/9
        target = 4*q/9 + 17*w/18
        check(0 < d < F(".27") and target > F("2.94"), "partition")
        check(2*(q+w)/3+2*d == target == 3*w/2-4*d, "weak incidence")
        check(max(q, w, q+7*d, 8*d+q/2) < F("2.94"), "walls and singletons")
    check(2*F(1, 6) == 1-4*F(1, 6) == F(1, 3), "logarithmic factor")
    print("Widened weak incidence range verified.")


def valid(q, tau, lt, b, lb):
    w = 4-2*tau
    check(F(".643") < tau < F(".667") and F(".29") < b-w < F(".35"), "cutoff")
    check(b == 4*q/9+17*w/18-delta/18 > F("2.94"), "B0")
    check(lb == F(1, 3)-17*lt/9, "B0 logarithm")


def lists():
    for ell, log_l in ((F(26, 27)-delta/18, F(1, 3)), (gamma, -A)):
        tau, lt = (58-18*ell-delta)/61, (6-18*log_l)/61
        b, lb = 1+ell+3*tau/2, log_l+3*lt/2
        valid(F(1), tau, lt, b, lb)
        check(b == F(148, 61)+34*ell/61-3*delta/122, "first list")
        check(lb == F(9, 61)+34*log_l/61, "first list logarithm")
        check(ell > tau/2 and b > 2+tau, "wall")
        check((b, lb) in ((2+ell, log_l), (3, 0)), "junction")
    for q in (F(1), F("1.01")):
        tau, lt = (16-5*q)/17-delta/34, F(3, 17)
        valid(q, tau, lt, q+2, 0)
        check(q+1+3*tau/4+3-gamma/2 == 6-gamma+(q-1)*F(53, 68), "energy")
        check(3*lt/4+A/2 == A, "energy logarithm")
    check(F(27, 61)+F(1, 2) == F(115, 122) < 1, "low ranks")
    print("List cutoffs and mixed energy verified.")


def transfer():
    check(gamma == F(28003, 27200), "distinct values")
    check(F(".209") > gamma/5, "degree range")
    check(gamma/F(15, 68) == (70+3*delta)/15, "candidate count")
    check(A/gamma == 18/(70+3*delta) and 1/gamma == 68/(70+3*delta), "logs")
    check(5/gamma == F(136000, 28003) < F(34, 7), "threshold")
    print("New power", 5/gamma, "improvement", F(34, 7)-5/gamma)


if __name__ == "__main__":
    paths()
    partition()
    components()
    lists()
    filtering()
    transfer()
