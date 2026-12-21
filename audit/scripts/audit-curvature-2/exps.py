#!/usr/bin/env python3
"""Second-referee exact rational recomputation for curvature.md."""
from fractions import Fraction as Q
from itertools import product

print("== Section 3: optimisation of I <~ wT + r^2 + rT + (r^3/T^4)K^5 + w^{3/2}T^{-1/2}K^{-4}")
# exponents in base n: r=n^a, w=n^b, T=n^h, K=n^k
def terms(a, b, h, k):
    return {
        "wT": b + h,
        "r^2": 2 * a,
        "rT": a + h,
        "U K^5": 3 * a - 4 * h + 5 * k,
        "w^1.5 T^-.5 K^-4": Q(3, 2) * b - h / 2 - 4 * k,
    }

# general symbolic solve: K^8 = w/T^3, and (r^3/T^4)K^5 = wT
# => 3a - 4h + 5(b-3h)/8 = b + h  => 3a - 3b/8 = h(1 + 4 + 15/8) = 55h/8 => h = (24a - 3b)/55
for a, b in product([Q(87, 100), Q(102, 100)], [Q(7, 4), Q(14, 5)]):
    h = (24 * a - 3 * b) / 55
    k = (b - 3 * h) / 8
    t = terms(a, b, h, k)
    cost = max(t.values())
    assert t["wT"] == t["U K^5"] == t["w^1.5 T^-.5 K^-4"] == (24 * a + 52 * b) / 55
    assert h > 0 and k > 0, (h, k)
    assert t["r^2"] <= t["wT"] and t["rT"] <= t["wT"]
    sz = Q(4, 9) * a + Q(17, 18) * b
    print(f" a={a} b={b}: T-exp={h} K-exp={k} cost={cost} ({float(cost):.5f}); SZ(s=8)={float(sz):.5f}; gain={float(sz-cost):.5f}; r^2 slack={float(t['wT']-t['r^2']):.4f}")

# where on the window is r^2 <= wT tightest:  86a <= 52b
print(" r^2<=wT  <=> 86a<=52b ; worst corner:", 86 * Q(102, 100), "<=", 52 * Q(7, 4))
# K>=1 <=> b >= 3h <=> 55b >= 72a - 9b <=> 64 b >= 72 a <=> b >= 9a/8
print(" K>=1 <=> b>=9a/8 ; worst corner:", Q(9, 8) * Q(102, 100), "<=", Q(7, 4))
# T>=1 <=> 24a>=3b <=> b<=8a
print(" T>=1 <=> b<=8a ; worst corner:", Q(14, 5), "<=", 8 * Q(87, 100))

print("== general family dimension s: K^s = w/T^3, U K^{s-3} = wT")
for s in range(3, 13):
    s = Q(s)
    # 3a - 4h + (s-3)(b-3h)/s = b + h -> 3a - 3b/s = h(5 + 3(s-3)/s) = h(8s-9)/s -> h = (3 s a - 3 b)/(8s-9)
    ea = 3 * s / (8 * s - 9)
    eb = 1 - 3 / (8 * s - 9)
    sza = 2 * s / (5 * s - 4)
    szb = (5 * s - 6) / (5 * s - 4)
    # compare at a=1,b=2.7
    a, b = Q(1), Q(27, 10)
    print(f" s={s}: new r^{ea} w^{eb}  SZ r^{sza} w^{szb};  at (1,2.7): new={float(ea*a+eb*b):.5f} SZ={float(sza*a+szb*b):.5f}")

print("== Section 4 parameters")
d = Q(67, 209)
Wexp = 4 - 4 * d
Sexp = d / 3
bal = Q(24, 55) + Q(52, 55) * Wexp - Q(3, 55) * Sexp
print(" d=", d, " W exp=", Wexp, float(Wexp), " S exp=", Sexp, " balance exponent=", bal)
assert bal == 3
print(" n^{232/55} D^{-209/55}:", Q(232, 55) - Q(209, 55) * d)
# direct, without S saving
print(" direct (2) with r=n,w=W:", Q(24, 55) + Q(52, 55) * Wexp, float(Q(24, 55) + Q(52, 55) * Wexp))
# overlapping
wo = Wexp - d
print(" overlap: W/D exp=", wo, float(wo), " cost=", float(Q(24, 55) + Q(52, 55) * wo))
assert Q(7, 4) <= wo <= Q(14, 5)
# ranges for labels
lo = Wexp - 7 * Sexp
print(" W/S^7 exp=", lo, float(lo), " >1.75:", lo > Q(7, 4), "; W exp<2.8:", Wexp < Q(14, 5))
print(" n/S exp=", 1 - Sexp, float(1 - Sexp), ">0.87:", 1 - Sexp > Q(87, 100))
# Hoelder: sum_l r^{24/55} w_l^{52/55} <= r^{24/55} (#labels)^{3/55} (sum w)^{52/55}
# r = n/H', #labels = H'^7, sum w = W E
eH = -Q(24, 55) + 7 * Q(3, 55)
print(" exponent of H' :", eH)
# H' = P' 2^{-u}, E = 2^{-u/2} (P'/S)^{1/6}
# H'^{-3/55} E^{52/55} = P'^{-3/55} 2^{3u/55} 2^{-26u/55} (P'/S)^{52/330}
e2 = Q(3, 55) - Q(26, 55)
ePS = Q(52, 330) - Q(3, 55)
print(" 2^u exponent:", e2, " (P'/S) exponent:", ePS, "=17/165?", ePS == Q(17, 165), " S exponent:", -Q(3, 55))
# components
v = 4 * d - 1
print(" u0 exponent=", v, " W u0 exponent=", Wexp + v)
for s, j in ((7, 0), (6, 1), (5, 2), (8, 0)):
    c = s - (Q(5 * s - 4, 2) - 1 - j) * v
    print(f"  (s,j)=({s},{j}) first-term exponent {c} = {float(c):.5f}  {'<3' if c<3 else '>=3 !!'}")
    # other terms: n^2 u^{j-2} (max at u=n if j>2 else at u0), n u^j
    print(f"     second term max exp: {float(2 + max((j-2)*v, (j-2)*1))}, third: {1+j}")
gamma = 2 - 3 * d
print(" gamma=", gamma, float(gamma), " 5/gamma=", 5 / gamma, float(5 / gamma))
print(" energy exp 4+3d=", 4 + 3 * d, " = 6-gamma:", 4 + 3 * d == 6 - gamma)
print(" CS: n^2 D^2 vs n^2 D^{3/2} L^{1/2} needs L>=D ok; groups*n^3 -> sqrt(n L D^3 n^3) = n^2 D^{3/2} L^{1/2}")
# deletion
eps = Q(1, 1000)
p = gamma / 5 - 1 - eps
print(" deletion exps: n^3p^4:", float(3 + 4 * p), " n^4p^5:", float(4 + 5 * p), " n^{6-g}p^6:", float(6 - gamma + 6 * p), " np:", float(1 + p))
# comparison with N: t = n^{2d}
print(" t exponent 2d=", 2 * d, float(2 * d), " in (0.640,0.667):", Q(640, 1000) < 2 * d < Q(667, 1000))
# N's own balance for comparison
tN = Q(192, 205) - Q(60, 205)
print(" N's t exponent:", tN, float(tN), " N's gamma:", 2 - Q(3, 2) * tN, " curvature gamma:", gamma)
print(" 1025/212=", float(Q(1025, 212)), " 1045/217=", float(Q(1045, 217)), " 375/79=", float(Q(375, 79)), " 34/7=", float(Q(34, 7)))
