#!/usr/bin/env python3
"""Independent exact re-computation of every exponent/balance in cutting.md (second referee)."""
from fractions import Fraction as Q

# ---- Section 2: recursion exponent ------------------------------------------------
# children: <= C b^4, each with <= A m / b^3 curves.  sum m_i^alpha <= C b^4 (A m/b^3)^alpha
for eps in [Q(1, 10), Q(1, 100), Q(1, 1000)]:
    alpha = Q(4, 3) + eps
    expo_b = 4 - 3 * alpha
    assert expo_b == -3 * eps
for j in range(1, 7):
    crit = Q(j + 2, j + 1)
    assert (j + 2) - (j + 1) * crit == 0
print("recursion exponents ok; critical alpha by jet order:", {j: str(Q(j + 2, j + 1)) for j in range(1, 5)})


# ---- Section 3: optimisation ------------------------------------------------------
def check(s, a):
    # r = n, w = n^a.  exponents in base n
    t = max(Q(0), (3 - a) / 5, 3 * (s - a) / (8 * s - 9))
    k = max(Q(0), (a - 3 * t) / s)
    assert 0 <= t <= a, (s, a, t)
    assert 0 <= k <= a / s
    terms = {
        'r': Q(1),
        'wT': a + t,
        'triple': 3 - 4 * t + (s - 3) * k,
        'leaf': Q(4, 3) * a - s * k / 3,
    }
    total = max(terms.values())
    claimed = max(Q(1), a, (3 + 4 * a) / 5, (3 * s + (8 * s - 12) * a) / (8 * s - 9))
    assert total == claimed, (s, a, terms, claimed)
    return total


cnt = 0
for s in range(3, 40):
    for num in range(1, 16 * s + 40):
        a = Q(num, 16)
        if a < Q(1, 2):
            continue
        check(s, a)
        cnt += 1
print("optimisation identity checked on", cnt, "pairs (s,a)")


def best(s, a, N=60):
    bestv = None
    for i in range(0, N + 1):
        t = a * Q(i, N)
        for j in range(0, N + 1):
            k = (a / s) * Q(j, N)
            v = max(Q(1), a + t, 3 - 4 * t + (s - 3) * k, Q(4, 3) * a - s * k / 3)
            if bestv is None or v < bestv:
                bestv = v
    return bestv


for s in [3, 4, 6, 8, 12]:
    for a in [Q(1, 2), Q(3, 4), Q(1), Q(9, 8), Q(3, 2), Q(2), Q(4), Q(s), Q(s + 2)]:
        c = check(s, a)
        b = best(s, a)
        assert b >= c, (s, a, b, c)
print("no grid point beats the claimed exponent")

s = 8
assert Q(3 * s, 8 * s - 9) == Q(24, 55) and Q(8 * s - 12, 8 * s - 9) == Q(52, 55)
for a in [Q(9, 8), Q(2), Q(5), Q(8)]:
    assert check(8, a) == (24 + 52 * a) / 55
assert check(8, Q(9, 8) - Q(1, 100)) == (3 + 4 * (Q(9, 8) - Q(1, 100))) / 5
assert check(8, Q(8) + Q(1, 10)) == Q(8) + Q(1, 10)
print("s=8: exponents 24/55, 52/55 on 9/8<=a<=8 confirmed")

for s in range(3, 40):
    assert check(s, Q(1)) == Q(7, 5)
print("a=1 gives 7/5 for all s (Zahl's remark)")


def sz(s, a):
    return (2 * s + (5 * s - 6) * a) / (5 * s - 4)


def new_mixed(s, a):
    return max((3 + 4 * a) / 5, (3 * s + (8 * s - 12) * a) / (8 * s - 9))


viol = 0
tested = 0
for s in range(3, 60):
    lo = Q(5 * s - 12, 5 * s - 14)
    for num in range(8, 16 * s + 60):
        a = Q(num, 16)
        tested += 1
        gain = new_mixed(s, a) < sz(s, a)
        pred = (s > 6) and (lo < a < s)
        if gain != pred:
            viol += 1
            print("mismatch", s, a, gain, pred)
print("improvement region check: tested", tested, "mismatches", viol)

import sympy as sp
S, A = sp.symbols('s a', positive=True)
d1 = sp.simplify((2 * S + (5 * S - 6) * A) / (5 * S - 4) - (3 * S + (8 * S - 12) * A) / (8 * S - 9))
d2 = sp.simplify((2 * S + (5 * S - 6) * A) / (5 * S - 4) - (3 + 4 * A) / 5)
print("SZ - new(second mixed term) =", sp.factor(d1))
print("SZ - new(first mixed term)  =", sp.factor(d2))

for lr in [Q(87, 100), Q(102, 100)]:
    for lw in [Q(175, 100), Q(28, 10)]:
        assert Q(9, 8) * lr <= lw <= 8 * lr
print("curvature.md Theorem 2 range lies inside r^{9/8}<=w<=r^8")

# K=1 version (no coefficient partition): I <~ r + w + r^{3/5} w^{4/5} + w^{4/3}
for num in range(8, 80):
    a = Q(num, 16)
    t = max(Q(0), (3 - a) / 5)
    v = max(Q(1), a + t, 3 - 4 * t, Q(4, 3) * a)
    assert v == max(Q(1), a, (3 + 4 * a) / 5, Q(4, 3) * a)
print("K=1 bound: r + w + r^{3/5}w^{4/5} + w^{4/3}")
