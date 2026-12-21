#!/usr/bin/env python3
"""Finite checks for metrics.md. Requires SymPy 1.14.

Check the modular marking argument on small fields, and exhibit a line,
a nonsingular conic and a transverse intersection in the metric plane.
These checks illustrate the proof. They do not prove the uniform estimates.
"""
from collections import Counter
from itertools import combinations, product

import sympy as sp

if __package__:
    from .contacts import construct
    from .cube import certify_position
else:
    from contacts import construct
    from cube import certify_position


def modular(p):
    def folded(x):
        return min(x % p, -x % p)

    labels = range(1, (p+1)//2)
    gaps = [(folded(x-y), folded(x*x-y*y)) for x, y in combinations(labels, 2)]
    assert len(set(gaps)) == len(gaps)
    # Normalize each relation by its first coefficient. Its three entries
    # are nonzero and sum to zero. Test the full field, allowing repeated
    # labels, and all possible pairs of residues for the rounding errors.
    most = 0
    for a, b in product(range(1, p-1), repeat=2):
        counts = Counter(((x+a*y-(1+a)*z) % p,
                          (x*x+b*y*y-(1+b)*z*z) % p)
                         for x, y, z in product(range(p), repeat=3))
        most = max(most, max(counts.values()))
    assert most <= 2*p
    print("p =", p, "unique folded gaps", len(gaps), "largest fiber", most)


A, B, C = sp.symbols("A B C")


def edges(triangle):
    return [(x-u, y-v) for (x, y), (u, v) in
            zip(triangle, triangle[1:]+triangle[:1])]


def linear(edge):
    x, y = edge
    return A*x*x + 2*B*x*y + C*y*y


def polynomial(triangle):
    sides = edges(triangle)
    det = sp.Matrix(sides[:2]).det()
    assert det != 0
    return sp.expand(sp.prod(map(linear, sides)) / det**2)


def line_example():
    a, b, c, d = (0, 0), (1, 1), (2, 3), (6, -9)
    certify_position((a, b, c, d))
    f = polynomial((a, b, c)) - polynomial((a, b, d))
    assert sp.expand(f - 56*B*(A+3*C)*(A+2*B+C)) == 0
    assert c[0]*d[1] == -c[1]*d[0]  # Unsigned slopes from a agree.
    print("Line of persistent ties:", sp.factor(f))


def conic_example():
    first = ((0, 0), (1, 1), (2, 3))
    other = ((10, 13), (12, 15), (14, 22))
    certify_position(first + other)
    f = polynomial(first) - polynomial(other)
    h = (272*B**2 + 1232*B*C + 12*B*A
         + 1023*C**2 + 161*C*A - 12*A**2)
    assert sp.expand(f + sp.Rational(3, 25)*(A+2*B+C)*h) == 0
    assert sp.hessian(h, (A, B, C)).det() != 0
    assert h.subs({A: 1, B: 0, C: 0}) < 0 < h.subs({A: 1, B: 0, C: 1})
    # After the common direction cancels, all four cross-intersections
    # on the remaining lines are distinct points of the conic.
    points = set()
    for u, v in product(edges(first)[1:], edges(other)[1:]):
        matrix, _ = sp.linear_eq_to_matrix([linear(u), linear(v)], [A, B, C])
        point, = matrix.nullspace()
        assert h.subs(dict(zip((A, B, C), point))) == 0
        points.add(tuple(point))
    assert len(points) == 4
    print("Conic with four distinct links:", sp.factor(f))


def isolated_example():
    pivot, blocks = construct(0)
    certify_position([pivot]+[point for block in blocks for point in block])
    f, g = [(polynomial((pivot,)+block[:2])-polynomial(block[2:])).subs(A, 1)
            for block in blocks]
    euclidean = {B: 0, C: 1}
    assert f.subs(euclidean) == g.subs(euclidean) == 0
    jac = sp.Matrix([f, g]).jacobian([B, C]).subs(euclidean).det()
    assert jac == 72962041600000000
    r = sp.Poly(sp.resultant(f, g, C), B)
    assert r.degree() == 9 and r.sqf_part().degree() == 9
    print("Transverse Euclidean ties, Jacobian", jac, "resultant degree", r.degree())


if __name__ == "__main__":
    for prime in (3, 5, 7, 11, 13, 17, 19, 23):
        modular(prime)
    line_example()
    conic_example()
    isolated_example()
