"""Exact / interval checks of the numerical balances used in construction.md and projection.md."""
from fractions import Fraction as Q
from mpmath import mp, mpf, iv, pi, e, sqrt, exp, log
mp.dps = 30
# construction.md
N_over_k2 = Q(1, 100)
print("3N < k^2/8 :", 3*N_over_k2 < Q(1, 8), " (", 3*N_over_k2, "<", Q(1, 8), ")")
print("distinct sums bound (k|Y|/2)^2/(2|Y|^2) = k^2 *", Q(1, 2)**2/2)
print("interval length m/200 < (sqrt(m)/10)^2 = m/100 :", Q(1, 200) < Q(1, 100))
iv.dps = 30
e_half = iv.exp(iv.mpf(1)/2)
print("shell fraction 1-e^{-1/2} in", 1 - 1/e_half, " > 1/4 ; e^{1/2} in", e_half, " < 3")
print("sqrt(2 pi e)/10 in", iv.sqrt(2*iv.pi*iv.e)/10, " < 1")
# N >= (16m)^m  =>  N/(4m)^{m/2} >= sqrt(N) 2^m : check identity (16m)^{m/2}/(4m)^{m/2} = 2^m for a few m
for m in (3, 7, 20):
    assert Q(16*m, 4*m)**m == Q(4)**m          # squared version: (16m/4m)^m = 4^m = (2^m)^2
print("(16m)^{m/2}/(4m)^{m/2} = 2^m  verified (squared, exactly)")
# projection.md: constant enclosure with interval arithmetic
c = (6*iv.pi/iv.e)**(iv.mpf(3)/2)/(8*iv.e**2)
m0 = iv.sqrt(2*iv.e/iv.pi)
print("m0 in", m0)
print("constant in", c)
c2 = (iv.mpf(6)/iv.e)**(iv.mpf(3)/2)/(2*iv.sqrt(iv.pi)*m0**4)
print("alt form in", c2)
# V L / k^2 -> a r^4/4 and optimum r^2 = 12/m^2 (exact algebra): d/dr [3 log r - m^2 r^2/8] = 0
import sympy as sp
r, m = sp.symbols('r m', positive=True)
print("stationary point:", sp.solve(sp.diff(3*sp.log(r) - m**2*r**2/8, r), r))
print("second derivative sign at optimum:", sp.simplify(sp.diff(3*sp.log(r) - m**2*r**2/8, r, 2).subs(r, sp.sqrt(12)/m)))
