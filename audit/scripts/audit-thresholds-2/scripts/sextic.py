#!/usr/bin/env python3
"""Second referee: identities for the comparison sextic and its factor classes."""
import sympy as sp
import random
from sympy import Rational as R

x, y = sp.symbols('x y', real=True)
X = sp.Matrix([x, y])

def Q(a):
    return (x-a[0])**2+(y-a[1])**2

def A(a, b):
    """double signed area det(b-a, X-a) (|ab| * signed distance to the oriented line ab)"""
    return (b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0])

def Dot(a, b):
    return (a[0]-x)*(b[0]-x)+(a[1]-y)*(b[1]-y)

def len2(a, b):
    return (a[0]-b[0])**2+(a[1]-b[1])**2

def Fcleared(a, b, c, e):
    """|ab|^2|ce|^2 (Q_a Q_b l_ce^2 - Q_c Q_e l_ab^2)"""
    return sp.expand(Q(a)*Q(b)*A(c, e)**2*len2(a, b)-Q(c)*Q(e)*A(a, b)**2*len2(c, e))

# 1. symbolic identity
a1, a2, b1, b2, c1, c2, e1, e2 = sp.symbols('a1 a2 b1 b2 c1 c2 e1 e2', real=True)
a, b, c, e = (a1, a2), (b1, b2), (c1, c2), (e1, e2)
lhs = Fcleared(a, b, c, e)
rhs = sp.expand(len2(a, b)*Dot(a, b)**2*A(c, e)**2-len2(c, e)*Dot(c, e)**2*A(a, b)**2
                + (len2(a, b)-len2(c, e))*A(a, b)**2*A(c, e)**2)
print("identity F = |ab|^2 D_ab^2 A_ce^2 - |ce|^2 D_ce^2 A_ab^2 + (|ab|^2-|ce|^2) A_ab^2 A_ce^2 :", sp.simplify(lhs-rhs) == 0)
# (uses Q_aQ_b = D_ab^2 + A_ab^2 with A_ab = det(a-X,b-X) = A(a,b))
print("Q_aQ_b = D^2 + A^2:", sp.expand(Q(a)*Q(b)-Dot(a, b)**2-A(a, b)**2) == 0)

# 2. random rational quadruples with |ab|=|ce| : factor pattern
random.seed(7)
def rnd():
    return R(random.randint(-9, 9))
pats = {}
for trial in range(40):
    # equal lengths: pick (a,b) and c, then e = c + rotation of (b-a) by a rational angle
    aa = (rnd(), rnd()); bb = (rnd(), rnd())
    if aa == bb:
        continue
    cc = (rnd(), rnd())
    t = R(random.randint(1, 7), random.randint(1, 7))
    co, si = (1-t**2)/(1+t**2), 2*t/(1+t**2)
    v = (bb[0]-aa[0], bb[1]-aa[1])
    ee = (cc[0]+co*v[0]-si*v[1], cc[1]+si*v[0]+co*v[1])
    if len({aa, bb, cc, ee}) < 4:
        continue
    F = Fcleared(aa, bb, cc, ee)
    fl = sp.factor_list(F)[1]
    pat = tuple(sorted(sp.Poly(f, x, y).total_degree() for f, m in fl for _ in range(m)))
    pats[pat] = pats.get(pat, 0)+1
print("factor degree patterns when |ab|=|ce| (generic rotation):", pats)

# 3. translated bases: c=a+t, e=b+t
pats = {}
for trial in range(40):
    aa = (rnd(), rnd()); bb = (rnd(), rnd()); t = (rnd(), rnd())
    if aa == bb or t == (0, 0):
        continue
    cc = (aa[0]+t[0], aa[1]+t[1]); ee = (bb[0]+t[0], bb[1]+t[1])
    if len({aa, bb, cc, ee}) < 4:
        continue
    F = Fcleared(aa, bb, cc, ee)
    fl = sp.factor_list(F)[1]
    pat = tuple(sorted(sp.Poly(f, x, y).total_degree() for f, m in fl for _ in range(m)))
    pats[pat] = pats.get(pat, 0)+1
print("factor degree patterns for translated bases:", pats)

# 4. parallel bases (affine degree drop)
pats = {}
for trial in range(30):
    aa = (rnd(), rnd()); bb = (rnd(), rnd()); cc = (rnd(), rnd()); lam = R(random.randint(2, 5), random.randint(1, 3))
    ee = (cc[0]+lam*(bb[0]-aa[0]), cc[1]+lam*(bb[1]-aa[1]))
    if len({aa, bb, cc, ee}) < 4 or aa == bb:
        continue
    F = Fcleared(aa, bb, cc, ee)
    fl = sp.factor_list(F)[1]
    pat = (sp.Poly(F, x, y).total_degree(), tuple(sorted(sp.Poly(f, x, y).total_degree() for f, m in fl for _ in range(m))))
    pats[pat] = pats.get(pat, 0)+1
print("parallel bases (total degree, factor pattern):", pats)

# 5. dimension of the cubic family {D_ab A_ce - D_ce A_ab} on the hypersurface |ab|=|ce|
#    parametrise: a, b free (4), c free (2), angle theta (1):  e = c + Rot(theta)(b-a)
th = sp.symbols('th', real=True)
v = sp.Matrix([b1-a1, b2-a2])
ev = sp.Matrix([c1, c2])+sp.Matrix([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]])*v
ee = (ev[0], ev[1])
for sign in (+1, -1):
    cubic = sp.expand(Dot(a, b)*A(c, ee)-sign*Dot(c, ee)*A(a, b))
    P = sp.Poly(cubic, x, y)
    coeffs = [P.coeff_monomial(x**i*y**j) for i in range(4) for j in range(4-i)]
    params = [a1, a2, b1, b2, c1, c2, th]
    Jm = sp.Matrix([[sp.diff(cf, p) for p in params] for cf in coeffs])
    pt = {a1: R(1, 3), a2: R(-2, 5), b1: R(7, 4), b2: R(3, 2), c1: R(-5, 3), c2: R(2, 7), th: sp.Rational(3, 5)}
    Jn = Jm.subs(pt).evalf(40)
    cn = sp.Matrix(coeffs).subs(pt).evalf(40)
    # projective rank: rank of [J | c] minus 1
    aug = Jn.row_join(cn)
    import mpmath
    M = mpmath.matrix(aug.tolist())
    sv = mpmath.svd_r(M, compute_uv=False)
    sv = sorted([abs(s) for s in sv], reverse=True)
    print("sign", sign, "singular values of [Jacobian | coeff vector] (10x8):", [mpmath.nstr(s, 5) for s in sv])
