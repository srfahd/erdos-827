#!/usr/bin/env python3
"""Exact controls for triples.md, not a verification of the limit argument."""
from fractions import Fraction as Q
from math import comb
from itertools import product


def oscillator():
    # f = (x^3-x)^2 - 1/1000, g=0. Six crossings with the
    # second jet on one side of the oscillator wall and g on it.
    def poly(x):
        return (x**3-x)**2-Q(1,1000)

    abscissae = [Q(i, 2) for i in range(-3,4)]
    assert all(poly(x)*poly(y)<0 for x,y in zip(abscissae,abscissae[1:]))
    # f'' + 1000 f on [-3/2,3/2], in the monomial basis.
    coeff = [1,0,976,0,-1970,0,1000]
    # Convert to Bernstein basis on each interval and use positivity.
    lower = []
    step = Q(1,100)
    for i in range(-150,150):
        x = i*step
        local = [sum(a*comb(m,j)*x**(m-j)*step**j
                     for m,a in enumerate(coeff) if m >= j) for j in range(7)]
        bernstein = [sum(local[j]*Q(comb(k,j),comb(6,j)) for j in range(k+1))
                     for k in range(7)]
        lower.append(min(bernstein))
    assert min(lower)>0
    print("uncut oscillator, six crossings, certified lower bound", min(lower))


def slopes():
    total = 0
    for p0,r0,den in product(range(-18,19),range(1,30),range(1,9)):
        if not p0:
            continue
        p = Q(p0,den)
        ratio = (1+Q(r0,4))**den
        # The exact main term t*b in the last secant estimate.
        value = (1+Q(r0,4))**p0
        b = p*(1-value/ratio)/(1-value)
        if p > 0:
            assert b+1 >= min(1,p)
        else:
            assert b*ratio+1 <= p < 0
        total += 1
    print("signed secant tests", total)


if __name__ == "__main__":
    oscillator()
    slopes()
