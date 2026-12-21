#!/usr/bin/env python3
"""Finite checks for neighbors.md. No certificate of the cutting theorem."""
from collections import defaultdict, Counter
from fractions import Fraction as Q
from itertools import combinations, product


def exponent(s, a):
    """log_n w=a, log_n r=1, with w>=sqrt(r)."""
    t = max(Q(0), (2-a)/3, (6-2*a)/11, 6*(s-a)/(17*s-18))
    k = max(Q(0), (a-3*t)/s)
    u = a-s*k
    q = max(Q(0), u-2*t)
    b = 2+(s-2)*k-2*t
    assert 0 <= t <= a and 0 <= k <= a/s
    assert u == min(a, 3*t)
    assert b+q/3 <= a+t
    if k > 0:
        assert b+q/3-a-t == 2-2*a/s-(Q(17, 3)-Q(6, s))*t
    assert a+t == max(a, 2*(1+a)/3, (6+9*a)/11,
                      a+6*(s-a)/(17*s-18))
    if a == 1:
        assert a+t == Q(15, 11)
    if Q(18, 17) <= a <= s:
        assert a+t == a+6*(s-a)/(17*s-18)
        if s == 8:
            assert a+t == (24+56*a)/59
    return t, k, q


def exponents():
    count = 0
    for s in range(3, 43):
        for a in sorted({Q(j, 10) for j in range(5, 10*s+3)}
                        | {Q(18, 17), Q(4, 5), Q(5, 4)}):
            exponent(s, a)
            count += 1
    print("rational balance checks", count)
    for a in (Q(4, 5), Q(1), Q(18, 17), Q(2), Q(8)):
        print("dimension 8, log_r w", a, "log_r T,K,Q", *exponent(8, a))


def projection():
    # Two distinct chambers of H=x*s-y, y=±(x²-1).
    # Opposite signs on the full graphs, same endpoints at x=±1.
    # Projection x=0 must be cut before the pair argument.
    for a in [-1, 1]:
        for x in [Q(i, 100) for i in range(-100, 101)]:
            y = a*(x*x-1)
            slope = 2*a*x
            assert a*(x*slope-y) == x*x+1 > 0
            if abs(x) == 1:
                assert y == 0
    print("two intersections across slope labels before projection cuts")


def blocks():
    # An explicit arrangement with many shared pairs but no shared triple.
    # Require each selected arc to stay inside one open slope interval.
    owner = {}
    seen = set()
    edges = defaultdict(set)
    rows = []
    for a, b, c in product(range(-3, 4), range(-9, 10), range(-8, 9)):
        curve = a, b, c
        def point(x):
            return x, (a*x+b)*x+c

        for x in range(-9, 10, 3):
            slope = lambda t: 2*a*t+b
            label = lambda t: (slope(t)+13)//27
            if label(x) != label(x+2):
                continue
            j = label(x)
            triple = tuple(map(point, range(x, x+3)))
            assert triple not in seen
            seen.add(triple)
            for pair in combinations(triple, 2):
                ((u, y), (v, z)) = pair
                sec = Q(z-y, v-u)
                assert 27*j-Q(27, 2) < sec < 27*j+Q(27, 2)
                assert owner.setdefault(pair, j) == j
                edges[j].add(pair)
            rows.append((j, triple, curve))
    B = len(owner)
    assert B == sum(map(len, edges.values())) < 3*len(rows)
    d = Counter((j, p) for j in edges for edge in edges[j] for p in edge)
    assert sum(d.values()) == 2*B
    nontrivial = 0
    for M in range(1, max(d.values())+1):
        kept = [(j, t) for j, t, curve in rows if min(d[j,p] for p in t)>M]
        low = len(rows)-len(kept)
        high = sum(v > M for v in d.values())
        assert low <= sum(v*(v-1)//2 for v in d.values() if v <= M) <= M*B
        assert high*M <= 2*B
        if kept and low:
            nontrivial += 1
    assert nontrivial > 0
    print("triple blocks", len(rows), "labels", len(edges), "distinct pairs", B,
          "thresholds with both classes", nontrivial)


if __name__ == "__main__":
    exponents()
    projection()
    blocks()
