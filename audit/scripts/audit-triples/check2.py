import mpmath as mp
from fractions import Fraction as Q
mp.mp.dps = 40

def phi(p, rho):
    # main term of t*b : p (1 - rho^(p-1)) / (1 - rho^p), rho = T/t > 1
    p = mp.mpf(p); rho = mp.mpf(rho)
    return p*(1 - rho**(p-1))/(1 - rho**p)

# p > 0 : claim  t b + 1 >= min(1,p)
worst = None
for pi in range(1, 4001):
    p = mp.mpf(pi)/200          # p in (0, 20]
    for k in range(-40, 81):
        rho = 1 + mp.mpf(10)**(mp.mpf(k)/10)   # rho-1 from 1e-4 to 1e8
        val = phi(p, rho) + 1 - min(1, p)
        if worst is None or val < worst[0]:
            worst = (val, p, rho)
print("p>0: min of (t b + 1 - min(1,p)) over grid:", mp.nstr(worst[0], 8), "at p=", mp.nstr(worst[1], 6), "rho=", mp.nstr(worst[2], 10))

# p < 0 : claim  t (b + 1/T) = phi + 1/rho <= -c_p < 0 ; compute sup over rho
print("p<0: sup_rho (phi_p(rho)+1/rho)  [should be negative, = -c_p]")
for p in [-0.01, -0.1, -0.5, -1, -2, -5, -20]:
    best = None
    for k in range(-60, 121):
        rho = 1 + mp.mpf(10)**(mp.mpf(k)/10)
        val = phi(p, rho) + 1/rho
        if best is None or val > best[0]:
            best = (val, rho)
    print("  p=%6.2f  sup=%s at rho=%s ; limits rho->1: %s, rho->inf: %s" % (
        p, mp.nstr(best[0], 8), mp.nstr(best[1], 8), mp.nstr(mp.mpf(p), 6), mp.nstr(mp.mpf(p), 6)))

# exact rational spot checks (independent of the repo script): rho = (a/b)^den, p = n/den
cnt = 0
for n in range(-30, 31):
    if n == 0: continue
    for den in range(1, 7):
        p = Q(n, den)
        for a, b in [(3, 2), (2, 1), (5, 4), (11, 10), (10, 1), (101, 100), (7, 3)]:
            base = Q(a, b)
            rho = base**den
            rp = base**n            # rho^p
            # rho^(p-1) = rp / rho
            tb = p*(1 - rp/rho)/(1 - rp)
            if p > 0:
                assert tb + 1 >= min(Q(1), p), (p, rho)
            else:
                assert tb + 1/rho < 0, (p, rho)
                assert tb*rho + 1 <= p, (p, rho)
            cnt += 1
print("exact rational checks passed:", cnt)
