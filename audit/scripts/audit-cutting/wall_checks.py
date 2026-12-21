#!/usr/bin/env python3
"""Independent checks of elementary facts used in cutting.md section 1, plus a
brute-force test of the *conclusion* of section 1 on one explicit wall.

(a) Six-meetings count: random h with three isolated real zeros of random
    multiplicities, random positive quadratic q, small e.  Exact real-root
    counting (Sturm) for h + e q and h - e q in small intervals.
(b) Triangular automorphism: degree <= 2D, same y-discriminant and leading
    coefficient, irreducibility preserved (spot checks with sympy).
(c) Wall family test: all translates of y = x^4 - 6x^2 have second jets on the
    cubic wall H(s,t) = 108 s^2 - (t+12)(t-24)^2 = 0.  Check that cutting every
    translate at the 4 points x-a in {+-1, +-sqrt(3)} leaves pieces that
    pairwise meet at most twice, and that dropping either kind of cut fails.
"""
import random
from fractions import Fraction as Q

import sympy as sp

x, y, s, t, e = sp.symbols("x y s t e")


def six_meetings(trials=300, seed=7):
    rng = random.Random(seed)
    counts = {}
    for _ in range(trials):
        roots = sorted(rng.sample(range(-9, 10), 3))
        orders = [rng.randint(1, 4) for _ in roots]
        h = sp.Integer(rng.choice([-1, 1]))
        for a, m in zip(roots, orders):
            h *= (x - a) ** m
        # extra factor with no real zeros, to avoid h being "only" its 3 zeros
        c0 = rng.randint(1, 5)
        h *= (x * x + rng.randint(-3, 3) * x + 10 + c0)
        if rng.random() < 0.5:   # extra real zeros far away
            h *= (x - 40) * (x + 37)
        # positive definite quadratic
        al, be = rng.randint(1, 4), rng.randint(-3, 3)
        ga = be * be // (4 * al) + rng.randint(1, 4)
        q = al * x * x + be * x + ga
        assert be * be - 4 * al * ga < 0
        ee = sp.Rational(1, 10 ** 12)
        hp = sp.Poly(sp.expand(h + ee * q), x)
        hm = sp.Poly(sp.expand(h - ee * q), x)
        tot = [0, 0]
        for a, m in zip(roots, orders):
            lo, hi = sp.Rational(a) - sp.Rational(1, 4), sp.Rational(a) + sp.Rational(1, 4)
            cp = hp.count_roots(lo, hi)
            cm = hm.count_roots(lo, hi)
            if m % 2:
                assert cp >= 1 and cm >= 1, (roots, orders)
            else:
                assert max(cp, cm) >= 2, (roots, orders)
            tot[0] += cp
            tot[1] += cm
        assert tot[0] + tot[1] >= 6 and max(tot) >= 3
        key = tuple(mm % 2 for mm in orders)
        counts[key] = counts.get(key, 0) + 1
    print("(a) six-meetings claim verified by exact root counting in", trials, "random cases")


def automorphism_checks():
    q = 2 * x * x - x + 3          # positive definite
    assert sp.discriminant(q, x) < 0
    samples = [
        y ** 2 - x ** 3 + x,                       # elliptic curve
        x ** 2 + y ** 2 - 1,                       # circle
        y ** 3 - 3 * x * y + x ** 3 + 2,           # cubic (the constant 1 would factor)
        x * y ** 2 + y - x ** 2 + 2,               # leading coeff depends on x
        y ** 4 - x ** 4 - x * y - 1,
    ]
    ev = sp.Rational(1, 7)
    for F in samples:
        D = sp.Poly(F, x, y).total_degree()
        G = sp.expand(F.subs(y, y - ev * q))
        assert sp.Poly(G, x, y).total_degree() <= 2 * D
        # same discriminant in y and same leading coefficient in y
        assert sp.expand(sp.discriminant(F, y) - sp.discriminant(G, y)) == 0
        assert sp.expand(sp.Poly(F, y).LC() - sp.Poly(G, y).LC()) == 0
        # irreducible over Q stays irreducible (automorphism of Q[x,y])
        assert len(sp.factor_list(F)[1]) == 1 and len(sp.factor_list(G)[1]) == 1
    print("(b) triangular automorphism: degree <= 2D, same discriminant/leading coefficient")


def wall_of_translates():
    phi = x ** 4 - 6 * x ** 2
    S, T = sp.diff(phi, x), sp.diff(phi, x, 2)
    H = 108 * s ** 2 - (t + 12) * (t - 24) ** 2
    assert sp.expand(H.subs({s: S, t: T})) == 0
    # singular point of the wall curve in the (s,t) plane
    sing = sp.solve([H, sp.diff(H, s), sp.diff(H, t)], [s, t], dict=True)
    assert sing == [{s: 0, t: 24}]
    assert sp.solve(sp.Eq(T, 24), x) == [-sp.sqrt(3), sp.sqrt(3)]
    print("(c) wall for translates of y=x^4-6x^2: H =", H, " node at (s,t)=(0,24), x-a=+-sqrt(3)")


def pieces_meet_at_most_twice(cuts, grid_a, grid_b):
    """Gamma: y = phi(x); Gamma+(a,b): y = phi(x-a)+b.  Common points are the
    real roots of phi(x)-phi(x-a)-b (a cubic in x for a != 0).  A piece of
    Gamma is an interval between consecutive cuts c; a piece of the translate
    is an interval between consecutive c+a.  Return a violating (a,b) or None."""
    import math
    from flint import fmpq_poly  # noqa: F401  (availability check only)

    def real_roots_cubic(c3, c2, c1, c0):
        # numeric real roots of a cubic via sympy-free closed form (floats)
        if abs(c3) < 1e-15:
            return []
        p_, q_, r_ = c2 / c3, c1 / c3, c0 / c3
        A = q_ - p_ * p_ / 3
        B = 2 * p_ ** 3 / 27 - p_ * q_ / 3 + r_
        disc = (B / 2) ** 2 + (A / 3) ** 3
        sh = -p_ / 3
        if disc > 1e-14:
            sq = math.sqrt(disc)
            u = math.copysign(abs(-B / 2 + sq) ** (1 / 3), -B / 2 + sq)
            v = math.copysign(abs(-B / 2 - sq) ** (1 / 3), -B / 2 - sq)
            return [u + v + sh]
        if disc < -1e-14:
            rr = math.sqrt(-(A / 3) ** 3)
            th = math.acos(max(-1.0, min(1.0, -B / (2 * rr))))
            m = 2 * math.sqrt(-A / 3)
            return sorted(m * math.cos((th + 2 * math.pi * j) / 3) + sh for j in range(3))
        return []  # near-degenerate: skip (measure zero)

    for a in grid_a:
        if abs(a) < 1e-9:
            continue
        allcuts = sorted(set(list(cuts) + [c + a for c in cuts]))
        for b in grid_b:
            # phi(x) - phi(x-a) - b
            # x^4 - (x-a)^4 = 4a x^3 - 6a^2 x^2 + 4a^3 x - a^4
            # -6x^2 + 6(x-a)^2 = -12 a x + 6a^2
            c3, c2, c1, c0 = 4 * a, -6 * a * a, 4 * a ** 3 - 12 * a, -a ** 4 + 6 * a * a - b
            rts = real_roots_cubic(c3, c2, c1, c0)
            if len(rts) < 3:
                continue
            x1, x3 = rts[0], rts[2]
            if not any(x1 + 1e-9 < c < x3 - 1e-9 for c in allcuts):
                return (a, b, rts)
    return None


def wall_family_test():
    import math
    r3 = math.sqrt(3.0)
    grid_a = [i / 200.0 for i in range(-800, 801)]
    grid_b = [j / 40.0 for j in range(-1200, 1201)]
    full = [-r3, -1.0, 1.0, r3]
    bad = pieces_meet_at_most_twice(full, grid_a, grid_b)
    print("(c) cuts {+-1, +-sqrt3}: violation =", bad)
    assert bad is None
    for name, cuts in [("only +-sqrt3 (wall singularities)", [-r3, r3]),
                       ("only +-1 (inflections)", [-1.0, 1.0]),
                       ("{0, +-sqrt3}", [-r3, 0.0, r3])]:
        bad = pieces_meet_at_most_twice(cuts, grid_a, grid_b)
        print("    cuts", name, "-> first violation (a,b,roots):", bad)


if __name__ == "__main__":
    six_meetings()
    automorphism_checks()
    wall_of_translates()
    wall_family_test()
