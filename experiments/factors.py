"""Finite exact stress test for equal-circumradius equations.

Run with: uv run --with sympy python experiments/factors.py
The point-set counts and factorization tests concern only the examples below.
They do not give a universal bound on component multiplicity.
"""

from itertools import combinations
from math import comb

import sympy as sp

X, Y, T, Z, W, U, V = sp.symbols("X Y T Z W U V")
I = sp.I


def poly(expr):
    return sp.Poly(expr, X, Y, T, domain=sp.QQ)


H = poly(X * Y - T**2)
INFINITY = poly(T)


def norm(p):
    return (X - p[0] * T)**2 + (Y - p[1] * T)**2


def length2(p, q):
    return sum((u - v)**2 for u, v in zip(p, q))


def line(p, q):
    return (q[0] - p[0]) * (Y - p[1] * T) - (q[1] - p[1]) * (X - p[0] * T)


def line_at(p, q, r):
    return line(p, q).subs({X: r[0], Y: r[1], T: 1})


def pair_data(p, q):
    return poly(norm(p) * norm(q)), poly(line(p, q)**2 / length2(p, q))


def sextic(first, second):
    # F = 4 d_ab^2 d_cd^2 (R_ab^2 - R_cd^2) at T=1 off both base lines.
    # Always homogenize to degree six, even when the leading terms cancel.
    n1, d1 = first
    n2, d2 = second
    return n1 * d2 - n2 * d1


def check_radius_formula():
    # Move the query point to the origin. Solve for the circumcenter
    # (h,k) by Cramer's rule, then check 4 det^2 R^2 = |a|^2 |b|^2 |a-b|^2.
    x, y, u, v = sp.symbols("x y u v")
    A, B, det = x*x + y*y, u*u + v*v, x*v - y*u
    h, k = (A*v - B*y) / (2*det), (B*x - A*u) / (2*det)
    assert sp.cancel(2*(x*h + y*k) - A) == 0
    assert sp.cancel(2*(u*h + v*k) - B) == 0
    assert sp.cancel(4*det**2*(h*h + k*k) - A*B*length2((x, y), (u, v))) == 0
    print("Circumcenter identity verified symbolically for noncollinear triples.")


def check_restrictions(f, a, b, c, d):
    # Parameterize the projective line ab by U(a,1) + V(b,1).
    # If ab || cd, the third double root is U+V=0 at infinity.
    on_ab = f.as_expr().subs({X: U*a[0] + V*b[0], Y: U*a[1] + V*b[1], T: U + V})
    cut = U*line_at(c, d, a) + V*line_at(c, d, b)
    expected = (U*V*length2(a, b)*cut)**2 / length2(c, d)
    assert sp.expand(on_ab - expected) == 0 and on_ab != 0

    # Z=X+iY, W=X-iY are independent projective coordinates over Q(i).
    # Conjugate only point constants. Check both Z=cT and W=conj(c)T.
    zw = f.as_expr().subs({X: (Z + W)/2, Y: (Z - W)/(2*I)})
    for sign, fixed, free in [(1, Z, W), (-1, W, Z)]:
        A, B, C, D = (p[0] + sign*I*p[1] for p in (a, b, c, d))
        coeff = -(C - A)*(C - B)*(D - C)**2 / (4*length2(c, d))
        rhs = (coeff*T**2 * (free - sp.conjugate(A)*T)
               * (free - sp.conjugate(B)*T) * (free - sp.conjugate(C)*T)**2)
        assert sp.expand(zw.subs(fixed, C*T) - rhs) == 0 and coeff != 0


def example(label, points, degrees, conic):
    a, b, c, d = points
    f = sextic(pair_data(a, b), pair_data(c, d))
    assert f.is_homogeneous and f.total_degree() == 6
    check_restrictions(f, a, b, c, d)
    check_restrictions(-f, c, d, a, b)
    factors = f.factor_list()[1]
    observed = sorted(g.total_degree() for g, k in factors for _ in range(k))
    assert observed == degrees and f.rem(H).is_zero == conic
    affine_degree = f.eval(T, 1).total_degree()
    assert affine_degree == (5 if f.rem(INFINITY).is_zero else 6)
    print(f"{label}: restrictions OK, affine degree {affine_degree}, "
          f"factor degrees over Q {observed}, H divides F: {conic}")
    if conic:
        print("  F =", sp.factor(f.as_expr()))


def point(t):
    return sp.Integer(t), sp.Rational(1, t)


def check_position(points):
    assert len(set(points)) == len(points)
    assert all(x*y == 1 for x, y in points)
    for a, b, c in combinations(points, 3):
        assert line_at(a, b, c) != 0
    for four in combinations(points, 4):
        assert sp.Matrix([[x, y, x*x + y*y, 1] for x, y in four]).det() != 0
    print(f"General position verified: {comb(len(points), 3)} noncollinear triples, "
          f"{comb(len(points), 4)} nonconcyclic quadruples.")


def sweep():
    params = [t for j in range(2, 8) for t in (j, -j)]
    check_position(list(map(point, params)))
    data = {edge: pair_data(*map(point, edge)) for edge in combinations(params, 2)}
    hits, parallel = [], 0
    distinct = set()
    for e, g in combinations(data, 2):
        f = sextic(data[e], data[g])
        assert not f.is_zero and f.total_degree() == 6 and f.is_homogeneous
        # The chord through parameters a,b has slope -1/(ab).
        at_infinity = f.eval(T, 0).is_zero
        assert at_infinity == (e[0]*e[1] == g[0]*g[1])
        parallel += at_infinity
        quotient, remainder = f.div(H)
        # Separate disjoint chords from chords with one common endpoint.
        expected = set(map(abs, e)) == set(map(abs, g))
        assert remainder.is_zero == expected, (e, g)
        if remainder.is_zero:
            assert not quotient.rem(H).is_zero, (e, g)
            disjoint = set(e).isdisjoint(g)
            if disjoint:
                assert set(g) == {-v for v in e} and at_infinity
            distinct.add(f.monic())
            hits.append((max(map(abs, e + g)), disjoint))
    print("Unordered pairs of distinct undirected chords. H = XY - T^2.")
    print("  n    disjoint tested   H hits   shared tested   H hits")
    for m in range(2, 7):
        n = 2*m
        direct = sum(separate for max_t, separate in hits if max_t <= m + 1)
        shared = sum(not separate for max_t, separate in hits if max_t <= m + 1)
        assert direct == n*(n - 2)//4 and shared == n*(n - 2)//2
        print(f"{n:3} {3*comb(n, 4):18} {direct:8} {3*comb(n, 3):15} {shared:8}")
    assert parallel == 38 and len(hits) == len(distinct) == 90
    print(f"Of {comb(len(data), 2)} equations, {parallel} have parallel chords. "
          "H occurs in 30 disjoint equations and 60 shared-endpoint equations.")
    print("Every H factor is simple. All 90 sextics are distinct up to scaling.")


if __name__ == "__main__":
    print("SymPy", sp.__version__)
    check_radius_formula()
    example("Nonparallel", [(0, 0), (2, 0), (1, 3), (4, 5)], [6], False)
    example("Parallel", [(0, 0), (2, 0), (1, 3), (5, 3)], [1, 5], False)
    example("Opposite chords", list(map(point, (2, 3, -2, -3))), [1, 2, 3], True)
    example("Parallel control", list(map(point, (2, 6, 3, 4))), [1, 5], False)
    example("Perturbed control", list(map(point, (2, 3, -2, -4))), [6], False)
    sweep()
