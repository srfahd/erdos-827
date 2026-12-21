"""Second referee: an exact example showing Theorem 1 is not vacuous for a nonlinear wall
and that 'cut at the zeros of the graph' (enough for linear homogeneous walls, by Sturm
theory) is NOT enough here.

Wall H = w + y^3 (degree 3).  g = 1 - (1+delta) x^2/2 (parabola), f = g + a (x^2-9/16)(x^2-36/25).
Claim: on J=[-6/5,6/5]: f>0, g>0, H(j2 f) > 0, H(j2 g) < 0, and f=g at x=+-3/4, +-6/5.
"""
import sympy as sp

x = sp.symbols('x')
delta = sp.Rational(1, 100)
a = sp.Rational(13, 10)
g = 1 - (1 + delta) * x**2 / 2
h = a * (x**2 - sp.Rational(9, 16)) * (x**2 - sp.Rational(36, 25))
f = sp.expand(g + h)
Hf = sp.expand(sp.diff(f, x, 2) + f**3)
Hg = sp.expand(sp.diff(g, x, 2) + g**3)
lo, hi = sp.Rational(-6, 5), sp.Rational(6, 5)


def sign_const(expr, lo, hi):
    P = sp.Poly(expr, x)
    return P.count_roots(lo, hi) == 0, sp.sign(P.eval(0))


print("f  no zero on J, sign at 0:", sign_const(f, lo, hi))
print("g  no zero on J, sign at 0:", sign_const(g, lo, hi))
print("H(j2 f) no zero on J, sign:", sign_const(Hf, lo, hi))
print("H(j2 g) no zero on J, sign:", sign_const(Hg, lo, hi))
print("common points of f and g:", sp.Poly(f - g, x).real_roots())
# features of f inside the hull of the common points
print("critical points of f in J:", [r for r in sp.Poly(sp.diff(f, x), x).real_roots() if lo <= r <= hi])
print("inflection points of f in J:", [sp.N(r, 6) for r in sp.Poly(sp.diff(f, x, 2), x).real_roots() if lo <= r <= hi])

# a one-sided variant: all three common points on x>0 with f, g strictly monotone there?
# search a small family h = a (x-r1)(x-r2)(x-r3) q(x) for triples inside (0, sqrt(2)) without critical points of f.
found = []
for r1n in range(2, 9):
    for gap1 in range(2, 7):
        for gap2 in range(2, 7):
            r1 = sp.Rational(r1n, 10)
            r2 = r1 + sp.Rational(gap1, 10)
            r3 = r2 + sp.Rational(gap2, 10)
            if r3 >= sp.Rational(13, 10):
                continue
            for an in (-40, -20, -10, -5, -2, 2, 5, 10, 20, 40):
                aa = sp.Rational(an, 10)
                hh = aa * (x - r1) * (x - r2) * (x - r3)
                ff = sp.expand(g + hh)
                Hff = sp.expand(sp.diff(ff, x, 2) + ff**3)
                ok1, s1 = sign_const(Hff, r1, r3)
                if not ok1 or sp.Poly(Hff, x).eval(r1) <= 0:
                    continue
                okf = sp.Poly(ff, x).count_roots(r1, r3) == 0 and sp.Poly(ff, x).eval(r1) > 0
                okg = sp.Poly(Hg, x).count_roots(r1, r3) == 0 and sp.Poly(Hg, x).eval(r1) < 0
                if okf and okg:
                    ncrit = sp.Poly(sp.diff(ff, x), x).count_roots(r1, r3)
                    ninfl = sp.Poly(sp.diff(ff, x, 2), x).count_roots(r1, r3)
                    found.append((r1, r2, r3, aa, ncrit, ninfl))
print("cubic perturbations of the parabola giving a one-sided triple (r1,r2,r3,a,#crit f,#infl f):")
for t in found[:12]:
    print("  ", t)
print("count:", len(found))
