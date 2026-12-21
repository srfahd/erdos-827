#!/usr/bin/env python3
"""Second referee: independent checks for nine.md.
(1) identity 2(w34-w08) of section 3; (2) the eight certificates of section 4 parsed from
multiplicity.py as text; (3) first sign test on ALL labelled linear ten-systems via 2-SAT/SCC;
(4) forced signs of the survivor; (5) lower-bound certificate and an end-to-end numeric instance.
Nothing is imported from the repository."""
import re, sys, itertools, time
from collections import Counter
from fractions import Fraction as Fr

REPO = sys.argv[1]
labels = range(9)
triples = list(itertools.combinations(labels, 3))
fours = list(itertools.combinations(labels, 4))
fidx = {D: n for n, D in enumerate(fours)}


def tr(word):
    return tuple(int(c) for c in word)


def addF(total, T, c):
    for p in itertools.combinations(sorted(T), 2):
        total[p] += c


def addB(total, i, j, k, l, c):
    assert i < j and k < l and len({i, j, k, l}) == 4
    total[tuple(sorted((i, k)))] += c
    total[tuple(sorted((j, l)))] += c
    total[tuple(sorted((i, l)))] -= c
    total[tuple(sorted((j, k)))] -= c


# ---------------------------------------------------------------- (1)
tot = Counter()
for u, v, c in [("057", "047", 1), ("128", "127", 1), ("157", "147", 1), ("258", "248", 2),
                ("024", "357", 1), ("267", "168", 1), ("348", "015", 1), ("348", "078", 1), ("147", "258", 2)]:
    addF(tot, tr(u), c); addF(tot, tr(v), -c)
for q in ["0178", "0412", "1268", "3678", "3758"]:
    addB(tot, *tr(q), 1)
tot = {k: v for k, v in tot.items() if v}
print("(1) identity: sum of the right side =", tot)
assert tot == {(3, 4): 2, (0, 8): -2}
A9 = [tr(w) for w in "015 024 078 123 168 267 348 357 456".split()]
B3 = [tr(w) for w in "036 147 258".split()]
for u, v in [("024", "357"), ("267", "168"), ("348", "015"), ("348", "078")]:
    assert tr(u) in A9 and tr(v) in A9
assert tr("147") in B3 and tr("258") in B3


def dominates(a, b):  # sorted four-sets, a >= b componentwise
    return all(x >= y for x, y in zip(sorted(a), sorted(b)))


# first-line differences need 0457,1278,1457,2458 > 0 from forced positives 0168,0267,0348,0357,0456
pos93 = [tr(w) for w in "0168 0267 0348 0357 0456".split()]
for w in ["0457", "1278", "1457", "2458", "2457", "1458", "1467", "1578"]:
    assert any(dominates(tr(w), p) for p in pos93), w
print("    monotone consequences 0457,1278,1457,2458,2457,1458,1467,1578 > 0 follow from the forced positives")

# ---------------------------------------------------------------- (2)
src = open(REPO + "/experiments/multiplicity.py").read()
proofs = re.search(r'proofs="""\n(.*?)\n"""', src, re.S).group(1).strip().splitlines()
assert len(proofs) == 8
ten = [tr(w) for w in "015 024 078 123 168 258 267 348 357 456".split()]
positive = [tr(w) for w in "0168 0258 0267 0348 0357 0456".split()]
negative = [tr(w) for w in "0158 0248 1238".split()]
branches = [tr(w) for w in "0347 1256 2345".split()]
for row, choice in zip(proofs, itertools.product([1, -1], repeat=3)):
    known = {D: 1 for D in positive}
    known.update({D: -1 for D in negative})
    known.update(dict(zip(branches, choice)))
    total = Counter()
    strict = 0
    for word in row.split():
        m = re.fullmatch(r"(\d?)([MEF])(\d+)", word)
        mult = int(m.group(1)) if m.group(1) else 1
        typ, digs = m.group(2), tr(m.group(3))
        assert mult >= 1
        if typ == "M":
            assert len(digs) == 4
            addB(total, *digs, mult); strict += 1
        else:
            assert len(digs) == 6
            u, v = digs[:3], digs[3:]
            assert tuple(sorted(u)) == u and tuple(sorted(v)) == v
            if typ == "E":
                assert u in ten and v in ten
            else:
                common = set(u) & set(v)
                assert len(common) == 2
                (iu,) = set(u) - common
                (iv,) = set(v) - common
                W = tuple(sorted(set(u) | set(v)))
                if iu > iv:      # F_u - F_v has the sign of sum(W): need sum(W) > 0
                    assert any(s == 1 and dominates(W, D) for D, s in known.items()), (word, choice)
                else:            # need sum(W) < 0
                    assert any(s == -1 and dominates(D, W) for D, s in known.items()), (word, choice)
                strict += 1
            addF(total, u, mult); addF(total, v, -mult)
    assert strict >= 1 and not any(total.values()), choice
print("(2) all eight rows: every summand is >=0 with at least one >0, and the w_ij coefficients cancel")
# the row displayed in nine.md for (+,+,-)
disp = "M0134 M0145 M4567 M4756 M5678 M5867 E258078 F058158 F047037 F037034 F138238 F235245 F234235"
assert proofs[1].split() == disp.split()

# ---------------------------------------------------------------- (3) 2-SAT over all labelled ten-systems
NV = len(fours)


def lit(D, positive_sign):   # node index of literal
    return 2 * fidx[D] + (0 if positive_sign else 1)


mono_edges = []
for D in fours:
    for k, x in enumerate(D):
        if x < 8 and x + 1 not in D:
            D2 = tuple(sorted(D[:k] + (x + 1,) + D[k + 1:]))
            a, b = lit(D, True), lit(D2, True)
            mono_edges.append((a, b)); mono_edges.append((b ^ 1, a ^ 1))


def sat(system, extra_units=()):
    adj = [[] for _ in range(2 * NV)]
    for a, b in mono_edges:
        adj[a].append(b)
    q = {}
    for t in system:
        for i in t:
            for j in labels:
                if j in t:
                    continue
                u = tuple(sorted((set(t) - {i}) | {j}))
                l = lit(tuple(sorted(t + (j,))), i < j)
                if u in q:
                    l0 = q[u]
                    adj[l].append(l0); adj[l0].append(l); adj[l ^ 1].append(l0 ^ 1); adj[l0 ^ 1].append(l ^ 1)
                else:
                    q[u] = l
    for l in extra_units:
        adj[l ^ 1].append(l)
    # iterative Tarjan
    n = 2 * NV
    index = [-1] * n; low = [0] * n; onst = [False] * n; comp = [-1] * n
    st = []; cnt = 0; nc = 0
    for s in range(n):
        if index[s] != -1:
            continue
        work = [(s, 0)]
        index[s] = low[s] = cnt; cnt += 1; st.append(s); onst[s] = True
        while work:
            v, pi = work[-1]
            if pi < len(adj[v]):
                work[-1] = (v, pi + 1)
                w = adj[v][pi]
                if index[w] == -1:
                    index[w] = low[w] = cnt; cnt += 1; st.append(w); onst[w] = True
                    work.append((w, 0))
                elif onst[w]:
                    if index[w] < low[v]:
                        low[v] = index[w]
            else:
                work.pop()
                if work:
                    p = work[-1][0]
                    if low[v] < low[p]:
                        low[p] = low[v]
                if low[v] == index[v]:
                    while True:
                        w = st.pop(); onst[w] = False; comp[w] = nc
                        if w == v:
                            break
                    nc += 1
    return all(comp[2 * i] != comp[2 * i + 1] for i in range(NV))


pairmask = {t: sum(1 << (a * 9 + b) for a, b in itertools.combinations(t, 2)) for t in triples}
systems = []


def gen(start, used, cur):
    if len(cur) == 10:
        systems.append(tuple(cur)); return
    for n in range(start, 84):
        t = triples[n]
        if used & pairmask[t]:
            continue
        cur.append(t)
        gen(n + 1, used | pairmask[t], cur)
        cur.pop()


t0 = time.time()
gen(0, 0, [])
print(f"(3) labelled linear ten-systems on nine ordered labels: {len(systems)}  [{time.time()-t0:.0f}s]")
assert len(systems) == 146160
surv = [s for s in systems if sat(s)]
print(f"    systems passing monotonicity + exchange-consistency (2-SAT): {len(surv)}  [{time.time()-t0:.0f}s]")
for s in surv:
    print("     ", " ".join("".join(map(str, t)) for t in s))
rev = tuple(sorted(tuple(sorted(8 - x for x in t)) for t in ten))
assert sorted(surv) == sorted([tuple(sorted(ten)), rev])
# (4) forced signs
for D in positive:
    assert not sat(ten, [lit(D, False)]), D
for D in negative:
    assert not sat(ten, [lit(D, True)]), D
free = [(D, sat(ten, [lit(D, True)]), sat(ten, [lit(D, False)])) for D in branches]
print("(4) forced signs confirmed: + 0168 0258 0267 0348 0357 0456, - 0158 0248 1238; branch four-sets (can be +, can be -):",
      [("".join(map(str, D)), a, b) for D, a, b in free])
# also: the nine-class order of Theorem 1 forces its listed signs under the first test alone?
for D in pos93:
    print("    (9,3) class A alone, first test forces", "".join(map(str, D)), "> 0:", not sat(A9, [lit(D, False)]))

# ---------------------------------------------------------------- (5) lower bound: nine equal radii
import mpmath as mp
text = open(REPO + "/nine.md").read()
blk = re.search(r"```text\n(\s*-?\d{9,}.*?)```", text, re.S).group(1)
c = [Fr(int(x), 10**12) for x in blk.split()]
assert len(c) == 9
nine = [tr(w) for w in "026 035 047 124 136 157 238 458 678".split()]
assert "026,035,047,124,136,157,238,458,678" in text
# linear class: no pair twice
assert len({p for T in nine for p in itertools.combinations(T, 2)}) == 27


def Q(z, T):
    return (sum(z[i] ** 2 for i in T) + sum(z[i] for i in T) ** 2) / 2


from flint import fmpq, fmpq_mat
J = [[(c[i] + sum(c[j] for j in T)) if i in T else Fr(0) for i in range(9)] for T in nine]
Aq = fmpq_mat(9, 9, [fmpq(x.numerator, x.denominator) for r in J for x in r]).inv()
normA = max(sum(abs(Fr(int(Aq[i, j].p), int(Aq[i, j].q))) for j in range(9)) for i in range(9))
err = max(abs(Q(c, T) - 1) for T in nine)
sep = min(abs(a - b) for a, b in itertools.combinations(c, 2))
four = min(abs(sum(q)) for q in itertools.combinations_with_replacement(c, 4))
rho = Fr(1, 10**10)
print(f"(5) |A|={float(normA):.4f} |G(c)|={float(err):.3e} sep={float(sep):.4e} four-sum(any repetition)={float(four):.4e}")
assert normA < 14 and err < Fr(2, 10**12) and min(sep, four) > Fr(3, 1000)
assert 12 * normA * rho < 1 and normA * err + 12 * normA * rho * rho < rho
mp.mp.dps = 60
t = mp.mpf(1) / 30
Z = [mp.mpf(v.numerator) / v.denominator for v in c]
for it in range(50):
    Fv = [sum(mp.log(mp.cosh(t * (Z[i] + Z[j]))) for i, j in itertools.combinations(T, 2)) - mp.log(1 + t * t) for T in nine]
    Jm = [[t * sum(mp.tanh(t * (Z[i] + Z[j])) for j in T if j != i) if i in T else mp.mpf(0) for i in range(9)] for T in nine]
    st = mp.lu_solve(mp.matrix(Jm), mp.matrix(Fv))
    for i in range(9):
        Z[i] -= st[i]
    if max(abs(s) for s in st) < mp.mpf(10) ** (-52):
        break
P = [(mp.exp(t * z), mp.exp(-t * z)) for z in Z]


def R2(p, q, r):
    ax, ay, bx, by, cx, cy = q[0] - p[0], q[1] - p[1], r[0] - p[0], r[1] - p[1], r[0] - q[0], r[1] - q[1]
    cr = ax * by - ay * bx
    return (ax * ax + ay * ay) * (bx * bx + by * by) * (cx * cx + cy * cy) / (4 * cr * cr)


vals = {T: R2(P[T[0]], P[T[1]], P[T[2]]) for T in triples}
target = 2 * (1 + t * t)
hits = [T for T in triples if abs(vals[T] / target - 1) < mp.mpf(10) ** (-40)]
others = min(abs(vals[T] / target - 1) for T in triples if T not in hits)
order = sorted(range(9), key=lambda i: Z[i])
print(f"    t=1/30: triangles with R^2=2(1+t^2) to 40 digits: {len(hits)} (listed: {sorted(hits) == sorted(nine)}), "
      f"closest other triangle differs relatively by {mp.nstr(others, 3)}; max listed deviation {mp.nstr(max(abs(vals[T]/target-1) for T in nine), 3)}")
foursum = min(abs(sum(Z[i] for i in D)) for D in fours)
print(f"    min |four-sum of distinct labels| = {mp.nstr(foursum, 4)} (no four concyclic), labels distinct: {len(set(mp.nstr(z, 30) for z in Z)) == 9}")
assert len(hits) == 9 and sorted(hits) == sorted(nine)
# relabel by rank and compare with the unique survivor pattern of Theorem 2's proof (it has ten triples; ours has nine)
rank = {lab: r for r, lab in enumerate(order)}
ranked = sorted(tuple(sorted(rank[i] for i in T)) for T in nine)
print("    the nine triples in rank order:", " ".join("".join(map(str, T)) for T in ranked), "| passes first test:", sat(ranked))
print("ALL NINE.MD CHECKS PASSED")
