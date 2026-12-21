#!/usr/bin/env python3
"""Exact finite controls for cutting.md. No proof of the comparison theorem."""
from fractions import Fraction as Q
from itertools import product


def zeros():
    # Sign witnesses alone certify the required numbers of distinct zeros.
    # h has three prescribed zeros. q=1+x^2 is strictly positive.
    counts = [0, 0, 0, 0]
    for roots in [(-7, 0, 2), (-2, -1, 0), (3, 5, 6)]:
        for orders in product(range(1, 7), repeat=3):
            for orientation in [-1, 1]:
                def h(x):
                    value = orientation
                    for a, m in zip(roots, orders):
                        value *= (x-a)**m
                    return value

                def change(x, sign):
                    return h(x) + Q(sign, 10**15)*(1+x*x)

                found = [0, 0]
                for a, m in zip(roots, orders):
                    left, right = Q(a)-Q(1, 4), Q(a)+Q(1, 4)
                    assert (h(left)*h(right) < 0) == bool(m % 2)
                    local = []
                    for i, sign in enumerate([-1, 1]):
                        l, c, r = (change(x, sign) for x in (left, Q(a), right))
                        assert l*h(left) > 0 and r*h(right) > 0 and c != 0
                        k = int(l*c < 0) + int(c*r < 0)
                        local.append(k)
                        found[i] += k
                    assert sorted(local) == ([1, 1] if m % 2 else [0, 2])
                assert sum(found) == 6 and max(found) >= 3
                counts[sum(m % 2 for m in orders)] += 1
    print("IVT witnesses by number of odd orders", counts, "total", sum(counts))


def exponents():
    # Put r = n, w = n^a, T = n^t and K = n^k.
    cases = gains = 0
    for s in range(3, 61):
        lo = Q(5*s-12, 5*s-14)
        slopes = {Q(i, 8) for i in range(4, 8*s+10)}
        slopes.update([lo, lo+Q(1, 1000), lo-Q(1, 1000), Q(9, 8)])
        for a in slopes:
            t = max(Q(0), (3-a)/5, 3*(s-a)/(8*s-9))
            k = max(Q(0), (a-3*t)/s)
            assert 0 <= t <= a and 0 <= s*k <= a
            old = (2*s+(5*s-6)*a)/(5*s-4)
            end = 4*a/3-s*k/3
            block = 3-4*t+(s-3)*k
            assert end <= a+t and block <= a+t
            cost = max(1, a+t)
            assert cost == max(1, a, (3+4*a)/5, (3*s+(8*s-12)*a)/(8*s-9))
            if s > 6 and lo < a < s:
                assert cost < old
                gains += 1
            if s == 8 and Q(9, 8) <= a <= 8:
                assert cost == (24+52*a)/55
            cases += 1
    print("exponent cases", cases, "strict comparison tests", gains)


if __name__ == "__main__":
    zeros()
    exponents()
