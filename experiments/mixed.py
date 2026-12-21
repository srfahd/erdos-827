#!/usr/bin/env python3
"""Check all endpoint optimizations of filter.md over the rationals.

This checks exponents conditional on the cited geometric and hypergraph
bounds. It neither proves those bounds nor samples any logarithms numerically.
"""
from fractions import Fraction as F
from itertools import product


def check(ok, term):
    if not ok:
        raise ArithmeticError(term)


def partition():
    for q, w in product((F(1), F("1.01")), (F("2.65"), F("2.73"))):
        d = 5*w/36 - q/9
        target = 4*q/9 + 17*w/18
        check(d < F(".27") and target > F("2.94"), "partition range")
        check(2*(q+w)/3 + 2*d == target == 3*w/2 - 4*d, "weak incidence")
        check(max(q, w, q+7*d, 8*d+q/2) < target, "walls and singletons")
    check(2*F(1, 6) == 1-4*F(1, 6) == F(1, 3), "logarithmic factor")
    print("Partition, singleton and band exponents verified.")


def components():
    # Dimension, extra power of n, cost in powers of u, table entries.
    rows = [(7, 0, 1, "2.865", "1.44", "1.01"),
            (6, 0, 2, "2.87", "1.73", "2.02"),
            (5, 0, 3, "2.875", "2.02", "2.91")]
    for s, a, b, first, second, third in rows:
        t = F("1.01")
        for u in (F(".29"), F(".95") if s == 5 else t):
            cost = a + b*u
            values = (s*t - F(5*s-4, 2)*u+cost, 2*t-3*u+cost, t-u+cost)
            for estimate, bound in zip(values, (first, second, third)):
                check(estimate <= F(bound) < F("2.94"), (s, u, estimate, bound))
    check(F("1.01") - F(".95") == F(".06"), "large curve count")
    check(2+3*F(".06") < F("2.94"), "exceptional pivots")
    print("Weighted terms, dimension-five family and large curves verified.")


def lists():
    # log exponents are coefficients of kappa, which remains unspecified.
    A = F(9, 34)
    for ell, log_l in ((F(26, 27), F(1, 3)), (F(35, 34), -A)):
        tau, log_t = (58-18*ell)/61, (6-18*log_l)/61
        b, log_b = 1+ell+3*tau/2, log_l+3*log_t/2
        w = 4-2*tau
        check(b == F(4, 9)+17*w/18 == F(148, 61)+34*ell/61, "first list")
        check(log_b == F(1, 3)-17*log_t/9 == F(9, 61)+34*log_l/61,
              "first list logarithm")
        check(F("2.65") < w < F("2.73") and F(".29") < b-w < F(".35"), "cutoff")
        check(ell > tau/2 and b > max(F("2.94"), 2+tau), "wall")
        check((b, log_b) in ((2+ell, log_l), (3, 0)), "list junction")
    for q in (F(1), F("1.01")):
        tau, log_t = (16-5*q)/17, F(3, 17)
        w, b = 4-2*tau, q+2
        check(F(4, 9)*q + 17*w/18 == b and F(1, 3)-17*log_t/9 == 0, "mixed term")
        check(F("2.65") < w < F("2.73") and F(".29") < b-w < F(".35"), "mixed cutoff")
        check(q+1+3*tau/4+3-F(35, 68) == F(169, 34)+(q-1)*F(53, 68), "mixed power")
        check(3*log_t/4+A/2 == A, "mixed log")
    check(F(27, 61)+F(1, 2) == F(115, 122) < 1, "summable at zero")
    print("List cutoffs and mixed energy verified for both endpoints.")


def filtering():
    p = -F(".79")
    check(max(3+4*p, 4+5*p) < 1+p, "small conflicts")
    check(max(10-i+(12-i)*p for i in range(2, 6)) == F(".10") < 1+p, "overlap")
    check(1+p-F(".002")/5 > F(".209") > F(7, 34), "degree range")
    check(F(35, 34)/F(15, 68) == F(14, 3), "candidate count")
    check(F(9, 34)*F(34, 35) == F(9, 35), "threshold logarithm")
    for j in range(8, 10001):
        b = j//4
        h, s = (b+1)//2, (5*j+7)//8
        check(0 < h < s < j and b+F((j-b)*(h-1), b+1) <= s, "rounding")
    print("Sampling, filter threshold and 9,993 rounding examples verified.")


if __name__ == "__main__":
    partition()
    components()
    lists()
    filtering()

