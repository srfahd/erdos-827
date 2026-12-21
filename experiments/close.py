"""Exact finite checks for close.md. Run with SymPy 1.14.0."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product

from sympy import I, cancel, diff, expand, gcd, resultant, symbols


def norm(v):
    return sum(c*c for c in v)


def delta(u, v):
    return tuple(a-b for a, b in zip(u, v))


def det(u, v):
    return u[0]*v[1]-u[1]*v[0]


def radius4(x, a, b):
    u, v = delta(x, a), delta(x, b)
    return norm(delta(a, b))*norm(u)*norm(v)/det(u, v)**2


def critical():
    x, y, a, b, d, lam = symbols("x y a b d lam")
    # Endpoints (-d,0),(d,0) and circles with centers (0,+-y).
    p = (x, a)
    q = (-d, 0)
    r = (d, 0)
    v = 4*(d**2+y**2)
    lhs = (radius4(p, q, r)-v)*det(delta(p, q), delta(p, r))**2
    rhs = 4*d**2*((x**2+a**2-d**2)**2-4*a**2*y**2)
    assert cancel(lhs-rhs) == 0

    # Parabola, a regularized endpoint and an alternate isotropic zero.
    f = (1+(x+a)**2)*(1+(x+b)**2)*(1+(a+b)**2)
    Q, R = (a, a*a), (b, b*b)
    assert cancel(radius4((x, x*x), Q, R)-f) == 0
    tangent = (1, 2*a)
    endpoint = norm(delta(Q, R))**2*norm(tangent)/det(tangent, delta(Q, R))**2
    assert cancel(f.subs(x, a)-endpoint) == 0
    alt = I-a
    assert expand(alt+I*alt**2-a-I*a**2) == 0
    assert expand(f.subs(x, alt)) == 0
    assert expand(diff(f, x).subs(x, alt)) != 0
    crit = resultant(f-lam, diff(f, x), x)
    left = crit.subs({a: 2, b: 7})
    right = crit.subs({a: 3, b: 11})
    assert gcd(left, right).as_poly(lam).degree() == 0
    print("Circle factorization, endpoint, simple zero and two disjoint finite branch lists passed")


def g(p, x):
    return (1+p)*x+(1+1/p)/x


def hyperbola():
    params = [F(i, j) for i in range(1, 6) for j in range(1, 6)]
    params = sorted({s*sign for s in params for sign in (-1, 1)})
    for a, b, c in combinations(params, 3):
        triangle = [(x, 1/x) for x in (a, b, c)]
        p = b*b*c*c
        assert radius4(*triangle) == g(p, a*a)+g(p, 1/(b*b))
    labels = sorted({x*x for x in params})
    matched = [(a, b) for i, a in enumerate(labels) for j, b in enumerate(labels)
               if i//4 == j//4]
    witnesses = defaultdict(set)
    exceptional = Counter()
    for (b, bp), (c, cp) in product(matched, repeat=2):
        p, pp = b*c, bp*cp
        k = g(pp, 1/bp)-g(p, 1/b)
        if pp in (p, 1/p) and not k:
            exceptional[b, c] += 1
            continue
        key = (p, pp, -k)
        witness = (1/b, 1/bp)
        assert witness not in witnesses[key]
        assert g(p, witness[0])-g(pp, witness[1]) == -k
        witnesses[key].add(witness)
    assert max(exceptional.values()) <= 4
    assert max(map(len, witnesses.values())) > 1
    print(len(labels), "labels,", len(matched)**2, "comparisons,",
          len(witnesses), "nonexceptional dual cubics passed")


def powers():
    m = F(4, 3)
    assert m*F(9, 4) == 3
    assert 1+m*F(15, 11) < 3 and 1+m*F(4, 3) < 3
    assert 3-F(7, 2)*F(2, 9) == F(20, 9)
    for t, e, e5, e4, target in [
            (F(2, 3), F(13, 3), F(11, 3), 3, F(1, 3)),
            (F(13, 20), F(43, 10), F(7, 2), 2, F(17, 50))]:
        assert (2-t)*F(20, 9) <= 3
        assert 3+2*t == e
        assert min((6-e)/5, (5-e5)/4, F(4-e4, 3)) == target
    assert F(3, 2)/F(23, 10) == F(15, 23)
    assert 2-2*F(15, 23) == F(16, 23)
    print("Incidence, sampling and field exponents passed")


if __name__ == "__main__":
    critical()
    hyperbola()
    powers()
