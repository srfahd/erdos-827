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
def concyclic(pts):
    return sp.Matrix([[p[0], p[1], p[0]**2 + p[1]**2, 1] for p in pts]).det() == 0
def is_circle(f):
    pf = sp.Poly(f, x, y)
    return pf.total_degree() == 2 and pf.coeff_monomial(x*y) == 0 and pf.coeff_monomial(x**2) == pf.coeff_monomial(y**2)
random.seed(1)
pool = [(i, j) for i in range(-3, 4) for j in range(-3, 4)]
stats = {}
bad = []
tested = 0
for _ in range(1500):
    qd = tuple(random.sample(pool, 4))
    if not general(qd): continue
    tested += 1
    a, b, c, d = qd
    P = Phi(*qd)
    fl = sp.Poly(P, x, y).factor_list()[1]
    dg = tuple(sorted((f.total_degree(), k) for f, k in fl))
    par = (b[0]-a[0])*(d[1]-c[1]) - (b[1]-a[1])*(d[0]-c[0]) == 0
    eq = len2(a, b) == len2(c, d)
    cyc = concyclic(qd)
    has_circle = any(is_circle(f.as_expr()) for f, k in fl)
    key = (par, eq, cyc)
    stats.setdefault(key, {}).setdefault((dg, has_circle), 0)
    stats[key][(dg, has_circle)] += 1
    if dg != ((6, 1),) and not (par or eq or cyc):
        bad.append(qd)
    if cyc != has_circle:
        bad.append(("circle mismatch", qd))
    # among quadruples that are NOT concyclic (as in P), no circle and no line component unless forced
print("tested", tested)
for key in sorted(stats):
    print("parallel=%s equal_len=%s concyclic=%s:" % key)
    for (dg, hc), v in sorted(stats[key].items(), key=str):
        print("     factor degrees", dg, " contains circle:", hc, " count", v)
print("reducible over Q without parallel/equal-length/concyclic, or circle mismatch:", bad)
