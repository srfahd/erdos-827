#!/usr/bin/env python3
"""Class (5,2) sanity check: on a rectangular hyperbola H centred at 0 the bases (a,b) and (-b,-a)
give equal circumradii from every pivot on H; so a conic can carry ~u^2 quadruples and ~u^3 comparisons."""
import sympy as sp
from sympy import Rational as R
x, y = sp.symbols('x y')
def Q(a): return (x-a[0])**2+(y-a[1])**2
def A(a, b): return (b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0])
def len2(a, b): return (a[0]-b[0])**2+(a[1]-b[1])**2
def F(a, b, c, e): return sp.expand(Q(a)*Q(b)*A(c, e)**2*len2(a, b)-Q(c)*Q(e)*A(a, b)**2*len2(c, e))
def pt(t): return (sp.Integer(t) if isinstance(t, int) else t, 1/sp.Rational(t))
for (s, t) in [(2, 3), (R(1, 2), 5), (-3, R(7, 2)), (4, -R(1, 3))]:
    a, b = pt(s), pt(t)
    c, e = (-b[0], -b[1]), (-a[0], -a[1])
    f = F(a, b, c, e)
    fl = sp.factor_list(f)[1]
    div = sp.rem(sp.Poly(f, x, y), sp.Poly(x*y-1, x, y)).is_zero if False else sp.simplify(sp.Poly(f, x, y).as_expr().subs(y, 1/x)) == 0
    print("a,b =", a, b, " xy-1 divides F:", div, " factor degrees:", sorted(sp.Poly(g, x, y).total_degree() for g, m in fl for _ in range(m)))
# count for a point set: m points and their antipodes on xy=1
import itertools, fractions
Fr = fractions.Fraction
ts = [Fr(2), Fr(3), Fr(5), Fr(7, 2), Fr(9, 4)]
P = [(t, 1/t) for t in ts]+[(-t, -1/t) for t in ts]
def R2(p, q, r):
    # squared circumradius (exact rational): |pq|^2|qr|^2|rp|^2 / (4 det^2)
    d = (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    l = lambda u, v: (u[0]-v[0])**2+(u[1]-v[1])**2
    return l(p, q)*l(q, r)*l(r, p)/(4*d*d)
from collections import Counter
cnt = Counter(R2(*tr) for tr in itertools.combinations(P, 3))
n = len(P)
print("n =", n, " triangles", sum(cnt.values()), " distinct radii", len(cnt), " multiplicity histogram", Counter(cnt.values()))
