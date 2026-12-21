"""Exact regression tests for two.md. Requires SymPy 1.14.0."""

from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter

import sympy as sp

x, y, t = sp.symbols("x y t")


def sub(a, b):
    return a[0]-b[0], a[1]-b[1]


def det(a, b):
    return a[0]*b[1]-a[1]*b[0]


def form(a, c):
    return a[0]**2+c*a[1]**2


def check_pencils():
    total = exceptional = coprime = 0
    z = x, y
    u = 2, 1
    a, b, d = (1, 0), (3, 1), (-2, 2)
    for g, j in product([-2, 2, 3], range(-8, 9)):
        w = j, 1
        c = sub(d, w)
        leading = []
        for h in (1, g):
            H = lambda v: form(v, h)
            B = H(u)*det(w, z)**2-H(w)*det(u, z)**2
            sextic = H(u)*H(sub(z, a))*H(sub(z, b))*det(w, sub(z, c))**2
            sextic -= H(w)*H(sub(z, c))*H(sub(z, d))*det(u, sub(z, a))**2
            top = sp.expand(sextic.subs({x: t*x, y: t*y})).coeff(t, 6)
            assert sp.expand(top-H(z)**2*B) == 0
            leading.append((top, B))
        total += 1
        if not det(u, w):
            assert all(top == 0 for top, B in leading)
            exceptional += 1
            continue
        if sp.gcd(leading[0][0], leading[1][0]).is_number:
            coprime += 1
        else:
            assert (form(u, 1)*form(w, g) == form(u, g)*form(w, 1)
                    or not sp.gcd(leading[0][1], form(z, g)).is_number
                    or not sp.gcd(leading[1][1], form(z, 1)).is_number)
            exceptional += 1
    assert min(coprime, exceptional) > 0
    print(f"{total} pairs of sextic parts, {coprime} coprime, {exceptional} exceptional")


def triangle(triple):
    a, b, c = triple
    delta = det(sub(a, c), sub(b, c))
    poly = sp.Poly(1, t)
    for p, q in combinations(triple, 2):
        poly *= sp.Poly(form(sub(p, q), t), t)
    # t has minimal polynomial t^2-2. Return both values in the power basis.
    r = poly.rem(sp.Poly(t**2-2, t))
    u, v = [F(int(r.nth(i)), delta**2) for i in [0, 1]]
    return (u, v), (u, -v)


def check_conjugation():
    pts = [(0, 0), (2, 0), (1, 3), (3, 3)] + [(i, i**2+1) for i in range(5, 14)]
    for group in combinations(pts, 4):
        rows = [[a, b, form((a, b), t), 1] for a, b in group]
        assert sp.expand(sp.Matrix(rows).det()) != 0  # linear in t
    joint = Counter(map(triangle, combinations(pts, 3)))
    first = Counter(triangle(t)[0] for t in combinations(pts, 3))
    assert len(first) == len(joint)
    assert max(first.values()) > 1
    print(f"{len(pts)} points, {sum(first.values())} triangles, {len(joint)} joint colors")


def balances():
    assert 4-2*F(52, 100) > F(292, 100)
    assert F(2, 3)-F(8, 10)/3 == F(4, 10) < F(42, 100)
    assert F(112, 25) < F(9, 2)
    assert F(56, 25)+F(36, 50) == 2+F(2, 3)*F(36, 25)
    for alpha, e, f in [(F(3, 10), F(9, 2), F(7, 2)), (F(4, 15), F(14, 3), F(39, 10)),
                        (F(3, 10), F(9, 2), F(11, 3))]:
        assert 6-5*alpha == e and 5-4*alpha > f
        p = alpha-1+F(1, 1000)
        assert max(3+4*p, f+5*p) < 1+p
        for j in range(2, 6):
            deg = max((1+e)/2, f-1) if j == 2 else 5-j
            assert e+deg+(12-j)*p < 1+p
    print("Partition scales and three linearization balances checked")


if __name__ == "__main__":
    check_pencils()
    check_conjugation()
    balances()
