from sympy import symbols, Poly, GF, gcd, expand, diff, factor_list, ZZ, QQ
x,y=symbols('x y')
a,b,c,d=(1,1),(5,4),(0,5),(2,2)
Q=lambda p:(x-p[0])**2+(y-p[1])**2
def L(p,q):  # unnormalised line form through p,q
    return (q[1]-p[1])*(x-p[0])-(q[0]-p[0])*(y-p[1])
lab,lcd=L(a,b),L(c,d)
nab=(b[0]-a[0])**2+(b[1]-a[1])**2; ncd=(d[0]-c[0])**2+(d[1]-c[1])**2
# F = Qa Qb lcd^2/|cd|^2 - Qc Qd lab^2/|ab|^2 ; clear denominators
H=expand(nab*Q(a)*Q(b)*lcd**2-ncd*Q(c)*Q(d)*lab**2)
print('|ab|^2,|cd|^2 =',nab,ncd,' lab=',expand(lab),' lcd=',expand(lcd))
print('total degree', Poly(H,x,y).total_degree())
h=Poly(H.subs(y,0),x,modulus=7); print('H(x,0) mod 7 =',h.as_expr(), ' deg',h.degree())
X=Poly(x,x,modulus=7)
def powmod(e):
    r=Poly(1,x,modulus=7); base=X
    while e:
        if e&1: r=(r*base).rem(h)
        base=(base*base).rem(h); e>>=1
    return r
for e in (7,49,343):
    r=(powmod(e)-X).rem(h); print('x^%d-x mod h ='%e, r.as_expr(), ' gcd deg', gcd(r,h).degree())
print('H(20,1)=',H.subs({x:20,y:1}),' H_x(20,1)=',diff(H,x).subs({x:20,y:1}))
print('factor over Q:', [ (f.as_expr() if hasattr(f,'as_expr') else f, m) for f,m in factor_list(H)[1]][:1] and len(factor_list(H)[1]),'irreducible factor(s)')
