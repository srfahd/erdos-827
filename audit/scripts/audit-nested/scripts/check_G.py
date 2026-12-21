"""Checks of the Section 1 and Section 3 formulas of nested.md (fast version: polynomial algebra only)."""
import math
import random
import sympy as sp

x1, x2 = sp.symbols('x1 x2')
a1, a2, b1, b2 = sp.symbols('a1 a2 b1 b2')
da1, da2, db1, db2 = sp.symbols('da1 da2 db1 db2')


def det2(p, q):
    return p[0] * q[1] - p[1] * q[0]


# polynomial form of G0 = |a-b|^3 G derived by hand:
#   l = det(b-a,x-a)/|a-b|,  |a-b|^3 l = n2*det,
#   |a-b|^3 ldot = n2*det' - det*((b-a).(db-da))
Qa = (x1 - a1) ** 2 + (x2 - a2) ** 2
Qb = (x1 - b1) ** 2 + (x2 - b2) ** 2
Qad = -2 * ((x1 - a1) * da1 + (x2 - a2) * da2)
Qbd = -2 * ((x1 - b1) * db1 + (x2 - b2) * db2)
n2 = (b1 - a1) ** 2 + (b2 - a2) ** 2
det = (b1 - a1) * (x2 - a2) - (b2 - a2) * (x1 - a1)
detd = (db1 - da1) * (x2 - a2) - (b1 - a1) * da2 - (db2 - da2) * (x1 - a1) + (b2 - a2) * da1
inner = (b1 - a1) * (db1 - da1) + (b2 - a2) * (db2 - da2)
G0 = sp.expand(n2 * det * (Qad * Qb + Qa * Qbd) - 2 * (n2 * detd - det * inner) * Qa * Qb)

P = sp.Poly(G0, x1, x2)
print('total degree of G0 in x:', P.total_degree(), '; number of x-monomials:', len(P.monoms()))
print('total degree of G0 in all variables:', sp.Poly(G0, x1, x2, a1, a2, b1, b2, da1, da2, db1, db2).total_degree())
Pv = sp.Poly(G0, da1, da2, db1, db2)
print('degrees in the velocity:', sorted(set(sum(m) for m in Pv.monoms())))

# numeric check against finite differences of f = l/sqrt(QaQb)
G0f = sp.lambdify((x1, x2, a1, a2, b1, b2, da1, da2, db1, db2), G0, 'math')


def f(x, a, b):
    d = (b[0] - a[0]) * (x[1] - a[1]) - (b[1] - a[1]) * (x[0] - a[0])
    l = d / math.hypot(b[0] - a[0], b[1] - a[1])
    return l / math.sqrt(((x[0] - a[0]) ** 2 + (x[1] - a[1]) ** 2) * ((x[0] - b[0]) ** 2 + (x[1] - b[1]) ** 2))


def circumradius(x, a, b):
    A = abs((a[0] - x[0]) * (b[1] - x[1]) - (a[1] - x[1]) * (b[0] - x[0])) / 2
    return math.dist(x, a) * math.dist(x, b) * math.dist(a, b) / (4 * A)


random.seed(7)
worst_R = 0.0
worst_d = 0.0
for _ in range(2000):
    x = (random.uniform(-2, 2), random.uniform(-2, 2))
    a = (random.uniform(-2, 2), random.uniform(-2, 2))
    b = (random.uniform(-2, 2), random.uniform(-2, 2))
    va = (random.uniform(-1, 1), random.uniform(-1, 1))
    vb = (random.uniform(-1, 1), random.uniform(-1, 1))
    worst_R = max(worst_R, abs(abs(f(x, a, b)) - 1 / (2 * circumradius(x, a, b))) * circumradius(x, a, b))
    h = 1e-6
    fp = f(x, (a[0] + h * va[0], a[1] + h * va[1]), (b[0] + h * vb[0], b[1] + h * vb[1]))
    fm = f(x, (a[0] - h * va[0], a[1] - h * va[1]), (b[0] - h * vb[0], b[1] - h * vb[1]))
    num = (fp - fm) / (2 * h)
    Qav = (x[0] - a[0]) ** 2 + (x[1] - a[1]) ** 2
    Qbv = (x[0] - b[0]) ** 2 + (x[1] - b[1]) ** 2
    nab = math.dist(a, b)
    pred = -G0f(x[0], x[1], a[0], a[1], b[0], b[1], va[0], va[1], vb[0], vb[1]) / (2 * nab ** 3 * (Qav * Qbv) ** 1.5)
    worst_d = max(worst_d, abs(num - pred) / (1 + abs(pred)))
print('max relative error of |f| = 1/(2R):', worst_R)
print('max relative error of fdot = -G/(2(QaQb)^{3/2}) (finite differences):', worst_d)

# nonvanishing: the linear map velocity -> coefficients of G0 in x has rank 4 whenever a != b
coeffs = P.coeffs()
Jm = sp.Matrix([[sp.diff(c, w) for w in (da1, da2, db1, db2)] for c in coeffs])
for trial in range(6):
    v = {s: sp.Rational(random.randint(-9, 9), random.randint(1, 5)) for s in (a1, a2, b1, b2)}
    if v[a1] == v[b1] and v[a2] == v[b2]:
        continue
    print('rank of velocity->coefficients at a=(%s,%s), b=(%s,%s):' % (v[a1], v[a2], v[b1], v[b2]), Jm.subs(v).rank())
# symbolic certificate: one 4x4 minor (or the sum of squares of a few) vanishes only on a=b
# normalise a=(0,0), b=(s,0) by a similarity (G0 is equivariant), s != 0
s = sp.symbols('s')
Js = Jm.subs({a1: 0, a2: 0, b1: s, b2: 0})
minors = []
rows = list(range(Js.rows))
import itertools
cnt = 0
g = 0
for comb in itertools.combinations(rows, 4):
    m = sp.factor(Js.extract(list(comb), [0, 1, 2, 3]).det())
    if m != 0:
        minors.append(m)
        cnt += 1
        if cnt >= 6:
            break
print('some nonzero 4x4 minors after normalising a=(0,0), b=(s,0):')
for m in minors:
    print('   ', m)

# lift coordinates: velocity (1, alpha, rho, rho*beta)
u, y, al, v_, z, be, rho = sp.symbols('u y alpha v z beta rho')
G7 = sp.expand(G0.subs({a1: u, a2: y, b1: v_, b2: z, da1: 1, da2: al, db1: rho, db2: rho * be}, simultaneous=True))
print('G0 in the seven variables: degree in the seven variables =', sp.Poly(G7, u, y, al, v_, z, be, rho).total_degree())
Px = sp.Poly(G7, x1, x2)
deg_norm = max(sp.Poly(c, u, y, al, v_, z, be, rho).total_degree() for c in Px.coeffs())
print('max degree of an x-coefficient of G0 in the seven variables:', deg_norm, '=> band wall (4) has degree <=', 2 * deg_norm)
