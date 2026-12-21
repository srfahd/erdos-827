#!/usr/bin/env python3
"""Second referee: independent re-verification of hyperbola.md (sections 1-4).
All data are parsed from the markdown itself.  Exact parts use Fractions / python-flint;
the end-to-end parts use mpmath at 70 digits and compute circumradii from coordinates."""
import re, sys, itertools
from fractions import Fraction as Fr
from math import comb
from flint import fmpq, fmpq_mat
import mpmath as mp

MD = sys.argv[1]
text = open(MD).read()
A36 = "0123456789abcdefghijklmnopqrstuvwxyz"

# ---------------------------------------------------------------- parse section 2 table
rows = re.findall(r"^\| (\d+) \| (\d+) \| (.+?) \| (.+?) \|$", text, re.M)
table = {}
for r, m, trip, frozen in rows:
    r, m = int(r), int(m)
    words = re.search(r"\$([0-9a-z,]+)\$", trip).group(1).split(",")
    base = [tuple(A36.index(c) for c in w) for w in words]
    if "even shifts" in trip:
        step = 2
    elif "all shifts" in trip:
        step = 1
    else:
        step = None
    if step:
        triples = [tuple(sorted((i + j) % m for i in t)) for t in base for j in range(0, m, step)]
    else:
        triples = [tuple(sorted(t)) for t in base]
    fz = [int(x) for x in re.search(r"\$([0-9,]+)\$", frozen).group(1).split(",")]
    table[r] = (m, triples, fz)
assert sorted(table) == [4, 5, 6, 7, 8, 9, 10], sorted(table)

# ---------------------------------------------------------------- parse section 3 centres
blocks = re.findall(r"~~~\n(.*?)~~~", text, re.S)
assert len(blocks) == 2
centres = {}
cur = None
for line in blocks[0].splitlines():
    if not line.strip():
        continue
    lead = len(line) - len(line.lstrip(" "))
    toks = line.split()
    if lead <= 1:
        cur = int(toks[0]); centres[cur] = []
        toks = toks[1:]
    centres[cur] += [int(x) for x in toks]
for r in centres:
    assert len(centres[r]) == table[r][0], (r, len(centres[r]))
Y = {r: [Fr(v) if r == 4 else Fr(v, 10**10) for v in centres[r]] for r in centres}
c4 = [Fr(int(x), 10**12) for x in blocks[1].split()]
assert len(c4) == 11


def Q(z, T):
    return (sum(z[i] ** 2 for i in T) + sum(z[i] for i in T) ** 2) / 2


def dQ(z, T, i):
    return (z[i] + sum(z[j] for j in T)) if i in T else Fr(0)


def inv_exact(M):
    n = len(M)
    A = fmpq_mat(n, n, [fmpq(x.numerator, x.denominator) for row in M for x in row])
    B = A.inv()
    assert A * B == fmpq_mat(n, n, [fmpq(int(i == j)) for i in range(n) for j in range(n)])
    return [[Fr(int(B[i, j].p), int(B[i, j].q)) for j in range(n)] for i in range(n)]


print("=== section 2/3: seven rows")
total_sel = 0
for r in sorted(table):
    m, triples, fz = table[r]
    y = Y[r]
    assert len(set(triples)) == len(triples) and all(len(set(t)) == 3 for t in triples)
    free = [i for i in range(m) if i not in fz]
    T0 = triples[0]
    assert len(triples) - 1 == len(free), "system not square"
    F = [Q(y, T) - Q(y, T0) for T in triples[1:]]
    J = [[dQ(y, T, i) - dQ(y, T0, i) for i in free] for T in triples[1:]]
    A = inv_exact(J)
    normA = max(sum(abs(x) for x in row) for row in A)
    err = max(abs(f) for f in F)
    # strict conditions: nonzero, distinct, four-sums with each label used at most twice
    gap = min(min(abs(v) for v in y), min(abs(a - b) for a, b in itertools.combinations(y, 2)))
    four = min(abs(sum(y[i] for i in idx)) for idx in itertools.combinations(list(range(m)) * 2, 4))
    rho = Fr(1, 10**7)
    L = 24 * rho * normA
    ok = (err < Fr(5, 10**10) and normA < 80 and gap > Fr(1, 10**4) and four > Fr(1, 10**4)
          and L < 1 and normA * err + L * rho < rho and min(gap, four) > 4 * rho)
    # combinatorics: every r+1 labels contain two listed triples
    k = r + 1
    bad = 0
    for sel in itertools.combinations(range(m), k):
        s = set(sel)
        if sum(1 for t in triples if s.issuperset(t)) < 2:
            bad += 1
    total_sel += comb(m, k)
    # maximum number of labels containing at most one listed triple (true capacity of the block)
    cap = 0
    for size in range(m, 0, -1):
        if any(sum(1 for t in triples if set(sel).issuperset(t)) < 2 for sel in itertools.combinations(range(m), size)):
            cap = size; break
    print(f"r={r} m={m} triples={len(triples)} frozen={fz} |F|={float(err):.3e} |A|={float(normA):.4f} "
          f"gap={float(gap):.3e} foursum={float(four):.3e} L={float(L):.2e} cert_ok={ok} "
          f"uncovered_{k}-sets={bad} largest_label_set_with_<2_triples={cap} m==floor(12r/7):{m == 12*r//7}")
    assert ok and bad == 0 and cap == r and m == 12 * r // 7
print("total selections checked", total_sel)
assert total_sel == 16743

# block arithmetic of 'Combining the rows'
for k in range(5, 5000):
    q, r = divmod(k - 1, 7)
    if r < 4:
        q, r = q - 1, r + 7
    assert q >= 0 and 4 <= r <= 10 and 7 * q + r == k - 1
    assert 12 * q + table[r][0] == 12 * (k - 1) // 7
print("block arithmetic 12q+floor(12r/7)=floor(12(k-1)/7) verified for 5<=k<5000")
print("table of the theorem:", [(k, 12 * (k - 1) // 7, 2 * (12 * (k - 1) // 7) + 1) for k in range(5, 12)])

# ---------------------------------------------------------------- section 4 certificate
print("=== section 4: eleven labels, one prescribed radius")
marked = ["012", "034", "056", "135", "246", "789", "14a", "25a", "37a", "68a"]
assert "012,\\ 034,\\ 056,\\ 135,\\ 246,\\ 789,\\ 14a,\\ 25a,\\ 37a,\\ 68a" in text and "$09a$" in text
G = [tuple(A36.index(c) for c in w) for w in marked + ["09a"]]
Gv = [Q(c4, T) - 1 for T in G]
J4 = [[dQ(c4, T, i) for i in range(11)] for T in G]
B = inv_exact(J4)
nB = max(sum(abs(x) for x in row) for row in B)
errG = max(abs(v) for v in Gv)
speed = min(abs(row[10]) for row in B)
sep = min(abs(a - b) for a, b in itertools.combinations(c4, 2))
four = min(abs(sum(q)) for q in itertools.combinations_with_replacement(c4, 4))
rho = Fr(1, 10**10)
L = 12 * nB * rho
print(f"|G|={float(errG):.3e} |B|={float(nB):.4f} min|B_i,10|={float(speed):.5f} sep={float(sep):.3e} "
      f"foursum(any repetition)={float(four):.3e} L={float(L):.3e} disp<={float(nB*errG):.3e}")
assert errG < Fr(2, 10**12) and nB < 8 and speed > Fr(1, 50) and sep > Fr(2, 10**4) and four > Fr(2, 10**4)
assert L < 1 and nB * errG + L * rho < rho
assert nB * errG <= Fr(16, 10**12) and 8 * (8 * 12 * rho) / (1 - 8 * 12 * rho) < Fr(1, 10**6)
assert Fr(1, 50) - Fr(1, 10**6) > 0
# block bounds
blocks4 = {1: "0", 2: "012", 4: "0123456", 5: "01234567a", 6: "0123456789a"}
for capb, lab in blocks4.items():
    labs = [A36.index(c) for c in lab]
    mk = [t for t in G[:-1] if set(t) <= set(labs)]
    # largest subset of labs containing no marked triple
    best = max(sz for sz in range(len(labs) + 1)
               if any(not any(set(t) <= set(s) for t in mk) for s in itertools.combinations(labs, sz)))
    print(f"   labels {lab}: marked triples inside {len(mk)}, largest marked-triple-free subset {best} (claimed {capb}), "
          f"labels {len(labs)} == floor(11*{capb}/6): {len(labs) == 11*capb//6}")
    assert best == capb
comb_rows = {4: (4,), 5: (5,), 6: (6,), 7: (6, 1), 8: (6, 2), 9: (5, 4)}
for d in range(4, 3000):
    base = d if d <= 9 else 4 + (d - 4) % 6
    sixes = (d - base) // 6
    assert base in comb_rows and sum(comb_rows[base]) == base and base + 6 * sixes == d
    labels = sum(len(blocks4[x]) for x in comb_rows[base]) + 11 * sixes
    assert labels == 11 * d // 6, (d, labels)
print("block arithmetic floor(11d/6) verified for 4<=d<3000")
for k in range(5, 40):
    a, b = 12 * (k - 1) // 7, (11 * (k - 2) // 6 if k >= 6 else 0)
    if k in (5, 6, 7, 16, 17, 18, 19, 25, 39):
        print(f"   k={k}: floor(12(k-1)/7)={a} floor(11(k-2)/6)={b} -> n_k >= {1 + 2*max(a, b)}")

# ---------------------------------------------------------------- end-to-end numerics
mp.mp.dps = 70


def solve(z0, triples, free, t, target=None):
    """Newton for sum log cosh(t(Zi+Zj)) equalities (target None: all equal to first triple;
    else target[T] = prescribed value of (C_T-1)/t^2)."""
    Z = [mp.mpf(v.numerator) / v.denominator for v in z0]
    t = mp.mpf(t)

    def lc(T):
        return sum(mp.log(mp.cosh(t * (Z[i] + Z[j]))) for i, j in itertools.combinations(T, 2))

    def dlc(T, i):
        return t * sum(mp.tanh(t * (Z[i] + Z[j])) for j in T if j != i) if i in T else mp.mpf(0)

    for it in range(60):
        if target is None:
            Fv = [lc(T) - lc(triples[0]) for T in triples[1:]]
            Jm = [[dlc(T, i) - dlc(triples[0], i) for i in free] for T in triples[1:]]
        else:
            Fv = [lc(T) - mp.log(1 + t * t * target[n]) for n, T in enumerate(triples)]
            Jm = [[dlc(T, i) for i in free] for T in triples]
        step = mp.lu_solve(mp.matrix(Jm), mp.matrix(Fv))
        for n, i in enumerate(free):
            Z[i] -= step[n]
        if max(abs(s) for s in step) < mp.mpf(10) ** (-62):
            break
    else:
        raise RuntimeError("Newton did not converge")
    return Z


def points(Zs, t, both=True):
    P = []
    for lab, z in Zs:
        x = mp.exp(mp.mpf(t) * z)
        P.append((lab, +1, (x, 1 / x)))
        if both:
            P.append((lab, -1, (-x, -1 / x)))
    return P


def R2(p, q, r):
    ax, ay = q[0] - p[0], q[1] - p[1]
    bx, by = r[0] - p[0], r[1] - p[1]
    cx, cy = r[0] - q[0], r[1] - q[1]
    cr = ax * by - ay * bx
    return (ax * ax + ay * ay) * (bx * bx + by * by) * (cx * cx + cy * cy) / (4 * cr * cr), cr


def incircle(p, q, r, s):
    M = mp.matrix([[v[0] - p[0], v[1] - p[1], (v[0] - p[0]) ** 2 + (v[1] - p[1]) ** 2] for v in (q, r, s)])
    return mp.det(M)


def general_position(P):
    pts = [p[2] for p in P]
    n = len(pts)
    scale = max(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a in pts[: n // 2] for b in pts[: n // 2])
    mincross = min(abs(R2(pts[i], pts[j], pts[k])[1]) for i, j, k in itertools.combinations(range(n), 3))
    mindet = min(abs(incircle(pts[i], pts[j], pts[k], pts[l])) for i, j, k, l in itertools.combinations(range(n), 4))
    return mincross, mindet


def classes(P):
    """cluster squared radii of all triangles of points; return dict triple->class id"""
    vals = []
    for i, j, k in itertools.combinations(range(len(P)), 3):
        vals.append((R2(P[i][2], P[j][2], P[k][2])[0], (i, j, k)))
    vals.sort(key=lambda v: v[0])
    cls = {}
    cid = 0
    mingap_rel = None
    maxin = mp.mpf(0)
    prev = None
    for v, tr in vals:
        if prev is not None:
            rel = (v - prev) / v
            if rel > mp.mpf(10) ** (-45):
                cid += 1
                mingap_rel = rel if mingap_rel is None else min(mingap_rel, rel)
            else:
                maxin = max(maxin, rel)
        cls[tr] = cid
        prev = v
    return cls, cid + 1, mingap_rel, maxin


print("=== end-to-end numerics for the seven rows (radii from coordinates, 70 digits)")
TVAL = {4: mp.mpf(1) / 2000, 5: mp.mpf(1) / 20, 6: mp.mpf(1) / 20, 7: mp.mpf(1) / 20, 8: mp.mpf(1) / 20,
        9: mp.mpf(1) / 20, 10: mp.mpf(1) / 20}
solutions = {}
for r in sorted(table):
    m, triples, fz = table[r]
    free = [i for i in range(m) if i not in fz]
    t = TVAL[r]
    Z = solve(Y[r], triples, free, t)
    solutions[r] = (t, Z)
    move = max(abs(Z[i] - mp.mpf(Y[r][i].numerator) / Y[r][i].denominator) for i in range(m))
    P = points(list(enumerate(Z)), t)
    cls, ncls, mingap, maxin = classes(P)
    # (a) radius depends only on labels, with the cosh formula
    worst = mp.mpf(0)
    for (i, j, k), c in cls.items():
        labs = (P[i][0], P[j][0], P[k][0])
        pred = 2 * mp.cosh(t * (Z[labs[0]] + Z[labs[1]])) * mp.cosh(t * (Z[labs[0]] + Z[labs[2]])) * mp.cosh(t * (Z[labs[1]] + Z[labs[2]]))
        worst = max(worst, abs(R2(P[i][2], P[j][2], P[k][2])[0] / pred - 1))
    # (b) listed triples share one class (positive representatives)
    pos = {lab: idx for idx, (lab, sg, _) in enumerate(P) if sg == 1}
    listed = {cls[tuple(sorted(pos[i] for i in T))] for T in triples}
    mc, md = general_position(P)
    line = (f"r={r} m={m} t={mp.nstr(t, 5)} |Z-y|={mp.nstr(move, 3)} points={len(P)} triangles={len(cls)} classes={ncls} "
            f"formula_err={mp.nstr(worst, 3)} listed_classes={len(listed)} min_rel_gap_between_classes={mp.nstr(mingap, 3)} "
            f"max_rel_spread_inside={mp.nstr(maxin, 3)} min|cross|={mp.nstr(mc, 3)} min|incircle|={mp.nstr(md, 3)}")
    assert len(listed) == 1 and worst < mp.mpf(10) ** (-55) and mc > mp.mpf(10) ** (-30) and md > mp.mpf(10) ** (-40)
    # (c) brute force over point subsets for the small rows
    if r <= 6:
        k = r + 1
        n = len(P)
        rainbow = 0
        for sub in itertools.combinations(range(n), k):
            seen = set()
            okk = True
            for tr in itertools.combinations(sub, 3):
                c = cls[tr]
                if c in seen:
                    okk = False; break
                seen.add(c)
            rainbow += okk
        # largest rainbow subset by DFS
        line += f" | rainbow {k}-subsets of the {n} points: {rainbow} of {comb(n, k)}"
        assert rainbow == 0
    print(line)

print("=== union of blocks, k=20: q=2 blocks of capacity 7 and one of capacity 5 (32 labels, 64 points)")
k = 20
q, r = divmod(k - 1, 7)
if r < 4:
    q, r = q - 1, r + 7
lam = [mp.mpf(1), mp.mpf(113) / 97, mp.mpf(71) / 89]
t = mp.mpf(1) / 40
allZ = []
blocksK = [(7, lam[0]), (7, lam[1]), (r, lam[2])]
listed_all = []
for b, (rr, la) in enumerate(blocksK):
    m, triples, fz = table[rr]
    free = [i for i in range(m) if i not in fz]
    Zb = solve(Y[rr], triples, free, la * t)
    allZ += [((b, i), la * Zb[i]) for i in range(m)]     # exponent = t * (la * Z)
    listed_all += [[(b, i) for i in T] for T in triples]
assert len(allZ) == 12 * (k - 1) // 7
P = points(allZ, t)
zs = [z for _, z in allZ]
sep = min(abs(a - b) for a, b in itertools.combinations(zs, 2))
four = min(abs(sum(zs[i] for i in idx)) for idx in itertools.combinations(list(range(len(zs))) * 2, 4))
pos = {lab: idx for idx, (lab, sg, _) in enumerate(P) if sg == 1}
spread = mp.mpf(0)
radii_blocks = []
for b in range(3):
    vals = [R2(*(P[pos[l]][2] for l in T))[0] for T in listed_all if T[0][0] == b]
    spread = max(spread, (max(vals) - min(vals)) / min(vals))
    radii_blocks.append(vals[0])
mc, md = general_position(P)
print(f"labels={len(allZ)} points={len(P)} min label separation={mp.nstr(sep, 4)} min |four-sum| (each label <=2)={mp.nstr(four, 4)} "
      f"rel spread of listed radii inside blocks={mp.nstr(spread, 3)} min|cross|={mp.nstr(mc, 3)} min|incircle|={mp.nstr(md, 3)}")
assert spread < mp.mpf(10) ** (-55) and sep > mp.mpf(10) ** (-6) and four > mp.mpf(10) ** (-6) and md > mp.mpf(10) ** (-45)
caps = [7, 7, r]
print(f"capacities {caps} sum to k-1={sum(caps)}; any {k} labels put more than capacity in one block -> two listed triples there (rows verified above)")

print("=== section 4 end-to-end: copies with s in {0, 2e-3, -3e-3, 5e-3}, t=1/50")
t = mp.mpf(1) / 50
svals = [mp.mpf(0), mp.mpf(2) / 1000, mp.mpf(-3) / 1000, mp.mpf(5) / 1000]
copies = []
for s in svals:
    Zc = solve(c4, G, list(range(11)), t, target=[1] * 10 + [1 + s])
    copies.append(Zc)
mono = all((copies[1][i] - copies[0][i]) * (copies[2][i] - copies[0][i]) < 0 for i in range(11))
print("each coordinate moves strictly and in opposite directions for s>0 and s<0:", mono)
dz = [(copies[1][i] - copies[0][i]) / svals[1] for i in range(11)]
print("dZ/ds (finite difference) vs last column of B:", [mp.nstr(v, 5) for v in dz], [round(float(row[10]), 5) for row in B])
# d = 9 (k = 11): blocks (5,4) -> labels 01234567a from copy 0 and 0123456 from copy 1 ; d=13: (6,6,1)
for d, plan in ((4, [(0, 4)]), (7, [(0, 6), (1, 1)]), (9, [(0, 5), (1, 4)]), (13, [(0, 6), (1, 6), (2, 1)]), (16, [(0, 6), (1, 6), (2, 4)]), (21, [(0, 6), (1, 6), (2, 5), (3, 4)])):
    labs = []
    for cp, capb in plan:
        labs += [((cp, A36.index(c)), copies[cp][A36.index(c)]) for c in blocks4[capb]]
    assert len(labs) == 11 * d // 6, (d, len(labs))
    P = points(labs, t)
    pos = {lab: idx for idx, (lab, sg, _) in enumerate(P) if sg == 1}
    present = {lab for lab, _ in labs}
    mk = [[(cp, i) for i in T] for cp, _ in plan for T in G[:-1] if all((cp, i) in present for i in T)]
    dev = max(abs(R2(*(P[pos[l]][2] for l in T))[0] / (2 * (1 + t * t)) - 1) for T in mk)
    zs = [z for _, z in labs]
    sep = min(abs(a - b) for a, b in itertools.combinations(zs, 2))
    four = min(abs(sum(q4)) for q4 in itertools.combinations_with_replacement(zs, 4)) if len(zs) <= 24 else None
    kk = d + 2
    bad = None
    if comb(len(labs), kk) <= 3_000_000:
        bad = 0
        L2 = [l for l, _ in labs]
        mks = [set(T) for T in mk]
        for sel in itertools.combinations(L2, kk):
            ss = set(sel)
            if sum(1 for T in mks if T <= ss) < 2:
                bad += 1
    mc, md = general_position(P) if len(P) <= 40 else (None, None)
    print(f"d={d} k={kk} plan={plan} labels={len(labs)} points={len(P)} marked triples={len(mk)} max|R^2/(2(1+t^2))-1|={mp.nstr(dev, 3)} "
          f"sep={mp.nstr(sep, 3)} min|four-sum, any repetition|={mp.nstr(four, 3) if four is not None else 'skipped'} "
          f"{kk}-label sets with <2 marked triples={bad} min|cross|={mp.nstr(mc, 3) if mc is not None else 'skipped'} "
          f"min|incircle|={mp.nstr(md, 3) if md is not None else 'skipped'}")
    assert dev < mp.mpf(10) ** (-55) and (bad in (0, None))
print("ALL HYPERBOLA CHECKS PASSED")
