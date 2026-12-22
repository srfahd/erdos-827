"""Symbolic checks for the weights and Euler operator in fourth-jets.md.

Run with uv run --offline --with sympy==1.14.0 python -B experiments/jet_weights.py
The analytic estimates and limiting arguments require separate proofs.
"""

import sympy as sp


def equal(actual, expected, label):
    discrepancy = sp.cancel(actual - expected)
    if discrepancy != 0:
        raise ArithmeticError(f"{label} failed with difference {discrepancy}")


def weights():
    # Each tuple lists the pieces on (0,a), (a,b), (b,1), with 0 < a < b < 1.
    t, a, b = sp.symbols("t a b")
    knots = (0, a, b, 1)
    u = (t / a, (b - t) / (b - a), sp.S.Zero)
    v = (sp.S.Zero, (t - a) / (b - a), (1 - t) / (1 - b))
    w = tuple(t * f / b + (1 - t) * g / (1 - a) for f, g in zip(u, v))
    for i, (f, g, piece) in enumerate(zip(u, v, w)):
        equal(piece.diff(t), 2 * f / b - 2 * g / (1 - a), f"W' on piece {i}")
    for i, knot in enumerate((a, b)):
        for order in (0, 1):
            jump = (w[i + 1] - w[i]).diff(t, order).subs(t, knot)
            equal(jump, 0, f"order {order} matching at {knot}")
    equal(w[0], t**2 / (a * b), "left piece")
    equal(w[2], (1 - t)**2 / ((1 - a) * (1 - b)), "right piece")
    equal(w[1].diff(t, 2), -2 * (1 / b + 1 / (1 - a)) / (b - a), "curvature")

    # The middle piece lies between min(t,1-t) and 1 by these nonnegative gaps.
    f, g = u[1], v[1]
    equal(f + g, 1, "middle hats")
    equal(w[1] - t * f - (1 - t) * g,
          t * f * (1 - b) / b + (1 - t) * g * a / (1 - a), "lower gap")
    equal(1 - w[1], f * (b - t) / b + g * (t - a) / (1 - a), "upper gap")

    def area(pieces):
        return sum(sp.integrate(q, (t, lo, hi))
                   for q, lo, hi in zip(pieces, knots, knots[1:]))

    equal(area(u), b / 2, "mass of U")
    equal(area(v), (1 - a) / 2, "mass of V")
    equal(area(w), sp.Rational(1, 3), "mass of W")
    equal(sp.integrate(2 * u[0] / b, (t, 0, t)), w[0], "left tail of U")
    equal(sp.integrate(2 * v[2] / (1 - a), (t, t, 1)), w[2], "right tail of V")

    # Integrate each piece against h^(order) by parts until only boundary
    # terms remain. Values of h at the four knots vanish, derivatives are free.
    h = sp.Function("h")
    for name, pieces, order in (("U", u, 2), ("V", v, 2), ("W", w, 3)):
        boundary = 0
        for q, lo, hi in zip(pieces, knots, knots[1:]):
            equal(q.diff(t, order), 0, f"degree of {name}")
            primitive = sum((-1)**j * q.diff(t, j) * h(t).diff(t, order - j - 1)
                            for j in range(order))
            boundary += primitive.subs(t, hi) - primitive.subs(t, lo)
        equal(boundary.xreplace({h(x): 0 for x in knots}), 0, f"zero mean for {name}")
    print("Weights U, V, W passed the piece, matching, mass, tail and zero-mean checks.")


def euler():
    z, E, p = sp.symbols("z E p")
    h = sp.Function("h")(z)
    falling = [sp.S.One]
    value = h
    for j in range(4):
        falling.append(falling[-1] * (E - j))
        value = z * value.diff(z) - j * value
        equal(value, z**(j + 1) * h.diff(z, j + 1), f"Euler factor of order {j + 1}")

    top = falling[4] - (p - 1) * falling[3]
    equal(top, E * (E - 1) * (E - 2) * (E - p - 2), "Euler factorization")
    lower = sum(c * falling[j] for j, c in enumerate(sp.symbols("c0:3")))
    polynomial = sp.Poly(top + lower, E)
    equal(polynomial.nth(4), 1, "monic quartic")
    root_sum = -polynomial.nth(3)
    equal(root_sum, p + 5, "sum of roots")

    r = sp.Symbol("r", positive=True)
    for exponent, expected in ((-r, 3 + r), (r, 3 + 3 * r)):
        margin = sp.simplify(4 * sp.Max(2, exponent + 2) - root_sum.subs(p, exponent))
        equal(margin, expected, f"exponent margin at p={exponent}")
        if margin.is_positive is not True:
            raise ArithmeticError(f"Unproved strict inequality at p={exponent}")
        print(f"For p={exponent} with r>0, 4s* minus the sum of roots equals {margin} > 0.")


if __name__ == "__main__":
    weights()
    euler()
