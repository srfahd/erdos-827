# Probe the reducible locus and the classes of Section 2 on explicit rational examples.
import itertools, random
import sympy as sp
x, y = sp.symbols('x y')
def Q(p): return (x-p[0])**2 + (y-p[1])**2
def lam(p, q, X=(x, y)): return (q[0]-p[0])*(X[1]-p[1]) - (q[1]-p[1])*(X[0]-p[0])
def len2(p, q): return (p[0]-q[0])**2 + (p[1]-q[1])**2
def Phi(a, b, c, d):
    return sp.expand(len2(a, b)*Q(a)*Q(b)*lam(c, d)**2 - len2(c, d)*Q(c)*Q(d)*lam(a, b)**2)
def general(pts):
    return len(set(pts)) == len(pts) and all(lam(p, q, r) != 0 for p, q, r in itertools.combinations(pts, 3))
def degs(P):
    fl = sp.Poly(P, x, y).factor_list()[1]
    return sorted((f.total_degree(), k) for f, k in fl), fl
def isoptic_cubic(a, b, c, d):
    # Im[(z-a)(z-d) conj((z-b)(z-c))], z = x + i y
    zz = x + sp.I*y
    A, B, C, D = (sp.Integer(p[0]) + sp.I*sp.Integer(p[1]) for p in (a, b, c, d))
    e = sp.expand((zz-A)*(zz-D)*sp.conjugate(sp.expand((zz-B)*(zz-C))).subs({sp.conjugate(x): x, sp.conjugate(y): y}))
    return sp.expand(sp.im(sp.expand(e.subs({x: sp.Symbol('x', real=True), y: sp.Symbol('y', real=True)})))).subs({sp.Symbol('x', real=True): x, sp.Symbol('y', real=True): y})

print("== (A) equal base lengths |ab| = |cd| ==")
quads = [((0, 0), (5, 0), (1, 2), (4, 6)), ((1, 1), (4, 5), (-2, 3), (3, 3)), ((0, 0), (0, 13), (2, 1), (7, 13)), ((2, -1), (5, 3), (0, 7), (-3, 3))]
for qd in quads:
    a, b, c, d = qd
    assert general(qd) and len2(a, b) == len2(c, d)
    P = Phi(*qd)
    dg, fl = degs(P)
    K1, K2 = isoptic_cubic(a, b, c, d), isoptic_cubic(a, b, d, c)
    r1 = sp.rem(sp.Poly(P, x, y), sp.Poly(K1, x, y)).is_zero
    r2 = sp.rem(sp.Poly(P, x, y), sp.Poly(K2, x, y)).is_zero
    prod_ok = sp.Poly(P, x, y).total_degree() == 6 and sp.cancel(P/sp.expand(K1*K2)).is_number
    print(qd, "factor degrees over Q:", dg, "| isoptic cubics divide F:", r1, r2, "| F = const*K1*K2:", prod_ok)

print("== (B) generic nearby quadruple (unequal lengths, non-parallel) ==")
for qd in [((0, 0), (5, 0), (1, 2), (4, 7)), ((1, 1), (4, 5), (-2, 3), (3, 4))]:
    assert general(qd)
    print(qd, "factor degrees over Q:", degs(Phi(*qd))[0])

print("== (C) parallel bases ==")
for qd in [((0, 0), (2, 0), (1, 3), (5, 3)), ((0, 0), (2, 4), (3, 1), (4, 3))]:
    assert general(qd)
    P = Phi(*qd)
    print(qd, "affine degree", sp.Poly(P, x, y).total_degree(), "factor degrees over Q:", degs(P)[0])

print("== (D) point-reflected bases (c,d) = (-a,-b) ==")
for qd in [((1, 2), (3, 1), (-1, -2), (-3, -1)), ((2, 5), (-1, 3), (-2, -5), (1, -3))]:
    assert general(qd)
    P = Phi(*qd)
    dg, fl = degs(P)
    print(qd, "affine degree", sp.Poly(P, x, y).total_degree(), "factor degrees over Q:", dg)
    for f, k in fl:
        if f.total_degree() == 2:
            co = f.as_expr()
            pf = sp.Poly(co, x, y)
            tr = pf.coeff_monomial(x**2) + pf.coeff_monomial(y**2)
            print("   conic:", co, " trace of quadratic part (0 = rectangular hyperbola):", tr,
                  " passes through endpoints:", [co.subs({x: p[0], y: p[1]}) == 0 for p in qd])

print("== (E) mirror-symmetric bases ==")
for qd in [((1, 2), (3, 1), (-1, 2), (-3, 1)), ((2, 1), (5, 4), (2, -1), (5, -4))]:
    assert general(qd)
    P = Phi(*qd)
    print(qd, "affine degree", sp.Poly(P, x, y).total_degree(), "factor degrees over Q:", degs(P)[0])

print("== (F) random small integer quadruples: which are reducible over Q, and why ==")
random.seed(1)
count = {}
unexplained = []
tested = 0
pool = [(i, j) for i in range(-3, 4) for j in range(-3, 4)]
for _ in range(1500):
    qd = tuple(random.sample(pool, 4))
    if not general(qd): continue
    tested += 1
    a, b, c, d = qd
    P = Phi(*qd)
    dg = tuple(degs(P)[0])
    par = (b[0]-a[0])*(d[1]-c[1]) - (b[1]-a[1])*(d[0]-c[0]) == 0
    eq = len2(a, b) == len2(c, d)
    key = (par, eq, dg)
    count[key] = count.get(key, 0) + 1
    if not par and not eq and dg != ((6, 1),):
        unexplained.append((qd, dg))
print("tested", tested)
for k in sorted(count, key=str):
    print("  parallel=%s equal_len=%s factor degrees=%s : %d" % (k[0], k[1], k[2], count[k]))
print("reducible over Q but neither parallel nor equal-length:", unexplained[:10], len(unexplained))
