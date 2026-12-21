#!/usr/bin/env python3
"""Exact tests illustrating Lemma 2 and the exponents in visits.md."""
from fractions import Fraction as Q
from itertools import combinations
from collections import Counter


def powers():
    rho, mass = Q(59, 205), Q(21, 50)
    cutoff = (17*rho - 1 - 4*mass)/8
    assert cutoff == Q(567, 2050)
    assert Q(19, 4)+3*rho/4 == Q(1018, 205)
    assert Q(1, 4)-3*rho/20 == Q(212, 1025)
    assert mass+2*cutoff == Q(399, 410)
    assert 4*(1+mass+2*cutoff)-18*rho == Q(556, 205)
    assert 8 - Q(18, 10) - Q(24, 100) == Q(149, 25)
    for s, j in [(8, 0), (6, 1), (5, 2)]:
        rich = Q(5*s-4, 2)
        assert Q(s, 2)*(3+Q(2*(s-2), s)) == rich
        assert Q(s, 2)*(Q(5, 2)+Q(2*(s-2), s)) <= 3*s
        # The inequality is affine in z = log_n(Z).
        for z in [1, 2]:
            v = Q(4*z-3, 17)
            assert z*Q(s, 2) - (rich-1-j)*v <= 3
        assert Q(11, 20)*(3+j) < 3
    print("critical H exponent", cutoff, "for m exponent", mass)


def tangent_test():
    # y = a*(x-c)^2+b. The tangent directions read (x-c)^2 and 1.
    # A centered pair of distinct abscissae loses rank. The single
    # critical abscissa c accounts for all such arcs on a graph.
    support = Counter()
    failures = 0
    curves = 0
    for a in range(1, 17):
        for b in range(-64, 65):
            c = 2
            curves += 1
            points = [(x, a*(x-c)**2+b) for x in range(-9, 14) if x != c]
            bad = 0
            for (x,y), (u,v) in zip(points, points[1:]):
                det = (x-c)**2-(u-c)**2
                if det == 0:
                    bad += 1
                    assert x < c < u
                else:
                    assert Q(y-v, det) == a
                    support[(x,y,u,v)] += 1
            assert bad == 1
            failures += bad
    assert max(support.values()) == 1
    print("parabolas", curves, "discarded arcs", failures, "surviving pairs", len(support))

def disk_test():
    from random import Random
    from cube import certify_position
    rng = Random(827)
    p = 1000000007
    centers = [(rng.randrange(100000), rng.randrange(100000)) for _ in range(30)]
    certify_position(centers)
    matrix = [[pow(x, i, p)*pow(y, j, p) % p
               for i in range(7) for j in range(7-i)] for x, y in centers]
    checked = 0
    for ids in combinations(range(len(centers)), 28):
        basis = {}
        for i in ids:
            row = matrix[i][:]
            for j in range(28):
                if row[j] == 0:
                    continue
                if j not in basis:
                    inv = pow(row[j], -1, p)
                    basis[j] = [v*inv % p for v in row]
                    break
                row = [(v-row[j]*u) % p for v,u in zip(row, basis[j])]
        assert len(basis) == 28
        checked += 1
    print(len(centers), "disk centers,", checked, "nonsingular minors modulo", p)


if __name__ == "__main__":
    powers()
    tangent_test()
    disk_test()
