import sympy as sp, random
tau = sp.symbols('tau')
x1,x2 = sp.symbols('x1 x2')
a1,a2,b1,b2 = [sp.Function(n)(tau) for n in ('a1','a2','b1','b2')]
A1,A2,B1,B2,dA1,dA2,dB1,dB2 = sp.symbols('A1 A2 B1 B2 dA1 dA2 dB1 dB2')
Qa = (x1-a1)**2 + (x2-a2)**2
Qb = (x1-b1)**2 + (x2-b2)**2
len2 = (b1-a1)**2 + (b2-a2)**2
det = (b1-a1)*(x2-a2) - (b2-a2)*(x1-a1)
ell = det/sp.sqrt(len2)
f = ell/sp.sqrt(Qa*Qb)
df = sp.diff(f, tau)
G = ell*(sp.diff(Qa,tau)*Qb + Qa*sp.diff(Qb,tau)) - 2*sp.diff(ell,tau)*Qa*Qb
claimed = -G/(2*(Qa*Qb)**sp.Rational(3,2))
sub = {sp.Derivative(a1,tau):dA1, sp.Derivative(a2,tau):dA2, sp.Derivative(b1,tau):dB1, sp.Derivative(b2,tau):dB2}
sub2 = {a1:A1,a2:A2,b1:B1,b2:B2}
dfe = df.subs(sub).subs(sub2)
cle = claimed.subs(sub).subs(sub2)
Ge = G.subs(sub).subs(sub2)
random.seed(1)
mx = 0
for _ in range(200):
    vals = {s: sp.Rational(random.randint(-50,50), random.randint(1,9)) for s in (x1,x2,A1,A2,B1,B2,dA1,dA2,dB1,dB2)}
    if (vals[A1],vals[A2])==(vals[B1],vals[B2]): continue
    d1 = sp.N(dfe.subs(vals), 30); d2 = sp.N(cle.subs(vals), 30)
    mx = max(mx, abs(d1-d2)/(abs(d1)+1e-30))
print("max relative error between d f/d tau and -G/(2 (Qa Qb)^{3/2}):", mx)
# G0 = |a-b|^3 G polynomial?
G0 = sp.expand(sp.simplify(Ge*sp.sqrt(len2.subs(sub2))**3))
G0 = sp.simplify(G0)
P = sp.Poly(sp.expand(G0), x1, x2)
print("G0 is polynomial in all vars:", sp.expand(G0).is_polynomial(x1,x2,A1,A2,B1,B2,dA1,dA2,dB1,dB2))
print("deg of G0 in x:", P.total_degree(), "; number of x-monomials:", len(P.monoms()))
Pall = sp.Poly(sp.expand(G0), x1,x2,A1,A2,B1,B2,dA1,dA2,dB1,dB2)
print("total degree of G0:", Pall.total_degree())
Pv = sp.Poly(sp.expand(G0), dA1,dA2,dB1,dB2)
print("homogeneous degree in velocity:", set(sum(m) for m in Pv.monoms()))
# G(x)=0 when x = a (endpoint meets pivot)
print("G0 at x=a:", sp.simplify(G0.subs({x1:A1,x2:A2})), " at x=b:", sp.simplify(G0.subs({x1:B1,x2:B2})))
# nonvanishing: the linear map velocity -> coefficient vector of G0 has rank 4 whenever a != b
coeffs = P.coeffs()
M = sp.Matrix([[sp.diff(c, v) for v in (dA1,dA2,dB1,dB2)] for c in coeffs])
# normalise a=(0,0), b=(s,0) (similarity invariance) and compute gcd of all 4x4 minors
s = sp.symbols('s', positive=True)
Mn = M.subs({A1:0,A2:0,B1:s,B2:0})
import itertools
g = 0
cnt = 0
for rows in itertools.combinations(range(Mn.rows), 4):
    m = sp.factor(Mn.extract(list(rows), [0,1,2,3]).det())
    if m != 0:
        g = sp.gcd(g, m); cnt += 1
        if cnt > 400: break
print("gcd of (first) nonzero 4x4 minors at a=(0,0), b=(s,0):", sp.factor(g))
# band wall degree in the 7 lift variables (u,y,v,z,alpha,beta,rho), velocity (1,alpha,rho,rho*beta)
u,y,v,z,al,be,rho = sp.symbols('u y v z alpha beta rho')
G0l = sp.expand(G0.subs({A1:u,A2:y,B1:v,B2:z,dA1:1,dA2:al,dB1:rho,dB2:rho*be}))
Pl = sp.Poly(G0l, x1, x2)
norm2 = sum(c**2 for c in Pl.coeffs())
X1,X2,eps = sp.symbols('X1 X2 epsilon')
wall = sp.expand(G0l.subs({x1:X1,x2:X2})**2 - eps**2*norm2)
print("degree of band wall in (u,y,v,z,alpha,beta,rho):", sp.Poly(wall, u,y,v,z,al,be,rho).total_degree())
