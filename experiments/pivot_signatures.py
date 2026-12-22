"""Exact finite checks for pivot-signatures.md. Python 3, standard library."""
from fractions import Fraction as F
from itertools import combinations


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1) ** i * a * det([r[:i] + r[i + 1:] for r in rows[1:]])
               for i, a in enumerate(rows[0]))


def lift(p):
    x, y = p
    return (x, y, x*x + y*y, 1)


PIVOTS = [(0, 0), (1, 0), (0, 1)]
RADII4 = [F(50), F(130), F(65, 4)]
SEED = [1, 3, 3]


def residual(t, y, u, v):
    x = 2 + t
    g = (x-u)**2 + (y-v)**2
    return [g * ((x-i)**2 + (y-j)**2) * ((u-i)**2 + (v-j)**2)
            - r * ((x-i)*(v-j) - (y-j)*(u-i))**2
            for (i, j), r in zip(PIVOTS, RADII4)]


def coeff(f, k, degree):
    # Recover the coefficient of t^k exactly by forward differences.
    vals = [f(t) for t in range(degree + 1)]
    poly = [F(1)]
    answer = F(0)
    for i in range(degree + 1):
        if k <= i:
            answer += vals[0] * poly[k]
        vals = [b-a for a, b in zip(vals, vals[1:])]
        poly = [(a - i*b)/(i+1) for a, b in
                zip([F(0)] + poly, poly + [F(0)])]
    return answer


def series(vals, t):
    return sum(x*t**i for i, x in enumerate(vals))


def solve():
    pts = PIVOTS + [(2, 1), (3, 3)]
    for p in combinations(pts, 3):
        check(det([(*q, 1) for q in p]) != 0, "collinear seed")
    for p in combinations(pts, 4):
        check(det(list(map(lift, p))) != 0, "concyclic seed")
    check(residual(0, *SEED) == [0]*3, "radii")
    jac = [[coeff(lambda h: residual(0, *[x + h*(i == j)
                for j, x in enumerate(SEED)])[l], 1, 6)
            for i in range(3)] for l in range(3)]
    d = det(jac)
    check(d == -3301200, "Jacobian")
    print("Jacobian determinant", d)
    s = [[x] for x in SEED]

    def error(t):
        return residual(t, *[series(q, t) for q in s])

    for k in (1, 2, 3):
        rhs = [-coeff(lambda t: error(t)[i], k, 6*k) for i in range(3)]
        col = [det([row[:j] + [b] + row[j+1:] for row, b in zip(jac, rhs)])/d
               for j in range(3)]
        for q, x in zip(s, col):
            q.append(x)
    for i in range(3):
        for k in range(4):
            check(coeff(lambda t: error(t)[i], k, 18) == 0, "Taylor residual")

    def mod(x):
        return (x.numerator * pow(x.denominator, 9, 11)) % 11

    check(all(x.denominator % 11 for q in s for x in q), "denominators")
    rows = [list(map(mod, q)) for q in s]
    print("Y, U, V modulo 11", rows)
    check(rows == [[1, 7, 2, 4], [3, 8, 8, 4], [3, 5, 0, 2]], "series")

    def a(t):
        return 2+t, series(s[0], t)

    def b(t):
        return series(s[1], t), series(s[2], t)

    def matrix(f):
        return [[coeff(lambda t: lift(f(t))[i], k, 6)
                 for i in range(4)] for k in range(4)]

    A, B = matrix(a), matrix(b)
    ds = list(map(mod, [det(A), det(B), det([A[0], B[0], A[1], B[1]])]))
    print("Lift determinants modulo 11", ds)
    check(ds == [1, 1, 9], "lifted spans")
    speed = coeff(lambda t: sum((x-y)**2 for x, y in zip(a(t), b(t))), 1, 6)
    print("Squared length derivative modulo 11", mod(speed))
    check(mod(speed) == 6, "length derivative")
    check(3 - F(7, 2)*F(2, 9) == 2 + F(2, 9), "moment balance")


if __name__ == "__main__":
    solve()
