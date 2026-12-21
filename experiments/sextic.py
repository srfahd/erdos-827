"""Verify the explicit witness in Section 2 by exact arithmetic."""
from itertools import combinations
from sympy import Poly, diff, symbols

x, y = symbols("x y")
a, b, c, d = (1, 1), (5, 4), (0, 5), (2, 2)


def area(u, v, p=(x, y)):
    return (v[0]-u[0])*(p[1]-u[1]) - (v[1]-u[1])*(p[0]-u[0])


def dist2(u, p=(x, y)):
    return sum((s-t)**2 for s, t in zip(u, p))


def term(u, v, w, z):
    return dist2(u, v)*dist2(u)*dist2(v)*area(w, z)**2


def check_section(poly):
    if poly.degree() != 6:
        return False
    for j in (2, 3):
        residue = Poly(x**(7**j)-x, x, modulus=7).rem(poly)
        gcd = poly.gcd(residue)
        print(j, residue.as_expr(), gcd.as_expr())
        if not gcd.is_one:
            return False
    return True


assert all(area(*triple) for triple in combinations((a, b, c, d), 3))
H = term(a, b, c, d) - term(c, d, a, b)
assert Poly(H, x, y).total_degree() == 6
h = Poly(H.subs(y, 0), x, modulus=7)
assert h == Poly(3*x**6 + 5*x**5 + 5*x**4 + 6*x**3 + x + 2, x, modulus=7)
print("Power index, residue, monic gcd")
assert check_section(h)
point = {x: 20, y: 1}
assert H.subs(point) == 0
assert diff(H, x).subs(point) == 209382888
print("Smooth rational point (20, 1), x derivative", diff(H, x).subs(point))
for u in (a, b, c, d):
    assert all(f.subs({x: u[0], y: u[1]}) == 0 for f in (H, diff(H, x), diff(H, y)))
print("Negative controls")
assert not check_section(Poly(x**5+1, x, modulus=7))
assert not check_section(Poly((x**2+1)**3, x, modulus=7))
assert not check_section(Poly((x**3-2)**2, x, modulus=7))
print("Controls detected a degree drop, quadratic factors and cubic factors.")
