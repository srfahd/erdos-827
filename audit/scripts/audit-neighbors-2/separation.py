#!/usr/bin/env python3
"""Second referee: attack on the separation lemma of neighbors.md section 2 (exact arithmetic).

Claim under test.  H(x,y,p) squarefree, H = H0(x,y) * H1(x,y,p) (H0 = p-free factors),
J = H0 * lc_p(H1) * disc_p(H1).  Let f,g be two different polynomial graphs with
f(xu)=g(xu), f(xv)=g(xv), xu<xv, such that on [xu,xv]
   J(x,f(x)) != 0, J(x,g(x)) != 0, H(x,f,f') != 0, H(x,g,g') != 0.
Then the two lifts lie in the same sector (same number of real p-roots of H1 below the
slope at the common points), in particular H has the same sign on both lifts.

All tests are exact: root counting on closed intervals uses Sturm sequences (sympy count_roots)
on polynomials with rational coefficients.
"""
import random
import sys
from fractions import Fraction as Fr

import sympy as sp

x, y, p = sp.symbols('x y p')


def rand_poly(vars_, deg, rng, density=0.7, cmax=3):
    """random integer polynomial of total degree <= deg in the given variables"""
    expr = 0
    def rec(i, rem, mon):
        nonlocal expr
        if i == len(vars_):
            if rng.random() < density:
                c = rng.randint(-cmax, cmax)
                expr += c * mon
            return
        for e in range(rem + 1):
            rec(i + 1, rem - e, mon * vars_[i] ** e)
    rec(0, deg, sp.Integer(1))
    return sp.expand(expr)


def make_H(rng):
    """returns (H, H1, J) or None"""
    b = rng.choice([1, 2, 2, 3, 3, 4])
    H1 = rand_poly([x, y, p], b, rng)
    if H1 == 0 or sp.degree(H1, p) < 1:
        return None
    H0 = sp.Integer(1)
    if rng.random() < 0.3:
        H0 = rand_poly([x, y], rng.choice([1, 2]), rng)
        if H0 == 0 or H0.is_number:
            H0 = sp.Integer(1)
    # squarefreeness of H1 in p over Q(x,y): discriminant non-zero
    P1 = sp.Poly(H1, p)
    lc = P1.LC()
    if P1.degree() >= 2:
        disc = sp.discriminant(H1, p)
        if sp.expand(disc) == 0:
            return None
    else:
        disc = sp.Integer(1)
    # remove p-free content from H1 into H0 (so that H1 has no p-free factor)
    cont = sp.gcd_list([sp.expand(c) for c in P1.all_coeffs()])
    if not sp.sympify(cont).is_number:
        return None  # keep things simple: skip non-primitive H1
    J = sp.expand(H0 * lc * disc)
    if J == 0:
        return None
    return sp.expand(H0 * H1), H1, J


def make_pair(rng):
    xu = Fr(rng.randint(-6, 6), rng.randint(1, 4))
    xv = xu + Fr(rng.randint(1, 8), rng.randint(2, 8))
    yu = Fr(rng.randint(-6, 6), rng.randint(1, 4))
    yv = Fr(rng.randint(-6, 6), rng.randint(1, 4))
    xu, xv, yu, yv = map(lambda q: sp.Rational(q.numerator, q.denominator), (xu, xv, yu, yv))
    line = yu + (yv - yu) / (xv - xu) * (x - xu)
    def bump():
        d = rng.choice([0, 1, 2])
        phi = sum(sp.Rational(rng.randint(-8, 8), rng.randint(1, 4)) * x ** i for i in range(d + 1))
        return sp.expand(line + (x - xu) * (x - xv) * phi)
    f = bump()
    g = bump()
    if sp.expand(f - g) == 0:
        return None
    return xu, xv, yu, yv, f, g


def no_root_closed(expr, a, b):
    """True iff the univariate polynomial expr(x) has no real root in [a,b]; None if expr == 0"""
    expr = sp.expand(expr)
    if expr == 0:
        return None
    P = sp.Poly(expr, x)
    if P.degree() == 0:
        return True
    return P.count_roots(a, b) == 0


def sector_index(H1, x0, y0, slope):
    """number of real roots of H1(x0,y0,.) that are < slope (slope is assumed not a root)"""
    q = sp.Poly(sp.expand(H1.subs({x: x0, y: y0})), p)
    if q.degree() <= 0:
        return 0
    return q.count_roots(-sp.oo, slope)


def run(seed, trials):
    rng = random.Random(seed)
    stats = dict(tried=0, admissible=0, viol_sign=0, viol_sector=0,
                 noJ_admissible=0, noJ_viol=0, extra_crossings=0)
    examples = []
    while stats['tried'] < trials:
        HH = make_H(rng)
        if HH is None:
            continue
        H, H1, J = HH
        # several curve pairs per H
        for _ in range(6):
            pr = make_pair(rng)
            if pr is None:
                continue
            xu, xv, yu, yv, f, g = pr
            stats['tried'] += 1
            fp, gp = sp.diff(f, x), sp.diff(g, x)
            Hf = H.subs({y: f, p: fp})
            Hg = H.subs({y: g, p: gp})
            okH = no_root_closed(Hf, xu, xv) and no_root_closed(Hg, xu, xv)
            if not okH:
                continue
            sf = sp.sign(Hf.subs(x, xu))
            sg = sp.sign(Hg.subs(x, xu))
            okJ = no_root_closed(J.subs(y, f), xu, xv) and no_root_closed(J.subs(y, g), xu, xv)
            # control group: only the H condition
            stats['noJ_admissible'] += 1
            if sf != sg:
                stats['noJ_viol'] += 1
            if not okJ:
                continue
            stats['admissible'] += 1
            # number of common points in the open interval (for information)
            if sp.Poly(sp.expand(f - g), x).count_roots(xu, xv) > 2:
                stats['extra_crossings'] += 1
            if sf != sg:
                stats['viol_sign'] += 1
                examples.append(('sign', H, f, g, xu, xv))
            for (x0, y0) in ((xu, yu), (xv, yv)):
                i_f = sector_index(H1, x0, y0, fp.subs(x, x0))
                i_g = sector_index(H1, x0, y0, gp.subs(x, x0))
                if i_f != i_g:
                    stats['viol_sector'] += 1
                    examples.append(('sector', H, f, g, xu, xv))
    return stats, examples


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 827
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 6000
    stats, ex = run(seed, trials)
    print("seed", seed, stats)
    for e in ex[:5]:
        print("VIOLATION", e)
