"""Finite sensitivity and exponent checks for hierarchy.md, Python 3.9+.

These use exact arithmetic. Neither the subsequence argument nor the
asymptotic geometry follows from the examples here.
"""
from fractions import Fraction as Q
from itertools import product


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def cross(x, y):
    return tuple(x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3))


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def scale(a, x):
    return tuple(a*t for t in x)


def norm2(x):
    return dot(x, x)


def check_pencils():
    # Columns of the inverse chart matrix. The first auxiliary coordinate
    # at x vanishes when x is one of the last two columns, a case deliberately
    # included. The projected point y always has first coordinate one.
    count = zero = 0
    for a, b in product((1, 5, 23), (2, 19)):
        c0, c1, c2 = (a, 1, 0), (1, -a, 0), (b, a, 1)
        for u, v in product(map(Q, (-3, 0, 5)), (Q(1, 3), Q(5), Q(-7))):
            y = add(add(c0, scale(u, c1)), scale(v, c2))
            for x in (c1, c2, c0, add(c1, c2), (1, 0, 1), (-1, 3, 4)):
                n = cross(x, y)
                if not norm2(n):
                    continue
                assert dot(c0, n) + u*dot(c1, n) + v*dot(c2, n) == 0
                assert dot(c1, n) or dot(c2, n)
                zero += dot(x, cross(c1, c2)) == 0
                # Express the squared angle derivative two ways. Project
                # onto x-perp and remove the radial part, then compare with
                # the transformed normal formula in section 5.
                r = add(y, scale(-Q(dot(x, y), norm2(x)), x))
                for c in (c1, c2):
                    t = add(c, scale(-Q(dot(x, c), norm2(x)), x))
                    angular = norm2(cross(r, t)) / norm2(r)**2
                    normal = Q(dot(c, n)**2, norm2(n)) / norm2(r)
                    assert angular == normal
                count += 1
    print(count, "pencils including", zero, "zero auxiliary denominators")


def check_margins():
    half = Q(1, 2)
    for B in range(2, 257):
        t0 = Q(5, 8*B**3)**4
        bstar = Q(3, 4) - t0**3/(8192*B**8)
        eta = (3-2*bstar)/(Q(9, 2)-2*bstar)-half
        assert Q(5, 8) <= bstar < Q(3, 4) and 0 < eta < Q(1, 10)
        # Worst allowed ratio mu/m; no need to evaluate the depth d.
        loss = eta/2+eta/10000+eta/100
        assert loss < 3*eta/5
        assert (1-3*eta/5)*(half+eta) > half+eta/4
        assert (half+eta/8)*(2-eta/8) > 1
        assert (half+eta/8)*10*Q(1, 10**6) < Q(1, 1000)
        assert 10*eta/1000000 < eta/2
    # Losses measured in powers of theta. Gaps between resolutions
    # are at least 100000 in these units.
    assert 30 + 2*20 + 2*20 < 200
    assert 50000-20 > 10000 and 10000-50-20 > 2*200
    assert 100000-70 > 2*200 and 100000-5 > 200
    print("Margins passed for B=2,...,256 and the chart losses.")


if __name__ == "__main__":
    check_pencils()
    check_margins()
