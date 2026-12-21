from fractions import Fraction as Q
import sympy as sp

# 1. second-derivative formula of log|U_f/U_g| at a critical point (section 3)
p, q, X, cf, cg = sp.symbols('p q X c_f c_g', real=True)
phi2 = -p/(X-cf)**2 + q/(X-cg)**2
# at phi'=0: p/(X-cf) = q/(X-cg)  =>  X-cg = q (X-cf)/p
val = sp.simplify(phi2.subs(cg, X - q*(X-cf)/p)*(X-cf)**2)
print("phi'' * (x-c_f)^2 at critical point:", val,
      "| claimed (1/q-1/p)p^2; diff:", sp.simplify(val-(1/q-1/p)*p**2))

# 2. (log|U|)'' for U = c z^p exactly
z, c = sp.symbols('z c', positive=True)
U = c*z**p
print("(log U)'' z^2 =", sp.simplify(sp.diff(sp.log(U), z, 2)*z**2))

# 3. Euler operator identity: D = z d/dz, D^2 h = D h + z^2 h''
h = sp.Function('h')
D = lambda e: sp.expand(z*sp.diff(e, z))
print("D^2 h - (D h + z^2 h''):",
      sp.simplify(D(D(h(z))) - (D(h(z)) + z**2*sp.diff(h(z), z, 2))))

# 4. double root substitution: h = z^r G ; D^2 h - 2 r D h + r^2 h = z^r D^2 G
r = sp.symbols('r', real=True)
G = sp.Function('G')
hh = z**r*G(z)
expr = D(D(hh)) - 2*r*D(hh) + r**2*hh - z**r*D(D(G(z)))
print("double root identity residual:", sp.simplify(expr))

# 5. exponents: p - 1 = r p  -> p = 1/(1-r); check a few rationals
for rr in [Q(-3), Q(-1, 2), Q(0), Q(1, 3), Q(2), Q(3), Q(7, 5)]:
    pp = 1/(1-rr)
    assert pp - 1 == rr*pp
print("p=1/(1-r) satisfies p-1=rp for sample rationals")

# 6. Euler indicial polynomial: Q(r)=r^2-(1+beta) r - alpha ; with w=r/z the bracket
#    a + b w - w' - w^2 = (alpha + beta r + r - r^2)/z^2 = -Q(r)/z^2
al, be = sp.symbols('alpha beta', real=True)
w = r/z
br = al/z**2 + (be/z)*w - sp.diff(w, z) - w**2
Qr = r**2-(1+be)*r-al
print("bracket + Q(r)/z^2 =", sp.simplify(br + Qr/z**2))

# 7. section 6 bracket with w = eta/t (t'=1) and w=-eta/T (T'=1)
eta, t, T, aa, bb, B1 = sp.symbols('eta t T a b B_1', real=True)
w1 = eta/t
br1 = aa + (bb-B1)*w1 - sp.diff(w1, t) - w1**2
print("p>0 bracket:", sp.simplify(br1 - (aa + (eta/t)*(bb+1/t) - B1*eta/t - eta**2/t**2)))
w2 = -eta/T
br2 = aa + (bb-B1)*w2 - sp.diff(w2, T) - w2**2
print("p<0 bracket:", sp.simplify(br2 - (aa - (eta/T)*(bb+1/T) + B1*eta/T - eta**2/T**2)))

# 8. constant-profile test function w = -(x-x1)/(2 L^2)
x, x1, L = sp.symbols('x x_1 L', positive=True)
w3 = -(x-x1)/(2*L**2)
print("-w'-w^2 with w=-(x-x1)/(2L^2):", sp.simplify(-sp.diff(w3, x) - w3**2))
