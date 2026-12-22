"""Exact finite checks of harmonic.md, especially section 6.

These tests do not certify the universal quantifier over pins or samples.
"""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import comb, lcm


def require(ok):
    if not ok:
        raise ArithmeticError("harmonic audit failed")


def sub(x, y):
    return x[0]-y[0], x[1]-y[1]


def area(x, y):
    return x[0]*y[1]-x[1]*y[0]


def norm(x):
    return x[0]**2 + x[1]**2


def cube():
    bits = list(product((0, 1), repeat=5))
    forms = [(4591, 2029, 2917, 2179, 1213, 1373),
             (3733, 1489, 1871, 1471, 1091, 2777)]
    rows = [tuple(f[0]+sum(a*b for a, b in zip(f[1:], x)) for f in forms) for x in bits]
    scale = lcm(*(v for row in rows for v in row))
    pts = [(scale//x, scale//y) for x, y in rows]
    require(len(set(pts)) == len(bits))
    # Three positive and two negative labels generate each target via
    # a split into three masks with the zero vector used twice.
    lookup = dict(zip(bits, pts))
    for target in bits:
        summands = [tuple(x if i % 3 == j else 0 for i, x in enumerate(target))
                    for j in range(3)]
        for col in range(2):
            reciprocal = sum(Fraction(1, lookup[s][col]) for s in summands)
            reciprocal -= Fraction(2, pts[0][col])
            require(1/reciprocal == lookup[target][col])
    sums = {norm(x)+norm(y) for x, y in combinations_with_replacement(pts, 2)}
    require(len(sums) == comb(33, 2))
    radii = set()
    for x, y, z in combinations(pts, 3):
        a, b, c = sub(y, x), sub(z, x), sub(z, y)
        t = area(a, b)
        require(t != 0)
        radii.add(Fraction(norm(a)*norm(b)*norm(c), 4*t*t))
    require(len(radii) == comb(32, 3))  # This also rules out four concyclic.
    print("cube size", len(pts), "distinct radii", len(radii),
          "distinct sums at the origin", len(sums))


def ratios():
    for h in range(3, 402, 2):
        B = [comb(i, i//2) for i in range(h+1)]
        for i in range(1, h+1):
            # Two-case bounds before choosing a sufficiently large h.
            if 2*i <= h:
                require(B[h-i] * (2*h)**i <= B[h] * (h+2)**i)
            else:
                require(B[h-i] * 2**i <= B[h] * (h+1))
        if h <= 13:
            for j in (0, 1):
                k = h//2
                solutions = [s for s in product((0, 1), repeat=h)
                             if sum(s[:k+1])-sum(s[k+1:]) == j]
                require(len(solutions) == B[h])
    print("central binomial ratios checked for odd arities 3 through 401")


if __name__ == "__main__":
    cube()
    ratios()
