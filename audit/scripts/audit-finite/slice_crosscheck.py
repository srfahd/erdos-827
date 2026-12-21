#!/usr/bin/env python3
"""Cross-check (pure Python, vector arithmetic on tuples, no bit tricks) of the second-slice decision on real
instances: for a first slice S in Q6 compute the MAXIMUM size of a Sidon set S' in Q6 whose nonzero ordered
differences avoid those of S.  Instances: the two slices of the note's 24-set of Q7 and the note's 15-set of Q6.
Also verify directly that S x {0} u S' x {1} is Sidon in Z^7 for the maximiser."""
from itertools import combinations
import sys
sys.setrecursionlimit(10000)

V = [tuple((x >> i) & 1 for i in range(6)) for x in range(64)]
add = lambda a, b: tuple(p + q for p, q in zip(a, b))
sub = lambda a, b: tuple(p - q for p, q in zip(a, b))


def max_second(S):
    D = {sub(V[a], V[b]) for a in S for b in S if a != b}
    assert len(D) == len(S) * (len(S) - 1), "first slice not Sidon"
    best = [0, []]

    def rec(start, chosen, sums, cand):
        if len(chosen) > best[0]:
            best[0] = len(chosen); best[1] = list(chosen)
        for idx, x in enumerate(cand):
            if len(chosen) + len(cand) - idx <= best[0]:
                return
            new = {add(V[x], V[c]) for c in chosen} | {add(V[x], V[x])}
            if len(new) != len(chosen) + 1 or (new & sums):
                continue
            nc = [y for y in cand[idx + 1:] if sub(V[x], V[y]) not in D]
            chosen.append(x)
            rec(x + 1, chosen, sums | new, nc)
            chosen.pop()
    rec(0, [], set(), list(range(64)))
    return best


def sidon7(S0, S1):
    pts = [V[a] + (0,) for a in S0] + [V[b] + (1,) for b in S1]
    sums = set()
    for i in range(len(pts)):
        for j in range(i, len(pts)):
            s = add(pts[i], pts[j])
            if s in sums:
                return False
            sums.add(s)
    return True


W7 = [0, 1, 6, 10, 21, 23, 24, 36, 43, 45, 51, 58, 61, 62, 71, 79, 80, 91, 92, 102, 105, 108, 112, 115]
W6 = [54, 10, 44, 26, 63, 22, 36, 29, 25, 7, 48, 5, 41, 35, 49]
A = [x for x in W7 if x < 64]; B = [x - 64 for x in W7 if x >= 64]
for name, S in [("14-slice of the 24-set", A), ("10-slice of the 24-set", B), ("the 15-set of Q6", W6)]:
    b = max_second(S)
    print(f"{name}: |S|={len(S)}, maximum compatible Sidon second slice = {b[0]}, total {len(S)+b[0]}, "
          f"union Sidon in Z^7: {sidon7(S, b[1])}")
