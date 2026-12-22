"""Numerical check of the secant estimates at the end of triples.md section 6.

b_main(t,T) = p (t^{p-1}-T^{p-1})/(t^p-T^p),  0<t<T.
Claims:  p>0:  t*(b_main + 1/t) >= min(1,p)
         p<0:  t*(b_main + 1/T) <= -c_p < 0   (c_p standard)
Also the limits t*b_main -> p-1 (t/T->1) and -> p (T/t->inf, p<0),
and the bracket of the final Riccati test.
"""
import mpmath as mp

mp.mp.dps = 40

def tb(p, tau):
    # t*b_main as a function of tau=t/T in (0,1)
    p = mp.mpf(p); tau = mp.mpf(tau)
    return p * (tau**(1 - p) - 1) / (tau**(-p) - 1)

taus = [mp.mpf(10)**(-k) for k in (12, 8, 4, 2, 1)] + [mp.mpf(j) / 20 for j in range(1, 20)] \
       + [1 - mp.mpf(10)**(-k) for k in (2, 4, 8, 12)]

print("p>0: min over tau of t*(b+1/t) - min(1,p)   (must be >= 0)")
for p in ["0.01", "0.2", "0.5", "0.999", "1", "1.001", "1.5", "2", "3", "7.5", "40"]:
    vals = [tb(p, tau) + 1 - min(1, mp.mpf(p)) for tau in taus]
    print(f"  p={p:>6}  min={mp.nstr(min(vals), 8)}")

print("p<0: max over tau of t*(b+1/T)   (must be <= -c_p < 0)")
for p in ["-0.01", "-0.2", "-0.5", "-1", "-1.5", "-2", "-3", "-7.5", "-40"]:
    vals = [tb(p, tau) + tau for tau in taus]
    print(f"  p={p:>6}  max={mp.nstr(max(vals), 8)}   (limits: tau->0: {p}, tau->1: {p})")

print("limits of t*b_main:")
for p in ["-2", "-0.5", "0.5", "3"]:
    print(f"  p={p}: tau=1-1e-12 -> {mp.nstr(tb(p, 1 - mp.mpf(10)**-12), 10)} (p-1={mp.mpf(p)-1});"
          f"  tau=1e-30 -> {mp.nstr(tb(p, mp.mpf(10)**-30), 10)}")

# final bracket, case |B1|T=o(1): a + (b-B1) w - w' - w^2 with a=B1=0
print("final bracket * t^2 (p>0, w=eta/t) and * T^2 (p<0, w=-eta/T), eta=0.3*min(1,|p|,c_p)")
for p in ["0.2", "1", "3"]:
    eta = mp.mpf("0.3") * min(1, mp.mpf(p))
    vals = [eta * (tb(p, tau) + 1) - eta**2 for tau in taus]
    print(f"  p={p}: min bracket*t^2 = {mp.nstr(min(vals), 6)}")
for p in ["-0.2", "-1", "-3"]:
    cp = -max(tb(p, tau) + tau for tau in taus)
    eta = mp.mpf("0.3") * cp
    # bracket*T^2 = -eta*T*(b+1/T) - eta^2 = -eta*(t b + tau)/tau - eta^2
    vals = [-eta * (tb(p, tau) + tau) / tau - eta**2 for tau in taus]
    print(f"  p={p}: c_p~{mp.nstr(cp, 6)}  min bracket*T^2 = {mp.nstr(min(vals), 6)}")
