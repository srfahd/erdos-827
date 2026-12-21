import sympy as sp
x,y = sp.symbols('x y')
def Qp(p): return (x-p[0])**2 + (y-p[1])**2
a,b,c,d = (1,1),(5,4),(0,5),(2,2)
H = 25*Qp(a)*Qp(b)*(3*x+2*y-10)**2 - 13*Qp(c)*Qp(d)*(4*y-3*x-1)**2
H = sp.expand(H)
print("total degree:", sp.Poly(H,x,y).total_degree())
fac = sp.factor_list(H)
print("factors over Q:", [(sp.Poly(f,x,y).total_degree(), m) for f,m in fac[1]])
print("H(20,1) =", H.subs({x:20,y:1}), " H_x(20,1) =", sp.diff(H,x).subs({x:20,y:1}))
h7 = sp.Poly(H.subs(y,0), x, modulus=7)
print("H(x,0) mod 7:", h7, " irreducible mod 7:", h7.is_irreducible)
# general symbolic check that all four anchors are singular points of F for generic anchors
a1,a2,b1,b2,c1,c2,d1,d2 = sp.symbols('a1 a2 b1 b2 c1 c2 d1 d2')
A=(a1,a2);B=(b1,b2);C=(c1,c2);Dd=(d1,d2)
def det2(p,q,r): return (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
X=(x,y)
Fg = Qp(A)*Qp(B)*det2(C,Dd,X)**2*((A[0]-B[0])**2+(A[1]-B[1])**2) - Qp(C)*Qp(Dd)*det2(A,B,X)**2*((C[0]-Dd[0])**2+(C[1]-Dd[1])**2)
for P in (A,B,C,Dd):
    sub = {x:P[0], y:P[1]}
    print("anchor singular:", sp.simplify(Fg.subs(sub))==0, sp.simplify(sp.diff(Fg,x).subs(sub))==0, sp.simplify(sp.diff(Fg,y).subs(sub))==0)
print("generic total degree:", sp.Poly(sp.expand(Fg), x, y).total_degree())
