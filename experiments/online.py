"""Exact witnesses for the three extension degrees in notes/online.md.

Run with Python 3 and SymPy 1.14. All computations use rational arithmetic.
"""
from fractions import Fraction
from itertools import combinations

from sympy import Poly, QQ, expand, resultant, symbols

X, Y = symbols("X Y")
CASES = (
    (4, 28, 14, [(-4, 11), (-7, 0), (4, -14), (1, 0),
                 (12, 12), (0, 10), (13, -13), (-3, -3)]),
    (4, 16, 8, [(2, -3), (-14, 0), (-4, -14), (-11, -7),
                (6, -13), (3, 5), (-15, 15), (-14, -9), (6, -1)]),
    (5, 8, 6, [(-1, -5), (7, 2), (11, -6), (-6, 3), (3, -15),
               (11, 5), (0, 10), (6, -6), (-7, 6), (5, 4)]),
)


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def q(a, b):
    return sum((u - v)**2 for u, v in zip(a, b))


def area(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (c[0]-a[0])*(b[1]-a[1])


def num(a, b, c):
    return q(a, b)*q(b, c)*q(c, a)


def tie(points):
    x = (X, Y)
    a, b, c, d, *rest = points
    e = rest[0] if rest else x
    f = expand(num(x, a, b)*area(e, c, d)**2 - num(e, c, d)*area(x, a, b)**2)
    order = 4 if rest else 6
    check(Poly(f, X, Y).total_degree() == order, "degree drop")
    check(Poly(f, Y).degree() == order, "vertical leading coefficient")
    return f


def verify(split, degree, real_count, points):
    # A rainbow set is automatically free of concyclic quadruples.
    values = set()
    for triangle in combinations(points, 3):
        det = area(*triangle)
        check(det != 0, "collinearity")
        value = Fraction(num(*triangle), det**2)
        check(value not in values, "repeated anchor radius")
        values.add(value)
    f = tie(points[:split])
    g = tie(points[split:])
    res = Poly(resultant(f, g, Y), X, domain=QQ)
    check(res.degree() == degree, "unexpected degree of resultant")
    check(res.gcd(res.diff()).degree() == 0, "non-simple projection")
    check(res.count_roots() == real_count, "wrong real count")
    # Extra cross-check. The general proof needs only simple roots.
    check(res.is_irreducible, "reducible projection over Q")
    print(f"{split} + {len(points)-split} inputs, degree {degree}, "
          f"{real_count} real roots, square-free and irreducible over Q")


if __name__ == "__main__":
    for case in CASES:
        verify(*case)
