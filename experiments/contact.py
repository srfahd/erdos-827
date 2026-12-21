#!/usr/bin/env python3
"""Rational checks for contact.md. No floating point arithmetic."""
from fractions import Fraction as Q
from itertools import combinations, product
from collections import defaultdict


def powers():
    rho, global_w = Q(59, 205), Q(556, 205)
    r, w = Q(183, 205), Q(402, 205)
    assert (8-global_w)/18 > rho
    assert (8*r-w)/18 == rho
    assert w+Q(154, 205) == global_w
    assert Q(87, 100) < r <= 1 and Q(7, 4) < w < global_w < Q(14, 5)
    for r,w in product([Q(87,100), Q(102,100)], [Q(7,4), Q(14,5)]):
        t = (8*r-w)/18
        k = r - Q(5,2)*t
        assert t > 0 and k >= t/6 and w == 8*k+2*t
        assert w+t == 4*r/9+17*w/18
        # The identities are affine in the log of mu.
        for m in [Q(0), -3*t, -6*k]:
            T, K = t+m/3, k+m/6
            assert w+T == 2*r-2*T+6*K == 3*w/2+m-4*K
            h = T
            if K <= 0 and h >= 0:
                assert 2*(r+h+w)/3+4*m/9 <= w+T
                assert 3*w/2+m <= w+T
        for h in [Q(0),t]:
            assert 4*(r+h/2)/9 + 5*h/3 + 17*(w-2*h)/18 == w+t
            assert 2*(r+h/2)/3 + h + 2*(w-2*h)/3 <= w+t
    print("contact exponents checked")


def leaf(f, x):
    # Quadratic graph a*x^2+b*x+c, with three successive local walls.
    a,b,c = f
    y, s = a*x*x+b*x+c, 2*a*x+b
    first = s - 1
    second = s + (1 if first > 0 else -1)*x
    # The last wall in slope space is s^2=2, with three sectors.
    # Record the sector rather than only its sign.
    assert first and second and s*s != 2
    return (first > 0, second > 0, (s > 0)-(s < 0) if s*s > 2 else 0)


def cut_free(f, x, z):
    a,b,c = f
    l,r = sorted([2*a*x+b,2*a*z+b])
    if l <= 1 <= r:
        return False
    sign = 1 if l > 1 else -1
    if ((2*a+sign)*x+b)*((2*a+sign)*z+b) <= 0:
        return False
    return (l > 0 and l*l > 2) or (r < 0 and r*r > 2) or max(l*l,r*r) < 2

def graph_test():
    seen = defaultdict(set)
    uncut = defaultdict(set)
    retained = 0
    for i,j in combinations(range(-7,8), 2):
        x,z = Q(i,5), Q(j,5)
        for slope,a in product(range(-6,7), range(-9,10)):
            if not a:
                continue
            # y = slope*x + a*(x-x0)*(x-x1) through this fixed pair.
            b,c = slope-a*(x+z), a*x*z
            f = a,b,c
            key = ((x,slope*x), (z,slope*z))
            assert all(a*u*u+b*u+c == v for u,v in key)
            if (2*a*x+b-1)*((2*a+1)*x+b)*((2*a-1)*x+b):
                uncut[key].add(leaf(f,x))
            if cut_free(f, x, z):
                assert leaf(f,x) == leaf(f,z)
                seen[key].add(leaf(f,x))
                retained += 1
    assert max(map(len,seen.values())) == 1
    assert retained > len(seen)
    ambiguous = sum(len(labels)>1 for labels in uncut.values())
    assert ambiguous > 0
    print("retained arcs", retained, "pairs", len(seen),
          "ambiguous start labels without cuts", ambiguous)


if __name__ == "__main__":
    powers()
    graph_test()
