"""Exact checks for notes/gradient-lines.md, using only the standard library."""
from fractions import Fraction as F
from itertools import combinations


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def exponents():
    h, tau, q = F(5257, 1452), F(40, 137), F(33607, 6849)
    a, b, d = F(280, 761), F(726, 761), F(901, 2904)
    check(3 + 2*d == h and a + (4 - 4*d)*b == 3, "max line")
    check(4*(F(15, 4) - h) == F(188, 363), "delta range")
    cutoff = F(16, 25)
    check(3 + 2*cutoff == F(107, 25) < 4 + tau, "small lines")
    check(F(980, 503) < 2 < 4 - 2*cutoff == F(68, 25) < 8, "range")
    check(F(980, 503) < 4 - 4*d < 8, "range without motions")
    check(b < 1 and 2 + a + 2*b < 4 + tau, "sextics")
    H = F(0)
    active = []
    for j in range(1, 9):
        H += F(1, j)
        cap = max(j + (2-j*H)*t for t in (tau, F(1)))
        check(cap <= 2 + tau, ("component", j, cap))
        if cap == 2 + tau:
            active.append(j)
    check(active == [6], "extremizer")
    theta = F(3691, 4329)
    check(2*a < 1 and tau > a*(1-theta), "restricted summation")
    check(8*theta > F(68, 25), "restricted range")
    H = F(1)
    for j in range(2, 9):
        H += F(1, j)
        lam = 1/(j*H)
        check(1/H >= a and 1-2*lam >= 0, "weight interpolation")
        check((j-2+tau)*lam <= tau, "weighted moment")
    full = 8+tau-a*(1-theta)
    check(full == F(3717929504, 451328553), "new full exponent")
    print("full after summing ranks", full)
    print("max line exponent", h, "tangent exponents", 8+tau, q+3+tau)


def plus(a, b):
    return a[0]+b[0], a[1]+b[1]


def times(t, a):
    return t*a[0], t*a[1]


def minus(a, b):
    return a[0]-b[0], a[1]-b[1]


def dot(a, b):
    return a[0]*b[0]+a[1]*b[1]


def det(a, b):
    return a[0]*b[1]-a[1]*b[0]


def unit(t):
    return (1-t*t)/(1+t*t), 2*t/(1+t*t)


def general(points):
    for p, q, r in combinations(points, 3):
        if not det(minus(q, p), minus(r, p)):
            return False
    for p, q, r, s in combinations(points, 4):
        a, b, c = (minus(y, p) for y in (q, r, s))
        if not (dot(a, a)*det(b, c) + dot(b, b)*det(c, a)
                + dot(c, c)*det(a, b)):
            return False
    return True


def direct_gradient(a, b):
    # Differentiate Q(a-x)Q(b-x)Q(a-b) / det(a-x,b-x)^2 at x=0.
    z = minus(a, b)
    r = dot(a, a)*dot(b, b)*dot(z, z)/det(a, b)**2
    log_deriv = plus(plus(times(-2/dot(a, a), a), times(-2/dot(b, b), b)),
                     times(-2/det(a, b), (z[1], -z[0])))
    return r, times(r, log_deriv)


def finite_example():
    points = [(F(0), F(0))]
    gradients = set()
    for j in range(2, 50):
        o = unit(F(1, j))
        lam = F(1, 3)/o[0]
        a = plus(o, unit(F(j+2, j+4)))
        u = minus(o, times(1-lam, a))
        b = plus(a, times(2*dot(minus(o, a), u)/dot(u, u), u))
        if not general(points + [a, b]):
            continue
        r, g = direct_gradient(a, b)
        check(r == 4 and g == times(-8*lam, o), "gradient")
        check(g[0] == F(-8, 3) and g not in gradients, "line")
        check(all(dot(v, v) != 4 for v in (a, b, minus(a, b))), "right")
        # Translate test with a nonunit normal. The equation is homogeneous.
        z = minus(a, b)
        nu = z[1], -z[0]
        t = dot(nu, minus(a, o))
        c = g[0]
        check(dot(plus((8*t, F(0)), times(c, nu)), o) == -c*t, "center")
        points.extend((a, b))
        gradients.add(g)
        if len(gradients) == 8:
            break
    check(len(gradients) == 8 and len(points) == 17, "fixture")
    print("general position:", len(points), "points,", len(gradients),
          "distinct gradients with first coordinate -8/3 at radius 1")


if __name__ == "__main__":
    exponents()
    finite_example()
