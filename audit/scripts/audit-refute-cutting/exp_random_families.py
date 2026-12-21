#!/usr/bin/env python3
"""Experiment (1) of the hunt: families of polynomial graphs (cubics, quartics, quintics;
random, translates, dilates, pencils through common points) against simple walls H.
For growing samples we list all bad windows (three common points, jets in different
components, no wall point in between) and compute
  * a greedy hitting set of cuts (upper bound on cuts needed), and
  * LP lower bounds on the total number of cuts and on the max number per curve.
If Theorem 1 were false for one of these configurations we would expect the LP lower
bound on the number of cuts per curve to keep growing with the sample size."""
import sys, math
import numpy as np
from numpy.polynomial import Polynomial as P
from lib_cut import X, bad_windows, summarize

rng = np.random.default_rng(20261221)

# ---------------- walls -----------------------------------------------------
def osc(lam):
    return lambda x, y, s, t: [t + lam * lam * y]
def conv(c):
    return lambda x, y, s, t: [t - c]
def riccati():
    return lambda x, y, s, t: [t - s * s]
def osc_ric(lam):
    return lambda x, y, s, t: [t + lam * lam * y - s * s]
def duffing(lam):
    return lambda x, y, s, t: [t + lam * lam * y * y * y]
def product(lam, c):
    return lambda x, y, s, t: [t + lam * lam * y, t - c]
def euler(kappa):
    return lambda x, y, s, t: [x * x * t + kappa * y]
def airy(lam):
    return lambda x, y, s, t: [t + lam * lam * x * y]
def damped(lam, mu):
    return lambda x, y, s, t: [t + mu * s + lam * lam * y]
def vdp(lam):
    return lambda x, y, s, t: [t + (y * y - 1) * s + lam * lam * y]

# ---------------- families --------------------------------------------------
def taylor_random(n, deg, scale=1.0):
    """random polynomials sum c_k x^k/k!  (derivatives comparable to values)"""
    out = []
    for _ in range(n):
        c = rng.normal(size=deg + 1) * scale
        out.append(P([c[k] / math.factorial(k) for k in range(deg + 1)]))
    return out

def translates(n, base, span, vshift=0.0):
    out = []
    for _ in range(n):
        a = rng.uniform(-span, span)
        b = rng.normal() * vshift
        out.append(base(X - a) + b)
    return out

def dilates(n, base, lo=0.5, hi=2.0, amp=True):
    out = []
    for _ in range(n):
        c = math.exp(rng.uniform(math.log(lo), math.log(hi)))
        a = math.exp(rng.normal() * 0.5) * (1 if rng.random() < 0.5 else -1) if amp else 1.0
        out.append(a * base(X * c))
    return out

def pencil(n, base, nodes, deg_extra=1):
    """curves base + q(x)*r(x), q vanishing at the common nodes: all pass through the
    same len(nodes) points of the base graph"""
    q = P([1.0])
    for z in nodes:
        q = q * (X - z)
    out = []
    for _ in range(n):
        r = P(rng.normal(size=deg_extra + 1))
        out.append(base + q * r)
    return out

def run(tag, H, make, sizes, lo, hi):
    print("==", tag, " domain", (lo, hi))
    res = []
    for n in sizes:
        curves = make(n)
        w = bad_windows(curves, H, lo, hi)
        res.append(summarize(w, len(curves), tag=f"  n={n}"))
    return res

if __name__ == '__main__':
    sizes = [40, 80, 160, 320]
    if len(sys.argv) > 1:
        sizes = [int(a) for a in sys.argv[1:]]
    base4 = P([0.3, 0.0, -1.0 / 2, 0.0, 1.0 / 24]) * 2 + 1.0     # ~ 1 + 2 cos-like quartic
    base6 = P([1.0, 0, -1 / 2, 0, 1 / 24, 0, -1 / 720]) * 2 + 0.5
    # trivially separating wall: convex vs concave -> there must be NO bad windows at all
    run("H=y''-c (c=0.3), random quartics", conv(0.3), lambda n: taylor_random(n, 4), sizes[:2], -4, 4)
    run("H=y''-y'^2, random quartics", riccati(), lambda n: taylor_random(n, 4), sizes[:3], -4, 4)
    run("H=y''+y, random cubics (h cubic: no bad window possible)", osc(1.0),
        lambda n: taylor_random(n, 3), sizes[:2], -6, 6)
    run("H=y''+y, random quartics", osc(1.0), lambda n: taylor_random(n, 4), sizes, -6, 6)
    run("H=y''+y, random quintics", osc(1.0), lambda n: taylor_random(n, 5), sizes, -6, 6)
    run("H=y''+y, random sextics", osc(1.0), lambda n: taylor_random(n, 6), sizes, -6, 6)
    run("H=y''+y, translates of a quartic (+vertical shifts)", osc(1.0),
        lambda n: translates(n, base4, 3.0, 0.5), sizes, -8, 8)
    run("H=y''+y, translates of a sextic (+vertical shifts)", osc(1.0),
        lambda n: translates(n, base6, 3.0, 0.5), sizes, -8, 8)
    run("H=y''+y, dilates a*q(cx) of a quartic", osc(1.0), lambda n: dilates(n, base4), sizes, -8, 8)
    run("H=y''+y, pencil of quintics through 3 common points", osc(1.0),
        lambda n: pencil(n, P([0.2]), [-2.0, 0.3, 2.4], 2), sizes, -6, 6)
    run("H=y''+y, pencil of sextics through 4 common points", osc(1.0),
        lambda n: pencil(n, P([0.2, 0.1]), [-2.5, -0.5, 1.0, 2.6], 2), sizes, -6, 6)
    run("H=y''+0.4y'+y (damped), random quintics", damped(1.0, 0.4),
        lambda n: taylor_random(n, 5), sizes, -6, 6)
    run("H=y''+y-y'^2, random quartics", osc_ric(1.0), lambda n: taylor_random(n, 4), sizes, -5, 5)
    run("H=y''+y^3 (Duffing), random quartics", duffing(1.0), lambda n: taylor_random(n, 4, 1.5), sizes, -5, 5)
    run("H=(y''+y)(y''-0.5), random quintics", product(1.0, 0.5), lambda n: taylor_random(n, 5), sizes, -6, 6)
    run("H=x^2y''+4y (Euler, complex exponents), random quartics on [0.2,8]", euler(4.0),
        lambda n: taylor_random(n, 4), sizes, 0.2, 8)
    run("H=x^2y''+0.25y (Euler, double exponent), random quartics on [0.2,8]", euler(0.25),
        lambda n: taylor_random(n, 4), sizes[:2], 0.2, 8)
    run("H=y''+xy (Airy), random quartics on [0,8]", airy(1.0), lambda n: taylor_random(n, 4), sizes, 0.0, 8)
    run("H=y''+(y^2-1)y'+y (van der Pol), random quartics", vdp(1.0),
        lambda n: taylor_random(n, 4), sizes, -5, 5)
