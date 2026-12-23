"""Finite and symbolic checks for the two recovery directions.

Run via uv run --no-project --python 3.13 --with sympy==1.14.0 python -B -O experiments/paired_recovery.py
"""
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from random import Random

from sympy import cancel, diff, discriminant, symbols
from cube import check, radius2, certify_position


def symmetric():
    rng = Random(827)
    for n in (6, 12, 24):
        pts = []
        for _ in range(n//2):
            x, y = (rng.randrange(-10**5, 10**5) for _ in range(2))
            pts += [(x, y), (-x, -y)]
        X, Y = (11, 37), (-11, -37)
        certify_position(pts+[X, Y])
        records = set()
        for i, j in combinations(range(n), 2):
            if i ^ 1 == j:
                continue
            k, l = i ^ 1, j ^ 1
            check(len({i, j, k, l}) == 4, "disjoint")
            check(radius2(X, pts[i], pts[j]) == radius2(Y, pts[k], pts[l]),
                  "central symmetry")
            records.add(((i, j), tuple(sorted([k, l]))))
        check(len(records) == comb(n, 2)-n//2, "record count")
        print(f"Central symmetry: {n} input points, {len(records)} ordered records.")


def margins():
    alpha, deg = Q(1, 4)+Q(1, 10000), Q(47, 140)
    check(6-5*alpha == Q(47495, 10000), "energy lower bound")
    check(alpha/deg < Q(746, 1000) < Q(748, 1000), "polynomial cover")
    check(4+Q(748, 1000) == 2+Q(2748, 1000) < 6-5*alpha, "peeling")
    check(6**4 == 1296 and 10**8 == 100000000 and comb(10, 4) == 210, "degrees")

    for gamma, lam in [(Q(1, 98), Q(1, 3000)), (Q(1, 300), Q(1, 1200))]:
        for h in (1, 2):
            f = 6-2*h
            kappa = 1-2*lam-4*gamma
            size = Q(23, 8)-2*lam-3*gamma if h == 1 else kappa
            codegrees = [1+Q(7, 8)+gamma, 1, 0, 0] if h == 1 else [0, 0]
            check(size-codegrees[0] >= kappa > Q(95, 100), "packing")
            for j, bound in enumerate(codegrees[:-1], start=1):
                check(bound < size*(1-Q(j, f)), "variance")
            seed = Q(9, 32)+lam/2+3*gamma/4 if h == 1 else Q(1, 2)+lam+2*gamma
            check(1-size/f == seed and f*4*h == 16, "sample cost")
    print("Both sets of exponents and the global peeling margins passed.")


def algebra():
    z, w, a, b, c, d = symbols("z w a b c d")
    t, u, r, h = symbols("t u r h")
    # Endpoint isotropic coordinates (a,c), (b,d).
    A, B = (z-a)/(z-b), (w-d)/(w-c)
    num = (z-a)*(w-c)*(z-b)*(w-d)
    det_square = -((z-a)*(w-d)-(z-b)*(w-c))**2/4

    def g(s):
        return -4*s/(s-1)**2

    check(cancel(num/det_square-g(A*B)) == 0, "isotropic identity")
    check(cancel(diff(g(t), t)-4*(t+1)/(t-1)**3) == 0, "critical value")
    check(g(t).subs(t, -1) == 1, "length test")

    poly = u**2+(4*h/g(t)-2)*u+1
    check(cancel((g(t)-h*g(u))*(u-1)**2/g(t)-poly) == 0, "quadratic")
    check(cancel(discriminant(poly, u)-16*h*(h-g(t))/g(t)**2) == 0, "discriminant")
    check(cancel(discriminant(h*(t-1)**2+4*t, t)-16*(1-h)) == 0, "simple zeros")
    # r and 1/r are the two roots. Compare the projective linear maps.
    def place(s):
        return d*(z-a)-c*s*(z-b), (z-a)-s*(z-b)

    n1, d1 = place(r)
    n2, d2 = place(1/r)
    check(cancel((A*B).subs(w, n1/d1)-r) == 0, "first place")
    check(cancel((A*B).subs(w, n2/d2)-1/r) == 0, "second place")
    expected = (z-a)*(z-b)*(d-c)*(r-1/r)
    check(cancel(n1*d2-n2*d1-expected) == 0, "base recovery")
    for x, y in ((a, c), (b, d)):
        check(cancel((n1/d1).subs(z, x)-y) == 0, "paired coordinates")
    print("The squared-diameter identity, critical value and two branch functions passed.")


if __name__ == "__main__":
    margins()
    symmetric()
    algebra()
