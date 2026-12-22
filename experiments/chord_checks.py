"""Exact finite checks for number-field-angles.md §7 and four-conflicts.md §1.

Run with uv run --with sympy==1.14.0 python experiments/chord_checks.py
The examples check identities and give explicit integrality certificates.
They do not test the divisor counts, incidence bounds or sampling arguments.
"""
from collections import Counter
from itertools import combinations, product

import sympy as sp
from sympy.polys.agca.extensions import FiniteExtension

if __package__:
    from .cube import check, circle_det, distance2, twice_area
else:
    from cube import check, circle_det, distance2, twice_area


# Fix zeta = exp(2 pi i/12). The real cube root t of 2 has degree three
# even over Q(zeta), whose degree is four. Both substitutions t -> omega^j t
# fix i and keep the plus/minus coordinates algebraic even at complex points.
K = sp.QQ.cyclotomic_field(12)
T = sp.Symbol("T")
F = FiniteExtension(sp.Poly(T**3 - 2, T, domain=K))
t = F.generator
zeta = F.convert(K.unit, K)
i, omega = zeta**3, zeta**4


def integral(z):
    """Membership in Z[zeta,t] suffices for integrality."""
    return all(r.denominator == 1 for c in z.rep.to_list() for r in c.to_list())


def directions(p):
    x, y = p
    return x + i*y, x - i*y


def witness(x, y, z):
    return distance2(x, y)*distance2(y, z)*distance2(z, x), twice_area(x, y, z)**2


def center(x, y, z):
    # Solve the two perpendicular bisector equations relative to Y.
    ux, uy = x[0]-y[0], x[1]-y[1]
    vx, vy = z[0]-y[0], z[1]-y[1]
    u2, v2 = distance2(x, y), distance2(z, y)
    d = 2*(ux*vy-uy*vx)
    return y[0] + (u2*vy-v2*uy)/d, y[1] + (v2*ux-u2*vx)/d


def scaled(points, ell, q):
    plus, minus = directions(center(*points))
    coords = list(map(directions, points))
    a = [ell*(plus-u) for u, v in coords]
    b = [ell*(minus-v) for u, v in coords]
    check(q and integral(q) and all(x*y == q for x, y in zip(a, b)), "Scaled radii")
    for j, k in product(range(3), repeat=2):
        u, v = a[j]*b[k], a[k]*b[j]
        trace = 2*q - (a[j]-a[k])*(b[j]-b[k])
        check(u+v == trace and u*v == q**2 and integral(u), "Within-triangle products")
    return a, b


def check_chord(points, image, A, B, Ap, Bp):
    x, y, z = points
    xp = image[0]
    check(points[1:] == image[1:], "Common chord")
    check(all(integral(u) for p in points + image for u in p), "Point coordinates")
    ell = 2*B*Bp
    q, qp = A*B*Bp**2, Ap*Bp*B**2
    a, b = scaled(points, ell, q)
    ap, bp = scaled(image, ell, qp)
    yp, ym = directions(y)
    zp, zm = directions(z)
    chord = (yp-zp)/(ym-zm)
    check(chord == -a[1]*a[2]/q == -ap[1]*ap[2]/qp, "Chord direction")
    Q = q*qp
    for u, v, up, vp in ((a, b, ap, bp), (ap, bp, a, b)):
        cy, cz = u[1]*vp[1], u[2]*vp[2]
        diff = (up[1]-up[2])*vp[1] + u[2]*(v[1]-v[2])
        check(cy*cz == Q and cy-cz == diff, "Mixed quadratic")
        check(integral(cy) and integral(cz), "Mixed roots")
        for j, k in product(range(3), repeat=2):
            mixed = Q*u[j]*vp[k]
            check(mixed == (u[j]*v[1])*cy*(up[1]*vp[k]) and integral(mixed),
                  "Mixed products")

    xplus, xminus = directions(x)
    dp, dm = [ell*(u-v) for u, v in zip(directions(x), directions(xp))]
    for d, u, up, v in ((dp, a, ap, b), (dm, b, bp, a)):
        check(d and d == (u[1]-u[0]) - (up[1]-up[0]), "Moved vertex")
        check(all(integral(Q*w*d) for w in v), "Products with displacement")
    lam = (yp-xplus)/(ym-xminus)
    check(lam == -a[0]*a[1]/q and 1/lam == -b[0]*b[1]/q, "Direction and inverse")
    if q != qp:
        check(not integral(lam) and not integral(1/lam), "Expected fractional coefficients")
    r, s = q*Q**2*dm**2, q*Q**2*dp**2
    check(all(integral(u) for u in (r, s, r*lam, s/lam)), "Direction multipliers")


def conjugates():
    # The first triangle witnesses its own radius. The second lies on the
    # radius-five circle, with a separate rational 6-8-10 witness triangle.
    def changing(u):
        return (1+u, u**2), (F(-2), F(1)), (F(2), F(3))

    def fixed(u):
        x = 5*(1-u**2)/(1+u**2), 10*u/(1+u**2)
        return x, (F(3), F(4)), (F(4), F(3))

    for v in (omega*t, omega**2*t):
        points, image = changing(t), changing(v)
        A, B = witness(*points)
        Ap, Bp = witness(*image)
        check(B != Bp and A*Bp != Ap*B, "Expected a change in squared radius")
        check_chord(points, image, A, B, Ap, Bp)
        A, B = witness((F(0), F(0)), (F(6), F(0)), (F(0), F(8)))
        check_chord(fixed(t), fixed(v), A, B, A, B)
    print("Both nonreal cubic images passed with changing and fixed squared radius.")


def factor(p, x, y):
    """Real and imaginary parts of (p-x)(p-y) for integer points."""
    u, v = p[0]-x[0], p[1]-x[1]
    s, t = p[0]-y[0], p[1]-y[1]
    return u*s-v*t, u*t+v*s


def radius_factors(a, b, x, y):
    # Clear denominators of the radius difference and cancel |a-b|^2.
    diff = (distance2(a, x)*distance2(b, x)*twice_area(a, b, y)**2
            - distance2(a, y)*distance2(b, y)*twice_area(a, b, x)**2)
    u, v = factor(a, x, y)
    s, w = factor(b, x, y)
    return diff, circle_det(a, b, x, y), u*w-v*s


def hyperbolas():
    # Translation lets us take x = 0 for a polynomial identity in six variables.
    a, b, y = (sp.symbols(name+"0:2") for name in "aby")
    diff, circle, H = radius_factors(a, b, (0, 0), y)
    check(sp.expand(diff-circle*H) == 0, "Symbolic radius factorization")
    counts = Counter()
    # Enumerate every shared side of every four-set without a collinear triple.
    for group in combinations(product(range(5), repeat=2), 4):
        if not all(twice_area(*triple) for triple in combinations(group, 3)):
            continue
        for a, b in combinations(group, 2):
            x, y = (p for p in group if p not in (a, b))
            diff, circle, H = radius_factors(a, b, x, y)
            check(diff == circle*H, "Radius factorization")
            if circle:
                check((diff == 0) == (H == 0), "Hyperbola criterion")
                counts["general"] += 1
                if not H:
                    # At the midpoint the product is -(x-y)^2/4.
                    u, v = factor(a, x, y)
                    r, h = factor(x, y, y)
                    counts["hyperbolas" if u*h != v*r else "line pairs"] += 1
            elif H:
                counts["cyclic exceptions"] += 1
    check(all(counts[k] for k in ("hyperbolas", "line pairs", "cyclic exceptions")),
          "Missing conflict type or cyclic control")
    print("Symbolic radius factorization passed.")
    print(f"5x5 grid, {counts['general']} shared sides in general position, "
          f"{counts['hyperbolas']} hyperbola ties, {counts['line pairs']} line-pair ties, "
          f"{counts['cyclic exceptions']} cyclic exceptions.")


if __name__ == "__main__":
    conjugates()
    hyperbolas()
