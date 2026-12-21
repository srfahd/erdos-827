"""Exact finite checks for boxes.md, sections 3 and 4.

Python 3.9+, standard library. These checks do not prove asymptotic bounds.
"""

from fractions import Fraction as F
from itertools import combinations, product


def check_sampling():
    """Enumerate all samples on 2 x 2 x 2 and all draws with replacement."""
    triples = list(product(range(2), repeat=3))
    draws = list(product(range(2), repeat=3))
    boxes = [set(product(*roles)) for roles in product(draws, repeat=3)]
    for mask in range(256):
        sample = {t for i, t in enumerate(triples) if mask & (1 << i)}
        hits = sum(box <= sample for box in boxes)
        assert F(hits, len(boxes)) >= F(len(sample), 8)**27
    print(f"256 samples, {len(boxes)} ordered draws per sample")


def point(i, a, b):
    """Stereographic coordinates near (1,0,0), then rotate by 120*i degrees."""
    s, t = F(a, 1000), F(b, 1000)
    d = 1 + 3*s*s + t*t
    x, y, z = 2/d - 1, 2*s/d, 2*t/d
    assert x*x + 3*y*y + z*z == 1  # physical second coordinate is sqrt(3)*y
    row = ((1+2*x)/3, (1-x)/3 + y, (1-x)/3 - y)
    return row[-i:] + row[:-i], z


def det(rows):
    (a, b, c), (d, e, f), (g, h, i) = rows
    return a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)


def plane(triangle):
    rows, z = zip(*triangle)
    cols = list(zip(*rows))
    return tuple(det(cols[:i] + [z] + cols[i+1:])/det(rows) for i in range(3))


def dot(row, g):
    return sum(x*y for x, y in zip(row, g))


def residual(p, g):
    row, z = p
    return z - dot(row, g)


def check_planes():
    delta = F(1, 32)
    offsets = [[(-4, 2), (1, 6), (5, -3)], [(2, 7), (4, -5), (-6, -2)],
               [(-2, -4), (5, 6), (-3, 5)]]
    groups = [[point(i, a, b) for a, b in pairs] for i, pairs in enumerate(offsets)]
    for i, group in enumerate(groups):
        for row, z in group:
            assert sum(row) == 1 and abs(z) <= delta
            assert sum(abs(x - (i == j)) for j, x in enumerate(row)) <= delta

    planes = {t: plane(t) for t in product(*groups)}
    assert len(set(planes.values())) == 27
    strict = boundary = 0
    for triangle, gt in planes.items():
        assert all(residual(p, gt) == 0 for p in triangle)
        assert max(map(abs, gt)) <= delta/(1-delta)
        for g in planes.values():  # includes the zero discrepancy case
            diff = [x-y for x, y in zip(gt, g)]
            error = delta*max(map(abs, diff))
            for i, p in enumerate(triangle):
                h = residual(p, g)
                assert abs(h - diff[i]) <= error
                for row, _ in groups[i]:
                    assert abs(dot(row, diff) - h) <= 2*error
                for a, c in combinations(groups[i], 2):
                    sign = residual(a, gt)*residual(c, gt)
                    if sign <= 0:
                        lo, hi = sorted((residual(a, g), residual(c, g)))
                        assert lo - 2*error <= h <= hi + 2*error
                        strict += sign < 0
                        boundary += sign == 0
    assert strict and boundary
    print(f"27 planes, {strict} strict and {boundary} boundary interval tests")


if __name__ == "__main__":
    check_sampling()
    check_planes()
