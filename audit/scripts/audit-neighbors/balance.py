#!/usr/bin/env python3
"""Independent exact re-derivation of the exponent balance of neighbors.md.
Everything in exponents: r = N^rho, w = N^omega.  We do NOT reuse the repo script."""
from fractions import Fraction as F


def bound_terms(rho, om, s):
    return [rho, om, F(2, 3) * (rho + om), (6 * rho + 9 * om) / 11,
            F(6 * s, 17 * s - 18) * rho + (1 - F(6, 17 * s - 18)) * om]


def proof_value(rho, om, s, t, k):
    """exponent of all losses of the proof given exponents t of T, k of K."""
    a = om - s * k                    # A = w/K^s
    b = 2 * rho + (s - 2) * k - 2 * t  # B = r^2 K^{s-2}/T^2
    q = max(F(0), a - 2 * t)          # Q = max(1, A/T^2)
    losses = [rho, om + t,            # r, wT (planar walls, jets, leftover marks)
              om,                     # curve costs of the coefficient recursion
              b,                      # pair charges
              om + a / 3,             # cutting cost sum m^{4/3} <= w A^{1/3}
              b + q / 3]              # low/high degree count
    constraints_ok = (0 <= t <= om) and (0 <= k <= om / s) and (a <= 3 * t)
    return max(losses), constraints_ok


def choice(rho, om, s):
    t = max(F(0), (2 * rho - om) / 3, (6 * rho - 2 * om) / 11,
            F(6, 17 * s - 18) * (s * rho - om))
    k = max(F(0), (om - 3 * t) / s)
    return t, k


bad = 0
n = 0
for s in range(3, 31):
    for num in range(0, 40 * s + 1):
        om = F(num, 40)          # rho = 1
        rho = F(1)
        if om < F(1, 2):          # r > w^2 : trivial O(r) bound, skip
            continue
        t, k = choice(rho, om, s)
        val, ok = proof_value(rho, om, s, t, k)
        target = max(bound_terms(rho, om, s))
        n += 1
        if not ok or val != target:
            bad += 1
            print("MISMATCH", s, om, t, k, val, target, ok)
print("checked", n, "points; mismatches", bad)

# is the choice of (T,K) optimal for the proof's own inequality?  brute-force grid
worse = 0
for s in (3, 4, 5, 8, 12):
    for om in [F(j, 8) for j in range(4, 8 * s + 1)]:
        rho = F(1)
        best = None
        for tnum in range(0, 161):
            t = F(tnum, 160) * min(om, F(1))
            if t > om:
                continue
            for knum in range(0, 81):
                k = F(knum, 80) * (om / s)
                val, ok = proof_value(rho, om, s, t, k)
                if ok and (best is None or val < best):
                    best = val
        target = max(bound_terms(rho, om, s))
        if best is not None and best < target:
            worse += 1
            print("proof inequality allows better exponent", s, om, best, target)
print("grid search: cases where another (T,K) beats the stated choice:", worse)

for s in (3, 4, 8, 20, 100):
    print("s=%d balanced exponent" % s, max(bound_terms(F(1), F(1), s)),
          " last term alone", bound_terms(F(1), F(1), s)[-1])
s = 8
for om in (F(18, 17), F(3, 2), F(2), F(5), F(8)):
    tt = bound_terms(F(1), om, s)
    print("s=8 omega", om, "max term", max(tt), "last", tt[-1],
          "claimed 24/59+56/59*om", F(24, 59) + F(56, 59) * om,
          "dominant index", tt.index(max(tt)))


def sz(rho, om, s):
    return max(rho, om, F(2, 3) * (rho + om),
               F(2 * s, 5 * s - 4) * rho + F(5 * s - 6, 5 * s - 4) * om)


def cut(rho, om, s):
    return max(rho, om, F(3, 5) * rho + F(4, 5) * om,
               F(3 * s, 8 * s - 9) * rho + F(8 * s - 12, 8 * s - 9) * om)


for s in (3, 4, 5, 6, 8, 12):
    print("s", s, "balanced: neighbors", max(bound_terms(F(1), F(1), s)),
          "cutting.md", cut(F(1), F(1), s), "Sharir-Zahl", sz(F(1), F(1), s))
# where does neighbors beat Sharir-Zahl? ratio exponent (4s-12)/((5s-4)(17s-18)) * (omega - s*rho)
for s in (3, 4, 8):
    for om in (F(1), F(3, 2), F(3)):
        print("s", s, "omega", om, "neighbors", max(bound_terms(F(1), om, s)), "SZ", sz(F(1), om, s))
