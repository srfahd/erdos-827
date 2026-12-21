#!/usr/bin/env python3
"""Rational controls for curvature.md. No certificate of the asymptotic proof."""
from fractions import Fraction as Q
from itertools import product, combinations


def exponents():
    # The checks of affine inequalities over the rectangle use its vertices.
    for a,b in product([Q(87,100), Q(102,100)], [Q(7,4), Q(14,5)]):
        h = (24*a-3*b)/55
        k = (b-3*h)/8
        cost = b+h
        assert h > 0 and k > 0 and b >= a
        assert 2*a < cost
        assert cost == 3*a-4*h+5*k == 3*b/2-h/2-4*k
        assert cost == (24*a+52*b)/55
        assert cost < 4*a/9+17*b/18
        print("log_n r,w", a, b, "T,K", h, k, "incidence cost", cost)
    d = Q(67,209)
    v = 4*d-1
    s0 = d/3
    w = 4-4*d
    assert (24+52*w-3*s0)/55 == 3 and v == Q(59,209)
    assert Q(7,4) < w-7*s0 < w < Q(14,5)
    assert 1-s0 > Q(87,100)
    assert Q(7,4) < w-d and (24+52*(w-d))/55 < 3
    assert Q(52,55)/2-Q(3,55) == Q(23,55)
    assert Q(52,55)/6-Q(3,55) == Q(17,165)
    for s,j in ((7,0),(6,1),(5,2)):
        cost = s - (Q(5*s-4,2)-1-j)*v
        print("smaller components",s,j,"cost",cost)
        assert cost < 3
    gamma = 2-3*d
    assert gamma == Q(217,209)
    assert gamma/5 < Q(1,4)
    assert 5/gamma == Q(1045,217) < Q(1025,212)
    print("gamma", gamma, "upper exponent", 5/gamma)

def determinants():
    # p(x)=x+i*x^2, q(x)=x^2+i*x^3. Determinants over Z[i].
    def p(x):
        return x,x*x

    def q(x):
        return x*x,x**3

    def difference(u,v):
        return u[0]-v[0],u[1]-v[1]

    def multiply(u,v):
        return u[0]*v[0]-u[1]*v[1],u[0]*v[1]+u[1]*v[0]

    tested = 0
    for a,b,c in combinations(range(-32,33),3):
        value = difference(multiply(difference(p(b),p(a)),difference(q(c),q(a))),
                           multiply(difference(q(b),q(a)),difference(p(c),p(a))))
        scale = (b-a)*(c-b)*(c-a)
        assert value == (scale*(1-a*b-b*c-a*c),scale*(a+b+c))
        assert value != (0,0)
        tested += 1
    print("complex tangent determinants",tested)


if __name__ == "__main__":
    exponents()
    determinants()
