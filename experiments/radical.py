#!/usr/bin/env python3
"""Exact circle and radical sign checks for reconstruction.md §2 (Python 3.9+)."""

from dataclasses import dataclass
from fractions import Fraction
from itertools import count

if __package__:
    from .cube import check, radius2
else:
    from cube import check, radius2


@dataclass(frozen=True)
class Term:
    """a + b*z, where z is the i-th formal root and z² = d."""

    i: int
    d: object
    a: object
    b: object

    def align(self, other):
        # Both operations are commutative. Split at the most recent root.
        if isinstance(other, Term):
            if other.i > self.i:
                return other.align(self)
            if other.i == self.i:
                return self.i, self.d, self.a, self.b, other.a, other.b
        return self.i, self.d, self.a, self.b, other, 0

    def __add__(self, other):
        i, d, a, b, c, e = self.align(other)
        return Term(i, d, a + c, b + e)

    def __mul__(self, other):
        i, d, a, b, c, e = self.align(other)
        return Term(i, d, a*c + b*e*d, a*e + b*c)

    __radd__ = __add__
    __rmul__ = __mul__

    def __sub__(self, other):
        return self + (-1)*other

    def __rsub__(self, other):
        return other + (-1)*self


def sign(x):
    if not isinstance(x, Term):
        return (x > 0) - (x < 0)
    a, b, d = x.a, x.b, x.d
    sa, sb = sign(a), sign(b)
    if not sb or not sign(d):
        return sa
    if not sa or sa == sb:
        return sb
    return sa * sign(a*a - b*b*d)


indices = count()


def root(d):
    # Never identify two generators, even if they have the same square.
    check(sign(d) >= 0, "Negative radicand")
    return Term(next(indices), d, 0, 1)


def circle(a, b, rho, branch=1):
    """Rational chord endpoints and squared radius."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    length2 = dx*dx + dy*dy
    if not length2:
        return None
    d = Fraction(rho, length2) - Fraction(1, 4)
    if d < 0:
        return None
    t = branch * root(d)
    return Fraction(a[0]+b[0], 2) - dy*t, Fraction(a[1]+b[1], 2) + dx*t, rho


def intersections(first, second):
    """Return both slots as (X, Y, Z) with positive denominator Z."""
    x, y, rho = first
    u, v, other = second
    dx, dy = u-x, v-y
    d = dx*dx + dy*dy
    if sign(d) == 0:
        return ()
    h = d + rho - other
    disc = 4*rho*d - h*h
    if sign(disc) < 0:
        return ()
    # Clearing 2d avoids division in a ring that can have zero divisors.
    t = root(disc)
    slots = tuple((2*d*x + h*dx - s*dy*t, 2*d*y + h*dy + s*dx*t, 2*d)
                  for s in (1, -1))
    for X, Y, Z in slots:
        for a, b, r in (first, second):
            p, q = X - Z*a, Y - Z*b
            check(sign(p*p + q*q - r*Z*Z) == 0, "Point off circle")
    return slots


def compare(slot, x, y):
    X, Y, Z = slot
    return sign(X - x*Z), sign(Y - y*Z)


def main():
    r = radius2((0, 0), (1, 0), (0, 3))
    s = radius2((0, 0), (1, 0), (0, 4))
    a = circle((-1, 0), (1, 0), r)
    b = circle((0, 1), (2, 1), s)
    # Centres (0, √6/2) and (1, 1 + √13/2). Conjugating √6 changes
    # the discriminant's sign, so it is not a square in Q(√6, √13).
    p, q = intersections(a, b)
    check(compare(p, -1, 2) == (-1, 1), "Wrong first branch")
    check(compare(q, 1, 1) == (1, -1), "Wrong second branch")
    check(not intersections(circle((-1, 0), (1, 0), r, -1), b), "Conjugate")

    # Independent formal generators for equal centre heights. The last
    # radical is √24 = 4*(√6/2), so one intersection is exactly rational.
    p, q = intersections(a, circle((1, 0), (3, 0), r))
    check(compare(p, 1, 2*a[1]) == (0, 0), "Dependent radicals")
    check(compare(q, 1, 0) == (0, 0), "Shared chord endpoint")
    tiny = Fraction(1, 2**200)
    check(compare(q, 1-tiny, tiny) == (1, -1), "Lower neighbour")
    check(compare(q, 1+tiny, -tiny) == (-1, 1), "Upper neighbour")

    unit = circle((-1, 0), (1, 0), 1)
    for other, x in ((circle((1, 0), (3, 0), 1), 1),
                     (circle((-1, 0), (3, 0), 4), -1)):
        p, q = intersections(unit, other)
        check(compare(p, x, 0) == compare(q, x, 0) == (0, 0), "Tangency")
    check(circle((0, 0), (0, 0), 1) is None, "Repeated endpoint")
    check(circle((0, 0), (3, 0), 1) is None, "Oversized chord")
    check(not intersections(a, circle((-1, 0), (1, 0), r)), "Same circle")
    check(not intersections(unit, circle((-2, 0), (2, 0), 4)), "Concentric")
    print("Exact signs verified: nested and dependent roots, both tangencies and guards.")


if __name__ == "__main__":
    main()
