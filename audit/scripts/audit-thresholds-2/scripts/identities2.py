#!/usr/bin/env python3
"""Second referee: derivative identity for f_x along a motion, G_0 polynomial, witness H."""
import sympy as sp
t = sp.symbols('t', real=True)
x1, x2 = sp.symbols('x1 x2', real=True)
a1, a2, b1, b2 = [sp.Function(n)(t) for n in ('a1', 'a2', 'b1', 'b2')]
Qa = (x1-a1)**2+(x2-a2)**2
Qb = (x1-b1)**2+(x2-b2)**2
L = sp.sqrt((b1-a1)**2+(b2-a2)**2)
ell = ((b1-a1)*(x2-a2)-(b2-a2)*(x1-a1))/L
f = ell/sp.sqrt(Qa*Qb)
fdot = sp.diff(f, t)
G = ell*(sp.diff(Qa, t)*Qb+Qa*sp.diff(Qb, t))-2*sp.diff(ell, t)*Qa*Qb
expr = fdot+G/(2*(Qa*Qb)**sp.Rational(3, 2))
# numeric check at random values
import random
random.seed(5)
A1, A2, B1, B2, dA1, dA2, dB1, dB2 = sp.symbols('A1 A2 B1 B2 dA1 dA2 dB1 dB2', real=True)
def subs_all(e):
    e = e.subs({sp.Derivative(a1, t): dA1, sp.Derivative(a2, t): dA2, sp.Derivative(b1, t): dB1, sp.Derivative(b2, t): dB2})
    return e.subs({a1: A1, a2: A2, b1: B1, b2: B2})
E = subs_all(expr)
vals = []
for k in range(5):
    pt = {s: sp.Rational(random.randint(-20, 20), random.randint(1, 7)) for s in (A1, A2, B1, B2, dA1, dA2, dB1, dB2, x1, x2)}
    vals.append(abs(sp.N(E.subs(pt), 30)))
print("max |fdot + G/(2(QaQb)^{3/2})| at 5 random rational points:", max(vals))
G0 = sp.simplify(subs_all(G)*((B1-A1)**2+(B2-A2)**2)**sp.Rational(3, 2))
G0 = sp.expand(G0)
print("G0 is polynomial in all variables:", G0.is_polynomial(A1, A2, B1, B2, dA1, dA2, dB1, dB2, x1, x2))
P = sp.Poly(G0, x1, x2)
print("degree of G0 in x:", P.total_degree())
print("G0 at x=a:", sp.simplify(G0.subs({x1: A1, x2: A2})), " at x=b:", sp.simplify(G0.subs({x1: B1, x2: B2})))
# linear in the velocity?
vel = (dA1, dA2, dB1, dB2)
print("G0 homogeneous linear in velocity:", sp.expand(G0.subs({v: 2*v for v in vel}, simultaneous=True)-2*G0) == 0)
# rank of the velocity -> coefficient map at a random point (nonvanishing for nonzero velocity)
coeffs = P.coeffs()
M = sp.Matrix([[sp.diff(c, v) for v in vel] for c in coeffs])
for k in range(3):
    pt = {s: sp.Rational(random.randint(-9, 9), random.randint(1, 5)) for s in (A1, A2, B1, B2)}
    print("  rank of velocity->coefficients map:", M.subs(pt).rank())

# witness of incidences.md
x, y = sp.symbols('x y')
def Q(p): return (x-p[0])**2+(y-p[1])**2
a, b, c, d = (1, 1), (5, 4), (0, 5), (2, 2)
H = 25*Q(a)*Q(b)*(3*x+2*y-10)**2-13*Q(c)*Q(d)*(4*y-3*x-1)**2
# check that H is the cleared comparison polynomial: |ab|^2=25, |cd|^2=13, lines: cd: through (0,5),(2,2): 3x+2y-10 ; ab: through (1,1),(5,4): 3x-4y+1
print("line cd through c,d:", (3*0+2*5-10, 3*2+2*2-10), " line ab through a,b:", (4*1-3*1-1, 4*4-3*5-1))
print("H irreducible over Q:", len(sp.factor_list(sp.expand(H))[1]) == 1 and sp.factor_list(sp.expand(H))[1][0][1] == 1,
      " total degree", sp.Poly(H, x, y).total_degree())
print("H(20,1) =", H.subs({x: 20, y: 1}), " H_x(20,1) =", sp.diff(H, x).subs({x: 20, y: 1}))
h = sp.Poly(sp.expand(H.subs(y, 0)), x, modulus=7)
print("H(x,0) mod 7:", h.as_expr(), " irreducible mod 7:", h.is_irreducible)
