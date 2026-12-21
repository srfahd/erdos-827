# Exact verification of the Section 1-2 identities on many random integer quadruples
# (identities are polynomial in the parameters; hand proofs are in the report).
import random, itertools
import sympy as sp
x, y, s, t, z, w = sp.symbols('x y s t z w')
I = sp.I
def Q(p, X=(x, y)): return (X[0]-p[0])**2 + (X[1]-p[1])**2
def lam(p, q, X=(x, y)): return (q[0]-p[0])*(X[1]-p[1]) - (q[1]-p[1])*(X[0]-p[0])
def len2(p, q): return (p[0]-q[0])**2 + (p[1]-q[1])**2
def Phi(a, b, c, d, X=(x, y)):
    return len2(a, b)*Q(a, X)*Q(b, X)*lam(c, d, X)**2 - len2(c, d)*Q(c, X)*Q(d, X)*lam(a, b, X)**2
def cplx(p): return sp.Integer(p[0]) + I*sp.Integer(p[1])
def cbar(p): return sp.Integer(p[0]) - I*sp.Integer(p[1])
random.seed(827)
ok = 0
for trial in range(200):
    while True:
        pts = [(random.randint(-9, 9), random.randint(-9, 9)) for _ in range(4)]
        if len(set(pts)) == 4 and all(lam(p, q, r) != 0 for p, q, r in itertools.combinations(pts, 3)):
            break
    a, b, c, d = pts
    P = sp.expand(Phi(a, b, c, d))
    # restriction to line ab
    Xl = ((s*a[0] + t*b[0]), (s*a[1] + t*b[1]))
    # homogeneous degree-6 form: substitute X = s a + t b, T = s + t
    Ph = sp.Poly(P, x, y).homogenize(sp.Symbol('T'))
    T = sp.Symbol('T')
    restr = sp.expand(Ph.as_expr().subs({x: Xl[0], y: Xl[1], T: s + t}))
    expected = sp.expand(len2(a, b)**3 * s**2 * t**2 * (s*lam(c, d, a) + t*lam(c, d, b))**2)
    assert sp.Poly(P, x, y).total_degree() in (5, 6)
    if sp.Poly(P, x, y).total_degree() == 6:
        assert sp.expand(restr - expected) == 0, (pts,)
    else:
        # degree drop: 'homogenizing each factor separately' = T * homogenization
        assert sp.expand(restr*(s+t) - expected) == 0, (pts,)
    # isotropic specialisation
    Pzw = sp.expand(P.subs({x: (z + w)/2, y: (z - w)/(2*I)}))
    for base, other in (((a, b), (c, d)), ((c, d), (a, b))):
        for e in other:
            spec = sp.expand(Pzw.subs(z, cplx(e)))
            target = sp.expand((w - cbar(base[0]))*(w - cbar(base[1]))*(w - cbar(e))**2)
            qpoly, rpoly = sp.div(sp.Poly(spec, w, extension=I), sp.Poly(target, w, extension=I))
            assert rpoly.is_zero and qpoly.degree() == 0 and qpoly.LC() != 0, (pts,)
    # double points at endpoints
    for e in pts:
        sub = {x: e[0], y: e[1]}
        assert P.subs(sub) == 0 and sp.diff(P, x).subs(sub) == 0 and sp.diff(P, y).subs(sub) == 0
    # multiplicity exactly 2 at p = ab ∩ cd when finite: check via restriction (order 2 on line ab at p)
    ok += 1
print("all identities verified on", ok, "random integer quadruples")
