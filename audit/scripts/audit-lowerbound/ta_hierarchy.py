"""Independent recomputation of the Ten-Advances Ch.2 hierarchy quantities used by projection.md section 1.
   A(u)=u(1+u), q(u)=sqrt(u(1+u))/(1+2u), H_sph(u)=(1+u)log2(1+u)-u log2 u,
   R_l = prod_m (x_l-y_m)/prod_{j!=l}(x_l-x_j), Gamma_r = sum R_l q(a_l), Phi_r = sum H(a_l) - sum H(b_m).
   packing exponent G = 1/2 log2(2/(1-2Gamma)) - Phi ; m = 2^{Phi} sqrt(2-4 Gamma) = 2^{1-G}.
   Checks: (i) Chebyshev tuples -> lambda* = 1/2 log2(2 pi/e); (ii) identity (101) with relative entropy;
   (iii) random tuples never exceed lambda*; (iv) classical KL value at level 0."""
from mpmath import mp, mpf, pi, e, sqrt, log, cos, quad, findroot, asin
import random
mp.dps = 30
lam_star = log(2*pi/e, 2)/2

def Hs(u):
    return (1+u)*log(1+u, 2) - (u*log(u, 2) if u > 0 else 0)
def Ainv(x):
    return (sqrt(1+4*x)-1)/2
def q_of_x(x):  # q(A^{-1}(x)) = sqrt(x)/(1+2a) = sqrt(x/(1+4x))
    return sqrt(x/(1+4*x))

def gamma_phi(xs, ys):
    """xs: r+1 ambient quadratic coords (decreasing), ys: r stabilizer coords, interlacing."""
    G = mpf(0)
    for l, xl in enumerate(xs):
        num = mpf(1)
        for ym in ys: num *= (xl - ym)
        den = mpf(1)
        for j, xj in enumerate(xs):
            if j != l: den *= (xl - xj)
        G += num/den*q_of_x(xl)
    P = sum(Hs(Ainv(x)) for x in xs) - sum(Hs(Ainv(y)) for y in ys)
    return G, P

def packing_exponent(xs, ys):
    G, P = gamma_phi(xs, ys)
    return log(2/(1-2*G), 2)/2 - P, G, P

# (iv) level 0: classical KL: maximise over a
best = max(((packing_exponent([mpf(i)/2000*(1+mpf(i)/2000)], [])[0]), mpf(i)/2000) for i in range(1, 2000))
print("level 0 (classical KL) packing exponent ~", best[0], "at a =", best[1], "; known KL exponent 0.5990...")
print("  -> m =", 2**(1-best[0]))

# (i) Chebyshev tuples
print("lambda* =", lam_star, " m0 =", 2**(1-lam_star))
for N, R in [(1, mpf('0.13')), (2, mpf('0.4')), (4, mpf('0.6')), (8, mpf(1)), (32, mpf(4)), (64, mpf(8)), (128, mpf(12))]:
    xs = [R/2*(1+cos((2*l-1)*pi/(2*N))) for l in range(1, N+1)]
    ys = [R/2*(1+cos(m*pi/N)) for m in range(1, N)]
    G, Gm, P = packing_exponent(xs, ys)
    m = 2**(1-G)
    # R_l should all be 1/N
    print(f"N={N:4d} R={float(R):6.2f}: 2Gamma={float(2*Gm):.6f} Phi={float(P):.6f} exponent={float(G):.10f} "
          f"deficit={float(lam_star-G):.3e} m={float(m):.10f}")

# (ii) identity (101): lambda* - G = D_KL(nu || rho_K)/(2 log 2)
def check_101(xs, ys):
    c = mpf(1)/4
    G, Gm, P = packing_exponent(xs, ys)
    Z = 1 - 2*Gm
    def emK(t):  # e^{-K(t)} = t/(t+x_{r+1}) prod (t+y_m)/(t+x_m)
        val = t/(t+xs[-1])
        for m_, ym in enumerate(ys):
            val *= (t+ym)/(t+xs[m_])
        return val
    # nu(dt) = dt/sqrt(c-t), rho(dt) = dt/(pi sqrt(t(c-t))), rho_K = Z^{-1} e^{-K} rho
    # D_KL(nu||rho_K) = int log( (dnu/drho) * Z / e^{-K} ) dnu, dnu/drho = pi sqrt(t)
    # substitution t = c(1-v^2): nu(dt) = 2 sqrt(c) dv, v in (0,1)
    f = lambda v: log(pi*sqrt(c*(1-v*v))*Z/emK(c*(1-v*v)))*2*sqrt(c)
    D = quad(f, [0, 0.5, 0.9, 0.99, 1])
    Zchk = quad(lambda th: emK(c*mp.sin(th)**2)*2/pi, [0, pi/4, pi/2])  # rho with t=c sin^2 th
    return lam_star - G, D/(2*log(2)), Z, Zchk

random.seed(1)
print("\nCheck of TA (101)/(104) on random strictly interlacing tuples:")
worst = 0
for trial in range(8):
    r = random.randint(0, 4)
    pts = sorted([mpf(random.random())*mpf(random.choice([0.3, 2, 10])) for _ in range(2*r+1)], reverse=True)
    xs = pts[0::2]; ys = pts[1::2]
    lhs, rhs, Z, Zchk = check_101(xs, ys)
    print(f" r={r}: lambda*-G = {float(lhs):.12f}   D_KL/(2 log 2) = {float(rhs):.12f}   Z={float(Z):.8f} Zchk={float(Zchk):.8f}")

# (iii) random search for violations of G <= lambda*
random.seed(7)
mx = -10
for trial in range(20000):
    r = random.randint(0, 5)
    scale = 10**random.uniform(-2, 2)
    pts = sorted([random.random()*scale for _ in range(2*r+1)], reverse=True)
    xs = [mpf(p) for p in pts[0::2]]; ys = [mpf(p) for p in pts[1::2]]
    try:
        G = packing_exponent(xs, ys)[0]
    except ZeroDivisionError:
        continue
    if G > mx: mx = G
print("\nmax packing exponent over 20000 random tuples:", mx, " (lambda* =", lam_star, ")")
