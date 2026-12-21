#!/usr/bin/env python3
"""Exact finite checks for chords.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb

from cube import CUBE, project, certify_position, radius_table, check


def population_counts(points, l, logarithmic):
    # Compare log(x)+j log(y) by x*y**j on positive inputs.
    scores = [[x * y**j if logarithmic else (j * 101 + 1) * x + 101 * y
               for x, y in points] for j in range(1, l + 1)]
    check(all(len(set(row)) == len(points) for row in scores), "probe tie")
    ranks = [{v: i for i, v in enumerate(sorted(set(a)))} for a in zip(*points)]
    tags = [tuple(l * rank[v] // len(rank) for v, rank in zip(p, ranks))
            for p in points]
    count = Counter()
    forward = Counter()
    for i, j in combinations(range(len(points)), 2):
        if tags[i] != tags[j]:
            continue
        signs = tuple(row[i] < row[j] for row in scores)
        count[i, signs] += 1
        count[j, tuple(not s for s in signs)] += 1
        forward[i, signs] += 1
    m = sum(count.values())
    z = sum(x**7 for x in count.values())
    check(m == sum(b * (b-1) for b in Counter(tags).values()), "cell count")
    for (i, signs), d in count.items():
        check(d == sum(j != i and tags[i] == tags[j]
                       and all((row[j] > row[i]) == s for row, s in zip(scores, signs))
                       for j in range(len(points))), "direct count")
    # For tuples ordered by index, compare monotone chains with the
    # easier count using only chords starting at the first point.
    for s in (5, 6, 8):
        candidates = sum(comb(d, s-1) for d in forward.values())
        chains = 0
        for tag in set(tags):
            ids = [i for i, label in enumerate(tags) if label == tag]
            for t in combinations(ids, s):
                chains += all(all(row[a] < row[b] for a, b in zip(t, t[1:]))
                              or all(row[a] > row[b] for a, b in zip(t, t[1:]))
                              for row in scores)
        check(chains <= candidates <= sum(x**(s-1) for x in count.values()), "tuple bound")
    return m, z


def main():
    rho, e = Q(59,205), Q(1018,205)
    check(4*e-19 == 3*rho, "inverse exponent")
    check(5*Q(43,205)>1 and 2*rho<Q(58,100), "exceptional sets")
    check(8-7*Q(58,100)>3+3*rho, "obstruction")
    energy = Q(19,4)+Q(3,16)
    a = (6-energy)/5
    check((energy,a,1/a,1/(5*a)) == (Q(79,16),Q(17,80),Q(80,17),Q(16,17)), "transfer")
    for l in range(2, 130):
        for d in range(257):
            check(l*d**5 <= max(d**7,l**4*d) and l**2*d**4 <= max(d**7,l**4*d),
                  "mixed moments")
    for name, points in (
        ("cube", [(x+101,y+103) for x,y in map(project,CUBE)]),
        ("parabola", [(i,i*i) for i in range(1,33)]),
    ):
        certify_position(points)
        radii = Counter(radius_table(points).values())
        print(name, "n", len(points), "radii", len(radii),
              "E", sum(m*m for m in radii.values()))
        for l in (2,3,4):
            print("  L", l, "linear and logarithmic (M,Z)",
                  *(population_counts(points,l,log) for log in (False,True)))


if __name__ == "__main__":
    main()
