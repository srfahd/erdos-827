#!/usr/bin/env python3
"""Verify two simultaneous contact patterns for Erdős problem 827.

Each of the ten anchor positions has two options. For X_i, the intended
choice in both blocks is option i at every position. This finite example
uses integer coordinates and compares squared circumradii as Fractions.
Run with Python 3 and the standard library.
"""

from collections import defaultdict
from itertools import combinations, product

if __package__:
    from .cube import certify_position, check, distance2, radius2, twice_area
else:
    from cube import certify_position, check, distance2, radius2, twice_area


# Each row gives the starting centre of CDE and six integer vectors of
# equal length. The first vector goes from X to the centre of XAB.
# The remaining vectors go from the respective centres to A,B and C,D,E.
BLOCKS = (
    ((-20188, 13952), (-33, 56), (63, 16), (39, -52),
     (16, 63), (25, 60), (63, -16)),
    ((-4885, 23470), (-51, -68), (51, -68), (84, -13),
     (-40, -75), (-68, 51), (-36, -77)),
)


def shift(point, vector, scale):
    return tuple(p + scale * v for p, v in zip(point, vector))


def construct(i):
    x = (i, 2 * i)
    scale = 100 + i
    centres, blocks = [], []
    for base, normal, a, b, c, d, e in BLOCKS:
        u = shift(x, normal, scale)
        v = shift(base, (2, 7), i)
        ab = tuple(shift(u, ray, scale) for ray in (a, b))
        cde = tuple(shift(v, ray, scale) for ray in (c, d, e))
        r2 = radius2(*cde)
        check(all(distance2(p, v) == r2 for p in cde), "Wrong centre of CDE")
        check(all(distance2(p, u) == r2 for p in (x,) + ab), "Wrong circle for XAB")
        check(twice_area(u, *ab) != 0, "AB is a diameter")
        centres.append(u)
        blocks.append(ab + cde)
    check(twice_area(x, *centres) != 0, "The circles are tangent at X")
    return x, blocks


def main():
    patterns = [construct(i) for i in range(2)]
    anchors = [p for _, blocks in patterns for block in blocks for p in block]
    points = anchors + [x for x, _ in patterns]
    certify_position(points)
    by_radius = defaultdict(set)
    for triple in combinations(points, 3):
        by_radius[radius2(*triple)].add(frozenset(triple))
    expected = {}
    for x, blocks in patterns:
        for a, b, c, d, e in blocks:
            expected[radius2(c, d, e)] = {frozenset((x, a, b)), frozenset((c, d, e))}
    repeated = {r: group for r, group in by_radius.items() if len(group) > 1}
    check(len(expected) == 4 and repeated == expected, "Unexpected radius collisions")
    check(len({radius2(*t) for t in combinations(anchors, 3)}) == 1140, "Anchor collision")
    print("22 points in general position, 1140 distinct anchor radii.")
    print("Exactly four repeated squared radii:", ", ".join(map(str, sorted(repeated))))

    queries = hits = 0
    for i, (x, _) in enumerate(patterns):
        for j in range(2):
            for choices in product(range(2), repeat=5):
                selected = [patterns[opt][1][j][pos] for pos, opt in enumerate(choices)]
                radii = [radius2(*t) for t in combinations([x] + selected, 3)]
                hit = choices == (i,) * 5
                check(len(set(radii)) == 20 - hit, f"Failed X{i}, block {j}, {choices}")
                queries += 1
                hits += hit
    check((queries, hits) == (128, 4), "Incomplete query enumeration")
    print("128 six-point queries, 4 with a repeated radius and 124 without.")


if __name__ == "__main__":
    main()
