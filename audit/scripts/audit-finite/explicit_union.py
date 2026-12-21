#!/usr/bin/env python3
"""Referee's end-to-end tests of the two 'union of blocks' constructions of hyperbola.md
(section 3 'Combining the rows' and section 4) at concrete parameters, with ball arithmetic.

For each test:
  * every block is solved at its own concrete parameter and the solution is certified by a Krawczyk test;
  * ALL points (both signs of every label of every block) are tested DIRECTLY for general position:
    pairwise distinct, every triple non-collinear, every quadruple non-concyclic (balls exclude zero);
  * the squared radii of the prescribed triangles are computed from coordinates and must overlap inside
    each class (and, for section 4, overlap the predicted value 2(1+t^2));
  * the combinatorial statement 'every k labels contain two prescribed triangles of one class' is checked
    exhaustively over all k-subsets of labels.
"""
import sys, re
from fractions import Fraction as F
from itertools import combinations
from math import comb
import mpmath as mp
from flint import arb, ctx, fmpq

ctx.prec = 1200
mp.mp.dps = 140
RAD = F(1, 10**90)

ALPH = "0123456789abcdefghijklmnopqrstuvwxyz"
def word(w): return tuple(sorted(ALPH.index(ch) for ch in w))
def orbit(n, patterns, step):
    return [tuple(sorted((i + j) % n for i in word(p))) for p in patterns for j in range(0, n, step)]
def A(q): return arb(fmpq(q.numerator, q.denominator))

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
m2 = re.search(r"denominator \$10\^\{12\}\$\.\n\n~~~\n(.*?)~~~", text, re.S)
y11 = [F(int(v), 10**12) for v in m2.group(1).split()]
marked = [word(w) for w in "012 034 056 135 246 789 14a 25a 37a 68a".split()]
aux = word("09a")


def solve(n, y, free, eqs, t):
    """eqs: list of (list of (coef, triple), const): sum coef*C_T(t,Z)/t^2 = const.  Returns arb enclosures."""
    tm = mp.mpf(t.numerator) / t.denominator
    def Cm(Z, T):
        p = mp.mpf(1)
        for i, j in combinations(T, 2): p *= mp.cosh(tm * (Z[i] + Z[j]))
        return p
    def fvec(Zfree):
        Z = [mp.mpf(v.numerator) / v.denominator for v in y]
        for i, v in zip(free, Zfree): Z[i] = v
        return [sum(c * Cm(Z, T) for c, T in terms) / tm**2 - (mp.mpf(const.numerator) / const.denominator) for terms, const in eqs]
    z0 = [mp.mpf(y[i].numerator) / y[i].denominator for i in free]
    sol = mp.findroot(lambda *v: fvec(v), z0, tol=mp.mpf(10)**(-120), maxsteps=200)
    zs = [F(int(mp.nint(v * mp.mpf(10)**110)), 10**110) for v in sol]
    tA = A(t)
    def C(Z, T):
        p = arb(1)
        for i, j in combinations(T, 2): p *= (tA * (Z[i] + Z[j])).cosh()
        return p
    def dC(Z, T, i):
        if i not in T: return arb(0)
        tot = arb(0)
        for a_, b_ in combinations(T, 2):
            if i in (a_, b_):
                term = tA * (tA * (Z[a_] + Z[b_])).sinh()
                for c_, d_ in combinations(T, 2):
                    if (c_, d_) != (a_, b_): term *= (tA * (Z[c_] + Z[d_])).cosh()
                tot += term
        return tot
    def full(vals):
        Z = [A(v) for v in y]
        for i, v in zip(free, vals): Z[i] = v
        return Z
    pm = arb(0, fmpq(RAD.numerator, RAD.denominator))
    Zmid = full([A(v) for v in zs]); Zbox = full([A(v) + pm for v in zs])
    fmid = [sum((c * C(Zmid, T) for c, T in terms), arb(0)) / tA**2 - A(const) for terms, const in eqs]
    Jbox = [[sum((c * dC(Zbox, T, i) for c, T in terms), arb(0)) / tA**2 for i in free] for terms, const in eqs]
    d = len(free)
    Jm = mp.matrix(d, d)
    for a_, (terms, const) in enumerate(eqs):
        for b_, i in enumerate(free):
            v = sum((c * dC(Zmid, T, i) for c, T in terms), arb(0)) / tA**2
            Jm[a_, b_] = mp.mpf(v.mid().str(100, radius=False))
    Ym = Jm**-1
    Y = [[A(F(int(mp.nint(Ym[a_, b_] * mp.mpf(10)**60)), 10**60)) for b_ in range(d)] for a_ in range(d)]
    dA = A(RAD)
    for a_ in range(d):
        acc = abs(sum((Y[a_][b_] * fmid[b_] for b_ in range(d)), arb(0)))
        for c_ in range(d):
            e = (arb(1) if a_ == c_ else arb(0)) - sum((Y[a_][b_] * Jbox[b_][c_] for b_ in range(d)), arb(0))
            acc += abs(e) * dA
        assert bool(acc < dA), "Krawczyk test failed"
    return Zbox


def geometry(blocks):
    """blocks: list of (t, Z enclosures, labels used).  Returns pts, (block,label) tags."""
    pts = []; tag = []
    for b, (t, Z, labs) in enumerate(blocks):
        tA = A(t)
        for i in labs:
            e = tA * Z[i]
            ex, em = e.exp(), (-e).exp()
            pts.append((ex, em)); tag.append((b, i))
            pts.append((-ex, -em)); tag.append((b, i))
    N = len(pts)
    for i, j in combinations(range(N), 2):
        assert not ((pts[i][0] - pts[j][0]).contains(0) and (pts[i][1] - pts[j][1]).contains(0)), "points may coincide"
    ntri = nquad = 0
    rel = None
    for i in range(N):
        rel = [(p[0] - pts[i][0], p[1] - pts[i][1]) for p in pts]
        sq = [u * u + v * v for u, v in rel]
        for j in range(i + 1, N):
            a_, b_ = rel[j]; f1 = sq[j]
            for k_ in range(j + 1, N):
                c_, d_ = rel[k_]; f2 = sq[k_]
                m3 = a_ * d_ - b_ * c_
                assert not m3.contains(0), ("possibly collinear", tag[i], tag[j], tag[k_])
                ntri += 1
                m1 = b_ * f2 - d_ * f1; m2_ = a_ * f2 - c_ * f1
                for l in range(k_ + 1, N):
                    det = rel[l][0] * m1 - rel[l][1] * m2_ + sq[l] * m3
                    assert not det.contains(0), ("possibly concyclic", tag[i], tag[j], tag[k_], tag[l])
                    nquad += 1
    return pts, tag, ntri, nquad


def R2(pts, idx):
    p, q, s = (pts[i] for i in idx)
    dd = (q[0] - p[0]) * (s[1] - p[1]) - (q[1] - p[1]) * (s[0] - p[0])
    n2 = lambda u, v: (u[0] - v[0])**2 + (u[1] - v[1])**2
    return n2(p, q) * n2(p, s) * n2(q, s) / (4 * dd * dd)


def test_rows(k, parts, t, lambdas):
    """section 3: blocks of capacities `parts` (list of r), block b uses parameter lambdas[b]*t."""
    assert sum(parts) == k - 1
    blocks = []; classes = []
    for b, r in enumerate(parts):
        n, triples, frozen = rows[r]
        y = [F(v) if r == 4 else F(v, 10**10) for v in centres[r]]
        free = [i for i in range(n) if i not in frozen]
        tb = lambdas[b] * t
        eqs = [([(1, T), (-1, triples[0])], F(0)) for T in triples[1:]]
        Z = solve(n, y, free, eqs, tb)
        blocks.append((tb, Z, list(range(n))))
        classes.append([(b, T) for T in triples])
    pts, tag, ntri, nquad = geometry(blocks)
    pos = {tg: 2 * i for i, tg in enumerate(tag[::2])}     # index of the positive point of a label
    for cl in classes:
        vals = [R2(pts, [pos[(b, i)] for i in T]) for b, T in cl]
        for u, v in combinations(vals, 2): assert u.overlaps(v)
    labels = tag[::2]
    assert len(labels) == (12 * (k - 1)) // 7
    nsub = 0
    for S in combinations(range(len(labels)), k):
        Sset = {labels[i] for i in S}
        ok = any(sum(1 for b, T in cl if all((b, i) in Sset for i in T)) >= 2 for cl in classes)
        assert ok, ("uncovered label set", S)
        nsub += 1
    print(f"[section 3] k={k}: blocks {parts} at parameters {[str(l*t) for l in lambdas]}: {len(labels)} labels, {len(pts)} points; "
          f"{ntri} triples non-collinear, {nquad} quadruples non-concyclic; prescribed radii agree within classes; "
          f"all {nsub} label {k}-subsets contain two prescribed triangles of one class  => n_{k} >= {len(pts)+1}")


def test_common(k, parts, t, svals):
    """section 4: copies with label sets of bounds `parts`, same t, auxiliary parameters svals."""
    sets = {1: "0", 2: "012", 4: "0123456", 5: "01234567a", 6: "0123456789a"}
    d = k - 2
    assert sum(parts) == d
    blocks = []; cls = []
    for b, (cap, s) in enumerate(zip(parts, svals)):
        eqs = [([(1, T)], 1 / (t * t) + 1) for T in marked] + [([(1, aux)], 1 / (t * t) + 1 + s)]
        Z = solve(11, y11, list(range(11)), eqs, t)
        labs = sorted(ALPH.index(ch) for ch in sets[cap])
        blocks.append((t, Z, labs))
        cls += [(b, T) for T in marked if set(T) <= set(labs)]
    pts, tag, ntri, nquad = geometry(blocks)
    pos = {tg: 2 * i for i, tg in enumerate(tag[::2])}
    target = 2 * (1 + A(t) * A(t))
    for b, T in cls:
        v = R2(pts, [pos[(b, i)] for i in T])
        assert v.overlaps(target), "marked triangle does not have R^2 = 2(1+t^2)"
    labels = tag[::2]
    assert len(labels) == (11 * d) // 6
    nsub = 0
    for S in combinations(range(len(labels)), k):
        Sset = {labels[i] for i in S}
        assert sum(1 for b, T in cls if all((b, i) in Sset for i in T)) >= 2, ("uncovered", S)
        nsub += 1
    print(f"[section 4] k={k}: copies with bounds {parts}, t={t}, s={[str(s) for s in svals]}: {len(labels)} labels, {len(pts)} points; "
          f"{ntri} triples non-collinear, {nquad} quadruples non-concyclic; all {len(cls)} marked triangles have R^2=2(1+t^2); "
          f"all {nsub} label {k}-subsets contain two marked triangles  => n_{k} >= {len(pts)+1}")


if __name__ == "__main__":
    # section 3 unions: k-1 = 7q + r
    test_rows(12, [7, 4], F(1, 10), [F(1), F(1, 137)])
    test_rows(13, [7, 5], F(1, 10), [F(1), F(13, 17)])
    test_rows(15, [7, 7], F(1, 10), [F(1), F(7, 11)])
    # section 4 unions: d = k-2
    test_common(6, [4], F(1, 10), [F(0)])
    test_common(7, [5], F(1, 10), [F(0)])
    test_common(8, [6], F(1, 10), [F(0)])
    test_common(9, [6, 1], F(1, 10), [F(0), F(1, 10**5)])
    test_common(10, [6, 2], F(1, 10), [F(0), F(1, 10**5)])
    test_common(11, [5, 4], F(1, 10), [F(0), F(-1, 10**5)])
    test_common(14, [6, 6], F(1, 10), [F(0), F(1, 10**5)])
