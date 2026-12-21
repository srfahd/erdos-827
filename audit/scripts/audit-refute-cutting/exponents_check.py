#!/usr/bin/env python3
"""Independent exact-rational checks of every exponent/balance in cutting.md.
Run with any python3 (only uses fractions)."""
from fractions import Fraction as Q

# ---------------------------------------------------------------------------
# 1. Recursion of section 2:  sum_i m_i^alpha <= C b^4 (A m / b^3)^alpha
#    exponent of b is 4 - 3 alpha ; it is negative iff alpha > 4/3.
# ---------------------------------------------------------------------------
for eps in [Q(1, 10), Q(1, 100), Q(1, 10**6)]:
    alpha = Q(4, 3) + eps
    assert 4 - 3 * alpha == -3 * eps < 0
assert 4 - 3 * Q(4, 3) == 0          # alpha = 4/3 exactly: no decay, epsilon loss is necessary
print("recursion: b-exponent 4-3*alpha = -3*eps  (ok; critical exponent 4/3 = d/(d-1), d=4)")
# general jet dimension d = k+2  ->  (k+2)/(k+1), Zahl's conjectured exponent
for k in range(1, 8):
    d = k + 2
    assert Q(d, d - 1) == Q(k + 2, k + 1)
print("recursion exponent d/(d-1) with d=k+2 equals Zahl's (k+2)/(k+1) for k=1..7")

# ---------------------------------------------------------------------------
# 2. Zahl's remark: k=2 case of Conjecture 5  =>  n points, n curves: n^{7/5}
#    Reproduce by the standard cutting argument:
#    I <= r rho^{-4/3} (X + w rho)^{2/3} + X + w rho,  X = w^{4/3}
#    in exponents (base n): r = n^1, w = n^a, rho = n^x
# ---------------------------------------------------------------------------
def std_bound(a, x):
    X = Q(4, 3) * a
    big = max(X, a + x)
    return max(1 - Q(4, 3) * x + Q(2, 3) * big, X, a + x)

best = min((std_bound(Q(1), Q(i, 3000)), Q(i, 3000)) for i in range(0, 3001))
assert best[0] == Q(7, 5) and best[1] == Q(2, 5)
print("standard argument at r=w=n: best exponent", best[0], "at rho=n^", best[1], "(= Zahl's 7/5)")
# general a: claimed r^{3/5} w^{4/5} valid iff w <= r^{9/8}
for a in [Q(1), Q(17, 16), Q(9, 8)]:
    x = Q(3, 5) - a / 5
    assert std_bound(a, x) == Q(3, 5) + Q(4, 5) * a, (a, std_bound(a, x))
a = Q(5, 4)
assert min(std_bound(a, Q(i, 2000)) for i in range(0, 2001)) > Q(3, 5) + Q(4, 5) * a
print("r^{3/5}w^{4/5} follows from the cutting theorem exactly for w <= r^{9/8}; fails beyond (ok with note)")

# ---------------------------------------------------------------------------
# 3. Section 3:  I <~ r + wT + r^3 T^-4 K^{s-3} + w^{4/3} K^{-s/3}
#    T = max(1,(r^3/w)^{1/5},(r^s/w)^{3/(8s-9)}),  K = max(1,(w/T^3)^{1/s})
# ---------------------------------------------------------------------------
def sec3(s, a):
    t = max(Q(0), (3 - a) / 5, 3 * (s - a) / (8 * s - 9))
    k = max(Q(0), (a - 3 * t) / s)
    terms = [Q(1), a + t, 3 - 4 * t + (s - 3) * k, Q(4, 3) * a - s * k / 3]
    return max(terms), t, k

def claimed(s, a):
    return max(Q(1), a, Q(3, 5) + Q(4, 5) * a, (3 * s + (8 * s - 12) * a) / (8 * s - 9))

def sharir_zahl(s, a):
    return max((2 * s + (5 * s - 6) * a) / (5 * s - 4), Q(2, 3) + Q(2, 3) * a, Q(1), a)

def pach_sharir(s, a):
    return max((s + (2 * s - 2) * a) / (2 * s - 1), Q(1), a)

def lower_poly_graphs(sp, a):
    """lattice construction with graphs of polynomials of degree sp-1 (an sp-dim family):
       I >~ w^{1-2/(sp(sp+1))} r^{2/(sp+1)}  valid for (sp-1)/2 <= a <= sp"""
    if Q(sp - 1, 2) <= a <= sp:
        return a * (1 - Q(2, sp * (sp + 1))) + Q(2, sp + 1)
    return None

cases = bad = 0
viol = []
for s in range(3, 41):
    for i in range(4, 8 * s + 9):          # a = log_r w from 1/2 to s+1
        a = Q(i, 8)
        val, t, k = sec3(s, a)
        assert val == claimed(s, a), (s, a, val, claimed(s, a))
        assert 0 <= t <= a and 0 <= s * k <= a
        # consistency with lower bounds coming from sub-families of dimension sp<=s
        for sp in range(2, s + 1):
            lb = lower_poly_graphs(sp, a)
            if lb is not None:
                cases += 1
                if claimed(s, a) < lb:
                    bad += 1
                    viol.append((s, a, sp, claimed(s, a), lb))
print("section 3 optimisation reproduces (1) for s=3..40;",
      "lower-bound comparisons:", cases, "violations:", bad)
assert bad == 0, viol[:5]

# thresholds quoted in the note
for s in range(7, 41):
    lo = Q(5 * s - 12, 5 * s - 14)
    for a in [lo + Q(1, 1000), (lo + s) / 2, s - Q(1, 1000)]:
        assert claimed(s, a) < sharir_zahl(s, a), (s, a)
    # at the lower threshold the 3/5,4/5 term ties with Sharir--Zahl
    assert Q(3, 5) + Q(4, 5) * lo == (2 * s + (5 * s - 6) * lo) / (5 * s - 4)
for s in range(3, 7):
    # for s<=6 the claimed range is empty or the comparison fails somewhere
    lo = Q(5 * s - 12, 5 * s - 14)
    a = (lo + s) / 2
    print("  s =", s, "mid-range a =", a, "claimed", claimed(s, a), "S-Z", sharir_zahl(s, a),
          "improves" if claimed(s, a) < sharir_zahl(s, a) else "does NOT improve")
s = 8
for a in [Q(9, 8), Q(2), Q(5), Q(8)]:
    assert claimed(s, a) == (24 + 52 * a) / 55
assert claimed(s, Q(1)) == Q(7, 5) > sharir_zahl(s, Q(1)) == Q(50, 36)
print("s=8: bound is r^{24/55} w^{52/55} on r^{9/8}<=w<=r^8 (ok); at r=w it is 7/5 =",
      float(Q(7, 5)), "> Sharir-Zahl", float(Q(50, 36)), "(no improvement at r=w, as expected)")
print("balanced case r=w: claimed", [str(claimed(s, Q(1))) for s in (3, 4, 8, 20)],
      "S-Z", [str(sharir_zahl(s, Q(1))) for s in (3, 4, 8, 20)])
print("ALL EXPONENT CHECKS PASSED")
