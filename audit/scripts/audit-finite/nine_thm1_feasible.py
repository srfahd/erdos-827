#!/usr/bin/env python3
"""Referee: enumerate all labelled linear classes on ordered labels 0<...<8 that pass the single-class
first sign test (2-SAT), using that the test is monotone under taking sub-classes (DFS pruning).
Writes the feasible classes (size >= 2) to feasible9.txt as lines 'size coverage triple-indices'."""
from itertools import combinations
from collections import Counter
import sys, time
sys.setrecursionlimit(100000)

L = range(9)
triples = list(combinations(L, 3))
pid = {p: i for i, p in enumerate(combinations(L, 2))}
pairmask = [sum(1 << pid[p] for p in combinations(t, 2)) for t in triples]
fours = list(combinations(L, 4))
fid = {D: i for i, D in enumerate(fours)}
NV = len(fours)
inside = []
for t in triples:
    m = 0
    for i, d in enumerate(triples):
        if not (set(t) & set(d)):
            m |= 1 << i
    inside.append(m)

MONO_ADJ = [[] for _ in range(2 * NV)]
for D in fours:
    for k, x in enumerate(D):
        if x < 8 and (x + 1) not in D:
            D2 = tuple(sorted(D[:k] + (x + 1,) + D[k + 1:]))
            a, b = 2 * fid[D], 2 * fid[D2]
            MONO_ADJ[a].append(b); MONO_ADJ[b ^ 1].append(a ^ 1)

# exchanges of each triple: list of (u, literal)
EXCH = []
for t in triples:
    ts = set(t); lst = []
    for i in t:
        for j in L:
            if j in ts: continue
            u = tuple(sorted((ts - {i}) | {j}))
            D = tuple(sorted(ts | {j}))
            lst.append((u, 2 * fid[D] + (0 if i < j else 1)))
    EXCH.append(lst)


def sat(extra_edges):
    n = 2 * NV
    adj = [list(a) for a in MONO_ADJ]
    for a, b in extra_edges:
        adj[a].append(b); adj[b ^ 1].append(a ^ 1)
    index = [-1] * n; low = [0] * n; comp = [-1] * n; onst = [False] * n
    st = []; idx = 0; nc = 0
    for s in range(n):
        if index[s] != -1: continue
        work = [(s, 0)]
        while work:
            v, pi = work[-1]
            if pi == 0:
                index[v] = low[v] = idx; idx += 1; st.append(v); onst[v] = True
            nb = adj[v]
            if pi < len(nb):
                work[-1] = (v, pi + 1)
                w = nb[pi]
                if index[w] == -1:
                    work.append((w, 0))
                elif onst[w]:
                    if index[w] < low[v]: low[v] = index[w]
            else:
                if low[v] == index[v]:
                    while True:
                        w = st.pop(); onst[w] = False; comp[w] = nc
                        if w == v: break
                    nc += 1
                work.pop()
                if work:
                    p = work[-1][0]
                    if low[v] < low[p]: low[p] = low[v]
    for v in range(NV):
        if comp[2 * v] == comp[2 * v + 1]:
            return False
    return True


out = open("feasible9.txt", "w")
cnt = Counter(); tested = [0]; t0 = time.time()


def rec(start, chosen, used, first, edges, once, twice):
    for i in range(start, 84):
        if pairmask[i] & used: continue
        new_first = None; new_edges = []
        for u, lit in EXCH[i]:
            a = first.get(u)
            if a is None:
                a = (new_first or {}).get(u)
            if a is None:
                if new_first is None: new_first = {}
                new_first[u] = lit
            else:
                new_edges.append((a, lit)); new_edges.append((lit, a))
        e2 = edges + new_edges
        tested[0] += 1
        if new_edges and not sat(e2):
            continue
        f2 = dict(first)
        if new_first: f2.update(new_first)
        ins = inside[i]
        o2, t2 = once | ins, twice | (once & ins)
        chosen.append(i)
        size = len(chosen)
        cnt[size] += 1
        if size >= 2:
            out.write(f"{size} {t2.bit_count()} {' '.join(map(str, chosen))}\n")
        rec(i + 1, chosen, used | pairmask[i], f2, e2, o2, t2)
        chosen.pop()


rec(0, [], 0, {}, [], 0, 0)
out.close()
print("feasible labelled classes by size:", sorted(cnt.items()), " 2-SAT calls:", tested[0], " time %.0fs" % (time.time() - t0))
