# Symbolic (generic-parameter) verification of the algebraic identities used in Sections 1-2.
import sympy as sp
a1, a2, b1, b2, c1, c2, d1, d2 = sp.symbols('a1 a2 b1 b2 c1 c2 d1 d2', real=True)
x, y, s, t, z, w = sp.symbols('x y s t z w')
I = sp.I
a, b, c, d = (a1, a2), (b1, b2), (c1, c2), (d1, d2)
def Q(p, X=(x, y)): return (X[0]-p[0])**2 + (X[1]-p[1])**2
def lam(p, q, X=(x, y)): return (q[0]-p[0])*(X[1]-p[1]) - (q[1]-p[1])*(X[0]-p[0])   # |p-q| * signed distance
def len2(p, q): return (p[0]-q[0])**2 + (p[1]-q[1])**2
# Phi = |ab|^2|cd|^2 F
def Phi(a, b, c, d, X=(x, y)):
    return len2(a, b)*Q(a, X)*Q(b, X)*lam(c, d, X)**2 - len2(c, d)*Q(c, X)*Q(d, X)*lam(a, b, X)**2

# (1) circumradius formula: 4 R^2 = Q_a Q_b / l_ab^2, i.e. 16 Area^2 R^2 = product of squared sides
#     with circumcentre solved explicitly.
u, v = sp.symbols('u v')
cx, cy = sp.symbols('cx cy')
sol = sp.solve([sp.expand(Q(a, (cx, cy)) - Q(b, (cx, cy))), sp.expand(Q(a, (cx, cy)) - Q((x, y), (cx, cy)))], [cx, cy], dict=True)[0]
R2 = sp.simplify(Q(a, (sol[cx], sol[cy])))
lhs = sp.simplify(4*R2*lam(a, b)**2/len2(a, b) - Q(a)*Q(b))
print("4R^2 l_ab^2 = Q_a Q_b :", lhs == 0)

# (2) restriction to the line ab, homogeneous parameter (s:t) -> point (s a + t b)/(s+t)
Xl = ((s*a1 + t*b1)/(s+t), (s*a2 + t*b2)/(s+t))
restr = sp.factor(sp.together(Phi(a, b, c, d, Xl))*(s+t)**6)
expected = len2(a, b)**3 * s**2 * t**2 * (s*lam(c, d, a) + t*lam(c, d, b))**2
print("F|_ab identity (times |ab|^2|cd|^2):", sp.expand(restr - expected) == 0)

# (3) isotropic specialisation z = c: Phi(c, w) = C (w - abar)(w - bbar)(w - cbar)^2
A, B, C_, D_ = a1 + I*a2, b1 + I*b2, c1 + I*c2, d1 + I*d2
Xzw = ((z + w)/2, (z - w)/(2*I))
Pzw = sp.expand(Phi(a, b, c, d, Xzw))
spec = sp.expand(Pzw.subs(z, C_))
conj = sp.conjugate
Cconst = sp.symbols('Cconst')
target = (w - conj(A))*(w - conj(B))*(w - conj(C_))**2
quot = sp.simplify(sp.cancel(spec/sp.expand(target)))
print("F(c,w)/[(w-abar)(w-bbar)(w-cbar)^2] is free of w:", not quot.has(w))
print("   constant =", sp.factor(quot))
# and at z = d
spec_d = sp.expand(Pzw.subs(z, D_))
quot_d = sp.simplify(sp.cancel(spec_d/sp.expand((w - conj(A))*(w - conj(B))*(w - conj(D_))**2)))
print("F(d,w)/[(w-abar)(w-bbar)(w-dbar)^2] is free of w:", not quot_d.has(w))

# (4) multiplicity >= 2 of F at each endpoint: value and gradient vanish
P = Phi(a, b, c, d)
for name, pt in (('a', a), ('b', b), ('c', c), ('d', d)):
    sub = {x: pt[0], y: pt[1]}
    vals = [sp.expand(e.subs(sub)) for e in (P, sp.diff(P, x), sp.diff(P, y))]
    print("endpoint", name, "F, F_x, F_y vanish:", all(val == 0 for val in vals))

# (5) top-degree form: degree-6 part is |X|^4 (|ab|^2 l0_cd^2 - |cd|^2 l0_ab^2); vanishes iff ab || cd
Ppoly = sp.Poly(sp.expand(P), x, y)
top = sum(coef*x**i*y**j for (i, j), coef in Ppoly.terms() if i + j == 6)
l0cd = (d1-c1)*y - (d2-c2)*x
l0ab = (b1-a1)*y - (b2-a2)*x
print("top form identity:", sp.expand(top - (x**2+y**2)**2*(len2(a, b)*l0cd**2 - len2(c, d)*l0ab**2)) == 0)
print("   top form factor:", sp.factor(len2(a, b)*l0cd**2 - len2(c, d)*l0ab**2))
