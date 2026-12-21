#!/usr/bin/env python3
"""Exact projective dimension of the families of proper components:
 (i) cubics from |ab|=|ce|, (ii) quintics from parallel bases, (iii) conics from translated bases."""
import sympy as sp
from sympy import Rational as R
import random

x, y = sp.symbols('x y')
a1, a2, b1, b2, c1, c2, t, lam, t1, t2 = sp.symbols('a1 a2 b1 b2 c1 c2 t lam t1 t2')

def Q(a): return (x-a[0])**2+(y-a[1])**2
def A(a, b): return (b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0])
def Dot(a, b): return (a[0]-x)*(b[0]-x)+(a[1]-y)*(b[1]-y)
def len2(a, b): return (a[0]-b[0])**2+(a[1]-b[1])**2

def coeff_vector(poly, deg):
    P = sp.Poly(sp.expand(poly), x, y)
    return [P.coeff_monomial(x**i*y**j) for i in range(deg+1) for j in range(deg+1-i)]

def proj_rank(coeffs, params, pt):
    J = sp.Matrix([[sp.diff(cf, p) for p in params] for cf in coeffs]).subs(pt)
    c = sp.Matrix(coeffs).subs(pt)
    rJ = J.rank()
    rJc = J.row_join(c).rank()
    return rJ, rJc, rJc-1

random.seed(3)
def rpt(params):
    return {p: R(random.randint(-12, 12), random.randint(1, 5)) for p in params}

a, b, c = (a1, a2), (b1, b2), (c1, c2)

# (i) equal lengths: e = c + Rot(b-a), rational rotation parameter t (clear the denominator 1+t^2)
co, si = (1-t**2), 2*t           # times (1+t^2)
v = (b1-a1, b2-a2)
den = 1+t**2
e = (c1+(co*v[0]-si*v[1])/den, c2+(si*v[0]+co*v[1])/den)
for sign in (1, -1):
    cubic = sp.together(Dot(a, b)*A(c, e)-sign*Dot(c, e)*A(a, b))
    cubic = sp.expand(sp.numer(cubic))     # clear the constant denominator (depends only on t)
    coeffs = coeff_vector(cubic, 3)
    params = [a1, a2, b1, b2, c1, c2, t]
    for k in range(3):
        pt = rpt(params)
        print("equal lengths, sign", sign, " rank J, rank [J|c], projective dim of image:", proj_rank(coeffs, params, pt))

# (ii) parallel bases: e = c + lam (b-a); affine F has degree 5.
e = (c1+lam*(b1-a1), c2+lam*(b2-a2))
F = sp.expand(Q(a)*Q(b)*A(c, e)**2*len2(a, b)-Q(c)*Q(e)*A(a, b)**2*len2(c, e))
print("parallel: total degree of F:", sp.Poly(F, x, y).total_degree())
# remove the common factor len2(a,b) (A(c,e) = lam*det(b-a, X-c), len2(c,e) = lam^2 len2(a,b))
F2 = sp.cancel(F/(lam**2*len2(a, b)))
F2 = sp.expand(F2)
coeffs = coeff_vector(F2, 5)
params = [a1, a2, b1, b2, c1, c2, lam]
for k in range(3):
    pt = rpt(params)
    print("parallel bases quintic: rank J, rank [J|c], projective dim:", proj_rank(coeffs, params, pt))

# (iii) translated bases: c = a+t, e = b+t : conic factor
tt = (t1, t2)
cT = (a1+t1, a2+t2); eT = (b1+t1, b2+t2)
for sign in (1, -1):
    g = sp.expand(Dot(a, b)*A(cT, eT)-sign*Dot(cT, eT)*A(a, b))
    P = sp.Poly(g, x, y)
    print("translated, sign", sign, "degree", P.total_degree())
    coeffs = coeff_vector(g, P.total_degree())
    params = [a1, a2, b1, b2, t1, t2]
    for k in range(2):
        pt = rpt(params)
        print("   rank J, rank [J|c], projective dim:", proj_rank(coeffs, params, pt))

# (iv) the full sextic family: 8 parameters
e1, e2 = sp.symbols('e1 e2')
e = (e1, e2)
F = sp.expand(Q(a)*Q(b)*A(c, e)**2*len2(a, b)-Q(c)*Q(e)*A(a, b)**2*len2(c, e))
coeffs = coeff_vector(F, 6)
params = [a1, a2, b1, b2, c1, c2, e1, e2]
pt = rpt(params)
print("generic sextic: rank J, rank [J|c], projective dim:", proj_rank(coeffs, params, pt))
