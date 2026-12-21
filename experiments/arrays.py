#!/usr/bin/env python3
"""Small exact checks for arrays.md. Python 3.9+, no dependencies."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product

if __package__:
    from . import cube, sharp
else:
    import cube, sharp


def unit(t):
    return Fraction(1-t*t, 1+t*t), Fraction(2*t, 1+t*t)


def plus(a, b):
    return a[0]+b[0], a[1]+b[1]


def small_array():
    indices = range(2)
    triples = tuple(product(indices, repeat=3))
    parameters = (3, -17, 81, -2, 6, 51, -38, 13)
    u = dict(zip(triples, map(unit, parameters)))
    x = {(i, j): plus(u[i, j, 0], u[i, j, 1]) for i, j in product(indices, repeat=2)}
    y = {(j, k): plus(u[0, j, k], u[1, j, k]) for j, k in product(indices, repeat=2)}
    z = {(k, i): plus(u[i, 0, k], u[i, 1, k]) for k, i in product(indices, repeat=2)}
    points = tuple(v for a in (x, y, z) for v in a.values())
    cube.check(len(points) == 12, "Array size")
    cube.certify_position(points)
    for i, j, k in triples:
        vertices = (x[i, j], y[j, k], z[k, i])
        cube.check(all(cube.distance2(v, u[i, j, k]) == 1 for v in vertices), "Center")
        cube.check(cube.radius2(*vertices) == 1, "Radius")
    print("s=2, 12 rational points in general position, all 8 radii equal 1.")


def mul(a, b):
    return tuple(a[i] for i in b)


def inv(a):
    return tuple(a.index(i) for i in range(len(a)))


def histogram(triples):
    return Counter(cube.radius2(*t) if len(set(t)) == 3 else None for t in triples)


def group_check():
    group = tuple(permutations(range(3)))
    cube.check(any(mul(a, b) != mul(b, a) for a, b in product(group, repeat=2)),
               "The example must be noncommutative")
    cube.certify_position(sharp.POINTS)
    for shift in range(6):
        def label(t):
            return dict(zip(group, sharp.POINTS[t:] + sharp.POINTS[:t]))

        a, b, c = label(0), label(shift), label((2*shift) % 6)
        direct = histogram((a[g], b[h], c[inv(mul(g, h))])
                           for g, h in product(group, repeat=2))
        lifted = histogram((a[mul(inv(i), j)], b[mul(inv(j), k)], c[mul(inv(k), i)])
                           for i, j, k in product(group, repeat=3))
        cube.check(direct[None] <= 3*len(group), "Too many degenerate triples")
        cube.check(lifted == Counter({r: len(group)*v for r, v in direct.items()}),
                   "Lifted counts disagree")
    print("S3, 6 labellings, exact histograms including degeneracies agree.")


if __name__ == "__main__":
    small_array()
    group_check()
