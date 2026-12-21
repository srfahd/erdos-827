#!/usr/bin/env python3
"""Exhaustively find minimum anchor sets for two finite examples of Erdős 827.

A seed S requires two distinct unordered bases ab in S for each x outside S.
For each base, R(xab) must equal R(cde) for some triple in S. The base and
the triple may overlap. All labels are zero-based. Run with Python 3.9+.
"""

from fractions import Fraction
from itertools import combinations
from math import comb, isqrt

if __package__:
    from . import contacts, cube
else:
    import contacts
    import cube


def witnesses(x, seed, anchor_radii, radii):
    # One triple per radius suffices. Two triples for the same base count once.
    for base in combinations(seed, 2):
        r2 = radii[tuple(sorted((x, *base)))]
        if r2 in anchor_radii:
            yield base, anchor_radii[r2]


def actual_centre(a, b, r2, x):
    """Construct the candidate centres from a, b and r², then use x to check the branch."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t2 = r2 / cube.distance2(a, b) - Fraction(1, 4)
    cube.check(t2 >= 0, "Chord longer than the diameter")
    # The actual centre is rational for a noncollinear triple of rational points.
    t = Fraction(isqrt(t2.numerator), isqrt(t2.denominator))
    cube.check(t * t == t2, "Unexpected irrational offset")
    mx, my = (Fraction(u + v, 2) for u, v in zip(a, b))
    candidates = {(mx - s * dy, my + s * dx) for s in (t, -t)}
    actual = [o for o in candidates if all(cube.distance2(o, p) == r2 for p in (a, b, x))]
    cube.check(len(actual) == 1, "Expected exactly one circle through x, a and b")
    return actual[0]


def run(name, points, k, expected):
    cube.certify_position(points)
    ids = range(len(points))
    radii = cube.radius_table(points)

    def anchors(seed):
        return {radii[t]: t for t in combinations(seed, 3)}

    cube.check(all(len(anchors(s)) < comb(k, 3) for s in combinations(ids, k)),
               "Unexpected rainbow k-subset")
    print(f"{name}, n={len(points)}, no rainbow subset of size {k}.")

    # If even P minus x cannot supply two bases, every seed must include x.
    forced = []
    for x in ids:
        others = tuple(i for i in ids if i != x)
        if len(list(witnesses(x, others, anchors(others), radii))) < 2:
            forced.append(x)
    optional = [i for i in ids if i not in forced]
    print("Mandatory labels:", forced)

    def certificate(seed):
        available = anchors(seed)
        result = {}
        for x in ids:
            if x in seed:
                continue
            matches = witnesses(x, seed, available, radii)
            first, second = next(matches, None), next(matches, None)
            if second is None:
                return None
            result[x] = (first, second)
        return result

    winners = []
    for j in range(len(optional) + 1):
        for extra in combinations(optional, j):
            seed = tuple(sorted((*forced, *extra)))
            proof = certificate(seed)
            if proof is not None:
                winners.append((seed, proof))
        size = len(forced) + j
        print(f"Size {size}: {len(winners)} seeds among {comb(len(optional), j)} candidates")
        if winners:
            break
    rainbow = sum(len(anchors(s)) == comb(size, 3) for s, _ in winners)
    cube.check((size, len(winners), rainbow) == expected, "Minimum or counts changed")
    for seed, proof in winners:
        for x, pairs in proof.items():
            centres = {actual_centre(points[a], points[b], radii[t], points[x])
                       for (a, b), t in pairs}
            cube.check(len(centres) == 2, "Witness circles coincide")

    seed, proof = winners[0]
    print(f"Minimum size {size}, {rainbow} rainbow seeds of this size.")
    print(f"Distinct centres verified for {len(winners) * (len(points) - size)} exterior points"
          " counted over all minimum seeds.")
    print("First minimum seed:", seed)
    for x, pairs in proof.items():
        print(f"  x={x}, (base, anchor triple):", *pairs)


if __name__ == "__main__":
    run("Projected 4-cube", tuple(map(cube.project, cube.CUBE)), 8, (7, 400, 240))
    patterns = [contacts.construct(i) for i in range(2)]
    fixed = [p for _, blocks in patterns for block in blocks for p in block]
    run("Contacts", fixed + [x for x, _ in patterns], 21, (20, 1, 1))
