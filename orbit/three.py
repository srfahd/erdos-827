"""Check the projection of three six-cubes and an explicit rainbow set."""

from itertools import combinations, combinations_with_replacement
from math import comb, gcd

COLUMNS = (
    (3869, 6503),
    (-23087, 98479),
    (78139, 21983),
    (1931, -54973),
    (87067, -27611),
    (17419, 51071),
    (-12647, -86257),
    (57503, -94057),
)
LAYERS = (
    (0, 1, 2, 12, 23, 29, 43, 47, 48, 54, 59),
    (7, 9, 18, 26, 29, 35, 44, 49, 52, 58),
    (6, 17, 24, 31, 36, 40, 43, 45, 55, 58),
)


def check(ok):
    if not ok:
        raise AssertionError("certificate check failed")


def digits(x):
    return tuple((x >> j) & 1 for j in range(8))


def project(x):
    return tuple(sum(u * a for u, a in zip(digits(x), row)) for row in zip(*COLUMNS))


def main():
    check(len(LAYERS) == 3)
    check(all(0 <= v < 64 for layer in LAYERS for v in layer))
    selected = {i * 64 + v for i, layer in enumerate(LAYERS) for v in layer}
    size = len(selected)
    check(size == 31 == sum(map(len, LAYERS)))
    sums = {
        tuple(u + v for u, v in zip(digits(i), digits(j)))
        for i, j in combinations_with_replacement(selected, 2)
    }
    check(len(sums) == comb(size + 1, 2))
    n = 192
    points = [project(x) for x in range(n)]
    check(len(set(points)) == n)
    radii = set()
    triples = 0
    for i, (x, y) in enumerate(points):
        # For a concyclic quadruple the least vertex would see a repeated center.
        centers = set()
        for j, k in combinations(range(i + 1, n), 2):
            a, b = points[j][0] - x, points[j][1] - y
            c, d = points[k][0] - x, points[k][1] - y
            q = 2 * (a * d - b * c)
            check(q != 0)
            f, h = a * a + b * b, c * c + d * d
            s, t = d * f - b * h, a * h - c * f
            g = gcd(gcd(s, t), q) * (1 if q > 0 else -1)
            center = (s // g, t // g, q // g)
            check(center not in centers)
            centers.add(center)
            triples += 1
            if i in selected and j in selected and k in selected:
                numerator, denominator = s * s + t * t, q * q
                g = gcd(numerator, denominator)
                radii.add((numerator // g, denominator // g))
    check(triples == comb(n, 3) and len(radii) == comb(size, 3))
    print(f"{n} points in general position, {triples} triangles")
    print(f"{size} selected, {len(sums)} sums, {len(radii)} distinct circumradii")


if __name__ == "__main__":
    main()
