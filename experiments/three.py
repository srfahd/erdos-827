"""Exact checks for three conjugate metrics, using SymPy 1.14.0."""

from fractions import Fraction
from itertools import combinations, product

import sympy as sp


def check_polar():
    u, v, w, a, b = sp.symbols("u v w a b")
    h = lambda s: u*s**2 + v*s + w
    polar = -v*(a+b) - 2*u*a*b - 2*w
    disc = v**2 - 4*u*w
    assert sp.expand(polar**2 - disc*(a-b)**2 - 4*h(a)*h(b)) == 0
    print("Verified the symbolic polar identity")


# Exact coefficients in Q(zeta_7).
K = sp.QQ.cyclotomic_field(7)
zeta = K.unit
zero, one = K.zero, K.one


def times(u, v):
    """Multiply modulo z^3, where z is the square of the projective coordinate w."""
    return tuple(sum((u[j]*v[i-j] for j in range(i+1)), zero) for i in range(3))


def evaluate(t, roots):
    value = (one, zero, zero)
    for a, d, e in roots:
        value = times(value, (t-a, -d, -e))
    return value


def check_poles(a, b, k):
    """Solve the metric equations at infinity through order w^4.

    For q(X) = product(X - a_i - d_i*z - e_i*z^2), the coefficient
    of z in q(a_i)q(b_i) is linear in d_i. Once all d_i are fixed,
    the coefficient of z^2 has the same linear part in e_i.
    """
    base = [(t, zero, zero) for t in a]
    indices = range(3)

    def products(roots):
        return [times(evaluate(u, roots), evaluate(v, roots)) for u, v in zip(a, b)]

    first = products([(t, one, zero) for t in a])
    d = [k[i]/first[i][1] for i in indices]
    second = products([(a[i], d[i], zero) for i in indices])
    e = [-second[i][2]/first[i][1] for i in indices]
    roots = list(zip(a, d, e))
    assert products(roots) == [(zero, t, zero) for t in k]

    # x=(s_j-s_l)/w and y=s_i*x. Recover the residue from the root jets.
    for i in indices:
        j, ell = (i+1) % 3, (i+2) % 3
        gap = tuple(u-v for u, v in zip(roots[j], roots[ell]))
        shift = (zero, d[i], e[i])
        offset = times(shift, gap)  # w * (y - a_i*x)
        assert offset[0] == zero
        residue = times(offset, gap)[1]  # constant term in x * (y - a_i*x)
        derivative = (a[i]-a[j])*(a[i]-a[ell])
        at_partner = evaluate(b[i], base)[0]
        assert residue != zero
        recovered = -residue*derivative*at_partner/(a[j]-a[ell])**2
        assert recovered == k[i]


def check_orbit(coefficient):
    # The six conjugates of zeta + coefficient*zeta^2 are paired by conjugation.
    values = {i: zeta**i + coefficient*zeta**(2*i) for i in range(1, 7)}
    assert len(set(values.values())) == 6
    pairs = [(values[i], values[7-i]) for i in (1, 2, 3)]
    p = lambda x: 5*(x+2)*(x-3)*(x-7)
    k = [p(u)*p(v) for u, v in pairs]
    assert zero not in k and len(set(k)) == 3
    sums, products = zip(*[(u+v, u*v) for u, v in pairs])
    det = ((sums[1]-sums[0])*(products[2]-products[0])
           - (sums[2]-sums[0])*(products[1]-products[0]))
    assert (det == zero) == (coefficient == 0)
    for choices in product((0, 1), repeat=3):
        a = [pair[i] for pair, i in zip(pairs, choices)]
        b = [pair[1-i] for pair, i in zip(pairs, choices)]
        check_poles(a, b, k)
    rank = 2 if det == zero else 3
    print(f"Rank {rank} orbit: 8 projective expansions and 24 recovered products")


def check_triangle():
    # L is irreducible by Eisenstein. Its two nonreal roots form the metric.
    X, s, t = sp.symbols("X s t")
    L = X**3 - 2
    denominator = L.subs(X, s)
    slopes = poles = 0
    for roots in combinations(range(-4, 5), 3):
        p = sp.expand(sp.prod(X-r for r in roots))
        value = p.subs(X, s)
        numerator = denominator*p - value*L
        h, rem = sp.div(numerator, X-s, X)
        assert rem == 0
        assert sp.expand(denominator*(p+t*L) - (value+t*denominator)*L - numerator) == 0
        N = sp.discriminant(h, X)
        assert sp.degree(N, s) <= 4
        # L(X)/(X-s) at any root s has discriminant -3*s**2.
        assert sp.rem(N + 3*s**2*value**2, denominator, s) == 0
        assert sp.degree(sp.gcd(N, denominator), s) == 0
        poles += 3
        for r in roots:
            u, v = set(roots) - {r}
            assert N.subs(s, r) == (u-v)**2 * denominator.subs(s, r)**2 > 0
            slopes += 1
    print(f"Triangle orbit: {slopes} displacement checks and {poles} double poles")


def check_powers():
    a, b = Fraction(10, 21), Fraction(19, 21)
    cutoff = Fraction(23, 19)
    assert (a+b)/(1-b) == Fraction(29, 2)
    assert 4/(1-b) == 42
    energy = (a+b-cutoff)/(1-b) + 2*cutoff
    assert energy == 3 + cutoff == Fraction(80, 19)
    assert 4-cutoff < energy
    alpha = (6-energy)/5
    assert alpha == Fraction(34, 95)
    assert 4*alpha < Fraction(3, 2) and 2*alpha < 1
    print(f"Six-point energy {energy}, selection exponent {alpha} before epsilon losses")


if __name__ == "__main__":
    check_polar()
    check_orbit(0)
    check_orbit(2)
    check_triangle()
    check_powers()
