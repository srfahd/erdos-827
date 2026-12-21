#!/usr/bin/env python3
"""How does the bound of neighbors.md depend on the exponent alpha of the
two-intersection cutting theorem (N curves -> N^{alpha} cuts)?  The note uses alpha=4/3
(cutting.md, a claimed proof of the k=2 case of Zahl's Conjecture 5).  alpha=3/2 is the
unconditional Sharir-Zahl pseudo-segment theorem (pseudo-segments are 2-intersecting).

Proof inequality (exponents, r=N^rho, w=N^om, T=N^t, K=N^k, A=w/K^s, B=r^2K^{s-2}/T^2,
Q=max(1,A/T^2)):   I <~ r + wT + w + B + w A^{alpha-1} + B Q^{1/3}.
We minimise the maximum exponent over (t,k) exactly by LP for each (rho,om,s,alpha)."""
from fractions import Fraction as F
from exactlp import lp_max


def best_exponent(rho, om, s, alpha):
    # variables: t, k, q, z  (all >= 0);  maximise -z
    # a = om - s k ; b = 2 rho + (s-2) k - 2 t
    rows = []
    rhs = []

    def le(coef, const):   # coef . (t,k,q,z) <= const
        rows.append([F(c) for c in coef])
        rhs.append(F(const))
    le([1, 0, 0, 0], om)                     # t <= om
    le([0, s, 0, 0], om)                     # s k <= om
    le([-2, -s, -1, 0], -om)                 # q >= a - 2t = om - s k - 2 t
    le([0, 0, 0, -1], -rho)                  # z >= rho
    le([1, 0, 0, -1], -om)                   # z >= om + t
    le([-2, s - 2, 0, -1], -2 * rho)         # z >= b
    le([0, -s * (alpha - 1), 0, -1], -om - (alpha - 1) * om)   # z >= om + (alpha-1)(om - s k)
    le([-2, s - 2, F(1, 3), -1], -2 * rho)   # z >= b + q/3
    st, val, x = lp_max([0, 0, 0, -1], rows, rhs)
    assert st == "optimal"
    return -val, x


def formula(rho, om, s, alpha):
    c = 1 / (alpha - 1)
    return max(rho, om, F(2, 3) * (rho + om), (6 * rho + 9 * om) / 11,
               om + 6 * (s * rho - om) / (c * (2 * s - 6) + 11 * s))


print("alpha = 4/3: LP optimum of the proof inequality vs the bound (1) of the note")
bad = 0
for s in (3, 4, 5, 8, 12, 20):
    for j in range(4, 8 * s + 1):
        om = F(j, 8)
        v, x = best_exponent(F(1), om, s, F(4, 3))
        claimed = formula(F(1), om, s, F(4, 3))
        if v != claimed:
            bad += 1
            print("  differs", s, om, v, claimed)
print("  mismatches:", bad)

print("alpha = 3/2 (unconditional Sharir-Zahl cutting): LP optimum vs Sharir-Zahl Theorem 1.3 exponent")
bad = 0
for s in (3, 4, 5, 8, 12):
    for j in range(4, 8 * s + 1):
        om = F(j, 8)
        v, x = best_exponent(F(1), om, s, F(3, 2))
        sz = max(F(1), om, F(2, 3) * (1 + om), F(2 * s, 5 * s - 4) + F(5 * s - 6, 5 * s - 4) * om)
        if v != sz:
            bad += 1
            print("  differs", s, om, v, sz)
print("  mismatches:", bad)

print("balanced case r=w=N: exponent of the method as a function of the cutting exponent alpha")
for alpha in (F(4, 3), F(27, 20), F(15, 11), F(11, 8), F(7, 5), F(29, 20), F(3, 2)):
    row = []
    for s in (3, 4, 8, 20, 100):
        v, x = best_exponent(F(1), F(1), s, alpha)
        row.append("s=%d: %s" % (s, v))
    print("  alpha=%s  " % alpha + "  ".join(row))

print("general formula check for intermediate alpha (last-term exponent 6/(c(2s-6)+11s), c=1/(alpha-1))")
bad = 0
tot = 0
for alpha in (F(4, 3), F(27, 20), F(11, 8), F(7, 5), F(29, 20), F(3, 2)):
    for s in (3, 4, 5, 8, 12):
        for j in range(4, 8 * s + 1):
            om = F(j, 8)
            v, x = best_exponent(F(1), om, s, alpha)
            f = formula(F(1), om, s, alpha)
            tot += 1
            if v > f:
                bad += 1
            # the closed formula ignores that for K=1 one needs om <= c t; LP is the truth
print("  cases", tot, " LP exponent exceeds closed formula in", bad, "cases")
