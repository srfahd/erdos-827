#!/usr/bin/env python3
"""Second referee: a concrete scale-invariant family showing what the comparison theorem
(triples.md Theorem 1) must handle, and that it is not vacuous for cubics.

Wall H = x^2 t + c x s + e y (Euler operator E).  E is diagonal on monomials:
E[x^k] = (k(k-1) + c k + e) x^k.  For a cubic h with roots x1<x2<x3>0 put f=h/2, g=-h/2.
Then E[f] = E[h]/2, E[g] = -E[h]/2, and f=g exactly at the roots of h.  So if E[h]>0 on
[x1,x3], the two cubic graphs lie on opposite sides of the wall on an interval containing
three common points.  By the dilation symmetry x -> mu x the same holds at every scale.
"""
import sympy as sp

x = sp.symbols('x')


def E(poly, c, e):
    return sp.expand(x**2*sp.diff(poly, x, 2) + c*x*sp.diff(poly, x) + e*poly)


def positive_on(poly, lo, hi):
    P = sp.Poly(poly, x)
    n = P.count_roots(lo, hi)
    return n == 0 and P.eval(lo) > 0


found = None
for c, e in [(100, 10**4), (100, 12000), (120, 12000), (90, 9000), (80, 10**4), (100, 8000)]:
    for r2 in [sp.Rational(k, 100) for k in range(1005, 1100, 5)]:
        h = (x - 10)*(x - r2)*(x - 11)
        Eh = E(h, c, e)
        if positive_on(Eh, sp.Rational(10), sp.Rational(11)):
            # margin
            vals = [Eh.subs(x, sp.Rational(1000 + i, 100)) for i in range(0, 101)]
            found = (c, e, r2, min(vals), max(vals))
            print("E[h]>0 on [10,11]: c=%s e=%s middle root=%s  min=%s max=%s" % (
                c, e, r2, float(min(vals)), float(max(vals))))
if found is None:
    print("no example in this small grid")
else:
    c, e, r2 = found[0], found[1], found[2]
    h = (x - 10)*(x - r2)*(x - 11)
    f, g = h/2, -h/2
    Ef, Eg = E(f, c, e), E(g, c, e)
    print("example wall: x^2 t + %s x s + %s y ; f = h/2, g = -h/2, h roots 10, %s, 11" % (c, e, r2))
    print("  E[f] > 0 on [10,11]:", positive_on(Ef, sp.Rational(10), sp.Rational(11)),
          "  E[g] < 0 on [10,11]:", positive_on(-Eg, sp.Rational(10), sp.Rational(11)))
    # where are the 'definable points' of f?  inflection, critical points, roots of E[f]
    infl = sp.solve(sp.diff(f, x, 2), x)
    crit = [sp.N(v) for v in sp.real_roots(sp.Poly(sp.diff(f, x), x))]
    wallx = [sp.N(v) for v in sp.real_roots(sp.Poly(Ef, x))]
    print("  inflection of f:", [sp.N(v) for v in infl], " critical points:", crit, " wall crossings of f:", wallx)
