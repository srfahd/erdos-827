#!/usr/bin/env python3
"""Sanity check of the Sidon definition against OEIS A309370 for d<=5 by plain DFS (no symmetry, no slices),
and of the slice principle f(d) = max |S0|+|S1| over Sidon S0,S1 in Q_{d-1} with disjoint difference sets (d<=5)."""
from itertools import combinations
import sys
sys.setrecursionlimit(10000)


def f_direct(d):
    n = 1 << d
    T = [sum(((x >> i) & 1) * 3**i for i in range(d)) for x in range(n)]
    best = [0, None]

    def rec(start, chosen, sums):
        if len(chosen) > best[0]:
            best[0] = len(chosen); best[1] = list(chosen)
        for x in range(start, n):
            if len(chosen) + (n - x) <= best[0]:
                break
            new = {T[x] + T[c] for c in chosen} | {2 * T[x]}
            if len(new) == len(chosen) + 1 and not (new & sums):
                chosen.append(x)
                rec(x + 1, chosen, sums | new)
                chosen.pop()
    rec(1, [0], {0})          # translation symmetry: 0 in S
    return best


def all_sidon(d):
    n = 1 << d
    T = [sum(((x >> i) & 1) * 3**i for i in range(d)) for x in range(n)]
    out = []

    def rec(start, chosen, sums):
        out.append(tuple(chosen))
        for x in range(start, n):
            new = {T[x] + T[c] for c in chosen} | {2 * T[x]}
            if len(new) == len(chosen) + 1 and not (new & sums):
                chosen.append(x)
                rec(x + 1, chosen, sums | new)
                chosen.pop()
    rec(0, [], set())
    return out, T


for d in range(1, 6):
    b = f_direct(d)
    print(f"f({d}) = {b[0]}   witness {b[1]}")

for d in range(2, 6):
    sets, T = all_sidon(d - 1)
    difs = []
    for s in sets:
        m = 0
        for a in s:
            for b in s:
                if a != b:
                    m |= 1 << (T[a] - T[b] + 3**(d - 1))
        difs.append(m)
    best = 0
    order = sorted(range(len(sets)), key=lambda i: -len(sets[i]))
    for ii, i in enumerate(order):
        if 2 * len(sets[i]) <= best:
            break
        for j in order[ii:]:
            if len(sets[i]) + len(sets[j]) <= best:
                break
            if not (difs[i] & difs[j]):
                best = len(sets[i]) + len(sets[j])
    print(f"slice principle in Q_{d-1}: max |S0|+|S1| with disjoint differences = {best}  ({len(sets)} Sidon subsets of Q_{d-1})")
