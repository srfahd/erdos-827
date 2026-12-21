#!/usr/bin/env python3
"""Second referee: joint first and second sign tests (nine.md section 1) on the labelled covers
found by thm1.cpp.  Own DPLL; nothing imported from the repository."""
import sys, itertools
sys.setrecursionlimit(10000)
labels = range(9)
fours = list(itertools.combinations(labels, 4))
var = {D: n + 1 for n, D in enumerate(fours)}


def clauses_for(classes, strong):
    cl = []
    for D in fours:
        for k, x in enumerate(D):
            if x < 8 and x + 1 not in D:
                D2 = tuple(sorted(D[:k] + (x + 1,) + D[k + 1:]))
                cl.append((-var[D], var[D2]))
    for A in classes:
        q = {}
        for t in A:
            for i in t:
                for j in labels:
                    if j in t:
                        continue
                    u = tuple(sorted((set(t) - {i}) | {j}))
                    assert u not in A
                    l = var[tuple(sorted(t + (j,)))] * (1 if i < j else -1)
                    if u in q:
                        if q[u] != l:
                            cl.append((-l, q[u])); cl.append((l, -q[u]))
                    else:
                        q[u] = l
        if strong:
            for D in fours:
                for i, j in itertools.combinations(D, 2):      # i < j
                    u = tuple(x for x in D if x != j)
                    v = tuple(x for x in D if x != i)
                    if u in q and v in q:
                        p = var[D]
                        cl.append((-p, -q[u], q[v]))
                        cl.append((p, -q[v], q[u]))
    return cl


def dpll(cl, assign):
    assign = dict(assign)
    while True:
        changed = False
        rest = []
        for c in cl:
            sat = False; free = []
            for l in c:
                v = assign.get(abs(l))
                if v is None:
                    free.append(l)
                elif (l > 0) == v:
                    sat = True; break
            if sat:
                continue
            if not free:
                return None
            if len(free) == 1:
                assign[abs(free[0])] = free[0] > 0; changed = True
            else:
                rest.append(tuple(free))
        cl = rest
        if not changed:
            break
    if not cl:
        return assign
    l = cl[0][0]
    for val in (True, False):
        a = dict(assign); a[abs(l)] = (l > 0) == val
        r = dpll(cl, a)
        if r is not None:
            return r
    return None


def satisfiable(classes, strong, units=()):
    return dpll(clauses_for(classes, strong) + [(u,) for u in units], {}) is not None


covers = []
for line in open(sys.argv[1]):
    if line.startswith("COVER"):
        parts = [p.strip() for p in line.split("|")[1:]]
        covers.append([[tuple(int(c) for c in w) for w in p.split()] for p in parts])
print("covers read:", len(covers))
surv2 = []
for cv in covers:
    sizes = tuple(len(c) for c in cv)
    f1 = satisfiable(cv, False)
    f2 = satisfiable(cv, True) if f1 else False
    print(sizes, " | ".join(" ".join("".join(map(str, t)) for t in c) for c in cv), "first:", f1, "second:", f2)
    if f2:
        surv2.append(cv)
A = [tuple(int(c) for c in w) for w in "015 024 078 123 168 267 348 357 456".split()]
B = [tuple(int(c) for c in w) for w in "036 147 258".split()]
rev = lambda cls: sorted(tuple(sorted(8 - x for x in t)) for t in cls)
assert sorted(map(lambda cv: (sorted(cv[0]), sorted(cv[1])), surv2)) == sorted([(sorted(A), sorted(B)), (rev(A), rev(B))])
print("survivors of both tests: exactly the displayed (9,3) order and its reversal")
for w, sgn in [("0168", 1), ("0267", 1), ("0348", 1), ("0357", 1), ("0456", 1), ("1258", -1)]:
    D = tuple(int(c) for c in w)
    forced_weak = not satisfiable([A, B], False, [-sgn * var[D]])
    forced_strong = not satisfiable([A, B], True, [-sgn * var[D]])
    print(f"   sign of {w} forced to {'+' if sgn > 0 else '-'}: first test {forced_weak}, with second test {forced_strong}")
    assert forced_strong
# the (6,6) remark of the note: first test forces 2357 > 0 on the displayed pair
C1 = [tuple(int(c) for c in w) for w in "014 078 123 257 368 456".split()]
C2 = [tuple(int(c) for c in w) for w in "026 035 158 167 248 347".split()]
print("   (6,6) displayed pair: first test satisfiable", satisfiable([C1, C2], False), "; forces 2357>0:",
      not satisfiable([C1, C2], False, [-var[(2, 3, 5, 7)]]), "; second test satisfiable", satisfiable([C1, C2], True))
