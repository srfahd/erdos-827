"""Exact local checks for notes/four-columns.md. Requires SymPy."""
from itertools import combinations, product
from collections import Counter

from sympy import Matrix, Rational as F, binomial, cancel, expand, symbols


def check(actual, expected, label):
    if actual != expected:
        raise ArithmeticError(f"{label}: got {actual}, expected {expected}")


def norm2(pt):
    return pt.dot(pt)


def differences():
    # Coefficients of t^k obtained from X=jt, Y=binom(j,2)t^2.
    gx, gy, gxx, gxy, gxxx = symbols("gx gy gxx gxy gxxx")
    for k, target in enumerate([gx, gxx+gy, gxxx+3*gxy], 1):
        for r in range(1, k+1):
            value = 0
            for j in range(k+1):
                y = binomial(j, 2)
                term = [0, j*gx, y*gy+j**2*gxx/2,
                        j*y*gxy+j**3*gxxx/6][r]
                value += (-1)**(k-j)*binomial(k, j)*term
            check(expand(value), target if r == k else 0, "difference")
    for triple in combinations(range(4), 3):
        mat = Matrix([[j, binomial(j, 2), 1] for j in triple])
        check(mat.inv()*Matrix([j*j for j in triple]), Matrix([1, 2, 0]),
              "circle through three pivots")
    print("Forward differences and pivot interpolation passed")


def local_data():
    u, v, p, q, x, y, s = symbols("u v p q x y s")
    variables = [u, v, p, q]
    seed = {u: 1, v: 1, p: 1, q: 2}
    g = ((u-p)**2+(v-q)**2)*((u-x)**2+(v-y)**2)*((p-x)**2+(q-y)**2)
    g /= ((u-x)*(q-y)-(p-x)*(v-y))**2
    jet = Matrix([g, g.diff(x), g.diff(x, 2)+g.diff(y),
                  g.diff(x, 3)+3*g.diff(x, y)]).subs({x: 0, y: 0})
    check(jet.subs(seed), Matrix([10, 6, 8, 24]), "jet")
    jac = jet.jacobian(variables).subs(seed)
    check(jac[:3, :3].det(), 1488, "three coordinates")
    check(jac.det(), 2880, "four coordinates")

    # Solve the first three level equations recursively with q=2+s.
    first = jet[:3, :]
    polys = (first-first.subs(seed)).applyfunc(
        lambda z: cancel(z).as_numer_denom()[0])
    inverse = polys.jacobian(variables[:3]).subs(seed).inv()
    series = Matrix([1, 1, 1, 2+s])
    for degree in range(1, 4):
        residual = polys.subs(dict(zip(variables, series)))
        rhs = residual.applyfunc(lambda z: expand(z).coeff(s, degree))
        series[:3, :] = series[:3, :] - inverse*rhs*s**degree

    tangent = series.diff(s).subs(s, 0)
    check(jac*tangent, Matrix([0, 0, 0, F(60, 31)]), "tangent")
    check((jac[:1, 2:]*tangent[2:, :])[0], -F(160, 31), "mixed bases")
    print("Seed, Jacobian and transverse derivatives passed")
    return s, {"A": series[:2, :], "B": series[2:, :], "O": Matrix([0, 0])}


def circles(s, arcs):
    def row(letter, order):
        pt = arcs[letter]
        lift = Matrix([1, *pt, norm2(pt)])
        return lift.applyfunc(lambda z: expand(z).coeff(s, order)).T

    targets = {"AAAA": F(1198592, 7987533129), "BBBB": F(183906250, 7987533129),
               "AAAB": F(752, 89373), "BBBA": -F(21875, 89373),
               "AABB": -F(192, 961), "AAAO": -F(32, 89373),
               "BBBO": -F(34375, 89373), "AABO": -F(16, 31), "BBAO": F(20, 31)}
    for letters, value in targets.items():
        rows = [row(c, letters[:i].count(c)) for i, c in enumerate(letters)]
        check(Matrix.vstack(*rows).det(), value, letters)
    for c, base, derivative in [("A", 2, -F(8, 31)), ("B", F(5, 2), F(25, 124))]:
        pt = arcs[c]
        ratio = norm2(pt)/pt[1]
        check(ratio.subs(s, 0), base, c+" intercept")
        check(ratio.diff(s).subs(s, 0), derivative, c+" derivative")
    print("Nine circle determinants and both intercept tests passed")


def triangles(s, arcs):
    targets = {"AAA": F(1152, 529), "BBB": F(45000, 4489),
               "AAB": 2, "BBA": F(1250, 289), "AAO": 2, "BBO": F(1250, 169)}
    for letters, value in targets.items():
        c, _, d = letters
        pt = arcs[c]
        U = pt.diff(s).subs(s, 0)
        if c == d:
            V = pt.diff(s, 2).subs(s, 0)/2
            numerator = norm2(U)**3
        else:
            V = (arcs[d]-pt).subs(s, 0)
            numerator = norm2(U)*norm2(V)**2
        area = Matrix.hstack(U, V).det()
        check(area != 0, True, letters+" normalized area")
        check(numerator/area**2, value, letters+" squared diameter")
        check(value != 10, True, letters+" separation")
    print("Six limiting triangle tests passed")


def example():
    for m in range(1, 6):
        rows = [(i, j, k, (i+j+k) % m) for i, j, k in product(range(m), repeat=3)]
        for size in range(1, 4):
            for idx in combinations(range(4), size):
                counts = Counter(tuple(r[i] for i in idx) for r in rows)
                check(len(counts), m**size, "projection size")
                check(set(counts.values()), {m**(3-size)}, "projection multiplicity")
    print("Four-column projection counts passed for m=1,...,5")


if __name__ == "__main__":
    differences()
    data = local_data()
    circles(*data)
    triangles(*data)
    example()
