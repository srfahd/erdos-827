#!/usr/bin/env python3
"""Finite tests of exploratory notes. No input to thresholds.md."""
from fractions import Fraction as Q
from itertools import product
from math import comb, isqrt

# All homotheties over F_9=F_3[i].
field = list(product(range(3), repeat=2))
zero, one = field[0], (1, 0)


def add(a, b):
    return (a[0]+b[0]) % 3, (a[1]+b[1]) % 3


def mul(a, b):
    return (a[0]*b[0]-a[1]*b[1]) % 3, (a[0]*b[1]+a[1]*b[0]) % 3


P = {(x, mul(x, x)) for x in field}
counts = [0, 0, 0]
for u, v, w in product(field[1:], field, field):
    image = {(add(mul(u, x), v), add(mul(u, y), w)) for x, y in P}
    n = len(P & image)
    if (u, v, w) == (one, zero, zero):
        assert n == 9
    else:
        assert n <= 2
        counts[n] += 1
print("nonidentity homotheties by overlap in F9", counts)


def ratio(t, slope=0):
    u, v = t*t, 2+t
    T = (u*u+v*v-1)/(2*v)
    z = u*T/(v-T)
    return (1+z)*(1+slope*T)/(1-z)


assert ratio(Q(0)) == 1
assert ratio(Q(0), Q(1)) - ratio(Q(0)) == Q(3, 4)
for i in range(5, 28):
    t = Q(1, 2**i)
    sym = (ratio(t)+ratio(-t)-2)/(t*t)
    assert abs(sym-Q(12, 5)) < 10*t*t
    assert abs((ratio(t)-ratio(-t))/(2*t)) < 2*t*t
print("stationary finite differences at 23 scales")

for L in (4, 9, 16, 25, 100):
    k = 3*isqrt(L)
    assert Q(comb(L, k)**2, L**k) <= Q(9*L, k*k)**k
    for B in (1, 4, 16):
        expected = comb(L, 3)**2*B**3*Q(1, L*B)**3
        assert expected == Q(comb(L, 3)**2, L**3)
print("chain-count checks on 15 product orders")
