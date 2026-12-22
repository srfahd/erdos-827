"""Finite exact checks for proper-factors.md. Requires SymPy.

Run with uv run --with sympy python -B -O experiments/proper_factors.py.
Factorization over Q in these examples does not test real irreducibility.
"""
from itertools import combinations, product
from math import comb, lcm

import sympy as sp

x, y, z, w = sp.symbols("x y z w")
I = sp.I
cross = ((0, 2), (0, 3), (1, 2), (1, 3))


def check(ok, where):
    if not ok:
        raise ArithmeticError(where)


def zero(t):
    return sp.expand(sp.radsimp(t)) == 0


def bar(t):
    return sp.conjugate(t)


def norm(t):
    return sp.expand(t * bar(t))


def point(t):
    return sp.re(t), sp.im(t)


def length(a, b):
    return norm(a-b)


def signed_area(a, b, c):
    return sp.im(bar(b-a)*(c-a)).expand()


def radius_sq(a, b, c):
    return length(a, b)*length(b, c)*length(c, a)/(4*signed_area(a, b, c)**2)


def comparison(a, b, c, d):
    def pair(p, q):
        u, v = point(p)
        r, s = point(q)
        prod = ((x-u)**2 + (y-v)**2)*((x-r)**2 + (y-s)**2)
        return prod, ((r-u)*(y-v)-(s-v)*(x-u))**2/length(p, q)

    ab, l = pair(a, b)
    cd, m = pair(c, d)
    return sp.Poly(ab*m-cd*l, x, y, domain=sp.QQ)


def isotropic(g):
    return sp.expand(g.as_expr().subs({x: (z+w)/2, y: (z-w)/(2*I)}))


def hermitian(g, anchors, weights):
    f = isotropic(g)
    check((sp.degree(f, z), sp.degree(f, w)) == (2, 2), "bidegree")
    mat = sp.Matrix(4, 4, lambda i, j: sp.simplify(
        weights[i]*bar(weights[j])*f.subs({z: anchors[i], w: bar(anchors[j])})))
    check(all(zero(v) for v in mat-mat.H), "Hermitian")
    check(all(zero(v) for v in mat*sp.ones(4, 1)), "row sums")
    # The row and column sums cancel the common shift in the quadratic
    # coefficient of the cubic Lagrange basis at the four anchors.
    top = sum(anchors[i]*bar(anchors[j])*mat[i, j] for i, j in product(range(4), repeat=2))
    check(zero(top - f.coeff(z, 2).coeff(w, 2)), "mixed interpolation coefficient")
    missing = {pair for pair in cross if zero(mat[pair])}
    check(len(missing) == 2, "cross zero count")
    for i, a in enumerate(anchors):
        row = f.subs(z, a)
        degree = 2 - sum(i in pair for pair in missing)
        for j in range(degree+1):
            check(zero(sp.diff(row, w, j).subs(w, bar(a))) == (j < degree),
                  ("root multiplicity", i, degree))
        if degree == 2:
            check(zero(sp.diff(f, z).subs({z: a, w: bar(a)})), "singular point")
    return mat, missing


def example(label, c, d, degrees, pattern=None):
    a, b = sp.Integer(0), sp.Integer(1)
    anchors = (a, b, c, d)
    check(all(not zero(signed_area(*t)) for t in combinations(anchors, 3)), "collinear")
    check(not zero(sp.Matrix([[1, *point(t), norm(t)] for t in anchors]).det()), "circle")
    f = comparison(*anchors)
    scalar, factors = f.factor_list()
    check(sorted(g.total_degree() for g, k in factors for _ in range(k)) == degrees, label)
    check((f.total_degree() < 6) == zero(sp.im(d-c)), "parallel drop")
    poly = isotropic(f)
    for i, p in enumerate(anchors):
        row = sp.Poly(poly.subs(z, p), w, extension=True)
        other = anchors[2:] if i < 2 else anchors[:2]
        check(row.degree() == 4 and zero(row.as_expr() - row.LC()*(w-bar(p))**2
              *sp.prod(w-bar(t) for t in other)), ("formula (1)", label, i))
    weights = [1/sp.prod(p-q for q in anchors if q != p) for p in anchors]
    prod_ab = 1/(4*c*d*(1-bar(c))*(1-bar(d)))
    prod_cd = -1/(4*length(c, d)*c*(c-1)*bar(d)*(bar(d)-1))
    for (i, j), expected in [((0, 1), prod_ab), ((2, 3), prod_cd)]:
        value = poly.subs({z: anchors[i], w: bar(anchors[j])})
        check(zero(weights[i]**2*bar(weights[j])**2*value - expected), ("formula (2)", label))
    if pattern:
        ((g, ng), (h, nh)) = factors
        check(ng == nh == 1, "simple factors")
        A, left = hermitian(g.mul_ground(scalar), anchors, weights)
        B, right = hermitian(h, anchors, weights)
        check(left ^ right == set(cross), "complementary zeros")
        check(zero(A[0, 1]*B[0, 1]-prod_ab) and zero(A[2, 3]*B[2, 3]-prod_cd),
              "entrywise products")
        shared = len(set().union(*left)) == 3
        check(shared == (pattern == "shared"), label)
        if shared:
            check(zero(radius_sq(a, b, c)-radius_sq(a, b, d)), "equal radii")
            check(not zero(length(a, b)-length(c, d)), "unequal lengths")
        else:
            check(zero(length(a, b)-length(c, d)), "equal lengths")
            for mat in (A, B):
                check(zero(norm(mat[0, 1])-norm(mat[2, 3])), "cycle modulus")
    print(label, "factor degrees over Q", degrees)


def multiplicity():
    # Points (Lt,L/t) on xy=L^2 with |t|>=2. No three collinear.
    # Four concyclic parameters would have product 1 by the circle quartic.
    labels = [t for j in range(2, 8) for t in (j, -j)]
    L = lcm(*range(1, 14))
    def pos(t):
        return L*t, L//t
    def data(edge, t):
        a, b = map(pos, edge)
        r, s = pos(t)
        u, v = a[0]-r, a[1]-s
        h, k = b[0]-r, b[1]-s
        return ((u*u+v*v)*(h*h+k*k)*((u-h)**2+(v-k)**2), (u*k-v*h)**2)

    # t^6 F(Lt,L/t) has degree at most 12. Thirteen zeros certify divisibility.
    samples = {e: [data(e, t) for t in range(1, 14)] for e in combinations(labels, 2)}
    hits = 0
    for e, f in combinations(samples, 2):
        if not set(e).isdisjoint(f):
            continue
        divides = all(a*d == b*c for (a, b), (c, d) in zip(samples[e], samples[f]))
        check(divides == (set(f) == {-v for v in e}), ("fixed base", e, f))
        hits += divides
    n = len(labels)
    check(8*hits == 2*n*(n-2), "ordered multiplicity")
    print("Hyperbola on", n, "points,", 3*comb(n, 4), "base pairings,", 8*hits, "ordered hits")


if __name__ == "__main__":
    example("Shared endpoint", (1-(2+sp.sqrt(3))*I)/2, (1-(2-sp.sqrt(3))*I)/2, [3, 3], "shared")
    example("Disjoint pairs", -3-3*I, -3-2*I, [3, 3], "disjoint")
    example("Parallel chords", -3-3*I, -2-3*I, [2, 3], "disjoint")
    example("Two line factors", (-3+4*I)/5, (2+4*I)/5, [1, 1, 3])
    example("Parallel control", 1+3*I, 5+3*I, [5])
    example("Sextic control", 1+3*I, 5+2*I, [6])
    multiplicity()
