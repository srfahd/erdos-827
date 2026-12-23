"""Modular and integer checks for notes/six-anchors.md."""
import sympy as sp

from gradient_lines import check, general


X, Y = sp.symbols("X Y")


def form(a, b, c, d):
    def terms(u, v):
        x, y = u
        z, w = v
        return (((X-x)**2+(Y-y)**2)*((X-z)**2+(Y-w)**2)*((x-z)**2+(y-w)**2),
                ((X-x)*(Y-w)-(Y-y)*(X-z))**2)

    n, m = terms(a, b)
    p, q = terms(c, d)
    return sp.Poly(n*q-p*m, X, Y).primitive()[1].as_expr()


def main():
    anchors = [(1, 3), (4, 1), (3, -1), (8, 2), (-2, 1), (7, 6)]
    check(general(anchors), "general position")
    a, c, b, d, h, i = anchors
    f = form(a, b, c, d)
    g = form(a, h, c, i)
    for eq, lc, t, u, v, dy in [(f, 63, 7, 0, 3, 4), (g, -63, 0, 1, 1, 6)]:
        check(sp.Poly(eq, X, Y).total_degree() == 6, "total degree")
        check(sp.Poly(eq, Y).LC() == lc, "constant leading coefficient")
        poly = sp.Poly(eq.subs(X, t), Y, modulus=11)
        check(poly.degree() == 6 and poly.is_irreducible, "modular sextic")
        check(eq.subs({X: u, Y: v}) % 11 == 0, "rational point")
        check(sp.diff(eq, Y).subs({X: u, Y: v}) % 11 == dy, "smoothness")

    r = sp.Poly(sp.resultant(f, g, Y), X, domain=sp.ZZ)
    known = -17791802109900*(X-1)**4*(X-4)**4*(4*X**2-20*X+29)
    residual = r.exquo(sp.Poly(known, X, domain=sp.ZZ))
    mod = residual.set_modulus(11)
    check(residual.degree() == mod.degree() == 18, "residual degree")
    check(mod.is_irreducible, "residual irreducibility")
    check(residual.eval(5) > 0 > residual.eval(6), "real pivot")
    check(residual.count_roots(-sp.oo, sp.oo) == 4, "real root count")
    print("degree", residual.degree(), "real roots", 4, "bracket", (5, 6))
    coefficients = [int(mod.nth(j)) % 11 for j in range(19)]
    check(coefficients == [1, 4, 5, 4, 7, 10, 1, 3, 0, 2, 6, 9, 2, 4, 8, 10, 5, 9, 10],
          "published coefficients")
    print("ascending coefficients mod 11", coefficients)


if __name__ == "__main__":
    main()
