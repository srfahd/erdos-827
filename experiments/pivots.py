"""Finite checks for pivots.md. The exponent identities do not prove incidence bounds."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import prod
from sympy import Poly, Rational, symbols


def exponents():
    d0 = F(66, 205)
    gamma, rho, omega = 2-3*d0, 4*d0-1, 4-4*d0
    assert (gamma, rho, omega) == (F(212, 205), F(59, 205), F(556, 205))
    # Section 1. Independent sampling and deletion, at the ends of the interval.
    gap, eps = F(".03"), F(".002")
    for a in map(F, (".04", ".25")):
        rate = a-1+eps
        energy, pinned = 6-5*a, 5-4*a-gap
        assert 5-5*a < pinned
        assert 3+4*rate < 1+rate and pinned+5*rate < 1+rate
        for j in range(2, 6):
            degree = max((1+energy)/2, pinned-1) if j == 2 else 5-j
            assert degree <= (6-j)*(1-a)-gap
            assert energy+degree+(12-j)*rate < 1+rate
        assert energy+6*rate-(1+rate) == 5*eps
    assert F(1, 4)-3*rho/20 == gamma/5
    # Sections 2-3. All inequalities are affine in eta or independent of it.
    p, beta, h = F(278, 73), F(205, 278), F(205, 54)
    assert beta == 1-1/p and 3-omega*beta == 1
    assert F(7, 9) > beta and d0/54 < (F(17, 18)-beta)/8
    assert 1+F('1.75')*beta > F('2.25') and h > 4*beta
    assert -F(4, 9)+7*(1-F(17, 18)) == -F(1, 18)
    assert F(1, 18)-F(2, 17)*F(17, 18) == -F(1, 18)
    assert F(14, 17)*F(17, 18) == F(7, 9)
    assert h*p-6*(p-1) < 0 and h-3*beta < 2
    assert 2-(h-F(20, 9)) == F(23, 54)
    for eta in (F(0), F('.0001')):
        d = d0-eta
        w, s = 4-4*d, d/3
        assert w == omega+4*eta and w+rho-4*eta == 3
        assert 4+3*d0-eta == 1+3*d+3+2*eta == 6-gamma-eta
        assert 4+2*d < 4+3*d0-eta and 4*(gamma+eta)/5+gap < 1
        assert F(4, 9)+17*w/18-s/18 == 3+h*eta
        assert 1-5*eta-s > F('.87') and w < F('2.8')
        assert w-F(1, 8)-7*s > F('1.75') and s < F(1, 8)
        assert 25*d/27 > F(7, 72)
        assert w+F('.287') < 3 and 18*eta/5 < rho-4*eta
        # Two simultaneous cuts. Track exponents of r, M_* and sum of m_ij.
        r, threshold, total = rho-4*eta, 1-13*s/7-11*eta, 1+12*s
        assert total-threshold == 97*s/7+11*eta < 14*s
        assert total+eta+7*threshold-18*r == omega-11*eta/3
        assert total-r < total+threshold-3*r < F('2.43') < omega
        assert w-d < omega
    for family, power in [(7, 1), (6, 2), (5, 3)]:
        assert family+F('.01')+F('.287')*(power-F(5*family-4, 2)) <= F('2.8575')
    # Section 4. Union bounds, list estimates and conditioning.
    assert 154-150*gamma < 0 and 16-16*gamma < 0
    theta = F(90, 205)
    assert gamma+theta/100 <= F('1.04') and F('.52')-gamma < -F('.5')
    assert 2-(gamma-theta)/2 == F(349, 205) and 1-theta/2 == F(160, 205)
    assert 4*gamma/5 < gamma and gamma > 1
    print("All rational exponent checks passed. Moment =", p, "and energy threshold =", 6-gamma)


def schedule(log_s):
    prefix = 0
    while log_s-prefix >= 10:
        local = (log_s-prefix)//10
        assert local >= 1
        assert 2*prefix+log_s+10*local-3*log_s <= prefix-log_s
        prefix += local
    assert 0 <= log_s-prefix < 10


def rich_example():
    x, y = symbols("x y")
    a, b, c, d = (1, 1), (5, 4), (0, 5), (2, 2)

    def norm(u, v=(x, y)):
        return sum((s-t)**2 for s, t in zip(u, v))

    def term(u, v, w, z):
        area = (z[0]-w[0])*(y-w[1]) - (z[1]-w[1])*(x-w[0])
        return norm(u, v)*norm(u)*norm(v)*area**2

    # Cross-multiply the two expressions for 4R^2. The tests below
    # exclude vanishing denominators and all collinear and concyclic degeneracies.
    H = term(a, b, c, d) - term(c, d, a, b)
    # The smooth point (20, 1) used in the irreducibility check is
    # excluded because it lies on the line through b and c, x+5y=25.
    scale = 10**12
    pts = [(u, v*scale, v*scale) for u, v in (a, b, c, d)]
    for u in (*range(6, 20), *range(21, 26)):
        f = Poly(H.subs(x, u), y)
        roots = f.intervals(eps=Rational(1, scale))
        assert len(roots) == 2
        for (lo, hi), mult in roots:
            assert 0 < lo < hi and mult == 1
            L, U = int(lo*scale), int(hi*scale)+1
            assert f.eval(Rational(L, scale))*f.eval(Rational(U, scale)) < 0
            pts.append((u, L, U))
        assert pts[-2][2] < pts[-1][1]

    # Interval Leibniz expansion. All entries are nonnegative, so each
    # unsigned product increases in every factor. Rescale columns 3 and 4.
    def row(u, L, U):
        w = (u*scale)**2
        return ((1, 1), (u, u), (L, U), (w+L*L, w+U*U))

    rows = [row(*pt) for pt in pts]
    for k in (3, 4):
        terms = [(p, (-1)**sum(i > j for i, j in combinations(p, 2)))
                 for p in permutations(range(k))]
        for matrix in combinations(rows, k):
            low = high = 0
            for p, sign in terms:
                low += sign*prod(matrix[i][j][sign < 0] for i, j in enumerate(p))
                high += sign*prod(matrix[i][j][sign > 0] for i, j in enumerate(p))
            assert low > 0 or high < 0
    print(len(pts), "points in general position,", len(pts)-4, "valid pivots on one sextic")


if __name__ == "__main__":
    exponents()
    for exponent in list(range(4097))+[2**i for i in range(13, 513)]:
        schedule(exponent)
    rich_example()
