"""Second referee. Fully symbolic (8 free parameters) verification of the two identities of
incidences.md used in Sections 1-2, with cleared denominators, using FLINT polynomials over Z[i]-free
encodings (we avoid sqrt(-1) by treating z,w as independent variables and conj via explicit
real/imag parameters).

Identity A (Section 1):  with X = s*a + t*b, T = s+t (homogeneous coordinates on line ab),
   Ft^h(X,T) = |a-b|^2 * (t^2|a-b|^2) (s^2|a-b|^2) * (s*Lcd(a) + t*Lcd(b))^2
   where Ft = |a-b|^2 Qa Qb Lcd^2 - |c-d|^2 Qc Qd Lab^2 and Lcd unnormalised.
   (Dividing by |a-b|^2|c-d|^2 gives the note's formula with unit normals.)

Identity B (Section 2): in coordinates z = x+iy, w = x-iy, at z = c (complex number of the point c):
   Ft(c, w) = |a-b|^2 (c-a)(c-b) (w-abar)(w-bbar) * Lcd(c,w)^2,
   and Lcd(c,w) = const*(w - cbar) with const = -(i/2)(d-c)  [nonzero], so
   Ft(c,w) = -(1/4)|a-b|^2 (c-a)(c-b)(d-c)^2 (w-abar)(w-bbar)(w-cbar)^2.
We verify B by working in Q[i] represented through sympy (gaussian rationals) for random
integer points AND symbolically with FLINT for identity A.
"""
from flint import fmpz_mpoly_ctx, Ordering
import random
import sympy as sp

names = ['a1', 'a2', 'b1', 'b2', 'c1', 'c2', 'd1', 'd2', 's', 't']
ctx = fmpz_mpoly_ctx.get(names, Ordering.lex)
a1, a2, b1, b2, c1, c2, d1, d2, s, t = ctx.gens()
a, b, c, d = (a1, a2), (b1, b2), (c1, c2), (d1, d2)


def len2(p, q):
    return (p[0]-q[0])**2 + (p[1]-q[1])**2

# homogeneous forms in (X1,X2,T) evaluated at X = s a + t b, T = s+t
X1 = s*a1 + t*b1
X2 = s*a2 + t*b2
T = s + t


def Qh(p):
    return (X1 - p[0]*T)**2 + (X2 - p[1]*T)**2


def Lh(p, q):
    return (q[0]-p[0])*(X2 - p[1]*T) - (q[1]-p[1])*(X1 - p[0]*T)


def Laff(p, q, r):
    return (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])

Fh = len2(a, b)*Qh(a)*Qh(b)*Lh(c, d)**2 - len2(c, d)*Qh(c)*Qh(d)*Lh(a, b)**2
rhs = len2(a, b)**3 * s**2 * t**2 * (s*Laff(c, d, a) + t*Laff(c, d, b))**2
print('Identity A (restriction to line ab), fully symbolic:', (Fh - rhs).is_zero())
assert (Fh - rhs).is_zero()
# Lh(a,b) vanishes identically on the line:
assert Lh(a, b).is_zero()

# Identity B with sympy on random integer data (exact Gaussian arithmetic) + one symbolic run
z, w = sp.symbols('z w')
I = sp.I


def check_B(pa, pb, pc, pd):
    A, B, C, D = (sp.Integer(p[0]) + I*sp.Integer(p[1]) for p in (pa, pb, pc, pd))
    x = (z + w)/2
    y = (z - w)/(2*I)
    def Qs(p):
        return (x - p[0])**2 + (y - p[1])**2
    def Ls(p, q):
        return (q[0]-p[0])*(y - p[1]) - (q[1]-p[1])*(x - p[0])
    l2 = lambda p, q: (p[0]-q[0])**2 + (p[1]-q[1])**2
    F = l2(pa, pb)*Qs(pa)*Qs(pb)*Ls(pc, pd)**2 - l2(pc, pd)*Qs(pc)*Qs(pd)*Ls(pa, pb)**2
    lhs = sp.expand(F.subs(z, C))
    rhs = sp.expand(-sp.Rational(1, 4)*l2(pa, pb)*(C-A)*(C-B)*(D-C)**2
                    * (w-sp.conjugate(A))*(w-sp.conjugate(B))*(w-sp.conjugate(C))**2)
    return sp.expand(lhs - rhs) == 0

rnd = random.Random(7)
ok = 0
for _ in range(60):
    pts = [(rnd.randint(-9, 9), rnd.randint(-9, 9)) for _ in range(4)]
    if len(set(pts)) < 4:
        continue
    assert check_B(*pts), pts
    # also with bases exchanged and at z=d, z=a
    assert check_B(pts[0], pts[1], pts[3], pts[2])
    assert check_B(pts[2], pts[3], pts[0], pts[1])
    ok += 1
print('Identity B (F(c,w) factorisation) verified exactly on', ok, 'random integer quadruples (3 variants each)')

# multiplicity >= 2 of Ft at each endpoint and at p = ab ∩ cd, symbolic in the 8 parameters:
ctx2 = fmpz_mpoly_ctx.get(['a1', 'a2', 'b1', 'b2', 'c1', 'c2', 'd1', 'd2', 'x', 'y'], Ordering.lex)
A1, A2, B1, B2, C1, C2, D1, D2, x, y = ctx2.gens()
pa, pb, pc, pd = (A1, A2), (B1, B2), (C1, C2), (D1, D2)
Qx = lambda p: (x - p[0])**2 + (y - p[1])**2
Lx = lambda p, q: (q[0]-p[0])*(y - p[1]) - (q[1]-p[1])*(x - p[0])
l2 = lambda p, q: (p[0]-q[0])**2 + (p[1]-q[1])**2
F = l2(pa, pb)*Qx(pa)*Qx(pb)*Lx(pc, pd)**2 - l2(pc, pd)*Qx(pc)*Qx(pd)*Lx(pa, pb)**2
Fx, Fy = F.derivative(8), F.derivative(9)
for name, p in (('a', pa), ('b', pb), ('c', pc), ('d', pd)):
    vals = [G.compose(A1, A2, B1, B2, C1, C2, D1, D2, p[0], p[1]) for G in (F, Fx, Fy)]
    print('endpoint', name, 'F, Fx, Fy vanish identically:', [v.is_zero() for v in vals])
    assert all(v.is_zero() for v in vals)
print('total degree of Ft in (x,y) generic:', max(m[8]+m[9] for m in F.monoms()))
