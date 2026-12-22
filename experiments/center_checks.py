"""Finite exact checks for center-sweep.md, many-radii.md and related notes.

Run with uv run --with sympy==1.14.0 python experiments/center_checks.py
Uses integer angular comparisons. These tests do not prove asymptotic bounds.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import lcm
from random import Random

import sympy as sp

if __package__:
    from .cube import certify_position, check, distance2, radius2, twice_area
else:
    from cube import certify_position, check, distance2, radius2, twice_area


def exponents():
    b = Q(11, 17)
    check(4 - 2*b == Q(46, 17) and Q(3, 4)-b == Q(7, 68), "Main split")
    check(5/(2-b) == Q(85, 23), "First exponent")
    check((1-3*b/2)/4 == Q(1, 136), "Pinned slack")
    b = Q(37, 59)
    w = 4-2*b
    check(w == Q(162, 59) and Q(12, 31) + w*Q(59, 62) == 3, "Sextics")
    check(5/(2-b) == Q(295, 81) and Q(3, 4)-b == Q(29, 236), "Optional")
    for s, j in [(7, 0), (6, 1), (5, 2)]:
        check(s-(3-w)*(s*Q(37, 12)-5-j) < 3, "Weighted incidence")
    for b in [Q(11, 17), Q(37, 59)]:
        q = 4*b/3
        check(b + 3*(q-2*b)/2 == 0 and Q(3, 4) < q < 1, "Entropy")


ORIGIN = (0, 0)


def angle(v):
    """Exact order on [0,2pi), recording the quadrant and a rational key."""
    x, y = v
    for q in range(4):
        if x > 0 and y >= 0:
            return q, Q(y, x)
        x, y = y, -x
    raise ValueError("Zero vector")


def sweep():
    rng = Random(827)
    # Choose rational centers of equal norm. Each spoke endpoint is the sum
    # of two consecutive centers. The final doubled center gives a tangency.
    slopes = [0] + rng.sample([i for i in range(-193, 194) if i], 23)
    scale = lcm(*(37**2+t*t for t in slopes))
    centers = [((37**2-t*t)*(scale//(37**2+t*t)),
                74*t*(scale//(37**2+t*t))) for t in slopes]
    check(all(distance2(c, ORIGIN) == scale**2 for c in centers), "Radii")
    centers = centers[1:12] + [centers[0]] + centers[12:]
    endpoints = list(zip(centers, centers[1:] + [centers[-1]]))
    anchors = [(a[0]+b[0], a[1]+b[1]) for a, b in endpoints]
    certify_position([ORIGIN] + anchors)
    for i, j in combinations(range(len(anchors)), 2):
        hit = radius2(ORIGIN, anchors[i], anchors[j]) == scale**2
        check(hit == (j == i+1), "Actual center times")
    times = list(map(angle, centers))
    calls = wraps = 0
    for _ in range(512):
        labels = list(range(len(anchors)))
        rng.shuffle(labels)
        size = rng.randrange(2, 11)
        blocks = defaultdict(list)
        spans = defaultdict(list)
        for i, p in enumerate(anchors):
            label = labels[i]//size
            blocks[label].append(p)
            a, b = endpoints[i]
            if twice_area(ORIGIN, a, b) < 0:
                a, b = b, a
            qa, ka = angle(a)
            qb, kb = angle(b)
            qp, kp = angle(p)
            if (qa, ka) > (qp, kp):
                qa -= 4
                wraps += 1
            if (qb, kb) < (qp, kp):
                qb += 4
                wraps += 1
            check((qa, ka) <= (qp, kp) <= (qb, kb), "Unwrapping")
            for sign, (q, key) in enumerate([(qa, ka), (qb, kb)]):
                for shift in (-4, 0, 4):
                    spans[qp, label, sign, shift].append((q+shift, key))
        intervals = [(label, min(vals), max(vals))
                     for (_, label, _, _), vals in spans.items()]
        for t, c in zip(times, centers):
            active = [label for label, lo, hi in intervals if lo <= t <= hi]
            boundary = [j for j, p in enumerate(anchors) if distance2(p, c) == scale**2]
            check(all(labels[j]//size in active for j in boundary), "Lost contact")

            def splits(predicate, blocks=blocks):
                return sum(len({predicate(p) for p in block}) == 2
                           for block in blocks.values())

            depth = max(splits(lambda p, c=c: distance2(p, c) <= scale**2),
                        splits(lambda p, c=c: twice_area(ORIGIN, c, p) >= 0),
                        splits(lambda p, c=c: twice_area(ORIGIN, c, p) <= 0))
            check(len(active) <= 24*(3*depth+3), "Interval count")
            # Verify each individual charge, including a block straddling a ray.
            for j in set(active):
                block = blocks[j]
                signs = [twice_area(ORIGIN, c, p) for p in block]
                dist = [distance2(p, c)-scale**2 for p in block]
                check(min(signs) <= 0 <= max(signs) or min(dist) <= 0 <= max(dist),
                      "Uncharged block")
            calls += 1
    check(wraps > 0, "No wrap cases")
    print(f"{calls} exact center sweeps on {len(anchors)} anchors, including tangency and wrap.")


def variations():
    """Differentiate the packet witness before specializing to a right angle."""
    t, u, v, s, r, h = sp.symbols("t u v s r h")
    b = sp.Matrix([1, t])

    def field(moving, stationary, direction):
        d = sp.Matrix([(stationary-moving).T, (b-moving).T])
        rhs = sp.Matrix([p.dot(p)-moving.dot(moving) for p in (stationary, b)])
        c = d.inv()*rhs/2
        l_a, l_b = d.T.inv()*(c-moving)
        value = l_a*(stationary-c).dot(direction)
        expr = ((l_b*value.diff(h)-value*l_b.diff(h))*(b-c)
                + value*l_b*c.diff(h))
        return expr.subs(h, 0).applyfunc(sp.factor)

    f = field(sp.Matrix([h*u, h*v]), sp.Matrix([1, 0]), sp.Matrix([s, r]))
    g = field(sp.Matrix([1+h*s, h*r]), sp.Matrix([0, 0]), sp.Matrix([u, v]))
    det = sp.factor(f[0]*g[1]-f[1]*g[0])
    expected = v*(1+t**2)**2*(s-r*t)**2*(u+v*t)/(256*t**2)
    check(sp.cancel(det-expected) == 0, "Right-angle determinant identity")
    print("Packet witness determinant:", det)


def linearization():
    """Check the infinitesimal equation in the matching construction."""
    c, theta, z, lam, eps, alpha = sp.symbols("c theta z lambda epsilon alpha")

    def unit(phi):
        return sp.Matrix([sp.cos(phi), sp.sin(phi)])

    for variant in ["original", "one radius", "one pivot"]:
        if variant == "one pivot":
            center = eps*c*sp.Matrix([1, 1])
            pivot = sp.Matrix([0, 1])
            weight = 1
        else:
            dx = 0 if variant == "original" else 1-sp.sqrt(1-(eps*c)**2)
            center = sp.Matrix([dx, eps*c])
            # To first order, the pivot is (1 + eps*c*sin(alpha))*unit(alpha).
            pivot = (1+eps*c*sp.sin(alpha))*unit(alpha)
            weight = sp.sin(alpha)
        radius = center-unit(0)
        rot = sp.Matrix([[sp.cos(eps*lam), -sp.sin(eps*lam)],
                         [sp.sin(eps*lam), sp.cos(eps*lam)]])
        p = (1+eps*z)*unit(theta)-pivot-rot*(center-pivot)
        f = sp.diff(p.dot(p)-radius.dot(radius), eps).subs(eps, 0)/2
        for var, coeff in [(theta, -c), (z, 1), (lam, -weight)]:
            check(sp.simplify(sp.diff(f, var).subs({theta: 0, z: 0, lam: 0})-coeff) == 0,
                  "Linearization "+variant)
    print("All three matching linearizations passed.")


if __name__ == "__main__":
    exponents()
    sweep()
    variations()
    linearization()

