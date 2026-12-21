#!/usr/bin/env python3
"""Referee's independent re-verification of the upper bound in nine.md Theorem 2
('no ten triangles with a common circumradius among nine points of the positive branch').

Independent design (no isomorphism reduction, no parity pre-filter, no code from the repo):
  * enumerate ALL 146,160 labelled linear systems of ten triples on the ORDERED labels 0<...<8;
  * for each, decide the 'first sign test' as a 2-SAT instance (Tarjan SCC):
        variables p_D (D a four-set, true iff a_D := sum of a_i over D is > 0),
        monotonicity  p_D -> p_D'  when D' is obtained from D by raising one index by one,
        for a class A: all ways (t in A, remove i, insert j) of producing the same triple u give the same
        truth value of 'F_u > common score', where that value is p_{t+j} if i<j and not p_{t+j} if i>j;
  * for the survivors compute the forced signs and check the eight positive-combination certificates
    (strings copied from experiments/multiplicity.py; they are DATA and are fully re-checked here).
The two analytic facts used (one-exchange sign rule and B(ij,kl)>0) were verified by hand/sympy separately.
"""
from itertools import combinations, product
from collections import Counter
import sys
sys.setrecursionlimit(100000)

L = range(9)
triples = list(combinations(L, 3))
pid = {p: i for i, p in enumerate(combinations(L, 2))}
pairmask = [sum(1 << pid[p] for p in combinations(t, 2)) for t in triples]
fours = list(combinations(L, 4))
fid = {D: i for i, D in enumerate(fours)}
NV = len(fours)

# literal encoding: variable v true -> node 2v, false -> node 2v+1
def node(v, val): return 2 * v + (0 if val else 1)

MONO = []
for D in fours:
    for k, x in enumerate(D):
        if x < 8 and (x + 1) not in D:
            D2 = tuple(sorted(D[:k] + (x + 1,) + D[k + 1:]))
            MONO.append((fid[D], fid[D2]))          # p_D -> p_D2


def build(system):
    """implication graph adjacency for the first test of one class."""
    adj = [[] for _ in range(2 * NV)]
    def imp(a, b):                 # a -> b  and  not b -> not a
        adj[a].append(b); adj[b ^ 1].append(a ^ 1)
    for u, v in MONO:
        imp(node(u, True), node(v, True))
    first = {}
    for t in system:
        ts = set(t)
        for i in t:
            for j in L:
                if j in ts: continue
                u = tuple(sorted((ts - {i}) | {j}))
                D = tuple(sorted(ts | {j}))
                lit = node(fid[D], i < j)          # literal meaning 'F_u > score'
                if u in first:
                    a = first[u]
                    imp(a, lit); imp(lit, a)       # equivalence
                else:
                    first[u] = lit
    return adj


def scc_sat(adj, assume=()):
    """2-SAT via iterative Tarjan; assume = list of literal nodes forced true."""
    n = len(adj)
    extra = [[] for _ in range(n)]
    for a in assume:
        extra[a ^ 1].append(a)        # (not a) -> a
    index = [-1] * n; low = [0] * n; comp = [-1] * n; onst = [False] * n
    st = []; idx = 0; nc = 0
    for s in range(n):
        if index[s] != -1: continue
        work = [(s, 0)]
        while work:
            v, pi = work[-1]
            if pi == 0:
                index[v] = low[v] = idx; idx += 1; st.append(v); onst[v] = True
            nb = adj[v] + extra[v] if extra[v] else adj[v]
            if pi < len(nb):
                work[-1] = (v, pi + 1)
                w = nb[pi]
                if index[w] == -1:
                    work.append((w, 0))
                elif onst[w]:
                    low[v] = min(low[v], index[w])
            else:
                if low[v] == index[v]:
                    while True:
                        w = st.pop(); onst[w] = False; comp[w] = nc
                        if w == v: break
                    nc += 1
                work.pop()
                if work:
                    p = work[-1][0]
                    low[p] = min(low[p], low[v])
    return all(comp[2 * v] != comp[2 * v + 1] for v in range(NV))


# enumerate labelled linear systems of size ten
systems = []
def rec(start, chosen, used):
    if len(chosen) == 10:
        systems.append(tuple(chosen)); return
    # at most 12 triples in total; prune when not enough room
    for i in range(start, 84):
        if pairmask[i] & used: continue
        chosen.append(triples[i]); rec(i + 1, chosen, used | pairmask[i]); chosen.pop()
rec(0, [], 0)
print("labelled linear systems of ten triples on nine ordered labels:", len(systems))
assert len(systems) == 146160

survivors = []
for sidx, sysm in enumerate(systems):
    if scc_sat(build(sysm)):
        survivors.append(sysm)
print("systems passing the first sign test:", len(survivors))
for s in survivors:
    print("  ", " ".join("".join(map(str, t)) for t in s))

word = lambda w: tuple(int(ch) for ch in w)
ten = tuple(sorted(word(w) for w in "015 024 078 123 168 258 267 348 357 456".split()))
rev = tuple(sorted(tuple(sorted(8 - i for i in t)) for t in ten))
assert sorted(survivors) == sorted({ten, rev}), "unexpected survivors"
print("survivors are exactly the displayed order and its reversal")

adj = build(ten)
forced_pos = [D for D in fours if not scc_sat(adj, [node(fid[D], False)])]
forced_neg = [D for D in fours if not scc_sat(adj, [node(fid[D], True)])]
show = lambda Ds: " ".join("".join(map(str, D)) for D in Ds)
claimed_pos = [word(w) for w in "0168 0258 0267 0348 0357 0456".split()]
claimed_neg = [word(w) for w in "0158 0248 1238".split()]
assert all(D in forced_pos for D in claimed_pos) and all(D in forced_neg for D in claimed_neg)
print("claimed forced signs confirmed: positive", show(claimed_pos), "| negative", show(claimed_neg))
print("  (all forced positive four-sets: %d, all forced negative: %d)" % (len(forced_pos), len(forced_neg)))
branches = [word(w) for w in "0347 1256 2345".split()]
for D in branches:
    assert D not in forced_pos and D not in forced_neg

proofs = """
M0134 M0145 2M4567 M4578 M4756 M5678 M5867 E123456 E348078 F058158 F047037 F037034 F138238 F128138 F256156 2F156126 F126125
M0134 M0145 M4567 M4756 M5678 M5867 E258078 F058158 F047037 F037034 F138238 F235245 F234235
M0312 M2367 M3467 M4567 M5678 M5867 E024078 E258015 E267357 F058158 F037034 F138238 F156256 F125126 F345245
M0134 M0145 M4567 M4756 M5678 M5867 E258078 F058158 F047037 F037034 F138238 F235245 F234235
M2367 M3467 2M4567 3M4578 M5678 M5867 E123015 E267078 E348258 E348456 F058158 F018058 F047347 2F037047 F048038 F057037 F128138 2F156126 F245235 F235234
M4567 M4578 M4756 M5678 E348168 F138238 F128138 F156126 F126125 F245345 F235245
M2367 M3467 M4567 2M4578 M5678 M5867 E267015 E348078 F058158 F018058 F047347 2F037047 F048038 F057037 F156256 F125126
M2367 M3467 M4567 2M4578 M5678 M5867 E267078 E348015 F058158 F018058 F047347 2F037047 F048038 F057037 F156256 F125126
""".strip().splitlines()
assert len(proofs) == 8
tenset = set(ten)
for row, choice in zip(proofs, product([1, -1], repeat=3)):
    known = {D: 1 for D in claimed_pos}
    known.update({D: -1 for D in claimed_neg})
    known.update(dict(zip(branches, choice)))
    def is_pos(W):      # sum over W provably > 0 : W dominates a known positive four-set
        return any(s == 1 and all(x >= y for x, y in zip(W, D)) for D, s in known.items())
    def is_neg(W):
        return any(s == -1 and all(x <= y for x, y in zip(W, D)) for D, s in known.items())
    tot = Counter(); strict = False
    for tok in row.split():
        mult = 1
        if tok[0].isdigit(): mult = int(tok[0]); tok = tok[1:]
        assert mult > 0
        kind, args = tok[0], tuple(int(ch) for ch in tok[1:])
        if kind == "M":
            i, j, k, l = args
            assert i < j and k < l and len({i, j, k, l}) == 4
            for (a, b, sg) in ((i, k, 1), (j, l, 1), (i, l, -1), (j, k, -1)):
                tot[tuple(sorted((a, b)))] += sg * mult
            strict = True
        else:
            u, v = tuple(sorted(args[:3])), tuple(sorted(args[3:]))
            assert len(set(u)) == 3 and len(set(v)) == 3
            if kind == "E":
                assert u in tenset and v in tenset
            else:
                assert kind == "F" and len(set(u) & set(v)) == 2
                W = tuple(sorted(set(u) | set(v)))
                (a,) = set(u) - set(v)      # index present in u only
                (b,) = set(v) - set(u)      # index present in v only;  u = W\{b}, v = W\{a}
                # F_{W\{b}} - F_{W\{a}} has the sign of sum_W if b<a, and the opposite sign if b>a
                assert (is_pos(W) if b < a else is_neg(W)), ("unjustified strict term", tok, choice)
                strict = True
            for p in combinations(u, 2): tot[p] += mult
            for p in combinations(v, 2): tot[p] -= mult
    assert strict and not any(tot.values()), ("certificate does not cancel", choice)
print("all eight sign branches (0347,1256,2345) are refuted by the positive-combination certificates")
print("=> no ordering of nine positive-branch points admits ten triangles of one radius (given the two sign rules)")
