#!/usr/bin/env python3
"""Referee check of hyperbola.md section 5 (nine labels) by exhaustive search.

Find ALL linear triple systems on 9 labels (each pair in at most one triple) such that every 6-subset
contains at least two triples and which are minimal along the branching (leaves).  Then test the
Sylvester-Gallai property used in the note: every subset of >= 4 labels has a pair lying in no triple
contained in that subset.
"""
from itertools import combinations
import sys
sys.setrecursionlimit(10000)
L = range(9)
triples = list(combinations(L, 3))
pairs = {t: frozenset(combinations(t, 2)) for t in triples}
sixes = list(combinations(L, 6))
inside = {s: [t for t in triples if set(t) <= set(s)] for s in sixes}
sols = set(); seen = set(); nodes = 0


def rec(chosen, usedpairs):
    global nodes
    key = frozenset(chosen)
    if key in seen:
        return
    seen.add(key); nodes += 1
    target = None
    for s in sixes:
        if sum(1 for t in inside[s] if t in key) < 2:
            target = s; break
    if target is None:
        sols.add(key); return
    for t in inside[target]:
        if t in key or (pairs[t] & usedpairs):
            continue
        rec(chosen + [t], usedpairs | pairs[t])


rec([], frozenset())
print("search nodes:", nodes, " linear systems covering every 6-set twice (leaves):", len(sols))
print("sizes of the solutions:", sorted({len(s) for s in sols}))


def sg_ok(sys_):
    for size in range(4, 10):
        for U in combinations(L, size):
            Us = set(U)
            tin = [t for t in sys_ if set(t) <= Us]
            covered = set().union(*[pairs[t] for t in tin]) if tin else set()
            if all(p in covered for p in combinations(U, 2)):
                return False
    return True


good = sum(1 for s in sols if sg_ok(s))
print("solutions that also have an ordinary pair in every subset of >= 4 labels:", good)
print("solutions with fewer than 12 triples:", sum(1 for s in sols if len(s) < 12))
