"""Exact fixtures for the differential obstruction on curves.

These computations illustrate specific examples. The uniform argument is in curves.md.
"""
from fractions import Fraction
from sympy import Matrix, cancel, diff, factor, symbols

a, b, x = symbols("a b x")


def radius_squared(point):
    u, v = point(a) - point(x), point(b) - point(x)
    w = u - v
    return factor(u.dot(u)*v.dot(v)*w.dot(w)/(4*Matrix.hstack(u, v).det()**2))


def test_grid(f, pivot, a_values, b_values):
    q = cancel(diff(f, b)/diff(f, a))
    vals = Matrix([[q.subs({x: pivot, a: s, b: t}) for t in b_values]
                   for s in a_values])
    assert all(v.is_Rational for v in vals)
    print("q =", vals, "determinant =", vals.det())
    return vals


parabola = lambda t: Matrix([t, t**2])
hyperbola = lambda t: Matrix([t, 1/t])
f = radius_squared(parabola)
assert cancel(f-(1+(x+a)**2)*(1+(x+b)**2)*(1+(a+b)**2)/4) == 0
# At b=0 the chords to a=1 and x=-1 are perpendicular.
assert (parabola(1)-parabola(0)).dot(parabola(-1)-parabola(0)) == 0
m = test_grid(f, -1, [1, 2], [0, 3])
assert m[0, 0] == 0 and m.det() != 0
assert test_grid(radius_squared(hyperbola), 1, [2, 3], [4, 5]).det() != 0
# A parametrized circle violates general position and has constant radius.
circle = lambda t: Matrix([(1-t**2)/(1+t**2), 2*t/(1+t**2)])
assert radius_squared(circle) == 1
# Additive and multiplicative negative controls have separated derivatives.
for form in (a**2+b**3+x, a*b*x):
    assert test_grid(form, 1, [2, 3], [4, 5]).det() == 0

powers = [base - size*Fraction(7, 10)
          for base, size in [(3, 4), (Fraction(11, 3), 5), (Fraction(9, 2), 6)]]
assert powers == [Fraction(1, 5), Fraction(1, 6), Fraction(3, 10)]
print("Conflict exponents", *powers)
