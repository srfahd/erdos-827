"""Exact finite checks for definable.md, independent of asymptotic constants."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def sub(a, b):
    return a[0] - b[0], a[1] - b[1]


def neg(a):
    return -a[0], -a[1]


def norm(a):
    return a[0]**2 + a[1]**2


def det(u, v):
    return u[0]*v[1] - v[0]*u[1]


def general_position(points):
    assert len(set(points)) == len(points)
    for a, b, c in combinations(points, 3):
        assert det(sub(b, a), sub(c, a))
    for a, b, c, d in combinations(points, 4):
        u, v, w = sub(b, a), sub(c, a), sub(d, a)
        assert norm(u)*det(v, w) + norm(v)*det(w, u) + norm(w)*det(u, v)


def four_radius_squared(a, b, x):
    u, v = sub(a, x), sub(b, x)
    return F(norm(u)*norm(v)*norm(sub(a, b)), det(u, v)**2)


def verify(pivots, bases, maps, expected):
    U = {(x, g(x)) for x in pivots for g in maps}
    V = {(u, v, r, s) for a, b in bases for u, v in ((a, b), (b, a))
         for c, d in [(maps[0](a), maps[0](b))] for r, s in ((c, d), (d, c))}
    points = sorted({p for row in U | V for p in row})
    assert (len(points), len(U), len(V)) == expected
    general_position(points)
    for (x, y), (a, b, c, d) in product(U, V):
        assert len({x, y, a, b, c, d}) == 6
        assert norm(sub(a, b)) == norm(sub(c, d))
        assert all({g(a), g(b)} == {c, d} for g in maps)
        assert four_radius_squared(a, b, x) == four_radius_squared(c, d, y)
    print(f"{len(points)} points, {len(U)} x {len(V)} genuine comparisons, GP verified")


def check_rank(points, degree):
    # No polynomial of this degree contains the entire first projection.
    matrix = [[F(x**i * y**j) for i in range(degree+1)
               for j in range(degree+1-i)] for x, y in points]
    assert len(matrix) == len(matrix[0])
    for j in range(len(matrix)):
        r = next(k for k in range(j, len(matrix)) if matrix[k][j])
        matrix[r], matrix[j] = matrix[j], matrix[r]
        pivot = matrix[j]
        for k in range(j+1, len(matrix)):
            ratio = matrix[k][j] / pivot[j]
            matrix[k] = [a - ratio*b for a, b in zip(matrix[k], pivot)]
    print(f"Full interpolation rank for degree {degree}")


def examples():
    gen = Random(827)
    q = (10007, 20011)

    def point():
        return gen.randrange(1, 100000), gen.randrange(1, 100000)

    def translate(z):
        return sub(q, neg(z))

    def half_turn(z):
        return sub(q, z)

    pivots = [point() for _ in range(10)]
    anchors = [point() for _ in range(4)]
    check_rank(pivots, 3)
    verify(pivots, [(a, neg(a)) for a in anchors], [translate, half_turn], (46, 20, 16))

    def invert(z):
        return translate((F(z[0], norm(z)), F(-z[1], norm(z))))

    # Signed products +1 and -1 through zero. The same nonaffine
    # transformation q+1/z works on all eight ordered tuples.
    bases = [((1, 1), (F(1, 2), F(1, 2))), ((1, -2), (F(-1, 5), F(2, 5)))]
    assert [a[0]*b[0]+a[1]*b[1] for a, b in bases] == [1, -1]
    assert all(det(a, b) == 0 for a, b in bases)
    verify(pivots[:6], bases, [invert], (20, 6, 8))
    assert norm(sub(*pivots[:2])) != norm(sub(*map(invert, pivots[:2])))


def exponents():
    t = F(11, 16)
    energy = 2*t + max((2-t)*F(16, 7), 3)
    pinned = 1 + F(1, 2) + max(F(3, 2)*F(4, 3), 2)
    assert (energy, pinned) == (F(35, 8), F(7, 2))
    a = (6-energy)/5
    b = 1-a
    delta = F(1, 1000)
    assert 1/a == F(40, 13) and 1/(5*a) == F(8, 13)
    assert F(1, 3)-F(1, 240) > a and F(5, 3)-F(1, 240) > 6-energy
    assert 3-4*b+4*delta < a+delta and pinned-5*b+5*delta < a+delta
    for j in range(2, 6):
        codegree = max((1+energy)/2, pinned-1) if j == 2 else 5-j
        assert (6-j)*b-codegree >= F(1, 80)
        assert energy+codegree+(12-j)*(delta-b) < a+delta
    print(f"Energy {energy}, pinned {pinned}, rainbow {a}, radius count {6-energy}")


if __name__ == "__main__":
    examples()
    exponents()
