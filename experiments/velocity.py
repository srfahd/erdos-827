#!/usr/bin/env python3
"""Exact arithmetic and finite tests for displacement.md. Standard Python 3.9+."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

if __package__:
    from . import cube
else:
    import cube

check = cube.check
P0 = F(22, 205)
TMAX = F(146, 83271)


def exponents():
    # The margins tested below are affine in t and h on 0<=t<=TMAX,
    # 0<=h<=q(t). The interval endpoints in y are affine too.
    check(TMAX == (1-6*P0)/F("203.1"), "Diagonal threshold")
    for t in (F(0), TMAX):
        d, q = 3*P0-t, P0+68*t
        gamma = 2-3*d
        b, lam = d+q-F("3.45")*t, d+3*q+t/10
        a = F(1, 2)+P0-38*t
        check(a == b+(1-lam)/2 and 0 < b < lam <= 1, "Radius scale")
        check(d-q > t/10 and 3*q-d == 205*t, "Degrees and trivial bound")
        check(q-d+2*b+t/10-lam == -F("6.9")*t, "Shifted cubes")
        check(31*F("6.9") > F("205.1"), "Interpolation")
        check(F(16, 17)*F(1, 16) == F(1, 17), "Schedule losses")
        omega = 4-4*d
        check(F(4, 9)+17*omega/18-q/18 == 3, "Balance")
        check(F(4, 9)+17*(omega-d)/18 < 3, "Horizontal overlaps")
        for h in (F(0), q):
            x = 1-h
            for y in (omega-7*h+(h-q)/17, omega):
                check(y >= omega-7*q, "Padding")
                check(y-4*x/5 >= F(".5146") and 5*x-y >= F("1.1480"),
                      "Incidence margins")
                e = 5*y/36-x/9
                v = 4*x/9+17*y/18
                check(e > 0 and v > max(x, y, x+7*e, 8*e+x/2), "Sextic error")
        check(4*d-1 >= F(".28079") and omega+F(".2765") < 3, "Low richness")
        check(F(".04") < gamma/5 < F(".25") and 4*gamma/5+F(".03") < 1,
              "Selection")
        if t:
            check(b == a == F(450239, 832710) and lam == 1, "Endpoint")
            check(gamma == F(144254, 138785) and 5/gamma == F(693925, 144254),
                  "Endpoint powers")
        else:
            check(lam/b == F(3, 2), "Pair count at zero")
    for s, power in ((7, 1), (6, 2), (5, 3)):
        check(s-(F(5*s-4, 2)-power)*F(".2765") < 3, "Rich curves")
    print("Exact exponents and margins passed. t* =", TMAX)


def det_sign(matrix):
    rows = [list(map(F, row)) for row in matrix]
    sign = 1
    for i, row in enumerate(rows):
        if not row[i]:
            pivot = next((j for j in range(i+1, len(rows)) if rows[j][i]), None)
            if pivot is None:
                return 0
            rows[i], rows[pivot] = rows[pivot], row
            sign *= -1
            row = rows[i]
        if row[i] < 0:
            sign *= -1
        for other in rows[i+1:]:
            scalar = other[i]/row[i]
            for j in range(i, len(row)):
                other[j] -= scalar*row[j]
    return sign


def finite_checks():
    # l=2 and h=6. Perturb y=x^3 rationally, then verify every ordered minor.
    pts = tuple((F(x), x**3+F((-1)**x*x**4, 10**8)) for x in range(1, 13))
    cube.certify_position(pts)
    table = cube.radius_table(pts)
    check(len(set(table.values())) == len(table), "Repeated radius")
    matrix = [(1, x, x*x, y, x*y, y*y) for x, y in pts]
    signs = Counter(det_sign(rows) for rows in combinations(matrix, 6))
    check(0 not in signs and len(signs) == 1, "Minor signs")
    print("Uniform minor signs:", signs, "distinct radii:", len(table))

    # Mixed linear and rational measurements. Ties use half-open cubes.
    images = [(x/12, y/1800, x*x/144, F(1)/(1+x), x/(x+y)) for x, y in pts]
    tests = 0
    for r in map(F, ("0.1", "0.2", "0.25", "0.3", "0.5")):
        ids = [tuple(z//r for z in img) for img in images]
        for leaf in (range(12), range(0, 12, 2), range(2, 10)):
            counts = Counter(ids[i] for i in leaf)
            close = sum(all(abs(a-b) <= r for a, b in zip(images[i], images[j]))
                        for i in leaf for j in range(12))
            square = sum(c*c for c in counts.values())
            check(square <= close, "Local degrees")
            for shift, width in product((-r, 0, r), (r, 2*r)):
                pairs = [(i, j) for i in leaf for j in leaf
                         if all(shift <= b-a <= shift+width
                                for a, b in zip(images[i], images[j]))]
                edges = {(ids[i], ids[j]) for i, j in pairs}
                degree = max((sum(e[k] == cell for e in edges)
                              for cell in counts for k in (0, 1)), default=0)
                upper = sum(counts[i]*counts[j] for i, j in edges)
                check(len(pairs) <= upper <= degree*square, "Directed box estimate")
                tests += 1
    print(tests, "finite directed box checks passed.")


def cluster_check():
    # 6 clusters, three points per cluster. Freeze the marker radii before
    # shrinking. Rational rotations keep copies congruent, including radii.
    centres = ((0, 0), (2, 2), (6, 7), (7, 6), (4, 3), (9, 6))
    shape = ((0, 0), (1, 0), (1, 2))
    markers = cube.radius_table(centres)
    cube.certify_position(centres)
    scale = F(1, 10**12)
    points = []
    for t, (a, b) in enumerate(centres, 37):
        c, s = F(1-t*t, 1+t*t), F(2*t, 1+t*t)
        for x, y in shape:
            points.append((a+scale*(c*x-s*y), b+scale*(s*x+c*y)))
    cube.certify_position(points)
    table = cube.radius_table(points)
    by_index = {idx: [r] for idx, r in markers.items()}
    rep = Counter()
    for triangle, r in table.items():
        key = tuple(i//3 for i in triangle)
        if key in by_index:
            by_index[key].append(r)
        else:
            rep[r] += 1
    intervals = [(min(group), max(group)) for group in by_index.values()]
    overlap = sum(max(a, c) <= min(b, d)
                  for (a, b), (c, d) in product(intervals, repeat=2))
    check(overlap == sum(v*v for v in Counter(markers.values()).values()),
          "Marker energies")
    check(rep[scale**2*cube.radius2(*shape)] >= len(centres), "Copied radii")
    check(max(rep.values()) <= 2*len(centres)*3, "Repeated index count")
    print("Cluster test:", len(points), "rational points, K =", overlap)


if __name__ == "__main__":
    exponents()
    finite_checks()
    cluster_check()
