"""An exact 15-input example of the first certificate in global-pivots.md.

Run python3 -B -O experiments/three_tests.py. Standard library only.
"""

from fractions import Fraction as F
from itertools import product

from cube import certify_position, check, distance2, radius2


ORIGIN = (0, 0)
DATA = [
    ((2, 1), (12, 4), (2, 3, 5, 7, 11)),
    ((-3, 2), (-7, 14), (13, 17, 19, 23, 29)),
    ((1, -4), (21, -6), (31, 37, 41, 43, 47)),
]


def on_circle(center, k):
    """The second intersection of y=k*x with the circle through zero."""
    x = F(2*(center[0]+center[1]*k), 1+k*k)
    return (x, k*x)


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def reflected(o, a, b):
    """The other equal-radius circle center through a and b."""
    return sub(add(a, b), o)


def line(circle):
    """Coefficients of the affine part of X²+Y²+uX+vY+w."""
    o, r2 = circle
    return (-2*o[0], -2*o[1], distance2(ORIGIN, o)-r2)


def solve(circles):
    rows = list(map(line, circles))
    a, b, c = sub(rows[1], rows[0])
    d, e, f = sub(rows[2], rows[0])
    det = a*e-b*d
    check(det != 0, "Dependent circle differences")
    return (F(b*f-c*e, det), F(c*d-a*f, det))


def main():
    pts = [ORIGIN]
    choices = []
    for o, offset, slopes in DATA:
        a, b, *others = [on_circle(o, k) for k in slopes]
        triple = [add(p, offset) for p in others]
        r2 = radius2(*triple)
        check(radius2(ORIGIN, a, b) == r2, "False test at origin")
        twin = reflected(o, a, b)
        check(twin != o, "Diameter base")
        for center in (o, twin):
            check(distance2(center, a) == distance2(center, b) == r2,
                  "Incorrect circle")
        choices.append(((o, r2), (twin, r2)))
        pts.extend([a, b, *triple])
    certify_position(pts)

    # The cleared squared radius equation is the product of the
    # two circle equations times |a-b|^2, by the Gram identity.
    # Each choice has at most one candidate over C, by subtraction.
    solutions = []
    for selected in product(*choices):
        candidate = solve(selected)
        if all(distance2(candidate, o) == r2 for o, r2 in selected):
            solutions.append(candidate)
    check(solutions == [ORIGIN], "Expected the origin and no other root")
    print("16 GP points, 3 comparisons, 8 circle choices, unique complex root (0,0)")


if __name__ == "__main__":
    main()
