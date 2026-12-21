#!/usr/bin/env python3
"""Exact tests for projective.md and degrees.md with SymPy 1.14.

Check pullback for several real maps, a varying inverse line on a cubic,
the biform change of basis and a rank-two conic of symmetric matrices.
These are tests of identities and examples, independent of the general proof.
"""
from itertools import combinations
import sympy as sp

from metrics import A, B, C, edges, polynomial


def bracket(x, y, z):
    return sp.Matrix.hstack(x, y, z).det()


def cycle(points):
    return list(zip(points, points[1:] + points[:1]))


def score(points, i, j):
    numerator = sp.prod(bracket(a, b, i)*bracket(a, b, j)
                        for a, b in cycle(points))
    denominator = bracket(*points)**2*sp.prod(bracket(a, i, j)**2 for a in points)
    assert denominator != 0
    return sp.cancel(numerator/denominator)


def actual(points):
    vertices = [p/p[2] for p in points]
    lengths = [sp.expand((a-b).dot(a-b)) for a, b in cycle(vertices)]
    return sp.cancel(sp.prod(lengths)/(4*bracket(*vertices)**2))


def pullback():
    points = [sp.Matrix([u, u*u, 1]) for u in range(1, 7)]
    maps = (sp.eye(3), sp.Matrix([[1, 1, 0], [1, 2, 1], [1, 0, 3]]),
            sp.Matrix([[2, 0, 1], [-1, 3, 0], [2, 1, 1]]))
    for matrix in maps:
        i, j = [matrix.inv()*sp.Matrix([1, sign*sp.I, 0]) for sign in (-1, 1)]
        for t in combinations(points, 3):
            r2 = actual([matrix*a for a in t])
            # With these circular representatives the three squared
            # denominator brackets contribute (-4)^3 in target coordinates.
            assert sp.cancel(score(t, i, j) + matrix.det()**2*r2/16) == 0
    print("Three projectivities, 60 exact squared-radius comparisons.")


def residual():
    # D is x*z^2 = y^3, O=(0:0:1). At projection (1:u^2),
    # the two points over that direction have last coordinates +/-u^3.
    u = sp.symbols("u")
    points = [sp.Matrix([1, a**2, a**3]) for a in range(1, 7)]
    i, j = [sp.Matrix([1, u**2, sign*u**3]) for sign in (-1, 1)]
    for t in combinations(points, 3):
        prod = 1
        for a, b in cycle(t):
            l, m, c = a.cross(b)
            g = sp.cancel(((l+m*u**2)**2-c**2*u**6) /
                          ((a[1]-u**2)*(b[1]-u**2)))
            assert sp.Poly(g, u).degree() == 2
            prod *= g
        expected = prod / (bracket(*t)**2 * (2*u**3)**6)
        assert sp.cancel(score(t, i, j)-expected) == 0
    print("Cubic residual-label identity on 20 triples.")


def matrices():
    x, y = sp.symbols("x y")
    change = {A: 1, B: (x+y)/2, C: x*y}

    def matrix(f):
        p = sp.Poly(f.subs(change), x, y)
        m = sp.Matrix(4, 4, lambda i, j: p.nth(i, j))
        assert m == m.T
        return m

    columns = [matrix(A**a * B**b * C**(3-a-b)).reshape(16, 1)
               for a in range(4) for b in range(4-a)]
    assert sp.Matrix.hstack(*columns).rank() == 10
    t = ((0, 0), (1, 1), (2, 3))
    v = ((10, 13), (12, 15), (14, 22))
    for tri in (t, v):
        matrix1 = matrix(polynomial(tri))
        product = sp.prod(a+b*x for a, b in edges(tri))
        det = sp.Matrix(edges(tri)[:2]).det()
        coef = sp.Matrix([sp.expand(product/det).coeff(x, i) for i in range(4)])
        assert matrix1 == coef*coef.T
    assert matrix(polynomial(t)-polynomial(v)).rank() == 2
    P, S = sp.diag(1, -1), sp.Matrix([[2, 1], [3, 4]])
    R = S.T*P.inv()*S
    z = sp.symbols("z")
    net = sp.BlockMatrix([[x*P, y*S], [y*S.T, z*R]]).as_explicit()
    assert sp.factor(net.det()) == sp.factor(S.det()**2*(x*z-y**2)**2)
    assert net.subs({x: 1, z: y**2}).rank() == 2
    print("Biform map rank 10, triangle matrix ranks 1 and difference rank 2.")
    print("Conic of rank-two matrices checked by exact polynomial identities.")


if __name__ == "__main__":
    pullback()
    residual()
    matrices()
