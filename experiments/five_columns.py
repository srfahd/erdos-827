"""Exact checks for five-columns.md. Run with Python 3 and SymPy 1.14."""
from itertools import combinations

from sympy import I, Matrix, Rational as F, cancel, diff, simplify, symbols


def same(x, y, label):
    if cancel(x - y) != 0:
        raise ArithmeticError(label)


u, v, p, q, z, w, t, length = symbols("u v p q z w t length")
coords = (u, v, p, q)
g = (-4*(u-p)*(v-q)*(z-u)*(z-p)*(w-v)*(w-q)
     / ((z-u)*(w-q)-(z-p)*(w-v))**2)
rows = [g.diff(x) for x in coords]
plane = {u: 0, p: 1}
line = {**plane, q: 0}
ku, kv, kp, kq = [cancel(y.subs(line)) for y in rows]
same(ku/(v*kv), 1-1/z-v*(1/w-1/(z*w)), "K")
same(kq/kv, -(1-v/w)**2*(1-(z-1)*v/w)/(1-(z+1)*v/w), "M")
same(g.subs(plane).subs({v: w-t*length, q: w-length}),
     4*z*(z-1)*length*t*(1-t)/(z-(z-1)*t)**2, "fiber")
for i in [0, 1]:
    ratio = (v-q)*(q/v if i == 0 else (1-v)/(1-q))
    for j, entry in enumerate(rows):
        value = cancel(entry.subs({z: i, w: i}).subs(plane)/ratio)
        if j == 2*i:
            if value == 0 or value.free_symbols:
                raise ArithmeticError("test differential")
        else:
            same(value, 0, "test row")
print("Two rows, rational fiber, K and M verified symbolically.")

# Abstract identity for points on the reciprocal circle.
o, ob, r2 = symbols("o ob r2")
si, sj, sk = symbols("si sj sk")


def a(s):
    return (ob+r2/(s-o))*(1-s)


same(-(a(sj)-a(sk))/(sj-sk), ob+(1-o)*r2/((sj-o)*(sk-o)),
     "circumcenter sign")
same((1-o)*r2/((si-o)*(sj-o)*(sk-o))*(o-si)*(o-sj)*(o-sk)
     + r2*(1+o), 2*r2*o, "evaluation at center")

# Independent numerical fixture over the exact Gaussian rationals.
pivots = [(0, 0), (1, 0), (F(1, 4), F(1, 5)), (F(2, 5), F(-1, 3)),
          (F(3, 5), F(1, 4))]
for k in (3, 4):
    for subset in combinations(pivots, k):
        if not Matrix([[1, x, y, x*x+y*y][:k] for x, y in subset]).det():
            raise ArithmeticError("pivot position")
for (x, y), (a0, b0) in combinations(pivots, 2):
    if (x-a0)**2 + (y-b0)**2 > 1:
        raise ArithmeticError("diameter")

# On G3=7 take t=2. Evaluate derivatives of the five by four Jacobian
# after restriction, not the derivatives of a restricted G1 or G2.
z3 = pivots[2][0]+I*pivots[2][1]
w3 = z3.conjugate()
l = 7*(z3-(z3-1)*t)**2/(4*z3*(z3-1)*t*(1-t))
vs, qs = w3-t*l, w3-l
data = []
for x, y in pivots:
    data.append([cancel(h.subs({z: x+I*y, w: x-I*y}).subs(plane)
                        .subs({v: vs, q: qs})) for h in rows])
numerical = []
for j in range(3):
    numerical.append(Matrix([[simplify(diff(h, t, j).subs(t, 2))
                              for h in row] for row in data]))

def det_without(matrix, excluded):
    return matrix.extract([i for i in range(5) if i != excluded], range(4)).det()


def derivative(excluded, order):
    """Leibniz rule applied to rows, once or twice."""
    if order == 0:
        return det_without(numerical[0], excluded)
    kept = [i for i in range(5) if i != excluded]
    ans = 0
    for i in kept:
        a = numerical[0].copy()
        a[i, :] = numerical[order][i, :]
        ans += det_without(a, excluded)
        if order == 2:
            for j in kept:
                if j != i:
                    b = numerical[0].copy()
                    b[i, :] = numerical[1][i, :]
                    b[j, :] = numerical[1][j, :]
                    ans += det_without(b, excluded)
    return cancel(ans)


n5 = cancel(derivative(4, 0))
wr = cancel(Matrix(3, 3, lambda i, j: derivative(int(j), int(i))).det())
for value in (n5, wr):
    if not value.is_finite or value.is_zero is not False:
        raise ArithmeticError("expected finite nonzero determinant")
same(2*F(6, 11) + 3*F(9, 11), F(39, 11), "incidence exponent")
print("Center calculation, nonzero N5 and Wronskian fixture passed.")
print("Five-list exponent 39/11")
