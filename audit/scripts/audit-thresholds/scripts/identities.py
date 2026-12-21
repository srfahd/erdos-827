#!/usr/bin/env python3
"""Symbolic sanity checks of the geometric identities that thresholds.md
imports from nested.md / incidences.md (comparison sextic, derivative
polynomial G, restriction to the base line, explicit irreducible witness)."""
import random
import sympy as sp

x, y = sp.symbols('x y', real=True)
X = sp.Matrix([x, y])


def Qf(a):
    return (x - a[0]) ** 2 + (y - a[1]) ** 2


def det2(u, v):
    return u[0] * v[1] - u[1] * v[0]


def area2(a, b):          # signed double area of (a, b, X)
    return det2((b[0] - a[0], b[1] - a[1]), (x - a[0], y - a[1]))


def F_cleared(a, b, c, e):
    """|a-b|^2 |c-e|^2 * (Q_a Q_b l_ce^2 - Q_c Q_e l_ab^2)."""
    lab2 = (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2
    lce2 = (e[0] - c[0]) ** 2 + (e[1] - c[1]) ** 2
    return sp.expand(lab2 * Qf(a) * Qf(b) * area2(c, e) ** 2
                     - lce2 * Qf(c) * Qf(e) * area2(a, b) ** 2)


def circumradius2(p, q, r):
    """squared circumradius, exact rational"""
    a2 = (q[0] - r[0]) ** 2 + (q[1] - r[1]) ** 2
    b2 = (p[0] - r[0]) ** 2 + (p[1] - r[1]) ** 2
    c2 = (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
    A2 = det2((q[0] - p[0], q[1] - p[1]), (r[0] - p[0], r[1] - p[1]))
    return sp.Rational(a2 * b2 * c2, 4 * A2 ** 2)


random.seed(7)
# 1. F vanishes at X iff R(Xab)=R(Xce) (unsigned), tested on exact rational data
for _ in range(200):
    pts = [(random.randint(-9, 9), random.randint(-9, 9)) for _ in range(5)]
    a, b, c, e, p = pts
    if len(set(pts)) < 5:
        continue
    if det2((b[0] - a[0], b[1] - a[1]), (p[0] - a[0], p[1] - a[1])) == 0:
        continue
    if det2((e[0] - c[0], e[1] - c[1]), (p[0] - c[0], p[1] - c[1])) == 0:
        continue
    try:
        r1 = circumradius2(p, a, b)
        r2 = circumradius2(p, c, e)
    except ZeroDivisionError:
        continue
    if a == b or c == e:
        continue
    val = F_cleared(a, b, c, e).subs({x: p[0], y: p[1]})
    assert (val == 0) == (r1 == r2), (pts, val, r1, r2)
print("1. comparison sextic: F(X)=0 <=> R(Xab)=R(Xce) on 200 random integer 5-tuples: ok")

# 2. the four anchors are singular points of F (order >= 2)
a, b, c, e = (1, 1), (5, 4), (0, 5), (2, 2)
F = F_cleared(a, b, c, e)
for p in (a, b, c, e):
    s = {x: p[0], y: p[1]}
    assert F.subs(s) == 0 and sp.diff(F, x).subs(s) == 0 and sp.diff(F, y).subs(s) == 0
print("2. anchors are singular points of the sextic: ok; total degree =", sp.Poly(F, x, y).total_degree())

# 3. the explicit witness of incidences.md section 2
H = sp.expand(25 * Qf(a) * Qf(b) * (3 * x + 2 * y - 10) ** 2
              - 13 * Qf(c) * Qf(e) * (4 * y - 3 * x - 1) ** 2)
assert sp.expand(F - H * sp.Rational(1, 1)) == 0 or sp.simplify(F / H).is_number
print("3a. witness H is proportional to the cleared sextic: ratio", sp.simplify(F / H))
fl = sp.factor_list(H)
print("3b. factorisation of H over Q:", [(sp.Poly(f, x, y).total_degree(), m) for f, m in fl[1]])
assert len(fl[1]) == 1 and fl[1][0][1] == 1
assert H.subs({x: 20, y: 1}) == 0
print("3c. H(20,1) =", H.subs({x: 20, y: 1}), " H_x(20,1) =", sp.diff(H, x).subs({x: 20, y: 1}))
assert sp.diff(H, x).subs({x: 20, y: 1}) == 209382888
# H(x,0) mod 7
h7 = sp.Poly(H.subs(y, 0), x, modulus=7)
print("3d. H(x,0) mod 7 =", h7.as_expr(), " irreducible mod 7:", h7.is_irreducible)
# independent check of absolute irreducibility: factor over Q(i), Q(sqrt2), Q(sqrt(-3)) etc. is not a proof,
# the smooth rational point argument is: irreducible over Q + smooth rational point => abs. irreducible.

# 4. derivative polynomial G of nested.md section 3
a1, a2, b1, b2, va1, va2, vb1, vb2, t = sp.symbols('a1 a2 b1 b2 va1 va2 vb1 vb2 t', real=True)
A = sp.Matrix([a1 + t * va1, a2 + t * va2])
B = sp.Matrix([b1 + t * vb1, b2 + t * vb2])
QA = (x - A[0]) ** 2 + (y - A[1]) ** 2
QB = (x - B[0]) ** 2 + (y - B[1]) ** 2
L = ((B[0] - A[0]) * (y - A[1]) - (B[1] - A[1]) * (x - A[0])) / sp.sqrt((B[0] - A[0]) ** 2 + (B[1] - A[1]) ** 2)
f = L / sp.sqrt(QA * QB)
fdot = sp.diff(f, t).subs(t, 0)
QA0, QB0, L0 = QA.subs(t, 0), QB.subs(t, 0), L.subs(t, 0)
QAd, QBd, Ld = sp.diff(QA, t).subs(t, 0), sp.diff(QB, t).subs(t, 0), sp.diff(L, t).subs(t, 0)
G = L0 * (QAd * QB0 + QA0 * QBd) - 2 * Ld * QA0 * QB0
# numeric check of fdot = -G / (2 (QA QB)^{3/2})
for _ in range(20):
    vals = {s: sp.Rational(random.randint(-20, 20), random.randint(1, 7)) for s in
            (a1, a2, b1, b2, va1, va2, vb1, vb2, x, y)}
    lhs = sp.N(fdot.subs(vals), 30)
    rhs = sp.N((-G / (2 * (QA0 * QB0) ** sp.Rational(3, 2))).subs(vals), 30)
    assert abs(lhs - rhs) < 1e-18 * max(1, abs(lhs)), (lhs, rhs)
print("4a. derivative formula  f' = -G/(2 (Q_a Q_b)^{3/2}) verified numerically (20 samples)")
lab = sp.sqrt((b1 - a1) ** 2 + (b2 - a2) ** 2)
G0 = sp.simplify(lab ** 3 * G)
G0p = sp.Poly(sp.expand(G0), x, y)
print("4b. G0=|a-b|^3 G is polynomial in all variables:", sp.expand(G0).is_polynomial(a1, a2, b1, b2, va1, va2, vb1, vb2, x, y),
      "; degree in (x,y):", G0p.total_degree())
assert G0p.total_degree() <= 5
# G vanishes at x = a and x = b
assert sp.simplify(G0.subs({x: a1, y: a2})) == 0 and sp.simplify(G0.subs({x: b1, y: b2})) == 0
print("4c. G vanishes at the two base endpoints: ok")
# nonvanishing of G for nonzero velocity: check that the coefficient ideal forces v=0 on random bases
ok = True
for _ in range(10):
    base = {a1: random.randint(-5, 5), a2: random.randint(-5, 5), b1: random.randint(6, 12), b2: random.randint(-5, 5)}
    coeffs = sp.Poly(sp.expand(G0.subs(base)), x, y).coeffs()
    M = sp.Matrix([[sp.diff(cf, v) for v in (va1, va2, vb1, vb2)] for cf in coeffs])
    ok = ok and (M.rank() == 4)
print("4d. G is linear in the velocity and its coefficient map has rank 4 (so G=0 only for zero velocity):", ok)
assert ok

# 5. restriction of F to the line ab (incidences.md section 1): three double roots a, b, p
s_, t_ = sp.symbols('s t')
a, b, c, e = (1, 1), (5, 4), (0, 5), (2, 2)
# homogeneous point s(a,1)+t(b,1): affine point (s a + t b)/(s+t)
px = (s_ * a[0] + t_ * b[0]) / (s_ + t_)
py = (s_ * a[1] + t_ * b[1]) / (s_ + t_)
Fr = sp.factor(sp.together(F.subs({x: px, y: py}) * (s_ + t_) ** 6))
print("5. F restricted to line ab (homogeneous in s,t):", Fr)
