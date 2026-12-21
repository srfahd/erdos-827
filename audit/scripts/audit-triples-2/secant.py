"""Second referee: the secant estimates of triples.md section 6.

phi_p(rho) = t*b_main = p (1 - rho^(p-1)) / (1 - rho^p),  rho = T/t >= 1.
Claims:  p>0:  phi_p + 1 >= min(1,p)
         p<0:  phi_p + 1/rho <= -c_p < 0 uniformly in rho in [1,oo)
"""
from fractions import Fraction as Fr
import mpmath as mp

mp.mp.dps = 50


def phi_exact(p0, den, base):
    # p = p0/den, rho = base**den (base rational > 1)
    p = Fr(p0, den)
    rho = base ** den
    rp = base ** p0  # rho^p
    return p * (1 - rp / rho) / (1 - rp), rho, p


bad = 0
cnt = 0
worst_pos = None
worst_neg = {}
for p0 in range(-40, 41):
    if p0 == 0:
        continue
    for den in range(1, 9):
        for k in range(1, 80):
            base = 1 + Fr(k, 16)
            ph, rho, p = phi_exact(p0, den, base)
            cnt += 1
            if p > 0:
                val = ph + 1 - min(Fr(1), p)
                if val < 0:
                    bad += 1
                if worst_pos is None or val < worst_pos[0]:
                    worst_pos = (val, p, rho)
            else:
                val = ph + 1 / rho
                # weaker claim from the script: T b + 1 <= p  <=> phi*rho + 1 <= p
                if not (ph * rho + 1 <= p):
                    bad += 1
                if val >= 0:
                    bad += 1
                if p not in worst_neg or val > worst_neg[p][0]:
                    worst_neg[p] = (val, rho)
print("exact instances", cnt, "violations", bad)
print("p>0 minimal slack", float(worst_pos[0]), "at p,rho =", worst_pos[1], float(worst_pos[2]))


def phi(p, rho):
    p = mp.mpf(p)
    rho = mp.mpf(rho)
    if abs(rho - 1) < mp.mpf(10) ** (-20):
        return p - 1
    return p * (1 - rho ** (p - 1)) / (1 - rho ** p)


print("p<0: sup over rho of phi_p(rho)+1/rho (grid in log rho, refined)")
for p in ["-0.01", "-0.1", "-0.5", "-1", "-1.5", "-2", "-3", "-5", "-20", "-100"]:
    best = None
    for i in range(0, 4001):
        lr = mp.mpf(i) / 100  # log rho in [0,40]
        rho = mp.e ** lr
        v = phi(p, rho) + 1 / rho
        if best is None or v > best[0]:
            best = (v, rho)
    print(p, mp.nstr(best[0], 8), "at rho =", mp.nstr(best[1], 6),
          " limits: rho->1:", mp.nstr(phi(p, 1) + 1, 6), " rho->oo:", mp.nstr(phi(p, mp.mpf(10) ** 30) + mp.mpf(10) ** (-30), 6))

print("p>0: inf over rho of phi_p(rho)+1-min(1,p)")
for p in ["0.01", "0.1", "0.5", "0.9", "1", "1.1", "2", "5", "20"]:
    best = None
    for i in range(1, 4001):
        lr = mp.mpf(i) / 100
        rho = mp.e ** lr
        v = phi(p, rho) + 1 - min(1, mp.mpf(p))
        if best is None or v < best[0]:
            best = (v, rho)
    print(p, mp.nstr(best[0], 8), "at rho =", mp.nstr(best[1], 6))

# monotonic/weighted-average sanity: phi_p(rho) is a weighted average of (p-1)/s on [1,rho]
for p in ["-3", "-0.3", "0.3", "3"]:
    for rho in ["1.5", "7", "1000"]:
        pp = mp.mpf(p)
        rr = mp.mpf(rho)
        num = mp.quad(lambda s: (pp - 1) / s * s ** (pp - 1), [1, rr])
        den = mp.quad(lambda s: s ** (pp - 1), [1, rr])
        assert abs(num / den - phi(p, rho)) < mp.mpf(10) ** (-25), (p, rho)
print("weighted average identity ok")
