#!/usr/bin/env python3
"""Referee's independent re-verification of the finite part of nine.md Theorem 1 (labelled approach).

Input: feasible9.txt = all labelled linear classes on ordered labels 0<...<8 passing the single-class
first sign test (produced by nine_thm1_feasible.py).  Since the sign tests are monotone in the classes,
every class of a hypothetical cover is in this list.

For every size list with cost <= 10 that can possibly cover the 84 six-sets we enumerate ALL labelled
covers by pairwise disjoint feasible classes, then apply the joint first test (2-SAT) and the second
test (3-clauses, DPLL).  Expected: the only survivors are the order displayed in nine.md and its reversal.
"""
from itertools import combinations
from collections import Counter, defaultdict
import sys, time
sys.setrecursionlimit(100000)

L = range(9)
triples = list(combinations(L, 3))
tix = {t: i for i, t in enumerate(triples)}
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
ALL = (1 << 84) - 1


def cover(idx):
    once = twice = 0
    for i in idx:
        twice |= once & inside[i]; once |= inside[i]
    return twice


# ---------------- size lists
maxcov = {2: 4, 3: 12, 4: 24, 5: 31, 6: 43, 7: 56, 8: 67, 9: 81, 10: 83, 11: 82}   # verified in nine_audit.py
lists = []
def gen(cost, largest, amount, acc):
    if amount <= 0:
        lists.append(tuple(acc))
    for h in range(2, min(largest, cost + 1) + 1):
        gen(cost - (h - 1), h, amount - maxcov[h], acc + [h])
gen(10, 11, 84, [])
minimal = sorted({l for l in lists if not any(len(m) < len(l) and l[:len(m)] == m for m in lists)})
print("size lists (cost<=10, total maximal coverage>=84), all:", sorted(set(lists)))
assert set(lists) == {(10, 2), (9, 3), (8, 4), (7, 5), (6, 6), (9, 2), (9, 2, 2), (7, 4, 2)}

# ---------------- feasible classes
F = defaultdict(list)
for line in open("feasible9.txt"):
    p = line.split(); F[int(p[0])].append(tuple(int(v) for v in p[2:]))
print("feasible labelled classes by size:", {b: len(v) for b, v in sorted(F.items())})
COV = {b: [cover(c) for c in F[b]] for b in F}
def build_index(covs):
    n = len(covs); nb = (n + 7) // 8
    arrs = [bytearray(nb) for _ in range(84)]
    for c, cv in enumerate(covs):
        while cv:
            low = cv & -cv
            arrs[low.bit_length() - 1][c >> 3] |= 1 << (c & 7)
            cv ^= low
    return [int.from_bytes(a, "little") for a in arrs]
IDX = {b: build_index(COV[b]) for b in F}

# all labelled 2-classes (linear pairs of triples); every 2-class trivially passes the single-class test?
# (not assumed: we take them from the feasible list F[2])
TWO = F[2]; TWOCOV = COV[2]

# ---------------- sign tests
MONO = []
for D in fours:
    for k, x in enumerate(D):
        if x < 8 and (x + 1) not in D:
            D2 = tuple(sorted(D[:k] + (x + 1,) + D[k + 1:]))
            MONO.append((2 * fid[D], 2 * fid[D2]))


def class_lits(idx):
    """dict u -> literal for 'F_u > score', plus list of equivalence pairs (first test)."""
    q = {}; eq = []
    for i in idx:
        t = triples[i]; ts = set(t)
        for a in t:
            for b in L:
                if b in ts: continue
                u = tuple(sorted((ts - {a}) | {b}))
                lit = 2 * fid[tuple(sorted(ts | {b}))] + (0 if a < b else 1)
                if u in q: eq.append((q[u], lit))
                else: q[u] = lit
    return q, eq


def clauses_for(classes, strong):
    cl = [(a ^ 1, b) for a, b in MONO]
    for idx in classes:
        q, eq = class_lits(idx)
        for a, b in eq:
            cl.append((a ^ 1, b)); cl.append((b ^ 1, a))
        if strong:
            for D in fours:
                p = 2 * fid[D]
                for i, j in combinations(D, 2):          # i<j
                    u = tuple(x for x in D if x != j); v = tuple(x for x in D if x != i)
                    if u in q and v in q:
                        cl.append((p ^ 1, q[u] ^ 1, q[v]))       # p & q(u) -> q(v)
                        cl.append((p, q[v] ^ 1, q[u]))           # ~p & q(v) -> q(u)
    return cl


def dpll(clauses, assume=()):
    val = {}
    def assign(lit, trail):
        v = lit >> 1; want = (lit & 1) == 0
        if v in val: return val[v] == want
        val[v] = want; trail.append(v); return True
    def propagate(trail):
        changed = True
        while changed:
            changed = False
            for c in clauses:
                sat_ = False; free = None; nfree = 0
                for lit in c:
                    v = lit >> 1
                    if v in val:
                        if val[v] == ((lit & 1) == 0): sat_ = True; break
                    else:
                        nfree += 1; free = lit
                if sat_: continue
                if nfree == 0: return False
                if nfree == 1:
                    if not assign(free, trail): return False
                    changed = True
        return True
    def solve():
        trail = []
        if not propagate(trail):
            for v in trail: del val[v]
            return False
        # pick an unassigned variable occurring in an unsatisfied clause
        pick = None
        for c in clauses:
            if any((lit >> 1) in val and val[lit >> 1] == ((lit & 1) == 0) for lit in c): continue
            for lit in c:
                if (lit >> 1) not in val: pick = lit; break
            if pick is not None: break
        if pick is None: return True
        for choice in (pick, pick ^ 1):
            t2 = []
            if assign(choice, t2) and solve(): return True
            for v in t2: del val[v]
        for v in trail: del val[v]
        return False
    tr = []
    for a in assume:
        if not assign(a, tr): return False
    return solve()


def passes(classes):
    if not dpll(clauses_for(classes, False)): return 0
    if not dpll(clauses_for(classes, True)): return 1
    return 2


stats = Counter(); survivors = []
def consider(classes, tag):
    sets = [set(c) for c in classes]
    for a, b in combinations(sets, 2):
        if a & b: return
    stats[(tag, "covers")] += 1
    r = passes(classes)
    if r >= 1: stats[(tag, "pass first")] += 1
    if r == 2:
        stats[(tag, "pass second")] += 1
        survivors.append((tag, classes))


def partners(m, b):
    """indices into F[b] of classes covering all six-sets of mask m (bitset intersection)"""
    idx = IDX[b]
    acc = -1
    while m:
        low = m & -m
        acc &= idx[low.bit_length() - 1]
        if acc == 0: return []
        m ^= low
    if acc == -1: return list(range(len(F[b])))
    out = []
    data = acc.to_bytes((len(F[b]) + 7) // 8 + 1, "little")
    for pos, byte in enumerate(data):
        if byte:
            for bit in range(8):
                if byte >> bit & 1: out.append(pos * 8 + bit)
    return out


t0 = time.time()
for (h, k) in [(9, 3), (8, 4), (7, 5), (6, 6)]:
    for ai, A in enumerate(F[h]):
        m = ALL & ~COV[h][ai]
        if m.bit_count() > maxcov[k]: continue
        for bi in partners(m, k):
            if h == k and bi < ai: continue
            consider((A, F[k][int(bi)]), (h, k))
    print(f"list {(h,k)} done [{time.time()-t0:.0f}s]", {kk: v for kk, v in stats.items() if kk[0] == (h, k)}, flush=True)
# (10,2), (9,2), (9,2,2)
for h in (10, 9):
    for ai, A in enumerate(F[h]):
        m = ALL & ~COV[h][ai]
        if m == 0:
            stats[((h,), "covers alone")] += 1; survivors.append(((h,), (A,))); continue
        if m.bit_count() <= 4:
            for bi in partners(m, 2):
                consider((A, TWO[int(bi)]), (h, 2))
        if h == 9 and m.bit_count() <= 8:
            first_miss = m & -m
            for bi, B in enumerate(TWO):
                if not (TWOCOV[bi] & first_miss): continue
                rest = m & ~TWOCOV[bi]
                if rest == 0: continue            # already handled as (9,2)
                if rest.bit_count() > 4: continue
                for ci in partners(rest, 2):
                    consider((A, B, TWO[int(ci)]), (9, 2, 2))
    print(f"lists with a {h}-class and 2-classes done [{time.time()-t0:.0f}s]", flush=True)
# (7,4,2)
for ai, A in enumerate(F[7]):
    m = ALL & ~COV[7][ai]
    if m.bit_count() > 28: continue
    for ci, C in enumerate(TWO):
        if TWOCOV[ci] & ~m: continue              # must cover only misses (exact partition forced by 56+24+4=84)
        if TWOCOV[ci].bit_count() != 4: continue
        rest = m & ~TWOCOV[ci]
        for bi in partners(rest, 4):
            consider((A, F[4][int(bi)], C), (7, 4, 2))
print(f"list (7,4,2) done [{time.time()-t0:.0f}s]", flush=True)
print("statistics:", dict(stats))
show = lambda c: " ".join("".join(map(str, triples[i])) for i in c)
print("survivors of both tests:", len(survivors))
for tag, classes in survivors:
    print("  ", tag, " | ".join(show(c) for c in classes))

word = lambda w: tuple(int(ch) for ch in w)
ordA = tuple(sorted(tix[word(w)] for w in "015 024 078 123 168 267 348 357 456".split()))
ordB = tuple(sorted(tix[word(w)] for w in "036 147 258".split()))
revc = lambda c: tuple(sorted(tix[tuple(sorted(8 - i for i in triples[j]))] for j in c))
expected = {(ordA, ordB), (revc(ordA), revc(ordB))}
got = {tuple(tuple(sorted(c)) for c in classes) for tag, classes in survivors}
assert got == expected, "survivors differ from nine.md"
print("survivors are exactly the order displayed in nine.md and its reversal")
# forced signs used in section 3 of nine.md
cl = clauses_for((ordA, ordB), True)
for w in "0168 0267 0348 0357 0456".split():
    assert not dpll(cl, [2 * fid[word(w)] + 1]), w
assert not dpll(cl, [2 * fid[word("1258")]])
print("forced signs 0168,0267,0348,0357,0456 > 0 and 1258 < 0 confirmed")
# the identity for 2(w34 - w08)
tot = Counter()
def score(u, d):
    for p in combinations(sorted(u), 2): tot[p] += d
for wd, d in [("057 047", 1), ("128 127", 1), ("157 147", 1), ("258 248", 2),
              ("024 357", 1), ("267 168", 1), ("348 015", 1), ("348 078", 1), ("147 258", 2)]:
    u, v = (word(x) for x in wd.split()); score(u, d); score(v, -d)
for i, j, k, l in [(0, 1, 7, 8), (0, 4, 1, 2), (1, 2, 6, 8), (3, 6, 7, 8), (3, 7, 5, 8)]:
    assert i < j and k < l and len({i, j, k, l}) == 4
    for a, b, s in ((i, k, 1), (j, l, 1), (i, l, -1), (j, k, -1)): tot[tuple(sorted((a, b)))] += s
assert {p: c for p, c in tot.items() if c} == {(3, 4): 2, (0, 8): -2}
print("identity 2(w34-w08) = [positive terms] + [class equalities] confirmed")
