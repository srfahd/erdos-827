"""Exact controls for product rigidity, including a complete residual rectangle."""

from fractions import Fraction as F
from itertools import combinations, product
from math import lcm

from sympy import Matrix, cancel, symbols


def symbolic():
    a, b, d, p, q, t, s = symbols("a b d p q t s")
    form = Matrix([[a, b], [b, d]])
    mat = p*Matrix.eye(2)+q*Matrix([[0, -1], [1, 0]])*form
    assert (mat.T*form*mat-mat.det()*form).applyfunc(cancel) == Matrix.zeros(2)
    assert cancel(mat.det()-p*p-q*q*form.det()) == 0

    x = t*t
    z = s*s
    L = F(2, 3)
    r = F(3, 4)
    u, v = z/L, 6/z
    assert cancel(u*v-9) == 0
    assert cancel(u+v-(z+4/z)/L) == 0
    left = 5*x+5/(4*x)+F(5, 4)*(z+4/z)
    right = r*(10*L*x+10/(9*L*x)+F(10, 9)*(u+v))
    assert cancel(left-right) == 0
    print("Matrix and nonisometric comparison identities passed")


def H(s):
    return F(s), F(1, s)


def target(point, base=False):
    # Section 8, followed by a 45-degree rotation and a fixed translation.
    x, y = point
    a, b = F(1, 2), F(3, 4)
    if base:
        a, b = b, a
    return (17+a*x-b*y, 31+a*x+b*y)


def lengths(triangle):
    def length2(a, b):
        return sum((x-y)**2 for x, y in zip(a, b))
    return {length2(a, b) for a, b in combinations(triangle, 2)}


def radius4(triangle):
    a, b, c = triangle
    det = (a[0]-c[0])*(b[1]-c[1])-(b[0]-c[0])*(a[1]-c[1])
    value = F(1, 1)/det**2
    for p, q in combinations(triangle, 2):
        value *= sum((x-y)**2 for x, y in zip(p, q))
    return value


def general_position(points):
    # Check every triple and quadruple via lifted integer difference vectors.
    assert len(set(points)) == len(points)
    for i, (x, y) in enumerate(points):
        diffs = []
        for u, v in points[i+1:]:
            delta = u-x, v-y, u*u+v*v-x*x-y*y
            scale = lcm(*(k.denominator for k in delta))
            diffs.append(tuple(int(scale*k) for k in delta))
        for j, (a, b, c) in enumerate(diffs):
            for k in range(j+1, len(diffs)):
                d, e, f = diffs[k]
                A, B, C = b*f-c*e, c*d-a*f, a*e-b*d
                assert C
                for u, v, w in diffs[k+1:]:
                    assert A*u+B*v+C*w


def rectangle(m=8):
    pivots = [(H(t), target(H(t))) for t in range(11, 11+m)]
    bases = []
    for s in range(101, 101+m):
        a, b = H(s), H(F(2, s))
        c, d = target(H(-s), True), target(b, True)
        bases.append((a, b, c, d))
        assert lengths([a, b]) == {F(5, 4)*(s-F(2, s))**2}
        assert lengths([c, d]) == {F(5, 4)*(s+F(2, s))**2}
    points = [p for row in pivots+bases for p in row]
    general_position(points)
    for (x, y), (a, b, c, d) in product(pivots, bases):
        first, second = (x, a, b), (y, c, d)
        assert radius4(first) == radius4(second)
        assert lengths(first).isdisjoint(lengths(second))
    print(len(points), "rational points in general position,", m*m, "residual equalities passed")


if __name__ == "__main__":
    symbolic()
    rectangle()
