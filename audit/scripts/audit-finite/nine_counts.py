#!/usr/bin/env python3
"""Histogram of labelled linear systems on nine labels by (size, number of six-sets covered twice)."""
from itertools import combinations
from collections import Counter
import sys
sys.setrecursionlimit(10000)
L = range(9)
triples = list(combinations(L, 3))
pid = {p: i for i, p in enumerate(combinations(L, 2))}
pairmask = [sum(1 << pid[p] for p in combinations(t, 2)) for t in triples]
inside = []
for t in triples:
    m = 0
    for i, d in enumerate(triples):
        if not (set(t) & set(d)):
            m |= 1 << i
    inside.append(m)
hist = [Counter() for _ in range(13)]


def rec(start, size, used, once, twice):
    hist[size][twice.bit_count()] += 1
    for i in range(start, 84):
        if pairmask[i] & used:
            continue
        ins = inside[i]
        rec(i + 1, size + 1, used | pairmask[i], once | ins, twice | (once & ins))


rec(0, 0, 0, 0, 0)
thr = {2: 0, 3: 3, 4: 17, 5: 28, 6: 41, 7: 53, 8: 60, 9: 72, 10: 80, 11: 80}
for b in range(2, 13):
    tot = sum(hist[b].values())
    top = sorted(hist[b].items(), reverse=True)[:8]
    ge = sum(v for c, v in hist[b].items() if c >= thr.get(b, 0))
    print(f"size {b:2d}: total {tot:8d}; with coverage >= {thr.get(b,0):2d}: {ge:8d}; top coverages {top}")
