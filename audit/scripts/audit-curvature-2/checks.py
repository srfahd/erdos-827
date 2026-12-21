#!/usr/bin/env python3
"""Second referee: symbolic / numeric checks for curvature.md sections 1 and 3."""
import random
import cmath
import sympy as sp

x, y, s, t = sp.symbols('x y s t', real=True)
u, v, tt = sp.symbols('u v tt', real=True)
x1, x2, x3 = sp.symbols('x1 x2 x3', real=True)

# ---------------------------------------------------------------
# (A) determinant identity of section 1
#   det[(1,p,q)(x_i)] = int_{x1}^{x2} int_{x2}^{x3} p'(u)p'(v) int_u^v b'(t) dt dv du,  b=q'/p'
# check with p' and b given as polynomials with complex coefficients (so q' = b p').
random.seed(1)
def randpoly(var, deg):
    return sum((random.randint(-3, 3) + sp.I * random.randint(-3, 3)) * var**k for k in range(deg + 1))

for trial in range(3):
    dp = randpoly(x, 2)          # p'
    b = randpoly(x, 2)           # b
    dq = sp.expand(b * dp)       # q'
    p = sp.integrate(dp, x)
    q = sp.integrate(dq, x)
    M = sp.Matrix([[1, p.subs(x, a), q.subs(x, a)] for a in (x1, x2, x3)])
    det = sp.expand(M.det())
    inner = sp.integrate(sp.diff(b, x).subs(x, tt), (tt, u, v))
    integrand = dp.subs(x, u) * dp.subs(x, v) * inner
    rhs = sp.integrate(sp.integrate(integrand, (v, x2, x3)), (u, x1, x2))
    assert sp.expand(det - rhs) == 0, "determinant identity fails"
print("(A) determinant identity: OK for 3 random complex polynomial pairs")

# (B) sector statement: if arg p' and arg b' are confined to sectors of width <= pi/6,
#     the triple products lie in a sector of width <= pi/2 and their integral is nonzero.
#     Numerical Riemann-sum sanity check with random smooth functions in sectors.
import math
def sector_fun(center, width, seed):
    rnd = random.Random(seed)
    cs = [rnd.uniform(-1, 1) for _ in range(6)]
    def f(z):
        ang = center + (width / 2) * math.tanh(cs[0] * math.sin(3 * z) + cs[1] * math.cos(5 * z))
        mod = 0.2 + abs(cs[2] + cs[3] * math.sin(2 * z + cs[4]))
        return mod * cmath.exp(1j * ang)
    return f
worst = 1e9
for trial in range(200):
    a1 = random.uniform(-math.pi, math.pi); a2 = random.uniform(-math.pi, math.pi)
    pp = sector_fun(a1, math.pi / 6, trial); bp = sector_fun(a2, math.pi / 6, 1000 + trial)
    X1, X2, X3 = sorted(random.uniform(0, 1) for _ in range(3))
    N = 24
    us = [X1 + (X2 - X1) * (i + .5) / N for i in range(N)]
    vs = [X2 + (X3 - X2) * (i + .5) / N for i in range(N)]
    tot = 0; totabs = 0
    for uu in us:
        for vv in vs:
            ts = [uu + (vv - uu) * (k + .5) / N for k in range(N)]
            I3 = sum(bp(z) for z in ts) * (vv - uu) / N
            val = pp(uu) * pp(vv) * I3
            tot += val; totabs += abs(val)
    worst = min(worst, abs(tot) / totabs)
print("(B) min |integral| / integral of |integrand| over 200 trials = %.4f (theory: >= cos(pi/4)=0.7071)" % worst)

# ---------------------------------------------------------------
# (C) second-jet lift equations of section 3
F = sp.Function('F')(x, y)
f = sp.Function('f')(x)
G = F.subs(y, f)
d1 = sp.diff(G, x).doit()
d2 = sp.diff(G, x, 2).doit()
print("(C) d/dx F(x,f(x)):", sp.simplify(d1))
print("    d2/dx2 F(x,f(x)):", sp.simplify(d2))

# (D) anchors are singular points of the comparison sextic (bounded multiplicity of sextics)
a1_, a2_, b1_, b2_, c1_, c2_, d1_, d2_ = sp.symbols('a1 a2 b1 b2 c1 c2 d1 d2', real=True)
def Qf(px, py):
    return (x - px)**2 + (y - py)**2
def Lsq_num(px, py, qx, qy):
    # (|q-p| * signed distance)^2
    return ((qx - px) * (y - py) - (qy - py) * (x - px))**2
def len2(px, py, qx, qy):
    return (qx - px)**2 + (qy - py)**2
Fc = (Qf(a1_, a2_) * Qf(b1_, b2_) * Lsq_num(c1_, c2_, d1_, d2_) * len2(a1_, a2_, b1_, b2_)
      - Qf(c1_, c2_) * Qf(d1_, d2_) * Lsq_num(a1_, a2_, b1_, b2_) * len2(c1_, c2_, d1_, d2_))
for (px, py) in ((a1_, a2_), (b1_, b2_), (c1_, c2_), (d1_, d2_)):
    vals = [sp.simplify(e.subs({x: px, y: py})) for e in (Fc, sp.diff(Fc, x), sp.diff(Fc, y))]
    assert vals == [0, 0, 0], vals
print("(D) F, F_x, F_y vanish at all four anchors: OK (cleared form has total degree",
      sp.Poly(Fc, x, y).total_degree(), "in x,y)")

# (E) witness of incidences.md section 2
Qa = Qf(1, 1); Qb = Qf(5, 4); Qc = Qf(0, 5); Qd = Qf(2, 2)
H = sp.expand(25 * Qa * Qb * (3 * x + 2 * y - 10)**2 - 13 * Qc * Qd * (4 * y - 3 * x - 1)**2)
PH = sp.Poly(H, x, y)
print("(E) witness total degree:", PH.total_degree(), " #factors over Q:", len(sp.factor_list(H)[1]),
      " H(20,1)=", H.subs({x: 20, y: 1}), " H_x(20,1)=", sp.diff(H, x).subs({x: 20, y: 1}))
h0 = sp.Poly(H.subs(y, 0), x, modulus=7)
print("    H(x,0) mod 7:", h0.as_expr(), " irreducible mod 7:", h0.is_irreducible)
# check the normalisation 25, 13: |c-d|^2 = 4+9 = 13, |a-b|^2 = 16+9 = 25 and line forms
print("    |a-b|^2, |c-d|^2 =", 16 + 9, 4 + 9)
