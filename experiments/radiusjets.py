"""Exact checks for jets.md, using Python's standard library."""
from fractions import Fraction as Q
from itertools import permutations
from math import prod
from random import Random


def area(x):
    a, b, c, d = x
    return a*d-b*c


def numerator(x):
    a, b, c, d = x
    return (a*a+b*b)*(c*c+d*d)*((a-c)**2+(b-d)**2)


def diff(f, x, i):
    # Central stencil through order eight, exact on the polynomials here.
    def at(j):
        y = list(x)
        y[i] += j
        return f(y)
    return sum(Q(w, 840)*(at(k)-at(-k))
               for k, w in enumerate((672, -168, 32, -3), 1))


def gradient_num(x, i):
    return area(x)*diff(numerator, x, i)-2*numerator(x)*diff(area, x, i)


def determinant(rows):
    n = len(rows)
    total = 0
    for p in permutations(range(n)):
        inv = sum(p[i] > p[j] for i in range(n) for j in range(i+1, n))
        total += (-1)**inv*prod(rows[i][p[i]] for i in range(n))
    return total


def jacobian():
    x = (1, 0, 2, 2)
    g = [gradient_num(x, i) for i in range(4)]
    assert g[0] == -32
    mat = [[diff(lambda y: gradient_num(y, i), x, j)
            for j in range(4)] for i in range(4)]
    hessian = [[(mat[i][j]-3*g[i]*diff(area, x, j)/area(x))/area(x)**3
                for j in range(4)] for i in range(4)]
    assert determinant(hessian) == -6000
    assert determinant(mat) == -172032000
    print("G", *g, "Jacobian", determinant(mat))


def margins():
    h, k, m, precision = map(Q, ("0.000001", "0.8634", "0.5465", "1.41"))
    assert m-4*(1-k)-2*h > Q("0.00009")
    assert precision-k-h > m and 2*k > precision
    bound = 1+2*k**3+((2*h)**3-(k-2*h)**3)/2
    assert bound < Q("1.9656") < Q(1018, 205)-3
    assert 1+Q(1, 320) < precision
    print("Exact multiplicity exponent", bound)

def interpolate(values):
    # Newton forward interpolation at integer nodes starting at zero.
    coeff = [Q(0)]*len(values)
    basis = [Q(1)]
    for i in range(len(values)):
        for j, a in enumerate(basis):
            coeff[j] += values[0]*a
        values = [b-a for a, b in zip(values, values[1:])]
        basis = [(a-i*b)/(i+1) for a, b in
                 zip([Q(0)]+basis, basis+[Q(0)])]
    return coeff


def rank(rows):
    a = [[Q(y) for y in row] for row in rows]
    r = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        for i in range(r+1, len(a)):
            if a[i][j]:
                f = a[i][j]/a[r][j]
                a[i] = [x-f*y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def multiplication(x, ell, m):
    # Include u as a common factor of all coordinates.
    values = [[sum(a*u**j for j, a in enumerate(poly, 1)) for poly in x]
              for u in range(7*len(x[0])+1)]
    g = [interpolate([gradient_num(y, i) for y in values]) for i in range(4)]
    assert all(not any(poly[:7]) for poly in g)
    return rank([([0]*j+poly)[:m] for poly in g for j in range(ell)])

if __name__ == "__main__":
    jacobian()
    margins()
    rng = Random(827)
    for ell in (1, 2, 3, 4):
        m = 7+4*ell
        x = [[v]+[rng.randint(-10, 10) for _ in range(5)]
             for v in (1, 0, 0, 1)]
        assert multiplication(x, ell, m) == 4*ell
        assert multiplication(x, ell, m-1) == 4*ell-1
        # A family whose displacements are proportional to one series.
        y = [[j, 2*j, 3*j, 0] for j in (1, 0, 0, 1)]
        assert multiplication(y, ell, m) == ell
        print("Full, short and deficient ranks", 4*ell, 4*ell-1, ell)
