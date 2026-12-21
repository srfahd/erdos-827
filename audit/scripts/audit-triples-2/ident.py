"""Second referee: symbolic re-derivation of the identities used in triples.md."""
import sympy as sp

x, z, t, T, eta, p, q, r, cf, cg, d, C0 = sp.symbols('x z t T eta p q r c_f c_g d C_0', real=True)

print("== sec 2: (log|c z^p|)'' z^2 = -p")
U = sp.Symbol('c', positive=True) * z**p
print(sp.simplify(sp.diff(sp.log(U), z, 2) * z**2 + p))

print("== sec 3: second derivative of log|U_f/U_g| at a critical point")
# phi' = p/(x-cf) - q/(x-cg), phi'' = -p/(x-cf)^2 + q/(x-cg)^2 ; at phi'=0: (x-cg) = (q/p)(x-cf)
X = sp.Symbol('X', positive=True)  # X = x - cf
xcg = q / p * X
phi2 = -p / X**2 + q / xcg**2
print(sp.simplify(phi2 * X**2 - (1 / q - 1 / p) * p**2))

print("== sec 4 test 1: derivative of h' - w h at a zero")
h = sp.Function('h')(x)
w = sp.Function('w')(x)
a, b, F = sp.symbols('a b F', real=True)  # F = u+v
hpp = a * h + b * sp.diff(h, x) + F
expr = sp.diff(sp.diff(h, x) - w * h, x).subs(sp.diff(h, x, 2), hpp)
expr = expr.subs(sp.diff(h, x), w * h)
target = (a + b * w - sp.diff(w, x) - w**2) * h + F
print(sp.simplify(expr - target))

print("== sec 5 Euler form: D^2 h = D h + z^2 h''")
hz = sp.Function('h')(z)
D = lambda g: z * sp.diff(g, z)
print(sp.simplify(D(D(hz)) - D(hz) - z**2 * sp.diff(hz, z, 2)))

print("== sec 5: bracket for w=r/z with a=alpha/z^2, b=beta/z equals -Q(r)/z^2")
al, be = sp.symbols('alpha beta', real=True)
ww = r / z
br = al / z**2 + be / z * ww - sp.diff(ww, z) - ww**2
Q = r**2 - (1 + be) * r - al
print(sp.simplify(br + Q / z**2))

print("== sec 5 double root: h = z^r G, 1+beta=2r, alpha=-r^2")
G = sp.Function('G')(z)
hh = z**r * G
e1, e2, Fz = sp.symbols('e1 e2 Fz', real=True)
lhs = D(D(hh))
rhs = (2 * r + e1) * D(hh) + (-r**2 + e2) * hh + Fz
# solve for D^2 G
D2G = sp.Symbol('D2G')
DG = sp.Symbol('DG')
Gs = sp.Symbol('Gs')
lhs_s = sp.simplify(lhs / z**r)
lhs_s = lhs_s.subs(sp.diff(G, z, 2), (D2G - DG) / z**2).subs(sp.diff(G, z), DG / z).subs(G, Gs)
rhs_s = sp.simplify(rhs / z**r)
rhs_s = rhs_s.subs(sp.diff(G, z), DG / z).subs(G, Gs)
sol = sp.solve(sp.Eq(lhs_s, rhs_s), D2G)[0]
print(sp.simplify(sol - (e1 * (r * Gs + DG) + e2 * Gs + Fz / z**r)))

print("== sec 6: k' = E + u with E = R(x,y,A0+K) - A0_x - (A0+K) A0_y")
y = sp.Function('y')(x)
A0 = sp.Function('A0')
R = sp.Function('R')
uu = sp.Symbol('u')
k = sp.diff(y, x) - A0(x, y)
kp = sp.diff(k, x).subs(sp.diff(y, x, 2), R(x, y, sp.diff(y, x)) + uu)
X1, Y1 = sp.symbols('X1 Y1')
A0x = sp.diff(A0(X1, Y1), X1)
A0y = sp.diff(A0(X1, Y1), Y1)
E = R(x, y, sp.diff(y, x)) - A0x.subs({X1: x, Y1: y}) - sp.diff(y, x) * A0y.subs({X1: x, Y1: y})
print(sp.simplify((kp - E - uu).doit()))

print("== sec 6: (l - w h)' at a zero, with h' = B1 h + l, l' = a h + b l + F")
hf = sp.Function('h')(x)
lf = sp.Function('l')(x)
B1 = sp.Symbol('B1')
expr = sp.diff(lf - w * hf, x)
expr = expr.subs(sp.diff(lf, x), a * hf + b * lf + F).subs(sp.diff(hf, x), B1 * hf + lf)
expr = expr.subs(lf, w * hf)
print(sp.simplify(expr - ((a + (b - B1) * w - sp.diff(w, x) - w**2) * hf + F)))

print("== sec 6: brackets")
tt = sp.Symbol('t', positive=True)
TT = sp.Symbol('T', positive=True)
# w = eta/t, dt/dx = 1
bb, aa, B = sp.symbols('b a B1', real=True)
w1 = eta / tt
br1 = aa + (bb - B) * w1 - sp.diff(w1, tt) - w1**2
print(sp.simplify(br1 - (aa + eta / tt * ((bb + 1 / tt) - B - eta / tt))))
w2 = -eta / TT
br2 = aa + (bb - B) * w2 - sp.diff(w2, TT) - w2**2
print(sp.simplify(br2 - (aa + eta / TT * (-(bb + 1 / TT) + B - eta / TT))))
sg = sp.Symbol('sigma')  # sign(B1), sigma^2 = 1
w3 = -sg * eta / tt
br3 = aa + (bb - B) * w3 - sp.diff(w3, tt) - w3**2
print(sp.simplify(br3 - (aa - sg * bb * eta / tt + sg * B * eta / tt - sg * eta / tt**2 - sg**2 * eta**2 / tt**2)))

print("== sec 6: p-1 = r p  <=> p = 1/(1-r); weighted-average form of the secant")
print(sp.simplify((1 / (1 - r) - 1) - r / (1 - r)))
zz = sp.Symbol('zeta', positive=True)
pp = sp.Symbol('p', real=True, nonzero=True)
num = sp.integrate((pp - 1) * zz**(pp - 2), (zz, tt, TT), conds='none')
den = sp.integrate(zz**(pp - 1), (zz, tt, TT), conds='none')
print(sp.simplify(num / den - pp * (tt**(pp - 1) - TT**(pp - 1)) / (tt**pp - TT**pp)))
