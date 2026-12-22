"""Exact examples for denominator.md, including (3), (4) and shared primes.

Run with python3 -B -O experiments/denominator.py. These checks do not
prove the uniform height bound for disjoint bases.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import lcm
from random import Random

PRIMES = (3, 7, 11, 19, 23, 31, 43, 47, 59, 67, 71, 79)


def check(ok, message):
    if not ok:
        raise ArithmeticError(message)


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def squared(v):
    return v[0] ** 2 + v[1] ** 2


def diameter_squared(a, b, c):
    u, v = sub(a, c), sub(b, c)
    return squared(u) * squared(v) * squared(sub(a, b)) / (u[0] * v[1] - u[1] * v[0]) ** 2


def valuation(n, p):
    check(n != 0, "valuation of zero")
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def log_norm(v, p):
    return max(valuation(t.denominator, p) - valuation(t.numerator, p) for t in v if t)


def check_weights(points):
    general_position(points)
    vertices = defaultdict(set)
    radii = {t: diameter_squared(*t) for t in combinations(points, 3)}
    for triple, u in radii.items():
        vertices[u].update(triple)
    for p in PRIMES:
        powers = {x: valuation(lcm(x[0].denominator, x[1].denominator), p) for x in points}
        levels = {}
        for x in points:
            distances = [log_norm(sub(x, y), p) for y in points if x != y]
            levels[x] = max(0, min(distances))
        weights = {}
        for x, level in levels.items():
            weights[x] = sum(
                Q(1, sum(k >= j for k in levels.values())) for j in range(1, level + 1)
            )
            excess = powers[x] - max(powers[y] for y in points if y != x)
            check(weights[x] >= max(0, excess), f"shared weight at {x}, p={p}")
        for triple, u in radii.items():
            maximum = max(log_norm(sub(a, b), p) for a, b in combinations(triple, 2))
            check(log_norm([u], p) >= 2 * maximum, f"(3) at {triple}, p={p}")
        for u, used in vertices.items():
            check(
                2 * sum(weights[x] for x in used) <= valuation(u.denominator, p),
                f"(4) at U={u}, p={p}",
            )
    return vertices


def general_position(points):
    # A nonzero determinant modulo this prime is nonzero over Q.
    p = 2**61 - 1
    reduced = [tuple(t.numerator * pow(t.denominator, -1, p) % p for t in x) for x in points]
    for i, x in enumerate(reduced):
        centers = set()
        differences = [sub(y, x) for y in reduced[i + 1 :]]
        for (u, v), (s, t) in combinations(differences, 2):
            det = (u * t - v * s) % p
            check(det != 0, "collinearity modulo the test prime")
            inv = pow(det, -1, p)
            a, b = (u * u + v * v) % p, (s * s + t * t) % p
            # Twice the center relative to x. A repeated center would
            # give a circle through x and at least three other points.
            center = ((a * t - b * v) * inv % p, (u * b - s * a) * inv % p)
            check(center not in centers, "concyclicity modulo the test prime")
            centers.add(center)


def disjoint_bases():
    rng = Random(827)

    def unit():
        t = Q(rng.randint(1, 10**7), rng.randint(1, 10**7))
        return ((1 - t * t) / (1 + t * t), 2 * t / (1 + t * t))

    points = [(Q(0), Q(0))]
    for _ in range(100):
        center = unit()
        for _ in range(2):
            points.append(tuple(a + b for a, b in zip(center, unit())))
        check(diameter_squared(points[0], *points[-2:]) == 4, "radius is not one")
    general_position(points)


def main():
    parabola = [(Q(1, p), Q(1, p * p)) for p in PRIMES]
    check(len(check_weights(parabola)) == 220, "parabola radius count")
    tied = [(Q(a, 11), Q(b, 11)) for a, b in [(0, 0), (1, 0), (0, 1), (1, -1)]]
    check(len(check_weights(tied)[Q(2, 121)]) == 4, "shared-prime tie")
    rng = Random(827)
    for _ in range(40):
        points = []
        for _ in range(9):
            den = rng.choice(PRIMES[:4]) ** rng.randint(1, 4)
            points.append((Q(rng.randint(1, 200), den), Q(rng.randint(1, 200), den)))
        check_weights(points)
    print("Denominator checks passed on 220 parabola triples, a tie and 40 seeded rational sets")
    disjoint_bases()
    print("201 points in general position with 100 disjoint bases of radius one through the origin")


if __name__ == "__main__":
    main()
