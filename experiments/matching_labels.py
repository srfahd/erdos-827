"""Check a rational family of tangent matchings for Erdős 827."""

from fractions import Fraction as F
from itertools import combinations


def make(t):
    t = F(t)
    x = (t + 1 / t) / 2
    y = t - x
    h = x * x + y * y
    return (x, y), (x / h, -y / h)


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def norm(a):
    return a[0] ** 2 + a[1] ** 2


def rad(a, b, c):
    return (
        norm(sub(a, b))
        * norm(sub(b, c))
        * norm(sub(c, a))
        / (4 * det(sub(b, a), sub(c, a)) ** 2)
    )


def inc(a, b, c, d):
    u, v, w = sub(b, a), sub(c, a), sub(d, a)
    return det(v, w) * norm(u) - det(u, w) * norm(v) + det(u, v) * norm(w)


def check(ok):
    if not ok:
        raise AssertionError("geometric control failed")


def demo():
    edges = [make(t) for t in range(2, 12)]
    points = [p for e in edges for p in e]
    check(len(set(points)) == 20)
    for a, b, c in combinations(points, 3):
        check(det(sub(a, b), sub(c, b)) != 0)
    for quad in combinations(points, 4):
        check(inc(*quad) != 0)
    for (x, y), (u, v) in edges:
        check(x * x - y * y == x * u - y * v == 1)
    for (a, b), (c, d) in combinations(edges, 2):
        check(rad(a, c, b) == rad(a, c, d))
        check(sub(a, b) not in [sub(c, d), sub(d, c)])
        check(sub(a, c) != sub(d, b))
    print("20 points in general position, 10 tangent pairs, 45 forced ties")
    sums = {(a & b, a | b) for a, b in combinations(range(128), 2)}
    check(len(sums) == 3**7 - 2**7)
    print("Q7 sum labels", len(sums), "pairs in 25 vertices", 25 * 24 // 2)


if __name__ == "__main__":
    demo()
