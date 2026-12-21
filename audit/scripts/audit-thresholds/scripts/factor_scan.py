#!/usr/bin/env python3
"""Scan small integer quadruples (a,b,c,e) for reducible comparison sextics
and test the structural claims of incidences.md section 2 that thresholds.md
section 2 relies on:
  * every non-linear, non-circular absolutely irreducible component Gamma
    contains at least one of a,b and at least one of c,e;
  * the degree patterns that actually occur.
Uses python-flint for fast factorisation over Q."""
import itertools
import sys
from collections import Counter

import flint

ctx = flint.fmpq_mpoly_ctx.get(('x', 'y'), 'lex')
x, y = ctx.gens()


def Qf(p):
    return (x - p[0]) ** 2 + (y - p[1]) ** 2


def area2(p, q):
    return (q[0] - p[0]) * (y - p[1]) - (q[1] - p[1]) * (x - p[0])


def sextic(a, b, c, e):
    lab2 = (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2
    lce2 = (e[0] - c[0]) ** 2 + (e[1] - c[1]) ** 2
    return lab2 * Qf(a) * Qf(b) * area2(c, e) ** 2 - lce2 * Qf(c) * Qf(e) * area2(a, b) ** 2


def collinear(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0]) == 0


def ev(poly, p):
    return poly(flint.fmpq(p[0]), flint.fmpq(p[1]))


R = int(sys.argv[1]) if len(sys.argv) > 1 else 4
a, b = (0, 0), (3, 1)
box = [(i, j) for i in range(-R, R + 1) for j in range(-R, R + 1)]
patterns = Counter()
viol = 0
examples = {}
tested = 0
for c, e in itertools.permutations(box, 2):
    if len({a, b, c, e}) < 4:
        continue
    if any(collinear(*t) for t in itertools.combinations([a, b, c, e], 3)):
        continue
    F = sextic(a, b, c, e)
    tested += 1
    fac = F.factor()[1]
    degs = tuple(sorted((f.total_degree(), int(m)) for f, m in fac))
    patterns[degs] += 1
    if len(fac) > 1 or fac[0][1] > 1:
        examples.setdefault(degs, (c, e))
        for f, m in fac:
            d = f.total_degree()
            if d < 2:
                continue
            on_ab = (ev(f, a) == 0) or (ev(f, b) == 0)
            on_ce = (ev(f, c) == 0) or (ev(f, e) == 0)
            # skip circles: x^2+y^2 leading form
            lead = [(mon, cf) for mon, cf in zip(f.monoms(), f.coeffs()) if sum(mon) == d]
            is_circle = d == 2 and dict(lead).get((1, 1), 0) == 0 and dict(lead).get((2, 0)) == dict(lead).get((0, 2))
            if is_circle:
                continue
            if not (on_ab and on_ce):
                viol += 1
                print("VIOLATION", c, e, f)
print("a,b =", a, b, " box radius", R, " quadruples tested:", tested)
for k, v in sorted(patterns.items(), key=lambda kv: -kv[1]):
    print("  factor pattern (deg,mult):", k, " count", v, " e.g. (c,e) =", examples.get(k))
print("violations of 'an endpoint of each base lies on every nonlinear noncircular Q-factor':", viol)
