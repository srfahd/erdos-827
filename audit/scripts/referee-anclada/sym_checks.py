import sympy as sp

# (a) hyperbola identity: 4R^2 = sum_{i=1..4} (t_i^2 + t_i^-2), t4 = 1/(t1 t2 t3)
t1, t2, t3 = sp.symbols('t1 t2 t3', positive=True)
P = [(t, 1/t) for t in (t1, t2, t3)]
def R2(p, q, r):
    a2 = (q[0]-r[0])**2 + (q[1]-r[1])**2
    b2 = (p[0]-r[0])**2 + (p[1]-r[1])**2
    c2 = (p[0]-q[0])**2 + (p[1]-q[1])**2
    cr = (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
    return a2*b2*c2/(4*cr**2)
t4 = 1/(t1*t2*t3)
lhs = 4*R2(*P)
rhs = sum(t**2 + 1/t**2 for t in (t1, t2, t3, t4))
print("(a) 4R^2 - sum|p_i|^2 simplifies to:", sp.simplify(lhs - rhs))
# also with signs (negative parameters): use general real symbols
s1, s2, s3 = sp.symbols('s1 s2 s3', real=True, nonzero=True)
P = [(t, 1/t) for t in (s1, s2, s3)]
s4 = 1/(s1*s2*s3)
print("(a') general real parameters:", sp.simplify(4*R2(*P) - sum(t**2 + 1/t**2 for t in (s1, s2, s3, s4))))
# concyclicity criterion: 4 points on xy=1 concyclic iff product of parameters = 1
a, b, c, d = sp.symbols('a b c d', real=True, nonzero=True)
M = sp.Matrix([[t, 1/t, t**2 + 1/t**2, 1] for t in (a, b, c, d)])
print("(a'') concyclic determinant factorisation:", sp.factor(sp.together(M.det())))

# (b) four-point conflict lemma. x=(0,0), a=(1,0) WLOG (similarity), b=(p,q), b'=(u,v).
p, q, u, v = sp.symbols('p q u v', real=True)
x = (sp.Integer(0), sp.Integer(0)); A = (sp.Integer(1), sp.Integer(0)); B = (p, q); Bp = (u, v)
# circle through x, a, b: X^2+Y^2 - X + e*Y = 0 with e from b
e = sp.symbols('e')
esol = sp.solve(p**2 + q**2 - p + e*q, e)[0]
# mirror circle in line xa (the X axis): X^2+Y^2 - X - e*Y = 0
mirror = sp.together(u**2 + v**2 - u - esol*v)
mirror_num = sp.numer(mirror)
# conic centred at m = (b+b')/2 through x, a, b:  S11 X^2 + 2 S12 XY + S22 Y^2 = 1 in centred coords
m = ((p+u)/2, (q+v)/2)
S11, S12, S22 = sp.symbols('S11 S12 S22')
eqs = []
for pt in (x, A, B):
    X, Y = pt[0]-m[0], pt[1]-m[1]
    eqs.append(S11*X**2 + 2*S12*X*Y + S22*Y**2 - 1)
sol = sp.solve(eqs, [S11, S12, S22], dict=True)[0]
tr = sp.together(sol[S11] + sol[S22])
tr_num = sp.factor(sp.numer(tr))
print("(b) numerator of trace(S) :", tr_num)
print("    mirror-circle numerator:", sp.factor(mirror_num))
print("    quotient trace_num / mirror_num:", sp.factor(sp.cancel(sp.numer(tr)/mirror_num)))
print("    denominator of trace:", sp.factor(sp.denom(tr)))

# (c) Elekes-Ronyai special-form test quoted in the report
uu, vv, w = sp.symbols('u v w', positive=True)
h = lambda z: z + 1/z
F = h(uu) + h(vv) + h(w*uu*vv)
Fu, Fv = sp.diff(F, uu), sp.diff(F, vv)
expr = sp.diff(sp.log(Fu/Fv), uu, vv)
num = sp.factor(sp.numer(sp.together(sp.simplify(expr))))
print("(c) numerator of d_u d_v log(F_u/F_v):", num)

# (d) witness of incidences.md
X, Y = sp.symbols('x y')
def Qf(pt): return (X-pt[0])**2 + (Y-pt[1])**2
aa, bb, cc, dd = (1, 1), (5, 4), (0, 5), (2, 2)
H = 25*Qf(aa)*Qf(bb)*(3*X+2*Y-10)**2 - 13*Qf(cc)*Qf(dd)*(4*Y-3*X-1)**2
H = sp.expand(H)
print("(d) deg:", sp.Poly(H, X, Y).total_degree(), "H(20,1)=", H.subs({X: 20, Y: 1}), "H_x(20,1)=", sp.diff(H, X).subs({X: 20, Y: 1}))
print("    factor over Q:", [(sp.Poly(f, X, Y).total_degree(), k) for f, k in sp.factor_list(H)[1]])
hx = sp.Poly(H.subs(Y, 0), X, modulus=7)
print("    H(x,0) mod 7:", hx, "irreducible:", hx.is_irreducible)
# is H really (a scalar multiple of) the comparison polynomial F for these points?
def lin(p1, p2):  # un-normalised signed distance form det(p2-p1, X-p1)
    return (p2[0]-p1[0])*(Y-p1[1]) - (p2[1]-p1[1])*(X-p1[0])
def d2(p1, p2): return (p1[0]-p2[0])**2 + (p1[1]-p2[1])**2
Fcmp = Qf(aa)*Qf(bb)*lin(cc, dd)**2/d2(cc, dd) - Qf(cc)*Qf(dd)*lin(aa, bb)**2/d2(aa, bb)
print("    H / F_abcd constant:", sp.simplify(sp.cancel(H/sp.expand(Fcmp))))
