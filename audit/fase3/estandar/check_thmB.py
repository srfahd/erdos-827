"""Random test of the explicit rule of Theorem B (notes-01) for the wall t + y - 1 = 0.

Graphs: random polynomials of degree <= deg on [-X, X].
Rule A: cut at zeros of u_f = f'' + f - 1 only.
Rule B: Rule A + zeros of f - 1.
A triple = three consecutive zeros x1<x2<x3 of f-g with no cut of f or g in [x1,x3]
and sign(u_f) != sign(u_g) on that interval.
Expected: Rule A leaves triples, Rule B leaves none (Theorem A/B).
"""
import random
import mpmath as mp

mp.mp.dps = 30
X = 9.0


def padd(p, q):
    n = max(len(p), len(q))
    p = p + [0.0] * (n - len(p)); q = q + [0.0] * (n - len(q))
    return [a + b for a, b in zip(p, q)]


def pder(p):
    return [i * p[i] for i in range(1, len(p))] or [0.0]


def pval(p, x):
    r = 0.0
    for c in reversed(p):
        r = r * x + c
    return r


def real_roots(p, lo=-X, hi=X):
    p = list(p)
    while p and abs(p[-1]) < 1e-14:
        p.pop()
    if len(p) <= 1:
        return []
    try:
        rts = mp.polyroots([mp.mpf(c) for c in reversed(p)], maxsteps=200, extraprec=60)
    except mp.libmp.libhyper.NoConvergence:
        return None
    out = sorted(float(r.real) for r in rts if abs(r.imag) < 1e-9 * (1 + abs(r.real)))
    return [r for r in out if lo < r < hi]


def u_of(f):
    return padd(padd(pder(pder(f)), f), [-1.0])


def run(trials, deg, seed):
    rng = random.Random(seed)
    stats = dict(pairs=0, triples_difflabel_ruleA=0, triples_difflabel_ruleB=0, triples_all=0)
    worst = None
    for _ in range(trials):
        fs = []
        for _g in range(2):
            p = [1.0 + rng.uniform(-1.5, 1.5)] + [rng.uniform(-1, 1) * rng.choice([1, 3, 6]) ** (-j)
                                                    for j in range(1, deg + 1)]
            fs.append(p)
        f, g = fs
        h = padd(f, [-c for c in g])
        zh = real_roots(h)
        if zh is None or len(zh) < 3:
            continue
        uf, ug = u_of(f), u_of(g)
        cutsA = (real_roots(uf) or []) + (real_roots(ug) or [])
        cutsB = cutsA + (real_roots(padd(f, [-1.0])) or []) + (real_roots(padd(g, [-1.0])) or [])
        stats['pairs'] += 1
        for i in range(len(zh) - 2):
            a, b = zh[i], zh[i + 2]
            stats['triples_all'] += 1
            if any(a <= c <= b for c in cutsA):
                continue
            m = 0.5 * (a + b)
            if (pval(uf, m) > 0) == (pval(ug, m) > 0):
                continue
            stats['triples_difflabel_ruleA'] += 1
            if any(a <= c <= b for c in cutsB):
                continue
            stats['triples_difflabel_ruleB'] += 1
            worst = (f, g, zh[i:i + 3])
    return stats, worst


if __name__ == '__main__':
    for deg in (3, 4, 5, 6):
        st, worst = run(6000, deg, seed=100 + deg)
        print('deg', deg, st)
        if worst:
            print('  SURVIVOR under rule B:', worst)
