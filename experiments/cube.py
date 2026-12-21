#!/usr/bin/env python3
"""Reproduce sallerk's known 4-cube example for Erdős problem #827.

Source: https://www.erdosproblems.com/forum/thread/827#post-9156
This is an independent choice of integer projection and an exhaustive check
of the lower bound n_8 >= 17. It does not determine the exact threshold.
Run with Python 3.9+ (standard library only).
"""

from fractions import Fraction
from itertools import combinations, product
from math import comb

MATRIX = ((1, 5, 16, 45), (4, 7, -9, 25))
CUBE = tuple(product((0, 1), repeat=4))


def check(condition, message):
    """Keep checks enabled even when Python runs with -O."""
    if not condition:
        raise AssertionError(message)


def project(vertex):
    return tuple(sum(a * b for a, b in zip(row, vertex)) for row in MATRIX)


def twice_area(a, b, c):
    return (a[0] - c[0]) * (b[1] - c[1]) - (a[1] - c[1]) * (b[0] - c[0])


def distance2(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def circle_det(a, b, c, d):
    """Translate d to zero and expand the determinant of rows (x,y,x²+y²,1)."""
    return (distance2(a, d) * twice_area(b, c, d)
            + distance2(b, d) * twice_area(c, a, d)
            + distance2(c, d) * twice_area(a, b, d))


def certify_position(points):
    check(len(set(points)) == len(points), "Duplicate points")
    min_area = min(abs(twice_area(*t)) for t in combinations(points, 3))
    min_circle = min(abs(circle_det(*q)) for q in combinations(points, 4))
    check(min_area > 0, "Collinear triple")
    check(min_circle > 0, "Concyclic quadruple")
    return min_area, min_circle


def pair_sums(points):
    """Table indexed by unordered pairs of vertex indices in any dimension."""
    return {(i, j): tuple(a + b for a, b in zip(points[i], points[j]))
            for i, j in combinations(range(len(points)), 2)}


def has_parallelogram(indices, sums):
    # Equal pair sums give diagonals with the same midpoint. Distinct vertices
    # force the two pairs to be disjoint. A linear projection preserves this
    # identity. A half-turn then exchanges the triangles on either diagonal.
    return len({sums[p] for p in combinations(indices, 2)}) < comb(len(indices), 2)


def radius2(a, b, c):
    """R = abc/(4 area), where a, b, c in the formula are side lengths."""
    return Fraction(distance2(a, b) * distance2(b, c) * distance2(c, a),
                    4 * twice_area(a, b, c) ** 2)


def radius_table(points):
    return {t: radius2(*(points[i] for i in t))
            for t in combinations(range(len(points)), 3)}


def distinct_count(indices, radii):
    return len({radii[t] for t in combinations(indices, 3)})


def controls():
    check(twice_area((0, 0), (1, 1), (2, 2)) == 0, "Collinearity control")
    check(circle_det((0, 0), (3, 0), (3, 4), (0, 4)) == 0, "Circle control")
    check(radius2((0, 0), (3, 0), (0, 4)) == Fraction(25, 4), "3-4-5 triangle")
    # The last case has a repeated radius without a parallelogram.
    cases = (
        (((0, 0), (3, 0), (0, 4), (1, 1)), False, 4),
        (((0, 0), (2, 0), (1, 3), (3, 3)), True, 2),
        (((0, 0), (3, 0), (1, 1), (1, -1)), False, 3),
    )
    for points, expected_parallel, expected_count in cases:
        certify_position(points)
        check(has_parallelogram(range(4), pair_sums(points)) == expected_parallel,
              f"Pair-sum control failed on {points}")
        check(distinct_count(range(4), radius_table(points)) == expected_count,
              f"Radius control failed on {points}")


def main():
    controls()
    print("Erdős #827, reproduction of sallerk's example. Controls passed.")
    points = tuple(map(project, CUBE))
    ids = range(len(points))
    print("Projection matrix:", MATRIX)
    print("Projected vertices in binary order 0000..1111:", points)
    area, circle = certify_position(points)
    print(f"{comb(len(ids), 3)} triples, minimum absolute double area = {area}")
    print(f"{comb(len(ids), 4)} quadruples, minimum absolute circle determinant = {circle}")

    # Method 1 uses only the original binary vectors. Method 2 uses only the
    # projected points, computing every squared circumradius as a Fraction.
    sums = pair_sums(CUBE)
    radii = radius_table(points)
    checked = parallel = repeated = most_distinct = 0
    for subset in combinations(ids, 8):
        checked += 1
        parallel += has_parallelogram(subset, sums)
        count = distinct_count(subset, radii)
        repeated += count < comb(8, 3)
        most_distinct = max(most_distinct, count)
    print(f"8-subsets: {checked}, with parallelogram: {parallel}, "
          f"with repeated radius: {repeated}")
    print(f"Most distinct radii on eight points: {most_distinct}/{comb(8, 3)}")
    check(checked == comb(16, 8) == parallel == repeated, "8-subset check failed")

    # Any larger all-distinct set would contain an all-distinct 8-subset.
    # Enumerating the 7-subsets therefore suffices once a witness is found.
    winners = [s for s in combinations(ids, 7)
               if distinct_count(s, radii) == comb(7, 3)]
    check(winners, "Missing 7-point witness")
    witness = winners[0]
    print(f"Maximum all-distinct size: 7 ({len(winners)} such subsets)")
    print("Witness indices (zero-based):", witness)
    print("Witness points:", tuple(points[i] for i in witness))
    print(f"Witness distinct radii: {distinct_count(witness, radii)}/{comb(7, 3)}")
    print("Confirmed lower bound: n_8 >= 17.")


if __name__ == "__main__":
    main()
