"""Referee spot check of the family numerics with an independent exact integer implementation."""
import sys, time, random, itertools
from fractions import Fraction as Fr
from math import gcd, lcm, comb
from collections import defaultdict, Counter


def to_int(pts):
    L = 1
    for x, y in pts:
        L = lcm(L, Fr(x).denominator, Fr(y).denominator)
    return [(int(Fr(x)*L), int(Fr(y)*L)) for x, y in pts]


def stats_int(pts):
    P = to_int(pts)
    n = len(P)
    PE = 0; E4u = 0; E5u = 0
    glob = Counter(); hist = Counter()
    coll = 0
    for x in range(n):
        px, py = P[x]
        rel = [(P[a][0]-px, P[a][1]-py) for a in range(n)]
        n2 = [u*u+v*v for u, v in rel]
        cl = defaultdict(list)
        for a in range(n):
            if a == x: continue
            ax, ay = rel[a]; A = n2[a]
            for b in range(a+1, n):
                if b == x: continue
                bx, by = rel[b]
                cr = ax*by - ay*bx
                if cr == 0:
                    coll += 1; continue
                num = A*n2[b]*((ax-bx)**2 + (ay-by)**2)
                den = 4*cr*cr
                g = gcd(num, den)
                key = (num//g, den//g)
                cl[key].append((a, b))
                if x < a: glob[key] += 1
        for key, lst in cl.items():
            m = len(lst); PE += m*m; hist[m] += 1
            if m >= 2:
                for u, v in itertools.combinations(lst, 2):
                    if u[0] in v or u[1] in v: E4u += 1
                    else: E5u += 1
    Q = sum(v*v for v in glob.values())
    return dict(n=n, coll=coll, PE=PE, E4u=E4u, E5u=E5u, Q=Q, distinct=len(glob), hist=dict(sorted(hist.items())),
                maxT=max(glob.values()))


def hyp(params):
    pts = []
    for t in params:
        t = Fr(t)
        pts.append((t, 1/t)); pts.append((-t, -1/t))
    return pts


def shell(d, N):
    r = int(N**0.5) + 1
    return [v for v in itertools.product(range(-r, r+1), repeat=d) if sum(c*c for c in v) == N]


GEN4 = [[Fr(1), Fr(3, 7), Fr(5, 11), Fr(-13, 19)], [Fr(2, 13), Fr(1), Fr(-7, 17), Fr(23, 29)]]
GEN3 = [[Fr(1), Fr(3, 7), Fr(5, 11)], [Fr(2, 13), Fr(1), Fr(-7, 17)]]


def proj(vs, M):
    return [(sum(M[0][i]*v[i] for i in range(len(v))), sum(M[1][i]*v[i] for i in range(len(v)))) for v in vs]


def ellipse(m, antipodal):
    den = 10*m
    pts = []
    for k in range(1, m+1):
        s = Fr(k, den)
        p = (2*(1-s*s)/(1+s*s), 2*s/(1+s*s))
        pts.append(p)
        if antipodal: pts.append((-p[0], -p[1]))
    return pts


if __name__ == "__main__":
    jobs = [
        ("hyp antipodal t=+-2^k, k=1..60 [report: PE=3320520 E4u=828360 E5u=410640 Q=2204240]", hyp([Fr(2)**k for k in range(1, 61)])),
        ("hyp antipodal t=+-(2..61) [report: same numbers]", hyp(range(2, 62))),
        ("hyp antipodal t=+-(3/2)^k [report: same numbers]", hyp([Fr(3, 2)**k for k in range(1, 61)])),
        ("parabola (k,k^2) n=120 [report: PE=842538 E4u=0 E5u=9 Q=280896]", [(Fr(k), Fr(k*k)) for k in range(1, 121)]),
        ("cubic (k,k^3) n=120 [report: all trivial]", [(Fr(k), Fr(k**3)) for k in range(1, 121)]),
        ("ellipse antipodal m=60 [report: PE=856680 E4u=7080 E5u=0 Q=561680]", ellipse(60, True)),
        ("shell Z^4 N=9 proj n=104 [report: PE=613752 E4u=33720 E5u=0 Q=582576]", proj(shell(4, 9), GEN4)),
        ("shell Z^3 N=101 proj n=168 [report: PE=2421048 E4u=46200 E5u=0 Q=1700592]", proj(shell(3, 101), GEN3)),
    ]
    sel = sys.argv[1:] or None
    for i, (name, pts) in enumerate(jobs):
        if sel and str(i) not in sel: continue
        pts = list(dict.fromkeys(pts))
        t0 = time.time()
        s = stats_int(pts)
        n = s["n"]
        print(name); print("   ", s, "[%.1fs]" % (time.time()-t0), flush=True)
