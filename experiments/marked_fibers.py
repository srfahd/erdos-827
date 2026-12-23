"""Exact certificates for notes/ellipse-obstruction.md, standard library only.

Run python3 -B -O experiments/marked_fibers.py from the repository root.
The first four points are the moving endpoints. All other points are fixed.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import comb, lcm
from random import Random

from cube import check, certify_position, distance2, radius2, radius_table, twice_area
from cube_motion import log_gradient
from marked_rank import add, rotate


def rank(rows):
    """Row reduction over the rationals."""
    pivots = {}
    for row in rows:
        v = list(map(Q, row))
        for j, p in sorted(pivots.items()):
            if v[j]:
                v = [x - v[j] * y for x, y in zip(v, p)]
        j = next((i for i, x in enumerate(v) if x), None)
        if j is not None:
            pivots[j] = [x / v[j] for x in v]
    return len(pivots)


def integral_copy(points):
    # A common positive scaling speeds up all triple and quadruple checks.
    scale = lcm(*(x.denominator for p in points for x in p))
    result = []
    for p in points:
        scaled = tuple(x * scale for x in p)
        check(all(x.denominator == 1 for x in scaled), "nonintegral copy")
        result.append(tuple(map(int, scaled)))
    certify_position(result)
    return result


def derivative(points, tri, column):
    """Differentiate the quotient independently of cube_motion.log_gradient."""
    def values(step):
        a, b, c = [tuple(x + (step if 2 * i + j == column else 0)
                         for j, x in enumerate(points[i])) for i in tri]
        return distance2(a, b) * distance2(b, c) * distance2(c, a), twice_area(a, b, c)

    n, area = values(0)
    # With one coordinate moving, n is quartic at most and area is affine.
    dn = Q(values(-2)[0] - 8 * values(-1)[0] + 8 * values(1)[0] - values(2)[0], 12)
    da = values(1)[1] - area
    return Q(area * dn - 2 * n * da, 4 * area ** 3)


def comparisons(points):
    """Verify all listed matches and their Jacobian in eight endpoint columns."""
    check(len(points) >= 6 and len(points) % 2 == 0, "pivot pairs")
    rows, labels = [], set()
    for i in range(4, len(points), 2):
        left, right = (0, 1, i), (2, 3, i + 1)
        value = radius2(*(points[j] for j in left))
        check(value == radius2(*(points[j] for j in right)), "unmatched radius")
        check(value not in labels, "duplicate prescribed label")
        labels.add(value)
        row = []
        for tri, sign in ((left, 1), (right, -1)):
            grad = log_gradient(points, tri)
            check(all(any(grad[2*j:2*j+2]) for j in tri), "right triangle")
            for j in tri[:2]:
                for column in (2*j, 2*j+1):
                    entry = derivative(points, tri, column)
                    check(entry == value * grad[column], "independent gradient check")
                    row.append(sign * entry)
        rows.append(row)
    return rows


def check_kernel(rows, vectors):
    check(rank(vectors) == len(vectors), "dependent tangent vectors")
    check(rank(rows) + len(vectors) == 8, "wrong local rank")
    for row in rows:
        for vector in vectors:
            check(len(row) == len(vector) == 8, "marked dimension")
            check(sum(a * b for a, b in zip(row, vector)) == 0, "not tangent")


def translated():
    rng = Random(827)
    left = [tuple(rng.randrange(-10**6, 10**6) for _ in range(2)) for _ in range(28)]
    shift = (101, -73)
    right = [add(p, shift) for p in left]
    points = left[:2] + right[:2] + [p for pair in zip(left[2:], right[2:]) for p in pair]
    integral_copy(points)
    check(distance2(*left[:2]) == distance2(*right[:2]), "equal lengths")
    # Each coordinate below is affine in four arbitrary increments to the
    # marked endpoints. Corresponding points differ by the fixed translation.
    def affine(point, i):
        return [(value,) + tuple(int(i < 2 and 2*i+j == k) for k in range(4))
                for j, value in enumerate(point)]

    for i, (p, q) in enumerate(zip(left, right)):
        for a, b, delta in zip(affine(p, i), affine(q, i), shift):
            check(tuple(y - x for x, y in zip(a, b)) == (delta, 0, 0, 0, 0),
                  "affine translation identity")
    rows = comparisons(points)
    check_kernel(rows, [tuple(int(j % 4 == i) for j in range(8)) for i in range(4)])
    print(f"Translated bases, {len(points)} GP points, {len(rows)} matches, rank 4.")


def pivot(t):
    return (1 - 2*t*t) / (1 + 2*t*t), 2*t / (1 + 2*t*t)


def separating_values():
    """The test parameters need not belong to the final open arc."""
    result = []
    for k, s in ((1, 5), (2, 7)):
        pivots = [(x, k*y) for x, y in map(pivot, (Q(1, 2), Q(1, 4), Q(0)))]
        result.extend(4 * radius2(pivots[0], pivots[1], (a, 0)) for a in (-s, s))
        result.append(4 * radius2(*pivots))
    check(result == [Q(8840, 81), Q(14600, 81), Q(200, 81),
                     Q(1241000, 13689), Q(10400, 81), Q(680, 81)],
          "pure triangle test values")


def ellipses():
    def frame(v):
        return add((101, -73), rotate(v, Q(1, 2)))

    points = [(-5, 0), (5, 0), frame((-7, 0)), frame((7, 0))]
    for i in range(1, 27):
        x, y = pivot(Q(i, 100))
        check(x*x + 2*y*y == 1 and y != 0, "ellipse")
        # Coefficients in u of (2u-1)+(2y)^2-x^2 and 2(u+y^2-x^2).
        check((2, -1 + 4*y*y - x*x) == (2, 2*(y*y - x*x)), "moving radii")
        points.extend(((x, y), frame((x, 2*y))))
    pts = integral_copy(points)
    distances = {distance2(a, b) for a, b in combinations(pts, 2)}
    check(len(distances) == comb(len(pts), 2) == 1540, "equal distances")
    labels = defaultdict(list)
    for tri, value in radius_table(pts).items():
        labels[value].append(tri)
    expected = {((0, 1, j), (2, 3, j + 1)) for j in range(4, len(pts), 2)}
    check({tuple(ts) for ts in labels.values() if len(ts) > 1} == expected,
          "extra or missing radius matches")
    check(len(labels) == comb(len(pts), 3) - len(expected), "label count")
    rows = comparisons(points)
    v = rotate((Q(1, 7), 0), Q(1, 2))
    check_kernel(rows, [(-Q(1, 10), 0, Q(1, 10), 0, -v[0], -v[1], *v)])
    print(f"Ellipses, {len(pts)} GP points, {len(rows)} matches, rank 7.")
    print(f"All {len(distances)} distances distinct, {len(labels)} radii on "
          f"{comb(len(pts), 3)} triangles, only the prescribed ties.")


def isolated():
    # Reproduce the h=2 instance of marked_rank.test, keeping pivots fixed.
    points = [(-1, 0), (1, 0), (19, 21), (19, 25)]
    for j in range(9):
        q = Q(5 + j)
        t, u = (q + 3/q) / 2, (q - 3/q) / 2
        points.append(add((0, t), rotate((1, -t), 11 + 7*j)))
        points.append(add((19+u, 23), rotate((-u, 2), 8 + 17*j)))
    integral_copy(points)
    check(distance2(*points[:2]) != distance2(*points[2:4]), "lengths")
    rows = comparisons(points)
    check(len(rows) == 9 and rank(rows) == 8, "marked rank")
    for eight in combinations(rows, 8):
        check(rank(eight) == 8, "singular eight-row minor")
    print("Isolated unequal bases, 22 GP points, 9 matches, all 9 maximal minors nonzero.")


def exponents():
    check(comb(10, 4) == 210 and (6 + 4)**8 == 100000000, "two-base degrees")
    curve = Q(251, 1000) / Q(3, 10)
    check(curve == Q(251, 300), "curve population")
    for gamma, lam in ((Q(1, 98), Q(1, 3000)), (Q(1, 300), Q(1, 1200))):
        w = Q(7, 8) + gamma
        minimum_p = Q(13, 2) - 2*lam
        check(minimum_p - 2 - 4*w == 1 - 2*lam - 4*gamma > curve,
              "two-mark groups exceed the curve exponent")
        check(minimum_p - (3 + 3*w) == Q(7, 8) - 2*lam - 3*gamma > 0,
              "equal-length count")
        check(Q(23, 8) - 2*lam - 3*gamma > 2, "one-mark groups")
    print("Verified the degree and group exponent checks.")


if __name__ == "__main__":
    separating_values()
    translated()
    ellipses()
    isolated()
    exponents()
