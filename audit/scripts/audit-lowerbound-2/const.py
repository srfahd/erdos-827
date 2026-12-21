"""Second referee: constants of projection.md, recomputed independently.
Run with the venv python (mpmath, sympy)."""
from fractions import Fraction as Q
import mpmath as mp
import sympy as sp

mp.mp.dps = 50

# ---- closed forms of the theorem constant --------------------------------------
m0 = mp.sqrt(2 * mp.e / mp.pi)
c1 = (6 / mp.e) ** mp.mpf('1.5') / (2 * mp.sqrt(mp.pi) * m0 ** 4)
c2 = (6 * mp.pi / mp.e) ** mp.mpf('1.5') / (8 * mp.e ** 2)
print('m0                    =', m0)
print('(6/e)^1.5/(2sqrt(pi)m0^4) =', c1)
print('(6pi/e)^1.5/(8e^2)        =', c2)
assert abs(c1 - c2) < mp.mpf(10) ** -45

# symbolic equality of the two closed forms
e, pi = sp.E, sp.pi
m0s = sp.sqrt(2 * e / pi)
expr = sp.simplify((6 / e) ** sp.Rational(3, 2) / (2 * sp.sqrt(pi) * m0s ** 4)
                   - (6 * pi / e) ** sp.Rational(3, 2) / (8 * e ** 2))
print('symbolic difference of closed forms:', expr)

# interval enclosure
mp.iv.dps = 40
ie, ipi = mp.iv.e, mp.iv.pi
civ = (6 * ipi / ie) ** mp.iv.mpf('1.5') / (8 * ie ** 2)
print('interval enclosure:', civ)

# ---- optimisation over r of r^4 Phi(m r)/4 --------------------------------------
r, m = sp.symbols('r m', positive=True)
Phi = lambda t: sp.exp(-t ** 2 / 8) / (sp.sqrt(2 * sp.pi) * t)
obj = r ** 4 * Phi(m * r) / 4
crit = sp.solve(sp.diff(sp.log(obj), r), r)
print('critical r:', crit)
val = sp.simplify(obj.subs(r, sp.sqrt(12) / m))
print('max value  :', val, ' ; claimed (6/e)^{3/2}/(2 sqrt(pi) m^4):',
      sp.simplify(val - (6 / sp.E) ** sp.Rational(3, 2) / (2 * sp.sqrt(sp.pi) * m ** 4)))
# second derivative sign of log objective: -3/r^2 - m^2/4 < 0  => unique max
print('d2 log obj:', sp.simplify(sp.diff(sp.log(obj), r, 2)))


def coeff(mm):
    return (6 / mp.e) ** mp.mpf('1.5') / (2 * mp.sqrt(mp.pi) * mm ** 4)


print()
for name, mm in [('ball*ball (sqrt 2)', mp.sqrt(2)), ('frequency (e/2)', mp.e / 2), ('gaussian (sqrt e)', mp.sqrt(mp.e)),
                 ('m0', m0)]:
    print(f'{name:22s} m={mp.nstr(mm, 12):15s} coefficient={mp.nstr(coeff(mm), 12)}')

# ---- hierarchy level optima (TA notation) -----------------------------------------
H = lambda u: (1 + u) * mp.log(1 + u, 2) - u * mp.log(u, 2) if u > 0 else mp.mpf(0)
q = lambda u: mp.sqrt(u * (1 + u)) / (1 + 2 * u)


def G_level0(a):
    return mp.mpf(1) / 2 * mp.log(2 / (1 - 2 * q(a)), 2) - H(a)


mp.mp.dps = 30
def golden_max(f, lo, hi, it=200):
    gr = (mp.sqrt(5) - 1) / 2
    c = hi - gr * (hi - lo); d = lo + gr * (hi - lo)
    fc, fd = f(c), f(d)
    for _ in range(it):
        if fc > fd:
            hi, d, fd = d, c, fc
            c = hi - gr * (hi - lo); fc = f(c)
        else:
            lo, c, fc = c, d, fd
            d = lo + gr * (hi - lo); fd = f(d)
    return (lo + hi) / 2
a_opt = golden_max(G_level0, mp.mpf('0.01'), mp.mpf('2'))
g0 = G_level0(a_opt)
print()
print('level 0 (classical KL): a* =', mp.nstr(a_opt, 12), ' s* = 2q(a*) =', mp.nstr(2 * q(a_opt), 12),
      ' packing exponent =', mp.nstr(g0, 12))
mKL = 2 ** (1 - g0)
print('   m_KL =', mp.nstr(mKL, 12), ' coefficient =', mp.nstr(coeff(mKL), 12))


def Grow(a, b):
    gam = (a - b) * (1 + a + b) / ((1 + 2 * a) * mp.sqrt(a * (1 + a)))
    return mp.mpf(1) / 2 * mp.log(2 / (1 - 2 * gam), 2) - (H(a) - H(b))


# crude grid then Newton
best = None
for i in range(1, 200):
    a = mp.mpf(i) / 100
    for j in range(1, i):
        b = mp.mpf(j) / 400
        if b >= a:
            break
        v = Grow(a, b)
        if best is None or v > best[0]:
            best = (v, a, b)
def best_b(a):
    return golden_max(lambda b: Grow(a, b), mp.mpf('1e-12'), a * (1 - mp.mpf('1e-9')), it=120)
a_r = golden_max(lambda a: Grow(a, best_b(a)), mp.mpf('0.05'), mp.mpf('3'), it=90)
sol = (a_r, best_b(a_r))
grow = Grow(sol[0], sol[1])
print('one-row: a* =', mp.nstr(sol[0], 12), ' b* =', mp.nstr(sol[1], 12), ' packing exponent =', mp.nstr(grow, 12))
mrow = 2 ** (1 - grow)
print('   m_row =', mp.nstr(mrow, 12), ' coefficient =', mp.nstr(coeff(mrow), 12))

lam_star = mp.mpf(1) / 2 * mp.log(2 * mp.pi / mp.e, 2)
print('lambda* = 1/2 log2(2 pi/e) =', mp.nstr(lam_star, 15), ' -> m0 = 2^(1-lambda*) =', mp.nstr(2 ** (1 - lam_star), 15))


# ---- general level r objective from (83), (93) -----------------------------------
def level_obj(avec, bvec):
    A = lambda u: u * (1 + u)
    xs = [A(a) for a in avec]
    ys = [A(b) for b in bvec]
    Gam = mp.mpf(0)
    for l, xl in enumerate(xs):
        num = mp.mpf(1)
        for y in ys:
            num *= (xl - y)
        den = mp.mpf(1)
        for qq, xq in enumerate(xs):
            if qq != l:
                den *= (xl - xq)
        Gam += num / den * q(avec[l])
    PhiR = sum(H(a) for a in avec) - sum(H(b) for b in bvec)
    return mp.mpf(1) / 2 * mp.log(2 / (1 - 2 * Gam), 2) - PhiR, Gam, PhiR


def cheb(N, R):
    Ainv = lambda x: (mp.sqrt(1 + 4 * x) - 1) / 2
    xs = [R / 2 * (1 + mp.cos((2 * l - 1) * mp.pi / (2 * N))) for l in range(1, N + 1)]
    ys = [R / 2 * (1 + mp.cos(mm * mp.pi / N)) for mm in range(1, N)]
    return [Ainv(x) for x in xs], [Ainv(y) for y in ys]


print()
print('Chebyshev tuples (TA (106)), packing exponent, m = 2^(1-exponent), coefficient:')
mp.mp.dps = 30
for N, R in [(1, 0.13), (2, 0.4), (4, 0.6), (8, 1), (32, 4), (64, 8), (128, 12)]:
    av, bv = cheb(N, mp.mpf(R))
    g, Gam, PhiR = level_obj(av, bv)
    mm = 2 ** (1 - g)
    print(f'N={N:4d} R={R:5}: 2Gamma={mp.nstr(2*Gam, 8)}, Phi={mp.nstr(PhiR, 8)}, exponent={mp.nstr(g, 10)}, '
          f'm={mp.nstr(mm, 10)}, coefficient={mp.nstr(coeff(mm), 10)}, deficit={mp.nstr(lam_star - g, 4)}')
