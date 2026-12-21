"""Exact finite checks for notes/restriction.md and notes/variable.md.

Use an integer realization of two-digit weights, without perturbation.
For larger examples only the combinatorics of the exponents is tested.
"""
from itertools import combinations, combinations_with_replacement, product
from math import comb


def det3(a, b, c):
    x, y = a
    z, w = b
    u, v = c
    return (z-x)*(v-y)-(w-y)*(u-x)


def circle(a, b, c, z):
    def distance2(p):
        return (p[0]-z[0])**2 + (p[1]-z[1])**2
    return (distance2(a)*det3(z,b,c) + distance2(b)*det3(z,c,a)
            + distance2(c)*det3(z,a,b))


def local():
    # 1,5,25,125 encode every monomial of degree <= 4.
    # The base exceeds the determinant coefficient l1 bound 24 * 2 * 2**4.
    base = 10000
    x = sorted(i*base**120+j for i, j in product(range(2), repeat=2))
    y = sorted(i*base**124+j*base**100 for i, j in product(range(2), repeat=2))
    grid = list(product(x, y))
    zeros = 0
    for group in combinations(grid, 4):
        if not circle(*group):
            assert sum(len(set(row)) for row in zip(*group)) <= 6
            zeros += 1
    assert zeros >= 36
    print(f"Four-label determinant zeros {zeros} of {comb(16, 4)}")
    return grid, base**260


def exterior(grid, step):
    # Check every intermediate row and column for each orientation of the
    # limiting triangle. Sample offsets at both endpoints of the probes.
    cases = 0
    for vertical, sign, other in product((False, True), (-1, 1), (-1, 1)):
        def shift(p, u, v):
            if vertical:
                u, v = v, u
            return p[0]+u*step, p[1]+v*step
        for p, q in product(grid[::5], repeat=2):
            b, c = shift(p, 2*sign, 0), shift(q, sign, other)
            for z in grid:
                orient = det3(b, c, z)
                assert orient
                for a in grid:
                    i = int(vertical)
                    if a[i] != z[i]:
                        value = circle(b, c, z, a)
                        assert value*orient*sign*(a[i]-z[i]) > 0
                        cases += 1
    print(f"Strict exterior probe comparisons {cases}")


def exponents(d):
    M = 10*(2*d)**4
    E = [sum((M*i)**j for j in range(5)) for i in range(1, 2*d+1)]
    sums = {sum(x) for k in range(5) for x in combinations_with_replacement(E, k)}
    assert len(sums) == comb(2*d+4, 4)
    for L in range(1, d):
        m = (3*L+1)//2
        if m < d:
            assert E[2*m] > 4*E[2*L-1]
    levels = [sum(16*(v-E[0]) < i*(E[-1]-E[0]) for v in E)
              for i in range(1,17)]
    assert levels == sorted(levels)
    print(f"d={d}, distinct sums {len(sums)}, prefix counts {levels}")


if __name__ == "__main__":
    exterior(*local())
    for d in (4, 10, 24):
        exponents(d)
