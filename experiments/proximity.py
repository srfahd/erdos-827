#!/usr/bin/env python3
"""Exact controls for local comparison curves. Run with SymPy 1.14.

Check projective differential rank and a failure of simultaneous
linearization on arbitrarily short segments. See RESEARCH.md.
"""
from itertools import combinations
import sympy as sp

if __package__:
    from .cube import check, certify_position
else:
    from cube import check, certify_position


x, y, t = sp.symbols("x y t")


def length2(point, other):
    return sum((a-b)**2 for a, b in zip(point, other))


def radius_row(ax, ay, bx, by):
    a, b, pivot = (ax, ay), (bx, by), (x, y)
    area = (ax-x)*(by-y) - (ay-y)*(bx-x)
    return length2(a, b)*length2(a, pivot)*length2(b, pivot), area**2


def differential():
    u = sp.symbols("u:8")
    n, d = radius_row(*u[:4])
    m, e = radius_row(*u[4:])
    f = n*e-m*d
    witness = (1, 1, 5, 4, 0, 5, 2, 2)
    values = dict(zip(u, witness))
    columns = [sp.Poly(g.subs(values), x, y) for g in [f] + [f.diff(v) for v in u]]
    rows = [[p.nth(i, j) for p in columns] for i in range(7) for j in range(7-i)]
    rank = sp.Matrix(rows).rank()
    check(rank == 9, "Projective differential rank")
    print("Sextic and eight differentials at the witness have rank", rank)
    for k in (3, 10, 100, 1000):
        points = [(-k, 0), (k, 0), (-k+1, 2), (k-2, 3)]
        certify_position(points)
        values = dict(zip(u, (v for p in points for v in p)))
        columns = [sp.Poly(g.subs(values), x, y) for g in [f] + [f.diff(v) for v in u]]
        rank = sp.Matrix([[p.nth(i, j) for p in columns]
                          for i in range(7) for j in range(7-i)]).rank()
        check(rank == 9, "Near-base rank")
    print("The same rank holds in four short-displacement fixtures.")


def simultaneous():
    u = sp.symbols("u:4")
    centre = (-1, 0, 1, 0)
    direction = (1, 2, -2, 3)
    path = [q+t*v for q, v in zip(centre, direction)]
    numerator, denominator = radius_row(*u)
    f = numerator/denominator
    gradient = [sp.cancel(f.diff(z).subs(dict(zip(u, centre)))) for z in u]
    n, d = radius_row(*path)
    cross = sp.cancel((n*d.subs(t, -t) - n.subs(t, -t)*d)/(2*t)).expand()
    f2, f3 = [sp.cancel(sp.diff(n/d, t, i).subs(t, 0)/sp.factorial(i)) for i in (2, 3)]
    root = sp.sqrt(34)
    limits = [(-1, -sp.Rational(4, 3)), (1, -1), (0, (-3+root)/5), (0, (-3-root)/5)]
    points = [tuple(path[:2]), tuple(path[2:])]
    points += [tuple(z.subs(t, -t) for z in p) for p in points]
    rows = []
    for a, b in limits:
        at = {x: a, y: b}
        c0 = cross.coeff(t, 0)
        check(sp.simplify(c0.subs(at)) == 0 and b != 0, "Pivot")
        slope = sp.simplify(c0.diff(y).subs(at))
        check(slope != 0, "Implicit function hypothesis")
        correction = sp.simplify(-cross.coeff(t, 2).subs(at)/slope)
        points.append((a, b+correction*t**2))
        rows.append([sp.simplify(z.subs(at)) for z in gradient+[f2, f3]])
    det = sp.simplify(sp.Matrix([row[:3]+[row[5]] for row in rows]).det())
    check(sp.simplify(det-970496*root/3125) == 0, "Rank witness")
    check(all(row[4] != 0 for row in rows[:2]), "Second derivative")
    check(rows[0][5]*rows[1][4] != rows[1][5]*rows[0][4], "Separate Rolle points")
    print("Determinant with the cubic column:", det)
    # Pivots have even analytic expansions, so replacing them by their
    # order-two Taylor polynomials incurs O(t^4). Order <= 2 suffices here.
    for size in (3, 4):
        for subset in combinations(points, size):
            mat = sp.Matrix([[1, a, b, a*a+b*b][:size] for a, b in subset])
            poly = mat.det(method="berkowitz").expand()
            check(any(sp.simplify(poly.coeff(t, j)) != 0 for j in range(4)),
                  "Uncertified position determinant")
    print("All 56 triples and 70 quadruples have a nonzero term before order four.")


if __name__ == "__main__":
    differential()
    simultaneous()
