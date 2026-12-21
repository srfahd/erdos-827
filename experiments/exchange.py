"""Exact one-round exchange tests for exchange.md.

Run with: uv run --with sympy python experiments/exchange.py
Both six-point examples have only collisions with a shared edge. We test
the indicated line and conic components and recover rational points only.
This does not test the disjoint-base sextics or the full real tables.
"""

from collections import Counter
from itertools import combinations, permutations
from math import comb

import sympy as sp

if __package__:
    from . import cube, sharp
else:
    import cube
    import sharp

check = cube.check
X, Y = sp.symbols("X Y")
# Labels b,c,u,d,y,z. All except d lie on XY = 3600.
OPPOSITES = ((120, 30), (-120, -30), (180, 20), (119, 15), (240, 15), (300, 12))


def shared(s, t, v, w):
    return (s**2 - t**2 - 1)*v*w - s*t*(v**2 - w**2 - 1)


def identities():
    s, t, r = sp.symbols("s t r")
    b, c, u, p = (-1, 0), (1, 0), (s, t), (X, Y)
    # Clear the squared circumradius equality and cancel the common |u-p|².
    def numerator(a):
        return cube.distance2(a, u)*cube.distance2(a, p)

    lhs = (numerator(b)*cube.twice_area(c, u, p)**2
           - numerator(c)*cube.twice_area(b, u, p)**2)
    g = shared(s, t, X, Y)
    check(sp.expand(lhs - 2*g*cube.circle_det(b, c, u, p)) == 0, "Shared edge")
    check(g.subs(s, 0) == (-t**2 - 1)*X*Y, "Axes")
    quartic = cube.distance2(b, p)*cube.distance2(c, p) - 4*r**2*Y**2
    circle = X**2 + Y**2 - 1
    check(sp.expand(quartic - circle**2 + 4*(r**2 - 1)*Y**2) == 0, "Circle pair")
    check(sp.expand(quartic.subs(r, 1) - circle**2) == 0, "Double diameter circle")


def equation(points, x, left, right):
    """Use x as a label only. Every coordinate read here is an anchor."""
    if x not in left:
        left, right = right, left
    check(x in left and len(left & right) == 2, "Unexpected collision type")
    if x not in right:
        a, b = (points[i] for i in sorted(left - {x}))
        r2 = sp.Rational(cube.radius2(*(points[i] for i in right)))
        p = X, Y
        return (cube.distance2(a, p)*cube.distance2(b, p)
                - 4*r2*cube.twice_area(a, b, p)**2 / cube.distance2(a, b))

    b, c = (points[i] for i in sorted(left ^ right))
    u, = (points[i] for i in (left & right) - {x})
    dx, dy = c[0] - b[0], c[1] - b[1]
    d2 = sp.Integer(cube.distance2(b, c))

    def normalize(p):
        v, w = (2*q - i - j for q, i, j in zip(p, b, c))
        return (dx*v + dy*w)/d2, (dx*w - dy*v)/d2

    return shared(*normalize(u), *normalize((X, Y)))


def components(points, collisions, anchors, x):
    found = set()
    for left, right in collisions:
        if not (left | right) <= anchors | {x}:
            continue
        f = sp.Poly(equation(points, x, left, right), X, Y, domain=sp.QQ)
        factors = f.factor_list()[1]
        through = [g.monic() for g, _ in factors if g(*points[x]) == 0]
        check(len(through) == 1, "Expected one branch through the point")
        g, = through
        if g.total_degree() != 1:
            # Smoothness certifies irreducibility even over the complex numbers.
            h = sp.Symbol("h")
            form = g.homogenize(h).as_expr()
            check(g.total_degree() == 2 and sp.hessian(form, (X, Y, h)).det() != 0,
                  "Expected a smooth conic")
        found.add(g)
    check(found, "No obstruction")
    return found


def kind(g):
    if g.total_degree() == 1:
        return "line"
    trace = g.coeff_monomial(X**2) + g.coeff_monomial(Y**2)
    if trace == 0:
        return "hyperbola"
    check(g.coeff_monomial(X*Y) == 0 and g.coeff_monomial(X**2) == g.coeff_monomial(Y**2),
          "Unexpected conic type")
    return "circle"


def removals(points, anchors, g):
    hits = {i for i in anchors if g(*points[i]) == 0}
    check(hits, "Missing anchor")
    if kind(g) == "hyperbola":
        # A pair is opposite exactly when its midpoint is the centre.
        pairs = []
        for i, j in combinations(hits, 2):
            mid = tuple(sp.Rational(a + b, 2) for a, b in zip(points[i], points[j]))
            if g.diff(X)(*mid) == g.diff(Y)(*mid) == 0:
                pairs.append({i, j})
        check(len(pairs) <= 1, "Two opposite pairs")
        if pairs:
            return hits, pairs[0]
    return hits, hits


def intersections(f, g):
    """Recover rational common zeros without supplying the missing point."""
    res = sp.Poly(sp.resultant(f.as_expr(), g.as_expr(), Y), X, domain=sp.QQ)
    check(not res.is_zero, "Shared component")
    for x in res.ground_roots():
        common = sp.gcd(f.eval(X, x), g.eval(X, x))
        for y in common.ground_roots():
            yield x, y


def run(name, points):
    cube.certify_position(points)
    radii = cube.radius_table(points)
    ids = set(range(len(points)))
    collisions = [(set(a), set(b)) for a, b in combinations(radii, 2) if radii[a] == radii[b]]

    def rainbow(s):
        return cube.distinct_count(sorted(s), radii) == comb(len(s), 3)

    maxima = [set(s) for s in combinations(ids, 4) if rainbow(s)]
    check(maxima and not any(rainbow(s) for s in combinations(ids, 5)), "Expected alpha = 4")
    counts = Counter()
    for anchors in maxima:
        curves, choices = {}, {}
        outside = ids - anchors
        for x in outside:
            found = components(points, collisions, anchors, x)
            if len(found) > 1:
                for f, g in combinations(found, 2):
                    check(points[x] in intersections(f, g), "Direct reconstruction")
                counts["direct"] += 1
                continue
            curves[x], = found
            hits, choices[x] = removals(points, anchors, curves[x])
            check(all(rainbow(anchors - {a} | {x}) for a in hits), "Invalid swap")
        # All choices that put both weak points in a common group.
        for z, y in permutations(choices, 2):
            if kind(curves[z]) == "circle" and kind(curves[y]) != "circle":
                continue
            for a in choices[z] & choices[y]:
                swapped = anchors - {a} | {z}
                for g in components(points, collisions, swapped, y):
                    check(g != curves[y], "Repeated component after exchange")
                    check(points[y] in intersections(curves[y], g), "Exchange reconstruction")
                    counts[f"{kind(curves[y])} -> {kind(g)}"] += 1

    if points == OPPOSITES:
        # Removing u instead of b or c would leave just the old hyperbola.
        old = sp.Poly(X*Y - 3600, X, Y, domain=sp.QQ)
        start, wrong = {0, 1, 2, 3}, {0, 1, 3, 5}
        check(rainbow(start) and rainbow(wrong), "Expected two maximum sets")
        check(removals(points, start, old) == ({0, 1, 2}, {0, 1}), "Opposite pair")
        for x in (4, 5):
            check(components(points, collisions, start, x) == {old}, "Initial hyperbola")
        check(components(points, collisions, wrong, 4) == {old}, "Negative control")
        print("Removing u preserves the rainbow property but repeats XY = 3600.")
    print(f"{name}: {len(maxima)} maximum rainbow sets, {counts['direct']} direct recoveries.")
    for pair, n in sorted(counts.items()):
        if pair != "direct":
            print(f"  {pair}: {n} exchange witnesses")
    return len(maxima), counts


if __name__ == "__main__":
    identities()
    check(run("Scarcity", sharp.POINTS) == (12, {
        "circle -> hyperbola": 8, "circle -> line": 8,
    }), "Scarcity counts")
    check(run("Opposites", OPPOSITES) == (11, {
        "direct": 2, "hyperbola -> hyperbola": 8, "hyperbola -> circle": 4,
        "circle -> circle": 8, "circle -> hyperbola": 4,
    }), "Opposites counts")
