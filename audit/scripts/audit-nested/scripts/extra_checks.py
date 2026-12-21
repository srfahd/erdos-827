"""Extra exact checks for the nested.md audit: sensitivity, general-sigma optimum, hierarchy."""
from fractions import Fraction as F
import math

# 1. Sensitivity of the 'smaller components' estimate to the multiplicity table of incidences.md
cut = F(287, 1000)
for theta in (F(1), F(101, 100)):
    print('theta =', theta)
    for s, mult_pow, label in ((7, 1, 'as used'), (7, 2, 'one power worse'), (6, 2, 'as used'), (6, 3, 'one power worse'),
                               (5, 3, 'as used'), (5, 4, 'one power worse'), (8, 1, 's=8 instead of 7')):
        val = theta * s - (F(5 * s - 4, 2) - mult_pow) * cut
        print('   s=%d cost u^%d (%s): first-term exponent %.4f  (target < %s)' % (s, mult_pow, label, float(val), theta + 2))

# 2. General sigma: S = D^sigma, saving S^{-1/18}; resulting gamma
def gamma(sigma):
    # t^{-(17/9 + sigma/36)} n^{34/9} q^{4/9} = q n^2, q = n
    et = F(17, 9) + sigma / 36
    tau = (F(34, 9) + F(4, 9) - 3) / et
    return 6 - 2 * (2 + F(3, 4) * tau), tau
for sigma in (F(0), F(1, 3), F(1)):
    g, tau = gamma(sigma)
    print('sigma=%s: tau=%s gamma=%s (%.6f)  n_k exponent %s (%.6f)' % (sigma, tau, g, float(g), 5 / g, float(5 / g)))

# 3. failing-mass constraint: (P')^2 Q k^10 / D <= 1 for all levels forces S <= D^{1/3};
#    with k = (S/P')^theta the bound is (P'/S)^{2-10 theta} S^{3}/D
for th in (F(1, 6), F(1, 5), F(1, 4)):
    print('k=(S/P)^%s: failed fraction <= (P/S)^%s * S^3/D' % (th, 2 - 10 * th))

# 4. hierarchy for realistic and large S: J, Q/S, checks of (6) and of k^10 <= R_0
def hierarchy(log2S):
    P = 0
    ks = []
    while log2S - P >= 6:
        k = (log2S - P) // 6
        ks.append(k)
        # (P')^2 Q k^10 / D <= (P'/S)^{1/3}, using Q <= S, D = S^3 (all in log2)
        assert 2 * P + log2S + 10 * k - 3 * log2S <= F(P - log2S, 3)
        assert 10 * k <= 2 * log2S
        P += k
    return ks, P
for e in (6, 12, 36, 100, 1000, 10**6):
    ks, P = hierarchy(e)
    print('log2 S=%d: J=%d, log2 k_i=%s%s, log2(S/Q)=%d' % (e, len(ks), ks[:8], '...' if len(ks) > 8 else '', e - P))

# 5. Summation: sum over stopping levels j and scale sequences of 2^{-5u/12} (P_j/S)^{11/108}
def summation(log2S):
    ks, P = hierarchy(log2S)
    tot = 0.0
    Pj = 0
    geo = 1.0
    per_round = 1.0 / (1 - 2 ** (-5 / 12))
    for j in range(len(ks) + 1):
        tot += geo * 2 ** ((Pj - log2S) * 11 / 108)
        if j < len(ks):
            Pj += ks[j]
            geo *= per_round
    return tot, len(ks), per_round
for e in (12, 36, 100, 1000):
    tot, J, pr = summation(e)
    print('log2 S=%d: J=%d, sum over outcomes <= %.3g  (compare (per-round const=%.3f)^J * (J+1) = %.3g)' % (e, J, tot, pr, pr ** J * (J + 1)))
