#!/usr/bin/env python3
"""Exploratory exact rank variation. Python 3.9+, standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb
from random import Random

if __package__:
    from . import cube
else:
    import cube


def examples(n):
    sequence = list(range(n))
    Random(827).shuffle(sequence)
    # A parabola, a radial sequence with angular order independent of index,
    # and disjoint 4-cube copies with repeated radii inside each copy.
    yield "parabola", [(t, t*t) for t in (1 << (4*i) for i in range(n))]
    base = n*n
    yield "rays", [(base << (16*i), (v+1) << (16*i))
                   for i, v in enumerate(sequence)]
    centers = [(t, t*t) for t in (10000*(1 << (4*i)) for i in range(n//16))]
    yield "copies", [(x+u, y+v) for u, v in centers
                     for x, y in (cube.project(s) for s in cube.CUBE)]


def ranks(n, table, a):
    """Right cumulative rank among all ordered pairs at pivot a."""
    pairs = [(r, i, j) for (i, j) in combinations(range(n), 2)
             if a not in (i, j) for r in [table[tuple(sorted((a, i, j)))]]]
    count = Counter(r for r, _, _ in pairs)
    cumulative = {}
    total = 0
    for r in sorted(count):
        total += count[r]
        cumulative[r] = total
    cube.check(total == comb(n-1, 2), "Rank denominator")
    out = [[0]*n for _ in range(n)]
    for r, i, j in pairs:
        out[i][j] = out[j][i] = cumulative[r]
    return out


def variation(matrices, groups):
    n = len(matrices)
    s = len(groups[0])
    cube.check(sorted(i for g in groups for i in g) == list(range(n)), "Partition")
    cube.check(all(len(g) == s for g in groups), "Balance")
    # Sum all ordered absolute differences, including replacements by self.
    cost = sum(abs(row[i]-row[j]) for mat in matrices for row in mat
               for g in groups for i in g for j in g)
    return F(cost, comb(n-1, 2)*n**3*s)


def probe_grids(l=3):
    """Test strict row and column separation for rational grid scales."""
    # Use integer coordinates throughout, replacing exp(-1) by 1/2.
    n = 4*l*l
    offset = 1 << (n*l)
    large = 1 << (3*n*l)
    steps = [offset >> (n*i) for i in range(1, l+1)]
    grid = [(x, y) for x in steps for y in steps]
    targets = [(x*large, y*large) for x, y in grid]
    unit = offset*large*large
    # The experiment uses 3*n*l in place of n**3 in the scale exponent.
    for axis in (0, 1):
        pool = [(x+2*unit*(1-axis), y+2*unit*axis) for x, y in grid]
        for x, y in grid:
            a = (x+unit, y+unit)
            low = [None]*l
            high = [None]*l
            for index, b in enumerate(targets):
                label = divmod(index, l)[axis]
                for c in pool:
                    r2 = cube.radius2(a, b, c)
                    if low[label] is None or r2 < low[label]:
                        low[label] = r2
                    if high[label] is None or r2 > high[label]:
                        high[label] = r2
            cube.check(all(high[i] < low[i+1] for i in range(l-1)), "Probe order")
    print(2*l**6, "unperturbed grid probe triples passed.")


def main():
    probe_grids()
    n = 64
    for name, points in examples(n):
        cube.certify_position(points)
        table = cube.radius_table(points)
        matrices = [ranks(n, table, i) for i in range(n)]
        print(name, len(set(table.values())), "radii out of", len(table))
        for m in (4, 8, 16):
            size = n // m
            along = [list(range(i, i+size)) for i in range(0, n, size)]
            across = [list(range(i, n, m)) for i in range(m)]
            print("groups", m, "contiguous", variation(matrices, along),
                  "interleaved", variation(matrices, across))
        cube.check(not variation(matrices, [[i] for i in range(n)]), "Singletons")


if __name__ == "__main__":
    main()
