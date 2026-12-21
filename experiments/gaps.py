#!/usr/bin/env python3
"""Exact exponent checks and a finite conic test for separated clusters."""
from fractions import Fraction as F
from itertools import combinations


def check(ok, label):
    if not ok:
        raise AssertionError(label)


def exponents():
    # Powers of n below are measured in units of a, 0 < a < 1/100.
    h, r = F(1, 1000), F(1, 10**6)
    K, J = 10**12, 10**8
    eta, gamma, beta = F(83, 205), F(212, 205), F(43, 205)
    # Smaller powers of rho are larger quantities.  n^-5 >= rho^(1/2).
    check(3+F(1, 2) < 5 < 7 < 10 and 2000-10 > 1000, "Base and slab")
    check(100-3*6 > 50 and 10+F(200, 3) < 100 and
          F(200, 3)-10 > 50, "Quadratic tests")
    low, rich = F(9, 10), F(3, 10)
    check(10**10-10*J > 10 > 2 and r*J > 8, "Strip enlargement")
    check(5*r-low*rich < -h/3 and 3*r-h/2 < -h/3 < -h/4, "Rich pairs")
    check(r*J/2 > 8 and 1-r > low and h-r > h/2, "Height cells")
    # D / K^(J+1) = K^9, and theta = tau_i^2.
    check(K**9 > 5 and 20*K > 2000 and K > 4*10**10, "Width scales")
    check(8 < (100-r)*F(11, 16), "Record range for N >= n^(1-a*r-o(1))")
    gain = beta*h/4
    check(min(6*eta-2, (eta-rich)*low, beta*(1-r)) > gain, "Case I")
    check(1000 > 900 and 900//2-10 >= 440 > 7, "Graph perturbation")
    check(min(eta-4*h, beta*(1-2*h), beta*h) > beta*r, "Case II")
    check(gain-gamma*r > beta*r > 0 and gamma+beta*r/100 < F(5, 4),
          "Selection")
    print("Gains in N^6/E over gamma in units of a", gain-gamma*r, beta*r)


def sub(p, q):
    return tuple(x-y for x, y in zip(p, q))


def norm2(v):
    return sum(x*x for x in v)


def cross(u, v):
    x, y, z = u
    a, b, c = v
    return y*c-z*b, z*a-x*c, x*b-y*a


def lift(x):
    return x, x*x, x*x+x**4


def geometric():
    # Four two-label clusters on a parabola. Only local geometry is tested.
    # The finite gap rho^200 is much smaller in exponent than the theorem's D.
    rho = F(1, 2**30)
    step, error = rho**202, rho**100
    pts = [lift(F(i, 16)+j*step) for i in range(1, 5) for j in range(2)]
    for i, j in combinations(range(len(pts)), 2):
        d = norm2(sub(pts[i], pts[j])[:2])
        check(d < 1 and (d <= error**4 if i//2 == j//2 else d >= rho**2),
              "Cluster separation")
    # Collinear cluster markers become separated in the (x, x²+y²) base.
    markers = [(x, 0, x*x) for x in (F(i, 16) for i in range(1, 5))]
    for a, b, c in combinations(markers, 3):
        normal = cross(sub(b, a), sub(c, a))
        check(normal[2] == 0 and abs(normal[1]) >= 2*rho**5,
              "Projection of collinear markers")
    tested = 0
    for i, j, k in combinations(range(len(pts)), 3):
        if len({i//2, j//2, k//2}) < 3:
            continue
        a, b, c = pts[i], pts[j], pts[k]
        u, v = sub(b, a), sub(c, a)
        area = cross(u, v)[2]
        check(abs(area) >= 2*rho**5, "Base area")
        # Translate the lift so its first label is zero.
        U, V = u[:2], v[:2]
        w = cross((*U, norm2(U)), (*V, norm2(V)))
        prod = norm2(U)*norm2(V)*norm2(sub(U, V))
        check(norm2(w[:2]) == prod, "Horizontal cross product identity")
        four_r2 = prod/(area*area)

        def conic(p, q):
            normal = cross(sub(p, a), sub(q, a))
            d = -sum(x*y for x, y in zip(normal, a))
            return norm2(normal[:2])-4*d*normal[2]-four_r2*normal[2]**2

        check(conic(b, c) == 0, "True radius")
        # Freeze the planar bases at the first representatives of the clusters.
        B, C = pts[j-j%2][:2], pts[k-k%2][:2]
        check(max(norm2(sub(B, b[:2])), norm2(sub(C, c[:2]))) <= error**4,
              "Base errors")
        vals = [conic((*B, b[2]+sign*error), (*C, c[2])) for sign in (-1, 1)]
        check(vals[0]*vals[1] < 0, "Nearby zero on a height segment")
        tested += 1
    check(tested == 32, "Triple enumeration")
    print("Separated-cluster conic checks", tested)


if __name__ == "__main__":
    exponents()
    geometric()
