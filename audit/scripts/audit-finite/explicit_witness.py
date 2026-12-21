#!/usr/bin/env python3
"""Referee's explicit, interval-certified witnesses on xy=1 for the rows of hyperbola.md section 2.

For a concrete parameter t>0 we
  1. solve C_T(t,Z)=C_{T0}(t,Z) for the free coordinates numerically (mpmath Newton from the printed centre),
  2. prove with ball arithmetic (python-flint/arb, Krawczyk operator) that an exact solution lies in a
     box of radius 1e-40 around the numerical solution,
  3. on that whole box verify with ball arithmetic: distinct points, all orientation determinants nonzero,
     all in-circle determinants nonzero (general position checked DIRECTLY from coordinates, not via the
     four-sum lemma), and additionally the four-sum condition,
  4. enumerate every k-subset of the 2m points and check that it contains two different triangles whose
     circumradii are exactly equal for a reason that is rigorous at the true solution:
        (a) same multiset of labels (the R^2 formula depends on squared abscissae only), or
        (b) both label sets are listed triples (equal by the certified solution of the system).
     As a cross-check the squared radii are also computed directly from the coordinates (balls) and the
     balls of triangles in one class must overlap, while balls from different classes are compared.
"""
import sys, re
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import comb
import mpmath as mp
from flint import arb, ctx, fmpq

ctx.prec = 600
mp.mp.dps = 80

ALPH = "0123456789abcdefghijklmnopqrstuvwxyz"
def word(w): return tuple(sorted(ALPH.index(ch) for ch in w))
def orbit(n, patterns, step):
    return [tuple(sorted((i + j) % n for i in word(p))) for p in patterns for j in range(0, n, step)]

MD = sys.argv[1]
text = open(MD, encoding="utf-8").read()
m = re.search(r"~~~\n( 4 .*?)~~~", text, re.S)
centres = {}; cur = None
for line in m.group(1).splitlines():
    if not line.strip(): continue
    toks = line.split()
    if line[:2].strip(): cur = int(toks[0]); centres[cur] = []; toks = toks[1:]
    centres[cur] += [int(v) for v in toks]
rows = {
    4: (6, [word(w) for w in "024 035 125 134".split()], [3, 4, 5]),
    5: (8, [word(w) for w in "012 034 056 135 147 237 246".split()], [0, 1]),
    6: (10, [word(w) for w in "047 058 069 129 136 178 238 257 349 456".split()], [0]),
    7: (12, orbit(12, ["012", "035"], 2), [8]),
    8: (13, orbit(13, ["013"], 1), [9]),
    9: (15, orbit(15, ["013"], 1), [13]),
    10: (17, orbit(17, ["013"], 1), [2]),
}

def to_arb(q):          # exact rational -> arb
    return arb(fmpq(q.numerator, q.denominator))

def certify(r, t, full_subsets):
    n, triples, frozen = rows[r]
    k = r + 1
    y = [F(v) if r == 4 else F(v, 10**10) for v in centres[r]]
    free = [i for i in range(n) if i not in frozen]
    T0 = triples[0]; others = triples[1:]
    tm = mp.mpf(t.numerator) / t.denominator
    # ---- numerical Newton (mpmath)
    def Cm(Z, T):
        p = mp.mpf(1)
        for i, j in combinations(T, 2): p *= mp.cosh(tm * (Z[i] + Z[j]))
        return p
    def fvec(Zfree):
        Z = [mp.mpf(v.numerator) / v.denominator for v in y]
        for i, v in zip(free, Zfree): Z[i] = v
        return [(Cm(Z, T) - Cm(Z, T0)) / tm**2 for T in others]
    z0 = [mp.mpf(y[i].numerator) / y[i].denominator for i in free]
    sol = mp.findroot(lambda *v: fvec(v), z0, tol=mp.mpf(10)**(-70), maxsteps=100)
    zs = [F(int(mp.nint(v * mp.mpf(10)**60)), 10**60) for v in sol]       # exact rational midpoints
    shift = max(abs(float(a) - float(y[i])) for a, i in zip(zs, free))
    # ---- Krawczyk in ball arithmetic
    delta = F(1, 10**40)
    tA = to_arb(t)
    def C(Z, T):
        p = arb(1)
        for i, j in combinations(T, 2): p *= (tA * (Z[i] + Z[j])).cosh()
        return p
    def dC(Z, T, i):         # d/dZ_i of C_T
        if i not in T: return arb(0)
        tot = arb(0)
        for a_, b_ in combinations(T, 2):
            if i in (a_, b_):
                term = tA * (tA * (Z[a_] + Z[b_])).sinh()
                for c_, d_ in combinations(T, 2):
                    if (c_, d_) != (a_, b_): term *= (tA * (Z[c_] + Z[d_])).cosh()
                tot += term
        return tot
    def full(vals):          # vals: arb list for free coordinates
        Z = [to_arb(v) for v in y]
        for i, v in zip(free, vals): Z[i] = v
        return Z
    Zmid = full([to_arb(v) for v in zs])
    pm = arb(0, fmpq(1, 10**40))            # ball [-1e-40, 1e-40] (outward rounded)
    Zbox = full([to_arb(v) + pm for v in zs])
    for i, v in zip(free, zs):
        assert Zbox[i].contains(to_arb(v + delta)) and Zbox[i].contains(to_arb(v - delta))
    fmid = [(C(Zmid, T) - C(Zmid, T0)) / tA**2 for T in others]
    Jbox = [[(dC(Zbox, T, i) - dC(Zbox, T0, i)) / tA**2 for i in free] for T in others]
    # approximate inverse of the Jacobian at the midpoint (mpmath), then used as an EXACT rational matrix
    Jm = mp.matrix(len(free), len(free))
    for a_, T in enumerate(others):
        for b_, i in enumerate(free):
            Jm[a_, b_] = mp.mpf((dC(Zmid, T, i) - dC(Zmid, T0, i)).mid().str(60, radius=False)) / tm**2
    Ym = Jm**-1
    Y = [[to_arb(F(int(mp.nint(Ym[a_, b_] * mp.mpf(10)**40)), 10**40)) for b_ in range(len(free))] for a_ in range(len(free))]
    d = len(free)
    dA = to_arb(delta)
    worst = arb(0)
    for a_ in range(d):
        yf = sum((Y[a_][b_] * fmid[b_] for b_ in range(d)), arb(0))
        acc = abs(yf)
        for c_ in range(d):
            e = (arb(1) if a_ == c_ else arb(0)) - sum((Y[a_][b_] * Jbox[b_][c_] for b_ in range(d)), arb(0))
            acc += abs(e) * dA
        assert bool(acc < dA), "Krawczyk test failed"
    # => unique exact solution Z in the box; from now on everything is evaluated on the WHOLE box
    Z = Zbox
    e = [tA * Z[i] for i in range(n)]
    # four-sum condition (each label at most twice)
    for ms in combinations_with_replacement(range(n), 4):
        if max(ms.count(i) for i in ms) <= 2:
            s = sum((e[i] for i in ms), arb(0))
            assert not s.contains(0), ("four-sum may vanish", ms)
    # the 2n points
    pts = []; lab = []
    for i in range(n):
        ex = e[i].exp(); em = (-e[i]).exp()
        pts.append((ex, em)); lab.append(i)
        pts.append((-ex, -em)); lab.append(i)
    N = 2 * n
    for i, j in combinations(range(N), 2):
        assert not (pts[i][0] - pts[j][0]).contains(0), "points may coincide"
    def det3(p, q, s):
        return (q[0] - p[0]) * (s[1] - p[1]) - (q[1] - p[1]) * (s[0] - p[0])
    R2 = {}
    for tri in combinations(range(N), 3):
        p, q, s = (pts[i] for i in tri)
        dd = det3(p, q, s)
        assert not dd.contains(0), ("possibly collinear", tri)
        n2 = lambda u, v: (u[0] - v[0])**2 + (u[1] - v[1])**2
        R2[tri] = n2(p, q) * n2(p, s) * n2(q, s) / (4 * dd * dd)
    nq = 0
    for i, j, k_, l in combinations(range(N), 4):
        a_, b_ = pts[j][0] - pts[i][0], pts[j][1] - pts[i][1]
        c_, d_ = pts[k_][0] - pts[i][0], pts[k_][1] - pts[i][1]
        g_, h_ = pts[l][0] - pts[i][0], pts[l][1] - pts[i][1]
        f1, f2, f3 = a_*a_ + b_*b_, c_*c_ + d_*d_, g_*g_ + h_*h_
        det = g_ * (b_*f2 - d_*f1) - h_ * (a_*f2 - c_*f1) + f3 * (a_*d_ - b_*c_)
        assert not det.contains(0), ("possibly concyclic", (i, j, k_, l))
        nq += 1
    # certified equality classes
    listed = set(triples)
    def key(tri):
        L = tuple(sorted(lab[i] for i in tri))
        if len(set(L)) == 3 and L in listed: return "CLASS"
        return L
    keys = {tri: key(tri) for tri in R2}
    # cross-check with the coordinates: same key => balls overlap ; different key => report closest
    bykey = {}
    for tri, kk in keys.items(): bykey.setdefault(kk, []).append(tri)
    for kk, ts in bykey.items():
        for u, v in combinations(ts, 2):
            assert R2[u].overlaps(R2[v]), ("certified-equal radii do not overlap numerically", u, v)
    reps = [(kk, R2[ts[0]]) for kk, ts in bykey.items()]
    other_coinc = sum(1 for (k1, r1), (k2, r2) in combinations(reps, 2) if r1.overlaps(r2))
    # the common radius of the class vs the formula 2*prod cosh
    cls = R2[bykey["CLASS"][0]]
    assert cls.overlaps(2 * C(Z, T0))
    # exhaustive subset check
    nsub = bad = distinct_label_subsets = 0
    if full_subsets:
        for S in combinations(range(N), k):
            nsub += 1
            ks = [keys[tri] for tri in combinations(S, 3)]
            if len(set(ks)) == len(ks): bad += 1
            if len({lab[i] for i in S}) == k: distinct_label_subsets += 1
        assert nsub == comb(N, k)
    else:
        for S in combinations(range(n), k):
            nsub += 1
            if sum(1 for T in triples if set(T) <= set(S)) < 2: bad += 1
    print(f"r={r} k={k} t={t}: Newton moved the centre by {shift:.2e}; Krawczyk box radius 1e-40 certified; "
          f"{N} points, {len(R2)} triangles non-degenerate, {nq} quadruples non-concyclic (ball arithmetic); "
          f"radius classes with other accidental overlaps: {other_coinc}; "
          f"{'point' if full_subsets else 'label'} {k}-subsets checked: {nsub}"
          + (f" (of which {distinct_label_subsets} have distinct labels)" if full_subsets else "")
          + f", rainbow candidates: {bad}")
    assert bad == 0
    return Z

if __name__ == "__main__":
    certify(4, F(1, 1000), True)
    certify(4, F(1, 200), True)
    certify(5, F(1, 10), True)
    certify(6, F(1, 10), True)
    for r in (7, 8, 9, 10):
        certify(r, F(1, 10), False)
