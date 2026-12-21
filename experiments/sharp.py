#!/usr/bin/env python3
"""Certify a sharp six-point example for the scarcity lemma of Erdős 827.

Labels are zero-based. Run with Python 3.9+ and the standard library.
All determinants are integers and all squared circumradii are Fractions.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb

if __package__:
    from . import cube
else:
    import cube


POINTS = ((0, 0), (2, 2), (6, 7), (7, 6), (4, 3), (9, 6))


def main():
    ids = range(len(POINTS))
    area, circle = cube.certify_position(POINTS)
    print("Points in label order:", POINTS)
    print(f"20 triples, minimum absolute double area = {area}")
    print(f"15 quadruples, minimum absolute circle determinant = {circle}")

    radii = cube.radius_table(POINTS)
    classes = defaultdict(list)
    for t, r in radii.items():
        classes[r].append(t)
    repeated = {r: group for r, group in classes.items() if len(group) > 1}
    expected = {
        Fraction(3485, 2): [(0, 1, 2), (0, 1, 3)],
        Fraction(5525, 2): [(0, 4, 5), (1, 4, 5)],
        Fraction(5): [(2, 3, 4), (2, 3, 5)],
    }
    cube.check(len(radii) == 20 and len(classes) == 17 and repeated == expected,
               "Unexpected radius classes")
    for r, group in repeated.items():
        print(f"Repeated squared radius {r} on {group}")

    # For each x the comparison triangle must omit x. It may share the base.
    for x in ids:
        other_radii = {r for t, r in radii.items() if x not in t}
        bases = {tuple(i for i in t if i != x) for t, r in radii.items()
                 if x in t and r in other_radii}
        cube.check(len(bases) == 1, f"Unexpected witness count at {x}")
        print(f"Point {x} has unique witness base {next(iter(bases))}")

    counts = [sum(cube.distinct_count(s, radii) == comb(j, 3)
                  for s in combinations(ids, j)) for j in range(len(ids) + 1)]
    cube.check(counts == [1, 6, 15, 20, 12, 0, 0], "Unexpected rainbow subset counts")
    print("Rainbow subset counts by size:", counts)
    print("For k = 5, |B| = 6 = 3(k-1)/2.")


if __name__ == "__main__":
    main()
