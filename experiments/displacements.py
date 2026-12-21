"""Exact tests for four-cycle displacements, using SymPy 1.14.0."""

from fractions import Fraction
from itertools import combinations

import sympy as sp

X, s = sp.symbols("X s", real=True)
i = sp.I


def interpolate(p):
    """Multiply by i at the two roots of F = X² − (1+i)."""
    a, b, c, d = (p.coeff(X, j) for j in range(3, -1, -1))
    return (a + c) * X**3 + (b + d) * X**2 - (2 * a + c) * X - 2 * b - d


def displacement(p, r):
    kernel = p.subs(X, s) * r - r.subs(X, s) * p
    quotient = sp.cancel(kernel / (X - s))
    assert sp.degree(quotient, X) <= 2 and sp.degree(quotient, s) <= 2
    numerator = sp.expand(sp.discriminant(quotient, X))
    denominator = sp.expand((p**2 + r**2).subs(X, s))
    assert sp.degree(numerator, s) <= 4 and sp.degree(denominator, s) == 6
    return numerator, denominator


def test_grid():
    F = X**2 - 1 - i
    real = nonreal = edges = 0
    graphs = {}
    for roots in combinations(range(-5, 6), 3):
        p = sp.expand(sp.prod(X - t for t in roots))
        r = interpolate(p)
        assert sp.expand(interpolate(r) + p) == 0
        residual, remainder = sp.div(p + i * r, F, X)
        assert remainder == 0 and sp.degree(residual, X) == 1
        u = residual.coeff(X, 1)
        z = sp.cancel(-residual.subs(X, 0) / u)
        if z.is_real:
            real += 1
            others = set(roots) - {z}
            assert len(others) == 2
            y1, y2 = (F.subs(X, t) for t in others)
            assert sp.im(y1 * sp.conjugate(y2)) == 0
            continue
        nonreal += 1
        num, den = displacement(p, r)
        for pole in (z, sp.conjugate(z)):
            assert sp.expand(num.subs(s, pole)) != 0
            assert sp.expand(den.subs(s, pole)) == 0
        assert sp.degree(sp.gcd(num, den, s), s) == 0
        assert sp.degree(sp.gcd(den, sp.diff(den, s), s), s) == 0
        graph = sp.cancel(num / den)
        graphs.setdefault(graph, set()).add((z, sp.expand(u * sp.conjugate(u))))
        for slope in roots:
            t, v = set(roots) - {slope}
            assert graph.subs(s, slope) == (t - v) ** 2
            edges += 1
    assert (real, nonreal, edges) == (45, 120, 360)
    assert max(map(len, graphs.values())) <= 2
    print(f"{real} real residual roots, {nonreal} nonreal, {edges} edge checks")
    print(f"{len(graphs)} distinct graphs on this grid")


def test_double_poles():
    # These are algebraic checks, independent of the Galois orbit hypothesis.
    F = (X - i) * (X - 2 * i)
    for z in (i, 2 * i):
        H = sp.expand(F * (X - z))
        p, r = sp.re(H), sp.im(H)
        assert sp.discriminant(p, X) > 0
        num, den = displacement(p, r)
        for w in (z, sp.conjugate(z)):
            assert sp.expand(num.subs(s, w)) != 0
            assert sp.expand(den.subs(s, w)) == 0
            assert sp.expand(sp.diff(den, s).subs(s, w)) == 0
            assert sp.expand(sp.diff(den, s, 2).subs(s, w)) != 0
        print(f"Residual root {z} gives {sp.factor(sp.cancel(num / den))}")


def test_powers():
    a, b = Fraction(10, 21), Fraction(19, 21)
    assert (a + b) / (1 - b) == Fraction(29, 2)
    assert 4 / (1 - b) == 42
    threshold = Fraction(23, 19)
    energy = (a + b - threshold) / (1 - b) + 2 * threshold
    assert energy == 3 + threshold == Fraction(80, 19)
    assert 4 - threshold < energy
    assert (6 - energy) / 5 == Fraction(34, 95)
    print(f"Six-point energy exponent {energy} before epsilon losses")


if __name__ == "__main__":
    test_grid()
    test_double_poles()
    test_powers()
