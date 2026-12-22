"""Exact checks for notes/three-levels.md. Run with SymPy 1.14 and python -B -O."""
from itertools import combinations

from sympy import I, Matrix, Poly, Rational, cancel, symbols


def check(actual, target, label):
    error = cancel(actual - target)
    if error != 0:
        raise ArithmeticError(f"{label} has residual {error}")


a, b, t, s, u, v, h, q, w = symbols("a b t s u v h q w")
C = Matrix([t, a/t])
D = Matrix([s, 1 + b/(s-1)])
Z = Matrix([u, v])


def norm(z):
    return z[0]*z[1]


P, T = cancel(norm(Z-C)-a), cancel(norm(Z-D)-b)
H = norm(C-D)
numerator = b*P**2 + a*T**2 + (H-a-b)*P*T
f = numerator/(P-T)**2


def at_zero(expr):
    return cancel(expr).subs(q, 0)


def pencil_and_poles():
    check(P, u*v-v*t-a*u/t, "power at C")
    check(T, (u-s)*(v-1)-b*(u-1)/(s-1), "power at D")
    check(norm(P*(Z-D)-T*(Z-C)), numerator, "pencil radius")
    # The denominator, after multiplying by t^2, is this quadratic squared.
    axis = Poly(cancel(t*(P-T)), t)
    check(axis.LC(), -v, "quadratic leading term")
    check(axis.TC(), -a*u, "quadratic constant term")
    check(axis.discriminant(), (u*v-T)**2-4*a*u*v, "discriminant")
    check(Poly(cancel(t**2*numerator), t).degree(), 4, "numerator degree")
    check(numerator-H*P**2, (P-T)*((b-H)*P-a*T), "numerator on axis")
    check(at_zero(q*T.subs(s, 1/q)), 1-v, "nonconstant T")
    for root, target in [(s, -1), (a/(1+b/(s-1)), v-1)]:
        check(H.subs(t, root), 0, "root of H")
        check(at_zero(q*(P.subs(t, root)-T).subs(s, 1/q)), target,
              "separation at a root of H")

    # Evaluate f at s=infinity by scaling the numerator and denominator by q^2.
    tq = cancel(q*T.subs(s, 1/q))
    hq = cancel(q*H.subs(s, 1/q))
    boundary = ((b*q**2*P**2+a*tq**2+(hq-q*(a+b))*P*tq)
                / (q*P-tq)**2).subs(q, 0)
    check(boundary, a+(1-a/t)*P/(1-v), "boundary value")
    check(at_zero(q**2*boundary.subs(t, q)), a**2*u/(1-v), "double pole")
    check(at_zero(q*boundary.subs(t, 1/q)), -v/(1-v), "simple pole")
    print("Pencil, generic degree four and boundary degree three passed")


def scaled_f(s_value, order):
    # With q=1/t evaluate q^order f by first removing the individual poles.
    change = {t: 1/q, s: s_value}
    p = cancel(q*P.subs(change))
    y = cancel(q*T.subs(change))
    k = cancel(q**order*H.subs(change))
    return (q**order*(b*p**2+a*y**2) + (k-q**order*(a+b))*p*y)/(p-y)**2


def first_limit():
    d = (v-1)/v
    scaled = scaled_f(h/q, 1)
    # Here q=-h(1-h)w^2, so the scaled expression is even in w.
    check(scaled.subs(q, 0)/(-h*(1-h)), d/(1-d*h)**2, "first limit")
    di, dj, ci, cj = symbols("di dj ci cj")
    gi, gj = [(1-z*h)*w for z in (di, dj)]
    check(Matrix([gi, gj]).jacobian([w, h]).det(), (di-dj)*w, "wedge sign")
    # The cyclic Jacobians give the coefficients in the differential relation.
    rows = Matrix(3, 2, symbols("x:6"))
    minors = Matrix([rows[[1, 2], :].det(), rows[[2, 0], :].det(),
                     rows[[0, 1], :].det()])
    for component in rows.T*minors:
        check(component, 0, "cyclic Jacobian signs")
    # The Jacobian ratio gains (dg_j/df_j)/(dg_i/df_i) after replacement.
    gi, gj = symbols("gi gj")
    fi, fj = ci/gi**2, cj/gj**2
    ratio = fi.diff(gi)/fj.diff(gj)
    for g, level, sign in [(gi, fi, 1), (gj, fj, -1)]:
        check(ratio.diff(g)/ratio, sign*3*level.diff(g)/(2*level),
              "logarithmic derivative")
    print("First limit, wedge orientation and change of variables passed")


def second_limit():
    r = (u-1)/v
    scaled = scaled_f(1+b*q/(h-q), 2)
    lead = scaled.subs(q, 0)
    slope = scaled.diff(q).subs(q, 0)
    check(lead, -h**2*r/(1-r*h)**2, "second limit")
    check(slope/lead, -1-u-v/h+2/(1-r*h), "relative correction")
    # g^2 f=-r through the linear term in w, now with q=hw.
    linear = 1-r*h
    quadratic = (v-r*(1+u)*h**2)/2
    product = (linear+quadratic*w)**2*(lead+slope*h*w)/h**2
    check(product.subs(w, 0), -r, "square root leading term")
    check(product.diff(w).subs(w, 0), 0, "square root correction")
    A, B, x, y, z = symbols("A B x y z")
    rows = Matrix([[1, j, j*(1+j*(A+B*j))] for j in (x, y, z)])
    check(rows.det(), (y-x)*(z-x)*(z-y)*(A+B*(x+y+z)), "affine constraint")
    ux, uy = [1+j*(A+B*j) for j in (x, y)]
    check((ux-uy).subs(A, -B*(x+y+z)), -B*z*(x-y), "conjugacy test")
    print("Second limit, square root through order two and interpolation passed")


def equal_radii_example():
    # Two equal prescribed radii and precisely two equal r_i.
    half = Rational(1, 2)
    x, y = (0, 0), (1, 0)
    p, e = (-4, -4), (-4, 5)
    pivots = [(half, 1), (half, 2), (3, 2)]
    points = [x, y, p, e, *pivots]
    for k in (3, 4):
        for group in combinations(points, k):
            rows = [[1, X, Y, X**2+Y**2][:k] for X, Y in group]
            if Matrix(rows).det() == 0:
                raise ArithmeticError(f"General position failed for {group}")
    values = {a: 41*half, b: 41*half, t: (-9+I)*half, s: (-7+I)*half}
    for center, pivot in [(C, x), (D, y)]:
        for X, Y in (p, e, pivot):
            check(norm(Matrix([X+I*Y, X-I*Y])-center.subs(values)),
                  41*half, "prescribed circle")
    for j, (X, Y) in enumerate(pivots):
        point = {u: X+I*Y, v: X-I*Y}
        if (cancel(((u-1)/v).subs(point)) == -1) != (j < 2):
            raise ArithmeticError("Unexpected multiplicity of r")
        U, V = [Matrix([X-L, Y-M]) for L, M in (p, e)]
        diameter2 = U.dot(U)*V.dot(V)*(U-V).dot(U-V)/Matrix.hstack(U, V).det()**2
        check(f.subs(values).subs(point), diameter2/4, "circumradius from area")
    print("Equal prescribed radii and a repeated r in general position passed")


if __name__ == "__main__":
    pencil_and_poles()
    first_limit()
    second_limit()
    equal_radii_example()
