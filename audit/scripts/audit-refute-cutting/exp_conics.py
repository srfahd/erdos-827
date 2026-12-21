#!/usr/bin/env python3
"""Conic branches  y = alpha + beta x + sigma*sqrt(q(x)),  q quadratic and positive on the
domain (ellipse / hyperbola arcs, regular graph branches of irreducible conics), against
the walls  y''-c,  y''+lam^2 y,  y''-y'^2,  (y''+lam^2 y)(y''-c).
Search for bad windows (three common points, different sign vectors of the wall factors,
no wall point in between) by dense sampling + bisection."""
import math, sys
import numpy as np

rng = np.random.default_rng(31415)
R = 3.0
GRID = np.linspace(-R, R, 6001)

def make_conic():
    while True:
        al, be = rng.normal(size=2) * np.array([1.0, 0.5])
        sg = 1.0 if rng.random() < 0.5 else -1.0
        ga, de, ep = rng.normal() * 1.0, rng.normal() * 1.0, rng.normal() * 3.0
        q = ga * GRID ** 2 + de * GRID + ep
        if q.min() > 0.05 and abs(ga) > 1e-3 and abs(de * de - 4 * ga * ep) > 1e-3:
            return (al, be, sg, ga, de, ep)

def jets(c, x):
    al, be, sg, ga, de, ep = c
    q = ga * x * x + de * x + ep
    q1 = 2 * ga * x + de
    rt = np.sqrt(q)
    y = al + be * x + sg * rt
    s = be + sg * q1 / (2 * rt)
    t = sg * (4 * ga * q - q1 * q1) / (4 * q * rt)
    return y, s, t

WALLS = {
    "y''-0.3": lambda x, y, s, t: [t - 0.3],
    "y''+4y": lambda x, y, s, t: [t + 4 * y],
    "y''+25y": lambda x, y, s, t: [t + 25 * y],
    "y''-y'^2": lambda x, y, s, t: [t - s * s],
    "y''+9y-y'^2": lambda x, y, s, t: [t + 9 * y - s * s],
    "(y''+9y)(y''-0.3)": lambda x, y, s, t: [t + 9 * y, t - 0.3],
    "x^2y''+4y": lambda x, y, s, t: [x * x * t + 4 * y],
}

def sign_changes(v):
    sgn = np.sign(v)
    idx = np.where(sgn[:-1] * sgn[1:] < 0)[0]
    return idx

def run(ncurves):
    curves = [make_conic() for _ in range(ncurves)]
    J = [jets(c, GRID) for c in curves]
    out = {}
    for name, H in WALLS.items():
        facs = [H(GRID, *J[i]) for i in range(ncurves)]
        triples = bad = 0
        for i in range(ncurves):
            for j in range(i + 1, ncurves):
                d = J[i][0] - J[j][0]
                idx = sign_changes(d)
                if idx.size < 3:
                    continue
                for k in range(idx.size - 2):
                    a, b = idx[k], idx[k + 2] + 1
                    triples += 1
                    ok = True
                    lab = []
                    for fl in (facs[i], facs[j]):
                        l = []
                        for comp in fl:
                            seg = np.sign(comp[a:b + 1])
                            if np.any(seg != seg[0]) or seg[0] == 0:
                                ok = False
                            l.append(seg[0])
                        lab.append(tuple(l))
                    if ok and lab[0] != lab[1]:
                        bad += 1
        out[name] = (triples, bad)
    return out

if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    res = run(n)
    npairs = n * (n - 1) // 2
    print(f"{n} random conic branches on [-{R},{R}], {npairs} pairs")
    for name, (tr, bad) in res.items():
        print(f"  wall {name:22s}: triples of consecutive common points = {tr:6d}, bad windows = {bad}")
