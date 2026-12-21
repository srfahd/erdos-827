#!/usr/bin/env python3
"""Exact finite checks for annuli.md. Standard Python 3.9+."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

if __package__:
    from . import cube
else:
    import cube

check = cube.check
EPS, J, W, H = F("1e-5"), 10**6, F("1e-100"), 256


def exponents():
    gamma, beta, lam = F(212, 205), F(43, 205), F(90, 205)
    e, cap, m = 6-gamma, F(11, 16), F(83, 248)
    saving = (e-2)+lam-2-1  # T² records and HT supported records
    sigma = m*beta
    check(saving == F(83, 205) and cap == (1-cap)*F(11, 5), "Record bound")
    check(2*m < 1 and sigma == F(3569, 50840) == saving-m < m*saving,
          "Omissions, fine and coarse terms")
    alpha = (gamma+cap*sigma)/5
    check(2+3*(alpha-1) < 0 and 3+4*(alpha-1) < 0, "Four and five vertices")
    check(e-cap*sigma+5*(alpha-1) == 1, "Six vertices")
    check(19*sigma > gamma and F(19, 40) <= cap*F(39, 40), "Converse")
    print("Energy saving and lacunary exponent", sigma, alpha)


def sign(x):
    return (x > 0) - (x < 0)


def square(x):
    return x*abs(x)  # signed square, strictly increasing


def compare(u, v, t):
    """Sign of k1 - (k2 + t) from signed squares u, v and rational t."""
    s = sign(v+square(t))  # sign of k2+t
    if sign(u) != s:
        return sign(sign(u)-s)
    # Compare k1²-k2²-t² with 2t k2, retaining the common sign.
    return s*sign(square(abs(u)-abs(v)-t*t)-square(2*t)*v)


def between(u, v, lo, hi):
    return compare(u, v, lo) >= 0 and compare(u, v, hi) <= 0


def signed_k2(fit):
    a, b, c = fit
    disc = 1+b*b-4*a*c
    check(disc > 0, "Real curvature")
    return square(c)/disc


def residual(p, fit):
    x, y, q = p
    a, b, c = fit
    return y-a-b*x-c*q


def interpolate(A, B, C):
    x, y, q = C

    def slopes(p):
        return (p[1]-y)/(p[0]-x), (p[2]-q)/(p[0]-x)

    u, v = slopes(A)
    r, s = slopes(B)
    c = (u-r)/(v-s)
    b = r-c*s
    fit = y-b*x-c*q, b, c
    check(all(residual(p, fit) == 0 for p in (A, B, C)), "Interpolation")
    check(max(abs(fit[0])/x, abs(b), abs(c)*A[0]) <= 10*EPS, "Fit bounds")
    k = signed_k2(fit)
    check(4*abs(k)*cube.radius2(A, B, C) == 1, "Circumradius identity")
    return k


def comparison(A, B, C, k, fit):
    a, b, c = fit
    check(max(abs(a)/A[0], abs(b), abs(c)*A[0]) <= 100*EPS, "Reference bounds")
    check(between(k, signed_k2(fit), F("-1e-21"), F("1e-21")), "Near cancellation")
    ha, hb, hc = (residual(p, fit) for p in (A, B, C))
    ta, tb, tc = (ha-hc)/A[0], (hb-hc)/B[0], hc/A[0]
    error = (abs(ta)+abs(tb)+abs(tc))/1000
    check(between(k, signed_k2(fit), (ta-tb-error)/A[0], (ta-tb+error)/A[0]),
          "Relative comparison (5)")


def adapted(A, fit):
    a, b, c = fit
    return a, b, c+residual(A, fit)/A[2]


def intervals(points, fit):
    # The maximum overlap of closed intervals occurs at an endpoint.
    rows = []
    for p in points:
        ref = adapted(p, fit)
        rows.append((p, ref[2], signed_k2(ref), H*W/p[0]))
    depths = []
    for _, _, center, radius in rows:
        for t in (-radius, radius):
            hits = [(p, d) for p, d, k, r in rows if between(k, center, t-r, t+r)]
            _, d0 = max(hits)
            for p, d in hits:
                check(abs(d-d0)*p[0] <= 4*H*W, "Overlapping intervals")
                check(abs(residual(p, (*fit[:2], d0))) <= 10*H*W*p[0], "Common fit")
            depths.append(len(hits))
    check(min(depths) == 1 < max(depths) < len(rows), "Interval depth variation")
    return max(depths)


def example(c):
    # Translate y = bx + cq up by h so curvature can vary nonlinearly
    # with the last coefficient. Two displacements nearly cancel in h_B-h_C.
    b, h = F("-2e-7"), F("1e-54")
    fit = tuple(z/(1+2*c*h) for z in (h+c*h*h, b, c))
    shifts = {1: F("1e-62"), 2: F("1e-62")+F("1e-80"), 4: F("-1e-73")}
    points = []
    for i in range(8):
        t = F(1, (2*J)**i)
        x = t*(1-b*c*t)/(1+(c*t)**2)
        y = h+t*(b+c*t)/(1+(c*t)**2)
        check(residual((x, y, x*x+y*y), fit) == 0, "Reference parametrization")
        y += shifts.get(i, (-1)**i*W*x/(i+2))
        points.append((x, y, x*x+y*y))
    cube.certify_position(points)
    check(all(abs(y) <= EPS*x for x, y, q in points), "Sector")
    check(all(p[0] >= J*r[0] for p, r in zip(points, points[1:])), "Separation")
    counts = Counter()
    for A, B, C in combinations(points, 3):
        k = interpolate(A, B, C)
        alt = adapted(A, fit)
        check(residual(A, alt) == 0, "Adapted fit")
        for ref in (fit, alt):
            comparison(A, B, C, k, ref)
        ha, hb, hc = (residual(p, fit) for p in (A, B, C))
        for role, ref, u, v in (
            ("outer", fit, abs(hb-hc)/B[0], abs(hc)/A[0]),
            ("middle", alt, abs(alt[2]-fit[2])*B[2]/B[0], abs(hc)/B[0]),
        ):
            if role == "outer" and (abs(ha) > W*A[0] or u <= 100*W):
                continue
            if role == "middle" and abs(hb) > W*B[0]:
                continue
            if min(u, v) > 0 and max(u, v) <= 100*min(u, v):
                continue
            if max(u, v) <= 100*W:
                r = H*W/A[0]
                check(between(k, signed_k2(ref), -r, r), "Small residual interval")
                counts["small"] += 1
            else:
                r = max(u, v)/A[0]
                check(any(between(k, signed_k2(ref), s*r-r/10, s*r+r/10)
                          for s in (-1, 1)), "Dominant scale")
                counts[role, "U" if u > v else "V"] += 1
    check(len(counts) == 5, "Both dominant terms in each order and small residuals")
    label = "Near line" if not c else "Near circle (c sign %d)" % sign(c)
    print(label, "maximum depth", intervals(points, fit), dict(counts))


if __name__ == "__main__":
    exponents()
    for a, b, t in product(range(-3, 4), repeat=3):
        check(compare(square(a), square(b), t) == sign(a-b-t), "Radical control")
    for c in map(F, ("0", "1e-7", "-1e-7")):
        example(c)
