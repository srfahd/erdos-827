"""Numerical check of projection.md section 2:
   (a) N*G_{u,v}(t) -> Phi(r t/D) for sphere radii u,v in the shell H;
   (b) for the simplest admissible kernel (g_d == 1, C_d = 1, A = 1, s = 0, m = sqrt 2)
       N * energy(uniform sphere measure) vs Phi(m r);
   (c) volume of the shell V vs N r^4/(2d).
All in log-space with mpmath."""
from mpmath import mp, mpf, pi, e, sqrt, exp, log, gamma, loggamma, quad, linspace
mp.dps = 30

def logv(d):  # log volume of unit ball
    return (mpf(d)/2)*log(pi) - loggamma(mpf(d)/2 + 1)

def Phi(t):
    return exp(-t**2/8)/(sqrt(2*pi)*t)

def setup(d, r, a):
    d = mpf(d)
    logN = d*log(d/r**2)            # N = (d/r^2)^d exactly, so d is the maximal integer
    logk = (logN - log(a))/2
    B = exp(-logv(d)/d)
    D = B*exp(logk/d)
    R = B*exp(logN/d)
    lam = B*exp(-log(d)/d)
    return dict(d=d, logN=logN, logk=logk, B=B, D=D, R=R, lam=lam)

def logNG(P, u, v, t):
    d = P['d']
    z = (u*u + v*v - t*t)/(2*u*v)
    logc = loggamma(d/2) - log(sqrt(pi)) - loggamma((d-1)/2)
    return P['logN'] + logc - log(d) - logv(d) - log(u) - log(v) - (d-2)*log(t) + ((d-3)/2)*log(1 - z*z)

for d in [20, 50, 200, 1000, 5000, 20000]:
    for r in [mpf('2.4494897'), mpf(1)]:
        a = mpf('0.05')
        P = setup(d, r, a)
        R, D, lam = P['R'], P['D'], P['lam']
        rin = sqrt(R*R - lam*lam)
        print(f"d={d} r={float(r):.3f}: sqrt(d)D/R={float(sqrt(P['d'])*D/R):.5f} (->r), "
              f"V/(N r^4/(2d))={float((1-(1-lam**2/R**2)**(P['d']/2))/(r**4/(2*P['d']))):.5f}, "
              f"d/(2L)={float(P['d']/(2*P['logk']/log(P['logk']))):.4f}")
        for x in [mpf('0.5'), mpf(1), mpf('1.4142'), mpf(3)]:
            t = x*D
            vals = []
            for (u, v) in [(R, R), (rin, R), (rin, rin)]:
                vals.append(exp(logNG(P, u, v, t)))
            print(f"   t/D={float(x):.4f}: N*G(R,R)={float(vals[0]):.6f} N*G(rin,R)={float(vals[1]):.6f} "
                  f"N*G(rin,rin)={float(vals[2]):.6f}  Phi(r t/D)={float(Phi(r*x)):.6f}")

# (b) energy for ball*ball kernel: Z = p - q, p,q uniform in ball radius U, vol = M = k d^2
print("\nEnergy check with K = 1_U*1_U/M^2 (m = sqrt 2):")
def energy(d, r, a):
    P = setup(d, r, a)
    dd = P['d']; R = P['R']; D = P['D']
    logM = P['logk'] + 2*log(dd)
    U = exp((logM - logv(dd))/dd)
    # pdf of |Z| at t: K(t)*S_d t^{d-1}, K(t) = vol(B_U cap (B_U + t))/M^2
    # vol(cap intersection) = 2 v_{d-1} U^d int_{t/2U}^1 (1-x^2)^{(d-1)/2} dx
    def logK(t):
        I = quad(lambda x: (1 - x*x)**((dd-1)/2) / (1 - (t/(2*U))**2)**((dd-1)/2), [t/(2*U), 1])
        return log(2) + logv(dd-1) + dd*log(U) + ((dd-1)/2)*log(1 - (t/(2*U))**2) + log(I) - 2*logM
    logS = log(dd) + logv(dd)
    def integrand(t, u, v):
        z = (u*u + v*v - t*t)/(2*u*v)
        if 1 - z*z <= 0:
            return mpf(0)
        return exp(logK(t) + logS + (dd-1)*log(t) + logNG(P, u, v, t))
    def pdf(t):
        return exp(logK(t) + logS + (dd-1)*log(t))
    # |Z| concentrates near sqrt2 U with width ~U/sqrt d
    c = sqrt(2)*U; w = U/sqrt(dd)
    pts = [c + j*w for j in range(-12, 13)]
    pts = [p for p in pts if 0 < p < 2*U]
    mass = quad(pdf, pts)
    m2 = quad(lambda t: pdf(t)*t*t, pts)/D**2
    E_RR = quad(lambda t: integrand(t, R, R), pts)
    rin = sqrt(R*R - P['lam']**2)
    E_in = quad(lambda t: integrand(t, rin, R), pts)
    return mass, m2, E_RR, E_in, U/D

for d in [50, 200, 1000, 4000]:
    r = sqrt(12)/sqrt(2)
    mass, m2, E_RR, E_in, UD = energy(d, r, mpf('0.05'))
    print(f"d={d}: mass={float(mass):.6f}, E|Z|^2/D^2={float(m2):.5f} (-> 2), U/D={float(UD):.5f}, "
          f"N*Energy(R,R)={float(E_RR):.6f}, N*Energy(rin,R)={float(E_in):.6f}, Phi(sqrt2 r)={float(Phi(sqrt(2)*r)):.6f}, "
          f"Phi(sqrt(m2) r)={float(Phi(sqrt(m2)*r)):.6f}")
