from fractions import Fraction as Q
from itertools import product

print("=== Theorem 2 balance (general s, then s=8) ===")
# I <~ wT + r^2 + rT + (r^3/T^4) K^(s-3) + w^(3/2) T^(-1/2) K^(-s/2); K^s = w/T^3
def balance(s):
    # exponents as linear forms (coef of a=log r, coef of b=log w, coef of tau=log T)
    # with K = (w/T^3)^(1/s): term3 = 3a - 4tau + (s-3)/s*(b-3tau); term4 = 3b/2 - tau/2 - (b-3tau)/2 = b + tau
    # solve term3 = b + tau: 3a + (s-3)/s b - b = tau*(1 + 4 + 3(s-3)/s)
    ca = Q(3); cb = Q(s-3, s) - 1; ct = 5 + Q(3*(s-3), s)
    return ca/ct, cb/ct   # tau = ta*a + tb*b
for s in range(3, 10):
    ta, tb = balance(s)
    # SZ exponents
    sz = (Q(2*s, 5*s-4), Q(5*s-6, 5*s-4))
    print(s, "T = r^%s w^%s ; I = r^%s w^%s ; SZ = r^%s w^%s" % (ta, tb, ta, 1+tb, sz[0], sz[1]))
ta, tb = balance(8)
assert (ta, tb) == (Q(24,55), Q(-3,55))
assert (ta, 1+tb) == (Q(24,55), Q(52,55))

print("=== range checks at corners of [0.87,1.02]x[1.75,2.8] ===")
for a, b in product([Q(87,100), Q(102,100)], [Q(7,4), Q(14,5)]):
    tau = (24*a - 3*b)/55
    kap = (b - 3*tau)/8
    cost = b + tau
    t3 = 3*a - 4*tau + 5*kap
    t4 = Q(3,2)*b - tau/2 - 4*kap
    assert tau > 0, "T>=1"
    assert kap > 0, "K>=1"
    assert b >= a
    assert 2*a <= cost, "r^2 <= wT"
    assert a + tau <= cost
    assert t3 == cost == t4
    sz = Q(4,9)*a + Q(17,18)*b
    print("a=%s b=%s  tau=%.4f kappa=%.4f cost=%.5f  SZ cost=%.5f  gain=%.5f  2a=%.3f" % (a, b, tau, kap, cost, sz, sz-cost, 2*a))
# r^2 <= wT  <=> 86 a <= 52 b
print("86*1.02 =", 86*Q(102,100), " 52*1.75 =", 52*Q(7,4))

print("=== Section 4 balance ===")
d = Q(67,209)
Wexp = 4 - 4*d
Sexp = d/3
lhs = Q(24,55) + Q(52,55)*Wexp - Q(3,55)*Sexp
print("d =", d, " log W =", Wexp, float(Wexp), " log S =", Sexp, float(Sexp), " balance exponent =", lhs)
assert lhs == 3
assert Q(232,55) - Q(209,55)*d == 3
# without the pivot restriction (no S factor)
print("direct (2) with r=n, w=W:", float(Q(24,55) + Q(52,55)*Wexp))
# overlapping intervals
print("overlap: W/D exponent", float(Wexp - d), " cost", float(Q(24,55) + Q(52,55)*(Wexp-d)))
assert Q(7,4) < Wexp - d < Q(14,5) and Q(24,55) + Q(52,55)*(Wexp-d) < 3
# padded weights and pivot ranges
print("W/S^7 exponent:", float(Wexp - 7*Sexp), " n/S exponent:", float(1 - Sexp))
assert Wexp - 7*Sexp > Q(7,4) and Wexp < Q(14,5) and 1 - Sexp > Q(87,100)
# Hoelder
assert Q(52,55)/2 - Q(3,55) == Q(23,55)   # exponent of 2^{-u}: H'^{-3/55} E^{52/55} with H' = P' 2^{-u}, E = 2^{-u/2}(P'/S)^{1/6}
# (P')^{-3/55} (P'/S)^{52/330} = S^{-3/55} (P'/S)^{-3/55 + 26/165}
assert -Q(3,55) + Q(52,55)/6 == Q(17,165)
# labels: sum over (H')^7 labels of r^{24/55} w_i^{52/55}, r = n/H', sum w_i <= W E:
# (n/H')^{24/55} (H'^7)^{3/55} (WE)^{52/55} = n^{24/55} H'^{(-24+21)/55} (WE)^{52/55}
assert Q(-24 + 21, 55) == Q(-3,55)
# smaller components
u0 = Q(59,209)
assert Wexp + u0 == 3
for s, j in ((7,0),(6,1),(5,2),(8,0)):
    cost = s - (Q(5*s-4,2) - 1 - j)*u0
    print("components (s,j)=(%d,%d): first-term exponent %s = %.4f %s" % (s, j, cost, cost, "<3" if cost < 3 else ">=3 !!"))
# energy and threshold
gamma = 2 - 3*d
print("gamma =", gamma, float(gamma), " 5/gamma =", 5/gamma, float(5/gamma), " previous 1025/212 =", float(Q(1025,212)))
assert gamma == Q(217,209) and 5/gamma == Q(1045,217)
# T_P(L) <= n^2 D^2 + sqrt(n L D^3 n^3) ; energy = sum_i (n^2 D^{3/2}/sqrt i)^2 = n^4 D^3 log
assert 4 + 3*d == 6 - gamma
# sampling
eps = Q(1,1000)
p = gamma/5 - 1 - eps
print("np:", float(1+p), " n^3p^4:", float(3+4*p), " n^4p^5:", float(4+5*p), " n^(6-gamma)p^6:", float(6-gamma+6*p))
assert 3+4*p < 1+p and 4+5*p < 1+p and 6-gamma+6*p < 1+p
# what if there were no nested saving: n^{24/55} W^{52/55} = n^3
d2 = (4 - Q(141,52))/4
print("without S^{-3/55}: d =", d2, "gamma =", 2-3*d2, "exponent", float(5/(2-3*d2)))
# nested's own numbers for comparison
dN = Q(66,205)
print("nested: d=66/205, check q^{4/9} W^{17/18} D^{-1/54} exponent:", Q(4,9) + Q(17,18)*(4-4*dN) - dN/54)
