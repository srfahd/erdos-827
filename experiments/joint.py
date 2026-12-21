#!/usr/bin/env python3
"""Exact arithmetic and finite conditional-rank checks for joint.md, Python 3.9+."""
from collections import defaultdict
from fractions import Fraction as F
from math import comb

if __package__:
    from . import cube, ranks
else:
    import cube
    import ranks

check = cube.check


def exponents():
    # The exponents of D and W are piecewise affine, ignoring rounding.
    for theta in (F(0), F(1, 200)):
        q = 1 - theta
        for mu in (F(0), (66 + 30*theta)/51, F(2)):
            d = max(F(0), (66 - 51*mu + 30*theta)/205)
            w = 4 - mu - 4*d
            check(2 <= w < F("2.72") and w - 7*d/3 > F("1.94"), "W range")
            check(q - d/3 > F("0.88"), "Pivot range")
            check(q + 2 - w > F("0.285"), "Low richness")
            cost = 4*q/9 + 17*w/18 - d/54
            check(cost <= q + 2 and (not d or cost == q + 2), "Sextics")
            support = F(1018, 205) + (52*mu + 90*theta)/205
            check(4 + mu + 3*d == max(4 + mu, support), "Group support")
    for s in (5, 6, 7):
        loss = F(5*s-4, 2) - (7-s) - 1
        check(s - F("0.285")*loss + F("0.01") <= F("2.878"), "Rich curves")
    b = 1 - 3*F(51, 205)
    check(F(66, 102) == F(11, 17) and b == F(52, 205), "Balanced cutoff")
    check(2*b - F(1, 2) == F(3, 410) and 1 - 2*b == F(101, 205), "Rank gap")
    print("Joint exponent corners passed.")


def windows(matrices, groups, h, k):
    """Use integer rank units 1/den, window radius h/den and threshold k/n."""
    n = len(matrices)
    den = comb(n-1, 2)
    size = len(groups[0])
    variation = ranks.variation(matrices, groups)
    bad = failures = hits = keys = 0
    for x, matrix in enumerate(matrices):
        occupied = defaultdict(set)
        for i, group in enumerate(groups):
            for a in group:
                row = matrix[a]
                # mu has denominator n. nu has denominator n*size.
                fail = [sum(abs(r - matrix[c][b]) > h for c in group)
                        for b, r in enumerate(row)]
                failures += sum(fail)
                removed = 0
                for b, r in enumerate(row):
                    members = [j for j, t in enumerate(row) if abs(t-r) <= h]
                    if 2*sum(fail[j] for j in members) > size*len(members):
                        removed += 1
                    elif r and len(members) >= k:
                        check(x != a and b not in (x, a), "Invalid witness")
                        occupied[r].add(i)
                        hits += 1
                check(removed*size <= 4*sum(fail), "Bad interval cover")
                bad += removed
        keys += len(occupied)
        for r, indices in occupied.items():
            near = [sum(abs(t-r) <= 2*h for a in group for t in matrix[a])
                    for group in groups]
            check(all(2*near[i] >= k*size for i in indices), "Witness product")
            check(len(indices)*k*size <= 2*sum(near), "Support charge")
            # At most n-1 unordered pairs in the first atom, then 4h
            # further pairs. Invalid ordered pairs can add n^2 - 2*den.
            extra = (n*n - 2*den) if r <= 2*h else 0
            check(sum(near) <= 2*(n-1+4*h) + extra, "Rank window mass")
    check(h*failures <= den*n**3*size*variation, "Mean replacement error")
    check(bad*size <= 4*failures, "Total bad mass")
    print(f"m={len(groups)}, h={h}, k={k}: {bad} bad ordered draws, "
          f"{hits} valid witnesses on {keys} pivot/radius keys")
    return bad, hits


def main():
    exponents()
    points = tuple(map(cube.project, cube.CUBE))
    cube.certify_position(points)
    table = cube.radius_table(points)
    n = len(points)
    matrices = [ranks.ranks(n, table, x) for x in range(n)]
    check(any(len({t for row in mat for t in row if t}) < comb(n-1, 2)
              for mat in matrices), "Missing equal-radius ties")
    for m in (2, 4):
        groups = [range(i, n, m) for i in range(m)]
        for h, k in ((1, 2), (7, 4), (21, 8)):
            bad, hits = windows(matrices, groups, h, k)
            check(bad and hits, "Missing test case")


if __name__ == "__main__":
    main()
