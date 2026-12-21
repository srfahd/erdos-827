#!/usr/bin/env python3
"""Numerical attempt to BREAK the first-jet separation lemma used in neighbors.md section 2:

  H(x,y,p) squarefree, J = (p-free factors) * lc_p * disc_p.  Two graph arcs y=f(x), y=g(x)
  over [x0,x1] with f=g at both ends, both avoiding J=0 in the plane and both with lifts
  (x, f, f') avoiding H=0, must lie in the same sector (same number of real p-roots of
  H(x,y,.) below the slope at a common point).

We sample random H of p-degree 2 or 3 with polynomial coefficients in (x,y) and random cubic
graphs through two fixed points, test the hypotheses on a fine grid with exact rationals at
the endpoints, and look for a violation of the conclusion.  We also record how often the
conclusion fails when the J-test is dropped (it must fail sometimes: that is the
'projection' example of the repo script), to confirm the search has teeth."""
import random
from fractions import Fraction as Fr
import sympy as sp

x, y, p = sp.symbols('x y p')
random.seed(12345)


def rand_poly_xy(deg, scale=3):
    expr = 0
    for i in range(deg + 1):
        for j in range(deg + 1 - i):
            expr += sp.Rational(random.randint(-scale, scale)) * x**i * y**j
    return expr


def sector_index(Hx, xv, yv, slope):
    """number of real roots in p of H(xv,yv,p) that are < slope"""
    poly = sp.Poly(Hx.subs({x: xv, y: yv}), p)
    roots = sp.real_roots(poly)
    return sum(1 for r in roots if sp.N(r) < slope), len(roots)


def test_once(pdeg, use_J=True):
    coeffs = [rand_poly_xy(1) for _ in range(pdeg + 1)]
    if coeffs[-1] == 0:
        return None
    H = sum(c * p**i for i, c in enumerate(coeffs))
    lc = coeffs[-1]
    disc = sp.discriminant(sp.Poly(H, p)) if pdeg >= 2 else sp.Integer(1)
    if disc == 0:
        return None
    Hf = sp.lambdify((x, y, p), H, 'math')
    lcf = sp.lambdify((x, y), lc, 'math')
    df = sp.lambdify((x, y), disc, 'math')
    # two cubic graphs through (0,0) and (1,0):  f = x(x-1)(a+bx)
    out = []
    for _ in range(40):
        a1, b1, a2, b2 = [random.uniform(-3, 3) for _ in range(4)]
        f = lambda t, a=a1, b=b1: t * (t - 1) * (a + b * t)
        fp = lambda t, a=a1, b=b1: (2 * t - 1) * (a + b * t) + t * (t - 1) * b
        g = lambda t, a=a2, b=b2: t * (t - 1) * (a + b * t)
        gp = lambda t, a=a2, b=b2: (2 * t - 1) * (a + b * t) + t * (t - 1) * b
        ok = True
        n = 400
        sH = [None, None]
        sJ = [[None, None], [None, None]]
        for k in range(n + 1):
            t = k / n
            for idx, (F, Fp) in enumerate(((f, fp), (g, gp))):
                hv = Hf(t, F(t), Fp(t))
                if hv == 0 or (sH[idx] is not None and (hv > 0) != sH[idx]):
                    ok = False
                sH[idx] = hv > 0
                if use_J:
                    for jdx, val in enumerate((lcf(t, F(t)), df(t, F(t)))):
                        if val == 0 or (sJ[idx][jdx] is not None and (val > 0) != sJ[idx][jdx]):
                            ok = False
                        sJ[idx][jdx] = val > 0
            if not ok:
                break
        if not ok:
            continue
        # both arcs satisfy the hypotheses (on the sampling grid); compare sectors at x=0
        i1, n1 = sector_index(H, 0, 0, fp(0))
        i2, n2 = sector_index(H, 0, 0, gp(0))
        out.append(i1 == i2)
    return out


for use_J in (True, False):
    tested = 0
    fails = 0
    for pdeg in (1, 2, 3):
        for _ in range(60):
            res = test_once(pdeg, use_J)
            if res is None:
                continue
            tested += len(res)
            fails += sum(1 for r in res if not r)
    print("use_J=%s: admissible pairs tested %d, different-sector pairs %d" % (use_J, tested, fails))
