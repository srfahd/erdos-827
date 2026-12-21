#!/usr/bin/env python3
"""Referee's from-scratch re-verification of the certificates in hyperbola.md (sections 1-4).

Data are parsed from the MARKDOWN text of hyperbola.md (not from the repo scripts), so that
the published tables themselves are what is being checked.  Exact rational arithmetic only
(fractions + sympy Rational matrices for an independent inverse).
"""
import re, sys
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import comb
import sympy as sp

MD = sys.argv[1]
text = open(MD, encoding="utf-8").read()

# ---------------------------------------------------------------- symbolic identities (H1)
a, b, c, t = sp.symbols("a b c t", positive=True)
P = lambda u: sp.Matrix([u, 1 / u])
area2 = sp.Matrix([[a, 1 / a, 1], [b, 1 / b, 1], [c, 1 / c, 1]]).det()
assert sp.simplify(area2 ** 2 - ((a - b) * (b - c) * (c - a) / (a * b * c)) ** 2) == 0
d2 = lambda u, v: (u - v) ** 2 + (1 / u - 1 / v) ** 2
assert sp.simplify(d2(a, b) - (a - b) ** 2 * (1 + 1 / (a * b) ** 2)) == 0
R2 = d2(a, b) * d2(a, c) * d2(b, c) / (4 * area2 ** 2)
claim = (1 + a**2 * b**2) * (1 + a**2 * c**2) * (1 + b**2 * c**2) / (4 * a**2 * b**2 * c**2)
assert sp.simplify(R2 - claim) == 0
# sign independence: formula only involves squares; check with a -> -a explicitly on the raw definition
am = -a
R2m = (d2(am, b) * d2(am, c) * d2(b, c)) / (4 * sp.Matrix([[am, 1 / am, 1], [b, 1 / b, 1], [c, 1 / c, 1]]).det() ** 2)
assert sp.simplify(R2m - claim) == 0
# cosh form
Z1, Z2, Z3 = sp.symbols("Z1 Z2 Z3", real=True)
sub = {a: sp.exp(t * Z1), b: sp.exp(t * Z2), c: sp.exp(t * Z3)}
cosh_form = 2 * sp.cosh(t * (Z1 + Z2)) * sp.cosh(t * (Z1 + Z3)) * sp.cosh(t * (Z2 + Z3))
assert sp.simplify((claim.subs(sub) - cosh_form).rewrite(sp.exp)) == 0
# second-order coefficient of the product of cosh's
ser = sp.series(sp.cosh(t * (Z1 + Z2)) * sp.cosh(t * (Z1 + Z3)) * sp.cosh(t * (Z2 + Z3)), t, 0, 4).removeO()
Q = sp.Rational(1, 2) * ((Z1 + Z2) ** 2 + (Z1 + Z3) ** 2 + (Z2 + Z3) ** 2)
assert sp.expand(ser - 1 - t**2 * Q) == 0
assert sp.expand(Q - sp.Rational(1, 2) * (Z1**2 + Z2**2 + Z3**2 + (Z1 + Z2 + Z3) ** 2)) == 0
# circle quartic: x^2*(x^2+1/x^2+D x+E/x+Fc) is monic with constant term one
x, D, E, Fc = sp.symbols("x D E Fc")
quart = sp.expand(x**2 * (x**2 + 1 / x**2 + D * x + E / x + Fc))
assert sp.Poly(quart, x).all_coeffs()[0] == 1 and sp.Poly(quart, x).all_coeffs()[-1] == 1
print("H1 symbolic identities: area, chord, R^2 formula, sign independence, cosh form, limit Q_T, circle quartic  OK")

# ---------------------------------------------------------------- parse section 2/3 tables
ALPH = "0123456789abcdefghijklmnopqrstuvwxyz"
def word(w):
    return tuple(sorted(ALPH.index(ch) for ch in w))

def orbit(n, patterns, step):
    out = []
    for p in patterns:
        for j in range(0, n, step):
            out.append(tuple(sorted((i + j) % n for i in word(p))))
    return out

# table of section 2 as printed:  r | m | triples | frozen
rows = {
    4: (6, [word(w) for w in "024 035 125 134".split()], [3, 4, 5]),
    5: (8, [word(w) for w in "012 034 056 135 147 237 246".split()], [0, 1]),
    6: (10, [word(w) for w in "047 058 069 129 136 178 238 257 349 456".split()], [0]),
    7: (12, orbit(12, ["012", "035"], 2), [8]),
    8: (13, orbit(13, ["013"], 1), [9]),
    9: (15, orbit(15, ["013"], 1), [13]),
    10: (17, orbit(17, ["013"], 1), [2]),
}
# cross-check the literal table text of the markdown
for needle in ["| 4 | 6 | $024,035,125,134$ | $3,4,5$ |", "| 5 | 8 | $012,034,056,135,147,237,246$ | $0,1$ |",
               "| 6 | 10 | $047,058,069,129,136,178,238,257,349,456$ | $0$ |",
               "| 7 | 12 | $012,035$ with all even shifts | $8$ |", "| 8 | 13 | $013$ with all shifts | $9$ |",
               "| 9 | 15 | $013$ with all shifts | $13$ |", "| 10 | 17 | $013$ with all shifts | $2$ |"]:
    assert needle in text, needle

# centres block of section 3
m = re.search(r"~~~\n( 4 .*?)~~~", text, re.S)
block = m.group(1)
centres = {}
cur = None
for line in block.splitlines():
    if not line.strip():
        continue
    toks = line.split()
    if line[:2].strip():           # a row label in the first two columns
        cur = int(toks[0]); centres[cur] = []; toks = toks[1:]
    centres[cur] += [int(v) for v in toks]
assert sorted(centres) == [4, 5, 6, 7, 8, 9, 10]

def Qf(z, T):
    return sum((z[i] + z[j]) ** 2 for i, j in combinations(T, 2)) / 2

def grad(z, T, n):
    s = sum(z[j] for j in T)
    return [z[i] + s if i in T else F(0) for i in range(n)]

def inv_exact(Mrows):
    M = sp.Matrix([[sp.Rational(v.numerator, v.denominator) for v in row] for row in Mrows])
    assert M.det() != 0
    Mi = M.inv()
    assert M * Mi == sp.eye(M.rows)
    return [[F(int(Mi[i, j].p), int(Mi[i, j].q)) for j in range(M.cols)] for i in range(M.rows)]

total_tests = 0
print("H2 certificates of section 3 (data parsed from hyperbola.md):")
for r in sorted(rows):
    n, triples, frozen = rows[r]
    z = [F(v) if r == 4 else F(v, 10**10) for v in centres[r]]
    assert len(z) == n == (12 * r) // 7, (r, len(z))
    assert len(set(triples)) == len(triples) and all(len(set(T)) == 3 for T in triples)
    free = [i for i in range(n) if i not in frozen]
    T0 = triples[0]
    assert len(triples) - 1 == len(free), "system not square"
    Fy = [Qf(z, T) - Qf(z, T0) for T in triples[1:]]
    J = [[g1 - g0 for g1, g0 in zip(grad(z, T, n), grad(z, T0, n))] for T in triples[1:]]
    Jfree = [[row[i] for i in free] for row in J]
    A = inv_exact(Jfree)
    normA = max(sum(abs(v) for v in row) for row in A)
    err = max(abs(v) for v in Fy)
    gap_coord = min(abs(v) for v in z)
    gap_sep = min(abs(u - v) for u, v in combinations(z, 2))
    # four-sums with each label used at most twice: multisets of size 4 with multiplicity <= 2
    gap_four = min(abs(sum(z[i] for i in ms)) for ms in combinations_with_replacement(range(n), 4)
                   if max(ms.count(i) for i in ms) <= 2)
    rho = F(1, 10**7)
    L = 24 * rho * normA
    disp = sum(0 for _ in ()) or max(abs(sum(A[i][j] * Fy[j] for j in range(len(Fy)))) for i in range(len(A)))
    ok_paper = err < F(5, 10**10) and normA < 80 and min(gap_coord, gap_sep, gap_four) > F(1, 10**4)
    ok_contr = L < 1 and normA * err + L * rho < rho and disp + L * rho < rho
    ok_persist = min(gap_coord, gap_sep) > 2 * rho and gap_four > 4 * rho
    # combinatorial property: every (r+1)-set of labels contains at least two listed triples
    cnt = 0; worst = 10**9
    for S in combinations(range(n), r + 1):
        Sset = set(S)
        k = sum(1 for T in triples if set(T) <= Sset)
        worst = min(worst, k); cnt += 1
    total_tests += cnt
    # maximum size of a label set containing at most one listed triple (true capacity)
    cap = max(len(S) for size in range(n, 0, -1) for S in combinations(range(n), size)
              if sum(1 for T in triples if set(T) <= set(S)) <= 1) if n <= 13 else None
    print(f"  r={r:2d} m={n:2d} eqs={len(free):2d} |F(y)|={float(err):.3e} |A|={float(normA):.6f} "
          f"gaps(coord,sep,4sum)=({float(gap_coord):.3e},{float(gap_sep):.3e},{float(gap_four):.3e}) "
          f"L={float(L):.3e} |A F(y)|={float(disp):.3e}  paper-bounds:{ok_paper} contraction:{ok_contr} "
          f"persistence:{ok_persist} subsets={cnt} min#triples={worst} max-size-with<=1-triple={cap}")
    assert ok_paper and ok_contr and ok_persist and worst >= 2
print(f"  total label selections checked: {total_tests} (paper: 16,743)")
assert total_tests == 16743

# ---------------------------------------------------------------- section 4 certificate
m = re.search(r"denominator \$10\^\{12\}\$\.\n\n~~~\n(.*?)~~~", text, re.S)
y = [F(int(v), 10**12) for v in m.group(1).split()]
assert len(y) == 11
marked = [word(w) for w in "012 034 056 135 246 789 14a 25a 37a 68a".split()]
aux = word("09a")
assert "012,\\ 034,\\ 056,\\ 135,\\ 246,\\ 789,\\ 14a,\\ 25a,\\ 37a,\\ 68a" in text
allT = marked + [aux]
G = [Qf(y, T) - 1 for T in allT]
J = [grad(y, T, 11) for T in allT]
Bm = inv_exact(J)
normB = max(sum(abs(v) for v in row) for row in Bm)
errG = max(abs(v) for v in G)
speed = min(abs(row[10]) for row in Bm)
gap_sep = min(abs(u - v) for u, v in combinations(y, 2))
gap_four = min(abs(sum(q)) for q in combinations_with_replacement(y, 4))
rho = F(1, 10**10)
L = 12 * normB * rho
print("H3 certificate of section 4:")
print(f"  |G(y)|={float(errG):.3e} (<2e-12: {errG < F(2,10**12)})  |B|={float(normB):.6f} (<8: {normB < 8})  "
      f"min|B_i,10|={float(speed):.6f} (>1/50: {speed > F(1,50)})  sep={float(gap_sep):.3e} 4sum(any repetition)={float(gap_four):.3e} "
      f"(>2e-4: {min(gap_sep, gap_four) > F(2,10**4)})")
assert errG < F(2, 10**12) and normB < 8 and speed > F(1, 50) and min(gap_sep, gap_four) > F(2, 10**4)
assert normB * errG + L * rho < rho and L < 1
assert normB * L / (1 - L) < F(1, 10**6) < speed
assert min(abs(v) for v in y) > 4 * rho
print(f"  contraction on radius 1e-10: L={float(L):.3e}, |B||G|={float(normB*errG):.3e}, inverse perturbation bound={float(normB*L/(1-L)):.3e}  OK")
blocks = {1: "0", 2: "012", 4: "0123456", 5: "01234567a", 6: "0123456789a"}
for cap, sym in blocks.items():
    labs = word(sym) if len(sym) > 1 else (0,)
    labs = tuple(sorted(ALPH.index(ch) for ch in sym))
    inside = [T for T in marked if set(T) <= set(labs)]
    # largest subset of labs avoiding all marked triples
    best = max(len(S) for size in range(len(labs), 0, -1) for S in combinations(labs, size)
               if not any(set(T) <= set(S) for T in inside))
    assert best == cap, (sym, best, cap)
    assert len(labs) == 11 * cap // 6
    print(f"  labels {sym:12s}: {len(labs):2d} labels, {len(inside):2d} marked triples inside, largest triple-free subset = {best} (claimed {cap})")

# ---------------------------------------------------------------- arithmetic of the general formulas (H7)
caps1 = {4: 6, 5: 8, 6: 10, 7: 12, 8: 13, 9: 15, 10: 17}
for k in range(5, 20001):
    q, r = divmod(k - 1, 7)
    if r < 4:
        q -= 1; r += 7
    assert q >= 0 and 4 <= r <= 10
    assert 12 * q + caps1[r] == (12 * (k - 1)) // 7
caps2 = {1: 1, 2: 3, 4: 7, 5: 9, 6: 11}
base = {4: (4,), 5: (5,), 6: (6,), 7: (6, 1), 8: (6, 2), 9: (5, 4)}
for d in range(4, 20001):
    e = d; extra = 0
    while e > 9:
        e -= 6; extra += 1
    parts = base[e] + (6,) * extra
    assert sum(parts) == d and sum(caps2[p] for p in parts) == (11 * d) // 6
print("H7 block arithmetic: 12q+floor(12r/7)=floor(12(k-1)/7) for 5<=k<=20000 and block sums = floor(11d/6) for 4<=d<=20000  OK")
tab = [(k, (12 * (k - 1)) // 7, (11 * (k - 2)) // 6 if k >= 6 else None) for k in range(5, 26)]
print("  k : floor(12(k-1)/7), floor(11(k-2)/6), bound 1+2max")
for k, m1, m2 in tab:
    mm = max(m1, m2 or 0)
    print(f"  {k:2d}: {m1:2d} {str(m2):>4s}  n_k >= {2*mm+1}")
