import sympy as sp
x,y = sp.symbols('x y')
a,b,c,d = (1,1),(5,4),(0,5),(2,2)
Q = lambda p: (x-p[0])**2 + (y-p[1])**2
def ell_num(p,q):  # unnormalised signed distance numerator
    return (q[0]-p[0])*(y-p[1]) - (q[1]-p[1])*(x-p[0])
lab, lcd = ell_num(a,b), ell_num(c,d)
len2ab = (b[0]-a[0])**2+(b[1]-a[1])**2; len2cd = (d[0]-c[0])**2+(d[1]-c[1])**2
print("ell_ab num:", sp.expand(lab), " |ab|^2 =", len2ab, "; ell_cd num:", sp.expand(lcd), " |cd|^2 =", len2cd)
# F = Qa Qb lcd^2/|cd|^2 - Qc Qd lab^2/|ab|^2 ; clear denominators
Fc = sp.expand(len2ab*Q(a)*Q(b)*lcd**2 - len2cd*Q(c)*Q(d)*lab**2)
H = sp.expand(25*Q(a)*Q(b)*(3*x+2*y-10)**2 - 13*Q(c)*Q(d)*(4*y-3*x-1)**2)
print("cleared F proportional to note's H:", sp.simplify(Fc/H))
print("total degree:", sp.Poly(H,x,y).total_degree())
fl = sp.factor_list(H)
print("number of irreducible factors over Q:", len(fl[1]), [sp.Poly(f,x,y).total_degree() for f,_ in fl[1]])
print("H(20,1) =", H.subs({x:20,y:1}), " H_x(20,1) =", sp.diff(H,x).subs({x:20,y:1}))
# singular at the four endpoints
for p in (a,b,c,d):
    print(p, H.subs({x:p[0],y:p[1]}), sp.diff(H,x).subs({x:p[0],y:p[1]}), sp.diff(H,y).subs({x:p[0],y:p[1]}))
