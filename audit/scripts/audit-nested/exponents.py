"""Independent exact recomputation of every exponent/balance in nested.md."""
from fractions import Fraction as F
import sympy as sp

# ---------- (2): choice of t ----------
# q^{4/9} W^{17/18} D^{-1/54} = q n^2 with D = t^{1/2}, W = n^4/t^2.
# unknown: t = n^x q^y.  Exponent of t on the left: -2*17/18 - 1/108
et = -F(2) * F(17, 18) - F(1, 2) * F(1, 54)
print("exponent of t on LHS of (2):", et, "(note says -205/108)")
assert et == -F(205, 108)
# n-exponent: 4*17/18 = 34/9 ; q-exponent 4/9
# t^{205/108} = q^{4/9-1} n^{34/9-2}
x = (F(34, 9) - 2) / F(205, 108)
y = (F(4, 9) - 1) / F(205, 108)
print("t = n^%s q^%s" % (x, y))
assert x == F(192, 205) and y == F(-60, 205)

# X=P : q=n
tau = x + y
print("tau = log_n t (q=n) =", tau, float(tau))
D = tau / 2
S = D / 3
print("log_n D =", D, float(D), " log_n S =", S, float(S))
N = 2 - tau
W = 2 * N
print("log_n N =", N, float(N), " log_n W =", W, float(W))

# ---------- (1) and section 7 ----------
Jq = 1 + 1 + F(3, 4) * tau
print("log_n J_n =", Jq, " 2*J_n =", 2 * Jq, " 6-gamma => gamma =", 6 - 2 * Jq)
gamma = 6 - 2 * Jq
assert gamma == F(212, 205)
# general q: J_q = q n t^{3/4} = n^{1+3/4*192/205} q^{1-3/4*60/205}
en = 1 + F(3, 4) * F(192, 205)
eq = 1 - F(3, 4) * F(60, 205)
print("J_q = n^%s q^%s" % (en, eq))
assert en == F(349, 205) and eq == F(160, 205)
# J_q J_n = n^{6-gamma} (q/n)^{32/41}
assert eq == F(32, 41)
assert en + eq + 2 * Jq - 2 * Jq == en + eq  # trivial
assert en + eq == Jq  # at q=n
# h(n) >= n^6 / sum m_R^2
print("h exponent =", 6 - (6 - gamma))
# deletion: p = n^{gamma/5-1}; kept n p = n^{gamma/5}
print("n_k exponent 5/gamma =", 5 / gamma, float(5 / gamma))
assert 5 / gamma == F(1025, 212)
# conflicts on 4 and 5 vertices
p = gamma / 5 - 1
print("4-vertex: 3+4p =", 3 + 4 * p, " 5-vertex: 4+5p =", 4 + 5 * p,
      " 6-vertex: 6-gamma+6p =", 6 - gamma + 6 * p, " target 1+p =", 1 + p)
assert 3 + 4 * p < 1 + p and 4 + 5 * p < 1 + p and 6 - gamma + 6 * p == 1 + p

# ---------- group count / Cauchy-Schwarz ----------
# T <= q n D^2 + sqrt(q L D^3 * q n^2) = q n t + q n t^{3/4} L^{1/2}
# with L >= D = t^{1/2}: t^{3/4} L^{1/2} >= t
assert F(3, 4) + F(1, 2) * F(1, 2) == 1
# small L: q n L <= q n t^{3/4} sqrt L  iff L <= t^{3/2}; L < D = t^{1/2} fine.

# ---------- (3) proof ----------
a, b = sp.symbols('a b')
e = sp.Rational(5, 36) * b - a / 9
v = sp.Rational(4, 9) * a + sp.Rational(17, 18) * b
t1 = sp.Rational(2, 3) * a + sp.Rational(2, 3) * b + 2 * e
t2 = a + 7 * e
t3 = sp.Rational(3, 2) * b - 4 * e
t4 = 8 * e + a / 2
print("(3): first term - v =", sp.simplify(t1 - v), "; last - v =", sp.simplify(t3 - v))
print("     v-(a+7e) =", sp.simplify(v - t2), "; v-(8e+a/2) =", sp.simplify(v - t4), "; v-b=", sp.simplify(v - b), "; v-a=", sp.simplify(v-a))

# general s (sanity): Sharir-Zahl exponent
for s in (5, 6, 7, 8):
    print("s=%d: m^{%s} n^{%s}" % (s, F(2 * s, 5 * s - 4), F(5 * s - 6, 5 * s - 4)))

# ---------- label sum ----------
# sum_labels (q/H')^{4/9} w_l^{17/18} <= (q/H')^{4/9} (H'^7)^{1/18} (W E)^{17/18}
eH = -F(4, 9) + 7 * F(1, 18)
print("exponent of H' :", eH)
assert eH == -F(1, 18)
# H' = P' 2^{-u}; E = 2^{-u/2} (P'/S)^{1/6}
# exponent of 2^u : +1/18 - 17/36
e2 = F(1, 18) - F(17, 18) * F(1, 2)
print("exponent of 2^u:", e2)
assert e2 == -F(5, 12)
# exponent of P'/S : -1/18 + 17/108 ; times S^{-1/18}
eP = -F(1, 18) + F(17, 18) * F(1, 6)
print("exponent of P'/S:", eP)
assert eP == F(11, 108)
# S^{-1/18} = D^{-1/54}
assert F(1, 18) * F(1, 3) == F(1, 54)

# ---------- (6) ----------
# (P')^2 Q k^10 / D with Q<=S, D=S^3, k^10 <= (S/P')^{5/3}
# exponent of P' : 2 - 5/3 = 1/3 ; exponent of S: 1 + 5/3 - 3 = -1/3
assert 2 - F(5, 3) == F(1, 3) and 1 + F(5, 3) - 3 == -F(1, 3)
# obstruction degree k^10 <= (S/P')^{10/6} <= S^{5/3} <= S^2 ~ R_0
assert F(10, 6) == F(5, 3)

# ---------- ranges for (3) ----------
for theta in (F(1), F(101, 100)):
    tt = (192 - 60 * theta) / F(205)
    Wv = 4 - 2 * tt
    Sv = tt / 6
    print("theta=%s: t=%s (%.4f) W=%.4f  W/S^7=%.4f  q/S=%.4f  W/D=%.4f  gap=%s" % (
        theta, tt, float(tt), float(Wv), float(Wv - 7 * Sv), float(theta - Sv), float(Wv - tt / 2),
        theta + 2 - Wv))
    assert Wv - 7 * Sv > F(175, 100) and theta - Sv > F(87, 100) and Wv < F(28, 10)
    assert theta + 2 - Wv == (85 * theta - 26) / 205

# ---------- smaller components ----------
for s, mult in ((7, 1), (6, 2), (5, 3)):
    qexp = F(5 * s - 4, 2)
    val = F(101, 100) * s - (qexp - mult) * F(287, 1000)
    print("s=%d: first-term exponent at u=n^0.287, q=n^1.01: %s = %.4f" % (s, val, float(val)))
print("third term s=5, u<=n^.95: ", F(101, 100) + 2 * F(95, 100))
print("s=5 very rich: first term exponent", 5 * F(101, 100) - F(21, 2) * F(95, 100), "second", 2*F(101,100)-3*F(95,100))

# comparison with previous exponents
print("455/94 =", float(F(455, 94)), " 1025/212 =", float(F(1025, 212)), " 34/7 =", float(F(34, 7)))
print("baseline (no saving): t = n^{16/17} q^{-5/17}; q=n: 11/17; gamma0 = 6-2*(2+3/4*11/17) =", 6 - 2 * (2 + F(3, 4) * F(11, 17)))
