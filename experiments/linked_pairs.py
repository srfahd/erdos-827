"""An exact example and exponent checks for notes/linked-pairs.md.

Use Python 3.13 and SymPy 1.14. Run from the repository root.
"""
from fractions import Fraction as F
import sympy as sp

from gradient_lines import (check, det, direct_gradient, dot, general, minus,
                            plus, unit)


def anchor(center, slope):
    # Rotate the vector from the center to the pivot (0,0).
    u, v = unit(F(slope))
    x, y = center
    return plus(center, (v*y-u*x, -u*y-v*x))


def two_bases(parameter, j, k):
    # Centers for fixed a=(1,0), c=(0,2) at the same distance from 0.
    q = F(parameter)
    t = (q + F(3, 4)/q)/2
    s = (q - F(3, 4)/q)/2
    o1, o2 = (F(1, 2), t), (s, F(1))
    check(dot(o1, o1) == dot(o2, o2), "radii")
    return anchor(o1, j), anchor(o2, k)


def sextic(a, b, c, d):
    X, Y = sp.symbols("X Y")
    def terms(u, v):
        s, t = minus(u, (X, Y)), minus(v, (X, Y))
        return dot(s, s)*dot(t, t)*dot(minus(u, v), minus(u, v)), det(s, t)**2
    n1, d1 = terms(a, b)
    n2, d2 = terms(c, d)
    f = sp.Poly(n1*d2 - n2*d1, X, Y, domain=sp.QQ)
    check(f.total_degree() == 6 and f.is_irreducible, "rational sextic")
    check(f.eval({X: 0, Y: 0}) == 0, "common pivot")
    normal = f.coeff_monomial(X), f.coeff_monomial(Y)
    check(normal != (0, 0), "smooth rational point")
    # Conjugates of an absolute factor of a rationally irreducible
    # polynomial are transitive. At a rational zero they would all
    # vanish, contradicting smoothness if there were several.
    return normal


def example():
    a, c = (F(1), F(0)), (F(0), F(2))
    b, d = two_bases(2, 2, 3)
    h, i = two_bases(3, 5, 7)
    points = [(F(0), F(0)), a, c, b, d, h, i]
    check(general(points), "general position")
    radii, normals = [], []
    for u, v in [(b, d), (h, i)]:
        r, g = direct_gradient(a, u)
        s, j = direct_gradient(c, v)
        check(r == s, "radius equality")
        for p, q in ((a, u), (c, v)):
            for side in (p, q, minus(p, q)):
                check(dot(side, side) != r, "right triangle")
        normal = sextic(a, u, c, v)
        check(det(normal, minus(g, j)) == 0, "direction")
        radii.append(r)
        normals.append(normal)
    check(radii[0] != radii[1] and det(*normals) != 0, "transverse pair")
    print("pivot and sextuple", [(str(s), str(t)) for s, t in points])
    print("squared diameters", *radii, "normal determinant", det(*normals))


def arithmetic():
    h = F(5257, 1452)
    limit = 2*(F(15, 4)-h)
    check(limit == F(94, 363), "delta limit")
    check(F(18, 5) < h, "monochromatic cost")
    for delta in [F(0), limit]:
        e = F(15, 4)-delta/2
        p = -F(3, 4)+delta/10
        check(e == F(3, 2)+(F(9, 2)-delta)/2, "energy exponent")
        check(1+e+6*p == 1+p, "six vertices")
        check(max(e+5*p, 3+4*p) < 1+p, "five or four vertices")
        check(1/(1+p) == 20/(5+2*delta), "threshold")


if __name__ == "__main__":
    arithmetic()
    example()
