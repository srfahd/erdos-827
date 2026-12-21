#!/usr/bin/env python3
"""Adversarial family for the oscillator wall H = y'' + y.
Curves  f = a + b*T_D(x-c),  T_D = degree-D Taylor polynomial of cos.
Then f''+f = a + b*(-1)^(D/2) (x-c)^D / D!  (tiny near c): the sign of a decides the
component near c, and f - g ~ (a-a') + B cos(x-gamma) has three zeros in a window whose
position gamma is determined jointly by (b,c,b',c').  This is the most 'window-moving'
bounded-degree family for this wall that we know.  We measure how many cuts per curve are
forced (LP lower bound) and how many suffice (greedy), for growing samples and degrees."""
import sys, math
import numpy as np
from numpy.polynomial import Polynomial as P
from lib_cut import X, bad_windows, summarize

rng = np.random.default_rng(827)
H = lambda x, y, s, t: [t + y]

def T(D):
    return P([(-1) ** (k // 2) / math.factorial(k) if k % 2 == 0 else 0.0 for k in range(D + 1)])

def family(n, D, cspread, same_b=False):
    Tp = T(D)
    out = []
    for i in range(n):
        sgn = 1 if i % 2 == 0 else -1          # half super (a>0), half sub (a<0)
        a = sgn * rng.uniform(0.02, 0.3)
        b = 1.0 + (0.0 if same_b else rng.uniform(-0.5, 0.5))
        c = rng.uniform(-cspread, cspread)
        out.append(a + b * Tp(X - c))
    return out

if __name__ == '__main__':
    sizes = [int(a) for a in sys.argv[1:]] or [40, 80, 160]
    for D, R in [(6, 6.0), (10, 9.0), (14, 12.0)]:
        for cspread in [0.3, 1.5]:
            print(f"== cosine-like family, degree {D}, centres in [-{cspread},{cspread}], domain [-{R},{R}]")
            for n in sizes:
                curves = family(n, D, cspread)
                pairs = [(i, j) for i in range(0, n, 2) for j in range(1, n, 2)]
                w = bad_windows(curves, H, -R, R, pairs=pairs)
                summarize(w, n, tag=f"  n={n}"); sys.stdout.flush()
