"""Finite exact checks for angle-cycles, two-bases and two-options.

These do not prove the dimension or infinite genericity statements.
"""

from fractions import Fraction
from itertools import combinations
from math import comb

import sympy as sp

from cube import certify_position, check, distance2, radius2, twice_area


def zero(expr, label):
    check(sp.cancel(expr) == 0, label)


def identities():
    x, y, a, b, c, m, p, q = sp.symbols("x y a b c m p q")
    r = x*x + y*y
    f = 4*a + (r-a)**2/y**2
    zero(f - ((r+a)**2 - 4*a*x*x)/y**2, "squared diameter")
    z = sp.sqrt(m-4*a)
    zero((r-a+z*y)*(r-a-z*y) - y*y*(f-m), "circle factors")
    vs = sp.symbols("v:3")
    cs = sp.symbols("c:3")
    ratios = [t*(u+v)/(u-v) for t, u, v in zip(cs, vs, vs[1:]+vs[:1])]
    zero(sum(cs[j]*ratios[j-1]*ratios[j-2] for j in range(3))
         + sp.prod(cs), "triangle trace identity")
    labels = [4*d + (((x-s)**2+y**2-d)/y)**2
              for s, d in zip((0, 1, 3), (3, -2, 6))]
    zero(sum(t/(4*d) for t, d in zip(labels, (3, -2, 6)))-2,
         "diagonal quadric")
    g = -4*a + (r+a)**2/y**2
    h = 4*a + (r-a)**2/x**2
    zero(h*(g-f)+4*a*(h-g), "perpendicular exceptional triple")
    num = ((a-c)*q-(b-c)*p)**2
    den = (a*q-b*p)*(q-p)-(a-b)**2
    repl = {p: (r-a)/y, q: (r-b)/y}
    zero(num.subs(repl)/den.subs(repl) - (r-c)**2/x**2, "elimination")
    cross = sp.Poly(num*den.subs(p, -p)-num.subs(p, -p)*den, p, q)
    zero(cross.coeff_monomial(p*q)-4*(a-b)**2*(a-c)*(b-c), "odd term")
    check(2*9*6 - 6**2 == 72, "evaluation dimension")
    d = 6**3
    count = lambda i: comb(i+2, 2)
    check(max(count(i)+count(d-i)-2 for i in range(d+1)) == 23652,
          "polynomial cover")
    print("identities OK, evaluation dimension 72, cover threshold 23653")


def point(i, slope):
    # Second meeting of y = slope*x with the chosen circle.
    t = Fraction(slope)
    x = 2*(1 if i == 0 else 2*t)/(1+t*t)
    return (x, t*x)


def real_seed():
    origins = [(0, 0), (101, 83)]
    slopes = [[(2, 3), (5, 7)], [(11, 13), (17, 19)]]
    all_points = []
    sides = []
    for origin, choices in zip(origins, slopes):
        all_points.append(origin)
        centers = [(1, 0), (0, 2)]
        check(twice_area((0, 0), *centers) != 0, "dependent normals")
        for i, chord in enumerate(choices):
            u, v = (point(i, t) for t in chord)
            target = 4**i
            check(distance2(u, centers[i]) == distance2(v, centers[i])
                  == target, "circle")
            check(distance2(u, v) != 4*target, "diameter")
            check(radius2((0, 0), u, v) == target, "radius")
            sides.extend(distance2(*pair)
                         for pair in combinations(((0, 0), u, v), 2))
            all_points.extend((origin[0]+x, origin[1]+y) for x, y in (u, v))
    certify_position(all_points)
    check(len(set(sides)) == 12, "repeated sides")
    print("real seed OK, 10 points in general position, 12 distinct sides")


if __name__ == "__main__":
    identities()
    real_seed()
