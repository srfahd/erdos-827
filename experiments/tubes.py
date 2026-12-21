#!/usr/bin/env python3
"""Exact checks for the projective lift and radial exponents. Python 3.9+."""
from fractions import Fraction as F
from math import prod

if __package__:
    from . import cube
else:
    import cube

check = cube.check
MAPS = (
    ((1, 0, 0, 0), (4, 2, 1, -1), (0, 0, 3, -2), (3, 0, 0, 1)),
    ((2, 1, 0, 1), (1, 1, 1, 0), (0, 1, -2, 1), (2, 0, -1, 1)),
)


def exponents():
    p0, t = F(22, 205), F(1, 100000)
    b0 = 4*p0 + F("63.55")*t
    lam0 = 6*p0 + F("203.1")*t
    check(b0 < F(".43"), "Ball exponent")
    check(lam0 < F("1.55")*b0, "Scale exponent")
    check(F(".43")*F("1.55") < F(11, 16), "Relative size")
    check(F("1.55")*F(122, 205) < 1, "Concentration")
    print("b0 and lambda0", b0, lam0)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def apply(matrix, v):
    return tuple(dot(row, v) for row in matrix)


def plane(a, b, c):
    """Signed cofactors W with W dot d = det(a,b,c,d)."""
    def minor(i, j, k):
        return (a[i]*(b[j]*c[k] - b[k]*c[j]) +
                a[j]*(b[k]*c[i] - b[i]*c[k]) +
                a[k]*(b[i]*c[j] - b[j]*c[i]))
    return -minor(1, 2, 3), minor(0, 2, 3), -minor(0, 1, 3), minor(0, 1, 2)


def replace(seq, i, v):
    return seq[:i] + (v,) + seq[i+1:]


def derivatives(vertices, w, matrix, transpose, radius2):
    # Clear the denominator of R² in the entire quadratic.
    n, d = radius2.numerator, radius2.denominator

    def quadratic(t):
        a, b, c, z = t
        return d*(b*b + c*c - 4*a*z) - 4*n*z*z

    t = apply(transpose, w)
    check(t[3] and quadratic(t) == 0, "Circumradius equation")
    a, b, c, z = t
    g = apply(matrix, (-2*d*z, d*b, d*c, -2*d*a - 4*n*z))
    check(dot(g, w) == 0, "G in witness span")
    k = next(j for j in range(4) if w[j])
    nonzero = False
    for i, v in enumerate(vertices):
        # Cramer's rule gives gamma_i = numerator / w[k].
        numerator = plane(*replace(vertices, i, g))[k]
        for j in range(4):
            def value(h):
                shifted = replace(v, j, v[j] + h)
                return quadratic(apply(transpose, plane(*replace(vertices, i, shifted))))
            # The centered difference is exact since the degree is at most two.
            diff = value(1) - value(-1)
            check(w[k]*diff == -4*numerator*w[j], "Derivative = -2 gamma_i W")
            nonzero |= j > 0 and diff != 0
    check(nonzero, "Missing nonzero spatial derivative")


def cross(x, y):
    return tuple(x[i]*y[j]-x[j]*y[i] for i, j in ((1, 2), (2, 0), (0, 1)))


def projected_derivatives(vertices, transpose, radius2):
    # Use integer representatives for directions and for the plane through A.
    a, b, c = vertices
    x, y = [tuple(a[0]*t-v[0]*s for s, t in zip(a[1:], v[1:])) for v in (b, c)]
    line = cross(x, y)
    check(any(line), "Degenerate pencil")
    n, d = radius2.numerator, radius2.denominator

    def value(first, second):
        normal = cross(first, second)
        coeffs = (-dot(normal, a[1:]),) + tuple(a[0]*t for t in normal)
        u, v, w, z = apply(transpose, coeffs)
        return d*(v*v + w*w - 4*u*z) - 4*n*z*z

    check(value(x, y) == 0, "Witness on conic")
    probes = []
    for order in range(2):
        def difference(i):
            return (value(x, replace(y, i, y[i]+1)) -
                    value(x, replace(y, i, y[i]-1)))
        gradient = tuple(map(difference, range(3)))
        check(not any(cross(gradient, line)), "Direction gradient parallel to line")
        probes.extend(gradient)
        x, y = y, x
    check(any(probes), "No nonzero projected gradient")


def lifts():
    points = tuple(map(cube.project, cube.CUBE))
    radii = cube.radius_table(points)
    check(len(radii) == 560, "Triangle count")
    lifted = tuple((1, x, y, x*x + y*y) for x, y in points)
    for index, matrix in enumerate(MAPS):
        det = dot(plane(*matrix[:3]), matrix[3])
        transpose = tuple(zip(*matrix))
        images = tuple(apply(matrix, v) for v in lifted)
        denominators = {v[0] for v in images}
        check(det and 0 not in denominators, "Invalid projective map")
        check((len(denominators) > 1) == bool(index), "Denominator variation")
        affine = tuple(tuple(F(x, v[0]) for x in v) for v in images)
        for tri, r2 in radii.items():
            vertices = tuple(images[i] for i in tri)
            w = plane(*vertices)
            scale = prod(v[0] for v in vertices)
            normalized = plane(*(affine[i] for i in tri))
            check(w == tuple(scale*x for x in normalized), "Affine normalization")
            original = plane(*(lifted[i] for i in tri))
            check(apply(transpose, w) == tuple(det*x for x in original), "Pullback")
            derivatives(vertices, w, matrix, transpose, r2)
            projected_derivatives(vertices, transpose, r2)
    print(len(MAPS)*len(radii), "projective lift and derivative checks passed.")


if __name__ == "__main__":
    exponents()
    lifts()
