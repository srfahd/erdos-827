"""Second referee: numerical check of projection.md Section 2:
  (i)  parameter asymptotics  sqrt(d) D/R -> r,  V ~ N r^4/(2d),  d/(2L) -> 1 (slowly)
  (ii) N G_{u,v}(t) -> Phi(r t/D) uniformly for D/2 <= t <= 3 A D and radii u,v in the shell
  (iii) the energy bound (3) for the simplest admissible kernel g=1 (K = normalised ball*ball),
        where everything is explicit:  N * E(sigma_R, sigma_R)  vs  Phi(m r), m^2 = E|Z|^2/D^2.
"""
import mpmath as mp

mp.mp.dps = 40


def lv(d):  # log of unit ball volume
    return (mp.mpf(d) / 2) * mp.log(mp.pi) - mp.loggamma(mp.mpf(d) / 2 + 1)


def Phi(t):
    return mp.e ** (-t ** 2 / 8) / (mp.sqrt(2 * mp.pi) * t)


def params(d, r, a, frac=0.5):
    """N chosen inside the admissible window (d/r^2)^d <= N < ((d+1)/r^2)^(d+1) (geometric interpolation)."""
    lo = d * mp.log(d / r ** 2)
    hi = (d + 1) * mp.log((d + 1) / r ** 2)
    logN = lo + frac * (hi - lo)
    logk = (logN - mp.log(a)) / 2
    logB = -lv(d) / d
    D = mp.e ** (logB + logk / d)
    R = mp.e ** (logB + logN / d)
    lam = mp.e ** (logB - mp.log(d) / d)
    return logN, logk, D, R, lam


def NG(d, R, u, v, t):
    z = (u * u + v * v - t * t) / (2 * u * v)
    logc = mp.loggamma(mp.mpf(d) / 2) - mp.log(mp.sqrt(mp.pi)) - mp.loggamma(mp.mpf(d - 1) / 2)
    # N = v_d R^d ;  G = c_d (1-z^2)^((d-3)/2) / (d v_d u v t^(d-2))
    lg = logc + (mp.mpf(d - 3) / 2) * mp.log(1 - z * z) - mp.log(d) - mp.log(u * v) - (d - 2) * mp.log(t) + d * mp.log(R)
    return mp.e ** lg


r, a = mp.mpf('2.6'), mp.mpf('0.05')
print('r =', r, ' a =', a)
for d in [20, 100, 1000, 10000, 100000]:
    for frac in (0.0, 0.999):
        logN, logk, D, R, lam = params(d, r, a, frac)
        L = logk / mp.log(logk)
        V_over = (1 - (1 - lam ** 2 / R ** 2) ** (mp.mpf(d) / 2)) / (r ** 4 / (2 * d))
        worst = 0
        for tau in ['0.5', '0.8', '1.0', '1.3155', '2', '3', '4.2']:
            t = mp.mpf(tau) * D
            for (u, v) in [(R, R), (mp.sqrt(R * R - lam * lam), R), (mp.sqrt(R * R - lam * lam),) * 2]:
                worst = max(worst, abs(NG(d, R, u, v, t) - Phi(r * t / D)))
        print(f'd={d:6d} frac={frac:5.3f}: sqrt(d)D/R={mp.nstr(mp.sqrt(d)*D/R, 8)}  V/(N r^4/2d)={mp.nstr(V_over, 8)} '
              f' d/(2L)={mp.nstr(d/(2*L), 6)}  V L/k^2 /(a r^4/4)={mp.nstr(V_over*2*L/d, 6)}  max|N G - Phi|={mp.nstr(worst, 3)}')

# (iii) ball*ball kernel: Z = P - Q with P,Q independent uniform in the ball of volume M = k d^2 (C_d = 1).
print()
print('energy check with g = 1 (K = density of difference of two uniform ball points, radius U):')
for d in [50, 400, 3000]:
    logN, logk, D, R, lam = params(d, r, a, 0.5)
    logB = -lv(d) / d
    U = mp.e ** (logB + (logk + 2 * mp.log(d)) / d)
    # density of |Z|/U = rho on (0,2):  f(rho) = d rho^{d-1} I_{1-rho^2/4}((d+1)/2, 1/2)  (ball-overlap fraction)
    dens = lambda rho: d * rho ** (d - 1) * mp.betainc(mp.mpf(d + 1) / 2, mp.mpf(1) / 2, 0, 1 - rho * rho / 4, regularized=True)
    pts = [0, 1, mp.sqrt(2) - 3 / mp.sqrt(d), mp.sqrt(2), mp.sqrt(2) + 3 / mp.sqrt(d), 2]
    pts = sorted(set([p for p in pts if 0 <= p <= 2]))
    mass = mp.quad(dens, pts)
    m2 = mp.quad(lambda rho: dens(rho) * (rho * U / D) ** 2, pts)
    def ng(rho):
        t = rho * U
        if t >= 2 * R:
            return mp.mpf(0)
        return NG(d, R, R, R, t)
    en = mp.quad(lambda rho: dens(rho) * ng(rho), pts)
    print(f'd={d:5d}: mass={mp.nstr(mass, 10)}  U/D={mp.nstr(U/D, 8)}  E|Z|^2/D^2={mp.nstr(m2, 8)} (formula 2(U/D)^2 d/(d+2) = {mp.nstr(2*(U/D)**2*d/(d+2), 8)})'
          f'  N*energy={mp.nstr(en, 8)}  Phi(sqrt(E|Z|^2) r/D)={mp.nstr(Phi(mp.sqrt(m2)*r), 8)}  Phi(sqrt2 r)={mp.nstr(Phi(mp.sqrt(2)*r), 8)}')
