"""Exact tests for quadratic.md and numerical quadrature for radial.md.

The dyadic interval sums use floats. They do not prove a limiting estimate.
"""
from fractions import Fraction as F
from math import e, erf, erfc, exp, expm1, fsum, pi, sqrt
from itertools import combinations, permutations
import sympy as sp


def geometry():
    x, y, a, b = sp.symbols("x y a b")
    def pt(s):
        return sp.Matrix([s, 1/s])
    def R4(t):
        u, v = pt(a)-pt(t), pt(b)-pt(t)
        return u.dot(u)*v.dot(v)*(u-v).dot(u-v)/sp.det(sp.Matrix.hstack(u, v))**2
    assert sp.cancel(R4(x)-(1+x*x*a*a)*(1+x*x*b*b)*(1+a*a*b*b)/(x*a*b)**2)==0
    diff = (1+a*a*b*b)*(x*x-y*y)*((x*y*a*b)**2-1)/(x*y*a*b)**2
    assert sp.cancel(R4(x)-R4(y)-diff)==0
    det = sp.Matrix([[*pt(t), pt(t).dot(pt(t)), 1] for t in (x,y,a,b)]).det(method="domain-ge")
    vand = sp.prod(t-s for s,t in combinations((x,y,a,b),2))
    assert sp.cancel(det*(x*y*a*b)**2/(vand*(x*y*a*b-1))) in (1,-1)
    # Verify the rational angle identity also on complex input.
    points = [sp.Matrix(t) for t in [(2,3), (0,-1), (6,4), (3*sp.I,1)]]
    for X,A,B in permutations(points, 3):
        u,v = A-X,B-X
        def U(w):
            return (w[0]+sp.I*w[1])/(w[0]-sp.I*w[1])
        ratio = U(u)/U(v)
        cross = sp.det(sp.Matrix.hstack(u, v))
        assert cross != 0 and u.dot(u)*v.dot(v)!=0
        assert sp.cancel(ratio + 1/ratio - 2 + 4*cross**2/(u.dot(u)*v.dot(v))) == 0
    print("Hyperbola, circle determinant and 24 angle tests passed.")


def powers():
    b, eta = F(55,100), F(1,100)
    mass, cut = 1+4*eta, F(1,2)-eta
    probability = -F(1,2)+eta/10
    costs = [(3,mass+b), (4,max(2+cut,2*mass)),
             (5,max(3*b+mass,b+2*mass)), (6,2*mass+F(5,2)*b)]
    assert [t for j,t in costs] == [F("1.59"),F("2.49"),F("2.69"),F("3.455")]
    assert all(t+j*probability<1+probability for j,t in costs)
    assert 2*probability+2+cut+2*probability<1+probability
    exps = ((4,3), (5,F(11,3)), (6,F(9,2)))
    assert [t-j*F(7,10) for j,t in exps]==[F(1,5), F(1,6), F(3,10)]
    print("Exact sampling exponents passed.")


def radial():
    r = sqrt(6)
    limit = exp(-r*r/4)/(2*sqrt(pi)*r)
    def mass(x, y):
        u, v = ((s-r*r/2)/(sqrt(2)*r) for s in (x,y))
        if v < 0:
            return (erfc(-v)-erfc(-u))/2
        if u > 0:
            return (erfc(u)-erfc(v))/2
        return (erf(v)-erf(u))/2
    def contribution(i,n):
        a,b = i/n,(i+1)/n
        return mass(a,b)**2/(exp(a)*expm1(1/n))
    prev = 0
    for n in (1, 4, 16, 64, 256, 1024):
        value = fsum(contribution(i,n) for i in range(-16*n,16*n))
        assert prev < value < limit
        print("width",1/n,"truncated coefficient",value*r**4/4)
        prev = value
    assert 0<limit-prev<1e-8
    assert abs(limit*r**4/4-(6/e)**1.5/(8*sqrt(pi)))<1e-14
    print("limiting coefficient",limit*r**4/4)


if __name__ == "__main__":
    geometry()
    powers()
    radial()
