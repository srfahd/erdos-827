"""Exact exponents and a finite width test. Run with Python 3.13."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

from paired_pivots import check, diameter2


def powers():
    # If j coordinates admit O(m^rho) bases, the rank boxes give
    # L >= n^a u^b V^(-c) up to the allowed small losses.
    def lower(j, rho):
        check(j >= rho, "q cancellation")
        return (1 + 1/rho, 1 + (j-1)/rho, 1 - 1/rho)

    four = lower(4, F(4))
    five = lower(5, F(39, 11))
    check(four == (F(5, 4), F(7, 4), F(3, 4)), "four lists")
    check(five == (F(50, 39), F(83, 39), F(28, 39)), "five lists")

    def combine(x, y):
        weight = (2-y[1])/(x[1]-y[1])
        check(0 < weight < 1, "interpolation")
        return tuple(weight*i+(1-weight)*j for i, j in zip(x, y))

    a, b, c = combine(four, five)
    check((a, b, c) == (F(75, 59), 2, F(43, 59)), "main balance")
    check(6-a > F(47, 10), "sparse classes")
    check(3*a/5 < 1 and 4*a/5 < 5-F(34350, 8747), "overlaps")
    check((a-F(5, 4))/c == F(5, 172), "critical width")
    alt, _, slope = combine((F(34, 27), F(17, 9), F(2, 3)), five)
    check(alt == F(80, 63) and slope == F(29, 42), "alternative")
    check((a-alt)/(c-slope) == F(2, 57), "intersection")
    print("Conditional exponent", 5/a, "critical width", (a-F(5, 4))/c)

    d = F(2703, 8747)
    omega = 4-4*d
    q = 7*sum(F(1, j) for j in range(1, 8))
    beta = omega - 7 + q*(3-omega)
    check(q == F(363, 20) and beta == F(1707, 34988), "parameter degree")
    b = F(726, 761)
    lam = F(35, 761)
    nu = 4*b+lam/3
    check(3-nu+b == F(280, 2283) and b/12 > lam, "sublists")
    print("Parameter degree barrier", beta)


def sample(size):
    # Signed points (t,1/t) with |t|>=2. A circle cuts the hyperbola
    # in parameters of product one if it meets it at four points.
    labels = [sign*i for i in range(2, size+2) for sign in (-1, 1)]
    n = len(labels)
    points = [(F(t), F(1, t)) for t in labels]
    radii = {}
    for i, j, k in combinations(range(n), 3):
        x, y, z = [labels[h]**2 for h in (i, j, k)]
        r = F((x*y+1)*(y*z+1)*(z*x+1), x*y*z)
        if k < 10:
            check(r == diameter2(points[i], points[j], points[k]), "radius")
        radii[i, j, k] = r
    count = 3*comb(n, 3)
    u = F(count, n**3)
    m = int(u*n/16)
    cells = [range(i*n//m, (i+1)*n//m) for i in range(m)]
    check(m >= 1 and all(len(c) <= 64/u for c in cells), "cell sizes")
    common = {r: i for i, r in enumerate(sorted(set(radii.values())), 1)}
    # Complete each pivot's partial ordering with its unused radii
    # in numerical order. Unused ranks do not enter the calculation.
    local = [{} for _ in labels]
    widths = [0, 0]
    for a, b in combinations(range(n), 2):
        for cell in cells:
            vals = [[], []]
            for x in cell:
                if x in (a, b):
                    continue
                r = radii[tuple(sorted((a, b, x)))]
                vals[0].append(common[r])
                vals[1].append(local[x].setdefault(r, len(local[x])+1))
            for j in range(2):
                if vals[j]:
                    widths[j] += max(vals[j])-min(vals[j])
    print("n", n, "distinct radii", len(common), "cells", m,
          "normalized sums (numerical, local)",
          *(F(w, n**2*len(common)) for w in widths))


if __name__ == "__main__":
    powers()
    for block in (36, 54):
        sample(block)
