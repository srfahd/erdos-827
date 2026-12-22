"""Exact translations, Jacobian minors, and tie checks on binary cubes.

Run from the repository root with python3 -B -O experiments/cube_motion.py.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import comb

from cubes67 import COLUMNS


def check(ok):
    if not ok:
        raise ArithmeticError("cube motion certificate failed")


def points(cols):
    result = [(0, 0)]
    for x, y in cols:
        result += [(u + x, v + y) for u, v in result]
    return result


def sub(a, b):
    return a[0] - b[0], a[1] - b[1]


def norm2(a):
    return a[0] ** 2 + a[1] ** 2


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def log_gradient(pts, triangle):
    # Derivative in the first position of log(4 R^2), cycled three times.
    row = [Q(0)] * (2 * len(pts))
    for _ in range(3):
        i, j, k = triangle
        u, v = sub(pts[i], pts[j]), sub(pts[i], pts[k])
        area = det(u, v)
        check(area != 0)
        da = (v[1] - u[1], u[0] - v[0])
        for r in range(2):
            row[2 * i + r] = 2 * (Q(u[r], norm2(u)) + Q(v[r], norm2(v)) - Q(da[r], area))
        triangle = j, k, i
    return row


def rank_four(cols):
    # Each row annihilates the 10-dimensional space of affine velocities.
    # Restrict to velocities zero at the affine frame 0,1,2,4,8.
    pts = points(cols)
    keep = [i for i in range(32) if i // 2 not in (0, 1, 2, 4, 8)]
    pivots = {}
    for bit in (1, 2, 4, 8):
        for tri in combinations([i for i in range(16) if not i & bit], 3):
            u = log_gradient(pts, tri)
            v = log_gradient(pts, tuple(x | bit for x in tri))
            row = [u[i] - v[i] for i in keep]
            for j, p in sorted(pivots.items()):
                if row[j]:
                    row = [a - row[j] * b for a, b in zip(row, p)]
            lead = next((i for i, t in enumerate(row) if t), None)
            if lead is not None:
                pivots[lead] = [t / row[lead] for t in row]
                if len(pivots) == 22:
                    return 22
    return len(pivots)

def tie_classes(cols):
    pts = points(cols)
    # XOR and the positive support in the orientation with larger first
    # index determine a binary difference up to sign.
    sides = {}
    for i, j in combinations(range(len(pts)), 2):
        sides[i, j] = ((i ^ j, j & (i ^ j)), norm2(sub(pts[i], pts[j])))
    classes = {}
    count = 0
    for i, j, k in combinations(range(len(pts)), 3):
        (a, x), (b, y), (c, z) = sides[i, j], sides[i, k], sides[j, k]
        area = det(sub(pts[j], pts[i]), sub(pts[k], pts[i]))
        check(area != 0)
        radius = Q(x * y * z, area * area)
        shape = tuple(sorted((a, b, c)))
        check(classes.setdefault(radius, shape) == shape)
        count += 1
    check(count == comb(len(pts), 3))
    return count, len(classes)


def main():
    ranks = [rank_four(cols) for cols in combinations(COLUMNS, 4)]
    check(len(ranks) == 35 and set(ranks) == {22})
    print("All 35 four-column restrictions have translation rank 22 over Q.")
    for d, expected in ((6, 9622), (7, 68082)):
        count, nr = tie_classes(COLUMNS[:d])
        check(nr == expected)
        print(f"Q{d}: {count} triangles, {nr} radius classes, all preserve the three differences.")
    for beta, size, kernel in (
        (Q(33, 34), Q(323, 338), Q(15, 68)),
        (Q(521, 557), Q(10583, 10996), Q(413, 2228)),
    ):
        check(Q(19, 4) / (4 + beta) == size)
        check(max(Q(5, 2) - Q(19, 8), 1 + 3 + beta - Q(19, 4)) == kernel)
        print(f"beta={beta}, size exponent {size}, kernel exponent {kernel}")


if __name__ == "__main__":
    main()
