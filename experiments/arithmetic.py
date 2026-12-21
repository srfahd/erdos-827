"""Exact finite checks of arithmetic.md, independent of any Mordell input."""

from fractions import Fraction as F
from collections import defaultdict
from itertools import combinations
from math import lcm, prod

import sympy as sp


def sub(a, b):
    return a[0]-b[0], a[1]-b[1]


def det(a, b):
    return a[0]*b[1]-a[1]*b[0]


def dot(a, b):
    return a[0]*b[0]+a[1]*b[1]


def sq(a):
    return dot(a, a)


def cmul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def hyperbola(A, B, C, D):
    # For equal radii through AB, compare (X-C)(X-D) with (A-C)(A-D).
    real, imag = cmul(sub(A, C), sub(A, D))
    a, b = -imag, real
    assert a*a+b*b
    val = lambda x, y: a*(x*x-y*y)+2*b*x*y
    c = val(*sub(C, D))
    for X in (A, B, C, D):
        x, y = sub(sub(X, C), sub(D, X))
        assert val(x, y) == c
        assert (a*x+b*y)**2-(a*a+b*b)*y*y == a*c
    return c != 0 and a != 0


def data(P):
    chords, ties = defaultdict(set), defaultdict(list)
    for group in combinations(P, 4):
        assert sp.Matrix([[*A, sq(A), 1] for A in group]).det() != 0
    for A, B, C in combinations(P, 3):
        triangle_u = set()
        for X, Y, Z in [(A, B, C), (B, C, A), (A, C, B)]:
            v, w = sub(X, Z), sub(Y, Z)
            d = sq(sub(X, Y))
            assert det(v, w)
            x = F(dot(v, w), det(v, w))
            u = d*(1+x*x)
            a, b = u.numerator, u.denominator
            assert (2*b*d-a)**2+(2*b*d*x)**2 == a*a
            assert (2*b*d*x).denominator == 1
            chords[u].add(d)
            triangle_u.add(u)
            ties[X, Y, u].append(Z)
        assert len(triangle_u) == 1
    for u, ds in chords.items():
        M = prod(2*e+1 for p, e in sp.factorint(u.numerator).items() if p%4 == 1)
        assert len(ds) <= 4*M
    assert max(map(len, ties.values())) <= 2
    checks = [hyperbola(A, B, *Z) for (A, B, _), Z in ties.items() if len(Z) == 2]
    print(f"{len(P)} points, {len(chords)} radii, {len(checks)} ties, {sum(checks)} norm equations")
    return len(checks), sum(checks)


def quadrics():
    # A rational point off the branch locus, four branch fibers over C
    # and all points at infinity on a sample of the genus-five family.
    t, *X = sp.symbols("t x:4")
    lengths = [F(1105, 1+j*j) for j in (1, 2, 3, 4)]
    values = [d*(t*t+x*x) for d, x in zip(lengths, X)]
    equations = sp.Matrix([v-values[0] for v in values[1:]])
    jac = equations.jacobian([t, *X])
    for s, u in [(1, 1105), (0, 1)]+[(1, d) for d in lengths]:
        coords = {x: sp.sqrt(sp.Rational(u)/d-s*s) for d, x in zip(lengths, X)}
        coords[t] = s
        assert equations.subs(coords).is_zero_matrix
        assert jac.subs(coords).rank() == 3  # changing signs scales the columns
    assert 2**3*(2*3-5) == 2*5-2
    p = F(-64, 100)
    assert max(3+5*p, 4+6*p) < 1+p
    assert 2+3*p == F(8, 100)
    assert 1+p-(2+3*p)/3 == F(1, 3)
    print("Sample diagonal quadrics, rank and sampling balances passed")


if __name__ == "__main__":
    quadrics()
    labels = [-13, -11, -7, -5, -3, -2, 2, 3, 5, 7, 11, 13]
    H = lcm(*labels)
    # Opposite labels on xy=H^2, far enough from x=0 to avoid cyclic fours.
    assert data([(H*j, H//j) for j in labels])[0] > 0
    # (x+y)^2 - 2y^2 = 1. Include one opposite pair plus two Pell points.
    assert min(data([(1, 0), (-1, 0), (1, 2), (5, 12)])) > 0
    assert data([(0, 0), (2, 0), (1, 3), (3, 3)])[0] > 0
