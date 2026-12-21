"""Exact identities and explicitly numerical convergence tests for frequency.md and barrier.md."""

from fractions import Fraction
from itertools import product
from math import e, exp, lgamma, log, pi, sqrt, factorial

import sympy as sp


def identities():
    b, j, s, r, u, v, t = sp.symbols("b j s r u v t", positive=True)
    z = (u*u+v*v-t*t)/(2*u*v)
    factorized = t*t/(u*v)*(1-(u-v)**2/t**2)*((u+v)**2-t*t)/(4*u*v)
    assert sp.cancel(1-z*z-factorized) == 0
    z1 = z.subs(v, 1)
    gap = 4*u*u*(t*t/u*(1-t*t/4)-(1-z1*z1))
    assert sp.expand(gap-(1-u)*((t*t-1+u)**2+(1-u)*(3*u+u*u))) == 0
    g = sp.exp(-s*r*r/8)/sp.sqrt(s)
    assert sp.simplify(sp.diff(g, s, 2)/g-(r*r/8+1/(2*s))**2-1/(2*s*s)) == 0
    c = r**3*sp.exp(-r*r*s*s/8)/s
    assert sp.simplify(sp.diff(c, r)/c-3/r+r*s*s/4) == 0
    # Ratio of beta integrals for integer b and j.
    def beta(x, y):
        return Fraction(factorial(x-1)*factorial(y-1), factorial(x+y-1))
    for a, n in product(range(2, 33), range(2, 19)):
        q = beta(a+1, 2*n-1)/beta(a, 2*n+1)
        assert q == Fraction(a*(a+2*n), 2*n*(2*n-1))
    print("Spherical factors, tangent, optimum and 527 exact beta ratios passed")


def numerical():
    m = e/2
    r = sqrt(12)/m
    old = (6/e)**1.5/(8*sqrt(pi))
    phi = lambda x: exp(-x*x/8)/(sqrt(2*pi)*x)
    new = r**4*phi(m*r)/4
    assert abs(new-old*64/e**4) < 1e-14
    print(f"Numerical coefficients: shifts {old:.14f}, Fourier {new:.14f}, bounded kernels {4*old:.14f}")
    # Dimension from (d/r²)^d = ak² at the boundary, with log k as real input.
    # Work in units of R when checking the sphere density.
    print("dimension, rms radius divided by D, maximum absolute error on 45 density samples")
    errors = []
    for d in [100, 400, 1600, 6400, 25600, 102400]:
        b, j = d/2, int(sqrt(d))
        log_B = lgamma(b+1)/d-log(pi)/2
        product_radii = exp(2*log_B-2*log(d)/d)
        rms = j*sqrt(b*(b+2*j)/(2*j*(2*j-1)))/(pi*product_radii)
        T = d/r**2
        log_k = (d*log(T)-log(phi(m*r)))/2
        dr = exp(log_k/d)/T
        ratio = (1-1/sqrt(d))/T
        cd = exp(lgamma(b)-lgamma(b-0.5))/sqrt(pi)
        err = 0
        for i, j2, w in product([0, .5, 1], [0, .5, 1], [.5, 1, m, sqrt(2), 3]):
            u, v = sqrt(1-i*ratio**2), sqrt(1-j2*ratio**2)
            t = w*dr
            factor = (1-((u-v)/t)**2)*((u+v)**2-t*t)/(4*u*v)
            density = cd/(d*t)*factor**((d-3)/2)/(u*v)**((d-1)/2)
            err = max(err, abs(density-phi(r*w)))
        errors.append((abs(rms-m), err))
        print(f"{d:6d}   {rms:.7f}   {err:.7g}")
    assert all(x < y for x, y in zip(errors[-1], errors[0]))
    assert errors[-1][0] < .02 and errors[-1][1] < .001


if __name__ == "__main__":
    identities()
    numerical()
