"""Optimised packing exponent / m / lower-bound coefficient for: classical KL (level 0), one-row, full level 1,
level 2 of the Ten-Advances hierarchy.  coefficient(m) = (6/e)^{3/2}/(2 sqrt(pi) m^4)."""
from math import log2, sqrt, pi, e
import random
from scipy.optimize import minimize
import numpy as np

lam_star = 0.5*log2(2*pi/e)
def Hs(u): return (1+u)*log2(1+u) - (u*log2(u) if u > 0 else 0.0)
def Ainv(x): return (sqrt(1+4*x)-1)/2
def q_of_x(x): return sqrt(x/(1+4*x))
def exponent(xs, ys):
    G = 0.0
    for l, xl in enumerate(xs):
        num = 1.0
        for ym in ys: num *= (xl-ym)
        den = 1.0
        for j, xj in enumerate(xs):
            if j != l: den *= (xl-xj)
        G += num/den*q_of_x(xl)
    P = sum(Hs(Ainv(x)) for x in xs) - sum(Hs(Ainv(y)) for y in ys)
    return 0.5*log2(2/(1-2*G)) - P, 2*G, P

def coeff(m): return (6/e)**1.5/(2*sqrt(pi)*m**4)

def param_to_tuple(z, r, last_zero=False):
    # z: 2r+1 (or 2r if last_zero) reals -> positive gaps -> decreasing interlacing sequence
    gaps = np.exp(z)
    seq = np.cumsum(gaps[::-1])[::-1]          # decreasing positive
    if last_zero:
        seq = list(seq) + [0.0]
    xs = list(seq[0::2]); ys = list(seq[1::2])
    return xs, ys

def optimise(r, last_zero=False, tries=60, seed=0):
    rng = random.Random(seed)
    best = (-1, None)
    nvar = 2*r+1 - (1 if last_zero else 0)
    for t in range(tries):
        z0 = np.array([rng.uniform(-4, 1) for _ in range(nvar)])
        def f(z):
            if np.any(np.abs(z) > 12): return 10.0
            xs, ys = param_to_tuple(z, r, last_zero)
            try:
                val = exponent(xs, ys)
            except (ZeroDivisionError, ValueError):
                return 10.0
            if not np.isfinite(val[0]) or val[1] >= 1 or val[0] > lam_star + 1e-6: return 10.0
            return -val[0]
        try:
            res = minimize(f, z0, method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-14, maxiter=20000))
        except Exception as ex:
            continue
        if -res.fun > best[0]:
            best = (-res.fun, res.x)
    xs, ys = param_to_tuple(best[1], r, last_zero)
    G, s, P = exponent(xs, ys)
    m = 2**(1-G)
    return G, s, P, m, coeff(m), [Ainv(x) for x in xs], [Ainv(y) for y in ys]

for name, r, lz in [("classical KL (level 0)", 0, False), ("one-row (level 1 with a_2=0)", 1, True),
                    ("full level 1", 1, False), ("level 2", 2, False), ("level 3", 3, False)]:
    G, s, P, m, c, a, b = optimise(r, lz)
    print(f"{name:30s}: exponent={G:.8f} (deficit {lam_star-G:.2e}) at s=2Gamma={s:.5f}, Phi={P:.5f}, "
          f"m=A*sqrt(2-2s)={m:.8f}, coefficient={c:.8f}\n      a={np.round(a,5)}, b={np.round(b,5)}")
print(f"limit: exponent={lam_star:.8f}, m0={2**(1-lam_star):.8f}, coefficient={coeff(2**(1-lam_star)):.8f}")
