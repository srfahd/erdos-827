"""Exact finite checks for the synchronization lemma. Python 3, stdlib.

These examples test local identities and exponent margins, not asymptotics.
"""
from fractions import Fraction as Q


def exponents():
    K, beta = 10**7, Q(43, 205)
    # S <= r_h(y)^(K/2) absorbs n^10. Then n^-10 S/2 >= S^(3/2).
    cutoff = Q(2, K)
    assert Q(K, 2) > 2 and Q(3, 2*K) < cutoff < Q(3, K)
    # S <= rho^(K/3) and n^5 <= rho^(-1/2).
    assert Q(K, 60) > 100 and 100 - 2 - Q(1, 2) > 90 > 20 > 10
    area_cost = 3*cutoff + Q(3, 2*K)  # three distances and n^5
    assert Q(1, 8) - area_cost > Q(1, 10) > Q(1, 20) > area_cost
    inverse = Q(12, K)  # rho^(-4) <= S^(-12/K)
    assert 1 - inverse - Q(1, 4) > Q(1, 2)
    assert min(Q(1, 4), 1 - inverse) - inverse > Q(1, 8)

    # In units of u, using an upper bound on h for collection counts.
    h, v, w = Q(1, 1000), Q(K), Q(K*K)
    ell = h/1000
    assert ell < h/40 and 42*h < 1 and w - 2*(w/4) > 0
    assert 3*v/8 - v/20 > v/4
    assert w/8 > w/16 - w/1000 > w/20
    assert 3*w/40 - w/16 == w/80
    for cost, discard, gain in ((50+ell, v/20, beta*v/800),
                                (2*v+101+ell, w/1000, beta*w/4000)):
        assert discard > cost and gain > 2*cost
        print("Energy margin in units of u", gain - 2*cost)


def area(p, q, r):
    return (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])


def plane(p, q, r):
    # Return coefficients of H = a U_1 + b U_2 + c.
    d = Q(area(p, q, r))
    a = ((q[2]-p[2])*(r[1]-p[1]) - (r[2]-p[2])*(q[1]-p[1]))/d
    b = ((q[0]-p[0])*(r[2]-p[2]) - (r[0]-p[0])*(q[2]-p[2]))/d
    return a, b, p[2]-a*p[0]-b*p[1]


def value(f, p):
    return f[0]*p[0] + f[1]*p[1] + f[2]


def distance(f, g):
    return sum(abs(a-b) for a, b in zip(f, g))


def cancellation():
    # On H = U_1^2 + U_2^2, y' approaches x along the circle tangent.
    x, y, z = (0, 0, 0), (0, 1, 1), (1, 0, 1)
    f = plane(x, y, z)
    for k in (4, 32, 256, 2048):
        t = Q(1, 2**k)
        yp = (t, -t, 2*t*t)
        fp, g = plane(x, yp, z), plane(x, y, yp)
        residual = abs(value(f, yp) - yp[2])
        assert residual == t*distance(f, fp) == 2*t*t
        assert distance(f, g) == residual/abs(area(x, y, yp)) == 2*t
    print("4 cancellation checks through t = 2^-2048")


def replacements():
    flips = ties = stable = 0
    for k in (4, 8, 16, 32):
        tol = Q(1, 2**k)  # S^(1/8)
        delta, S, W = tol**2, tol**8, tol**4

        def height(p):
            return W*(p - 1/p)/2  # asinh(H'/W) = log(p)

        for p in (W, Q(1), 1/W):
            q = p*(1 + delta/2)
            assert q/p - 1 < delta  # log(q/p) <= q/p - 1
            x, y, z = (0, 0, height(p)), (1, 0, W/2), (0, 1, 1)
            x0, y0 = (S/2, S/2, height(q)), (1-S/2, -S/2, 0)
            D = max(W, abs(x[2]), abs(y[2]), abs(z[2]))
            assert abs(x0[2]-x[2]) <= delta*max(W, abs(x[2]))
            assert max(W, abs(y[2])) < delta*D
            assert area(x0, y0, z)*area(x, y, z) > 0
            f, g = plane(x, y, z), plane(x0, y0, z)
            assert distance(f, g) < tol*D/10
            a = (Q(1, 3), Q(1, 3))
            lo, hi = sorted((value(f, a), value(g, a)))
            for H in (lo-1, lo, (lo+hi)/2, hi, hi+1):
                sign = (H-lo)*(H-hi)
                if sign <= 0:
                    assert abs(H-value(f, a)) <= tol*D
                flips += sign < 0
                ties += sign == 0
                stable += sign > 0
    assert (flips, ties, stable) == (12, 24, 24)
    print("12 double replacements,", flips, "flips,", ties, "ties,", stable, "stable")


if __name__ == "__main__":
    exponents()
    cancellation()
    replacements()
