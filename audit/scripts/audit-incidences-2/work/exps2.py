"""Second referee: exact-rational recomputation of every exponent in incidences.md."""
from fractions import Fraction as Fr
from math import comb

tau = Fr(11, 17)                 # t = n^tau
W = 4 - 2*tau                    # number of candidate quadruples n^W
x0 = Fr(5, 17)                   # richness threshold
print('W =', W, ' W+x0 =', W + x0)
assert W == Fr(46, 17) and W + x0 == 3


def q(s):
    return Fr(5*s - 4, 2)

# Sharir-Zahl exponents m^{2s/(5s-4)} n^{(5s-6)/(5s-4)}
for s in (5, 6, 8):
    assert Fr(2*s, 5*s-4) == s/q(s)
    assert Fr(5*s-6, 5*s-4) == 1 - 1/q(s)
    print('s', s, 'q', q(s), 'point exp', s/q(s), 'curve exp', 1-1/q(s))

# s=8, M=n^W curves: incidence exponent
print('s=8 incidence exponent at M=n^W:', Fr(8)/q(8) + W*(1-1/q(8)))
assert Fr(8)/q(8) + W*(1-1/q(8)) == 3

# table: M << n^s u^{-q} + n^2 u^{-3} + n/u ; cost u^c
rows = {}
for s, c in ((8, 1), (6, 2), (5, 3)):
    def terms(x):
        return (s - q(s)*x + c*x, 2 - 3*x + c*x, 1 - x + c*x)
    lo, hi = terms(x0), terms(Fr(1))
    mx = tuple(max(a, b) for a, b in zip(lo, hi))
    rows[s] = mx
    print('s', s, 'cost u^%d' % c, 'at x0:', lo, 'at 1:', hi, 'max:', mx)
    assert max(mx) <= 3
assert rows[8] == (3, Fr(24, 17), 1)
assert rows[6] == (Fr(47, 17), Fr(29, 17), 2)
assert rows[5] == (Fr(95, 34), 2, 3)

# counterfactuals: what if the dimension drop failed
for s, c in ((7, 2), (6, 3), (7, 3), (8, 2), (8, 3), (7, 1)):
    v = s - q(s)*x0 + c*x0
    print('counterfactual s=%d cost u^%d first term at x0: %s (%s 3)' % (s, c, v, '<=' if v <= 3 else '>'))

# Section 5
e_main = 4 + Fr(3, 2)*tau
print('4+(3/2)tau =', e_main)
assert e_main == Fr(169, 34)
# wall term (t n^2)^2 = n^{4+2tau}; need <= n^{169/34} L  <=> L >= n^{4+2tau-169/34}
cross = 4 + 2*tau - e_main
print('crossover exponent for L:', cross, ' sqrt(t) exponent:', tau/2)
assert cross == tau/2 == Fr(11, 34)
# small L: T <= L n^2 => T^2 <= L^2 n^4 <= L n^{4+11/34}
print('small-L exponent:', 4 + cross)
assert 4 + cross == Fr(147, 34) and 4 + cross < e_main
# consequences
h = 6 - e_main
print('h exponent:', h)
assert h == Fr(35, 34)
beta = Fr(7, 34)
# p = n^{beta-1-eps}: exponents (const, eps-coefficient)
c4 = (3 + 4*(beta-1), -4)
c5 = (4 + 5*(beta-1), -5)
c6 = (e_main + 6*(beta-1), 1 - 6)
print('conflict exponents (const, eps coeff):', c4, c5, c6, ' sample:', (beta, -1))
assert c4 == (Fr(-3, 17), -4) and c5 == (Fr(1, 34), -5) and c6 == (beta, -5)
assert 1/beta == Fr(34, 7)

# optimal tau for the scheme: sum of squares bound n^{max(3, s/q + (4-2tau)(1-1/q))} with s=8
# U^2 << n * L * t^{3/2} * that
best = None
for num in range(0, 1701):
    tt = Fr(num, 1700)
    I = max(Fr(3), Fr(4, 9) + (4-2*tt)*Fr(17, 18))
    e = 1 + Fr(3, 2)*tt + I
    if best is None or e < best[0]:
        best = (e, tt)
print('grid optimum (exponent, tau):', best, ' = ', float(best[0]))
assert best == (Fr(169, 34), Fr(11, 17))

# Barone-Basu bound for k=4,k'=3,s=1,d0=6,d=2D (D>=6): coefficients of D^3 and constant
k, kp, s_, d0 = 4, 3, 1, 6
coefD3, const = 0, 0
for j in range(0, kp+1):
    c = 4**j * comb(s_+1, j)
    # F = C(k+1,k-kp+j+1) (2 d0)^{k-kp} d^j max(2d0,d)^{kp-j} + 2(k-j+1), with d=2D>=12
    coefD3 += c * comb(k+1, k-kp+j+1) * (2*d0)**(k-kp) * 2**kp
    const += c * 2*(k-j+1)
print('Barone-Basu: <= %d D^3 + %d' % (coefD3, const))
assert (coefD3, const) == (16320, 170)
print('all exponent checks passed')
