#!/usr/bin/env python3
"""Referee spot-checks for nine.md.

(a) Maximum number of six-sets (of nine labels) containing >= 2 triples of ONE linear class, by class size:
    full enumeration of all labelled linear triple systems on 9 labels (no isomorphism reduction).
    nine.md table: sizes 2..11 -> 4,12,24,31,43,56,67,81,83,82.
(b) The realisation of nine equal radii (nine.md section 5): exact rational re-check of the Newton data and
    an explicit interval-certified configuration at t=1/10 with direct general-position test.
"""
import sys
from fractions import Fraction as F
from itertools import combinations
import runpy

L = range(9)
triples = list(combinations(L, 3))
pairmask = []
pid = {p: i for i, p in enumerate(combinations(L, 2))}
for t in triples:
    m = 0
    for p in combinations(t, 2):
        m |= 1 << pid[p]
    pairmask.append(m)
# six-set = complement of an omitted triple d; it contains t iff t and d are disjoint
inside = []
for t in triples:
    m = 0
    for i, d in enumerate(triples):
        if not (set(t) & set(d)):
            m |= 1 << i
    inside.append(m)

best = [0] * 13
count = [0] * 13
sys.setrecursionlimit(10000)


def rec(start, size, used, once, twice):
    count[size] += 1
    c = twice.bit_count()
    if c > best[size]:
        best[size] = c
    for i in range(start, 84):
        if pairmask[i] & used:
            continue
        ins = inside[i]
        rec(i + 1, size + 1, used | pairmask[i], once | ins, twice | (once & ins))


rec(0, 0, 0, 0, 0)
print("(a) labelled linear systems on 9 labels by size:", count[1:])
print("    max number of six-sets covered twice, sizes 2..12:", best[2:])
assert best[2:12] == [4, 12, 24, 31, 43, 56, 67, 81, 83, 82], best
assert best[12] == 84 and count[12] == 840

# (b)
MD = sys.argv[1]
ns = runpy.run_path("explicit_union.py", run_name="not_main", init_globals=None) if False else None
import importlib.util, types
sys.argv = [sys.argv[0], sys.argv[2]]          # explicit_union parses hyperbola.md
spec = importlib.util.spec_from_file_location("eu", "explicit_union.py")
eu = importlib.util.module_from_spec(spec); spec.loader.exec_module(eu)
import re, sympy as sp
text = open(MD, encoding="utf-8").read()
m = re.search(r"```text\n\s*(-838848363253.*?)```", text, re.S)
c = [F(int(v), 10**12) for v in m.group(1).split()]
assert len(c) == 9
row = [tuple(int(ch) for ch in w) for w in "026 035 047 124 136 157 238 458 678".split()]
assert "026,035,047,124,136,157,238,458,678" in text
Q = lambda z, T: sum((z[i] + z[j]) ** 2 for i, j in combinations(T, 2)) / 2
G = [Q(c, T) - 1 for T in row]
J = sp.Matrix([[sp.Rational((c[i] + sum(c[j] for j in T)).numerator, (c[i] + sum(c[j] for j in T)).denominator) if i in T else 0
                for i in range(9)] for T in row])
Ji = J.inv()
normA = max(sum(abs(Ji[i, j]) for j in range(9)) for i in range(9))
err = max(abs(g) for g in G)
from itertools import combinations_with_replacement as cwr
gap = min(min(abs(a - b) for a, b in combinations(c, 2)), min(abs(sum(q)) for q in cwr(c, 4)))
rho = F(1, 10**10)
Lc = 12 * F(int(normA.p), int(normA.q)) * rho
print(f"(b) |A|={float(normA):.6f} (<14: {normA < 14})  |G(c)|={float(err):.3e} (<2e-12: {err < F(2,10**12)})  "
      f"gap={float(gap):.6f} (>3e-3: {gap > F(3,1000)})  contraction: {F(int(normA.p), int(normA.q))*err + Lc*rho < rho and Lc < 1}")
assert normA < 14 and err < F(2, 10**12) and gap > F(3, 1000) and F(int(normA.p), int(normA.q)) * err + Lc * rho < rho and Lc < 1
# linear class? (each pair at most once)
prs = [p for T in row for p in combinations(T, 2)]
assert len(prs) == len(set(prs)), "class not linear"
# explicit certified configuration
t = F(1, 10)
eqs = [([(1, T)], 1 / (t * t) + 1) for T in row]
Z = eu.solve(9, c, list(range(9)), eqs, t)
# positive branch only: direct general position
from flint import arb
pts = []
for i in range(9):
    e = eu.A(t) * Z[i]
    pts.append((e.exp(), (-e).exp()))
for i, j, k in combinations(range(9), 3):
    dd = (pts[j][0] - pts[i][0]) * (pts[k][1] - pts[i][1]) - (pts[j][1] - pts[i][1]) * (pts[k][0] - pts[i][0])
    assert not dd.contains(0)
for i, j, k, l in combinations(range(9), 4):
    a_, b_ = pts[j][0] - pts[i][0], pts[j][1] - pts[i][1]
    c_, d_ = pts[k][0] - pts[i][0], pts[k][1] - pts[i][1]
    g_, h_ = pts[l][0] - pts[i][0], pts[l][1] - pts[i][1]
    f1, f2, f3 = a_*a_ + b_*b_, c_*c_ + d_*d_, g_*g_ + h_*h_
    det = g_ * (b_*f2 - d_*f1) - h_ * (a_*f2 - c_*f1) + f3 * (a_*d_ - b_*c_)
    assert not det.contains(0)
target = 2 * (1 + eu.A(t) * eu.A(t))
same = 0; others_overlap = 0
for tri in combinations(range(9), 3):
    v = eu.R2(pts, tri)
    if tri in row:
        assert v.overlaps(target); same += 1
    elif v.overlaps(target):
        others_overlap += 1
print(f"    explicit configuration at t=1/10 certified (Krawczyk); 9 positive-branch points in general position; "
      f"{same} prescribed triangles have R^2=2(1+t^2); other triangles possibly with that radius: {others_overlap}")
