#!/usr/bin/env python3
"""Second-referee exact re-derivation of every exponent in visits.md."""
from fractions import Fraction as Q

ok = True
def check(name, cond):
    global ok
    print(("OK   " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

# ---------- (2) -> (3) ----------
# L >= wu/2 ; L << n^{d/2}(w + U K^{s-2} + w^{3/2} K^{-s/2}),
# U << n^{2d} Z / u^2, K = (n^d sqrt(w)/u)^{2/s}.
# Track exponent vectors (n^delta, w, u, Z).
for s in range(2, 13):
    # K exponents
    K = {'d': Q(2, s), 'w': Q(1, s), 'u': -Q(2, s), 'Z': Q(0)}
    # w^{3/2} K^{-s/2}
    t3 = {'d': -Q(s, 2)*K['d'], 'w': Q(3, 2)-Q(s, 2)*K['w'], 'u': -Q(s, 2)*K['u'], 'Z': Q(0)}
    check(f"s={s}: w^(3/2)K^(-s/2) = w u n^-delta", t3 == {'d': Q(-1), 'w': Q(1), 'u': Q(1), 'Z': Q(0)})
    # n^{d/2} * that = w u n^{-d/2} = o(wu); n^{d/2} w = o(wu) since u >= n^{2d}
    # main: w u << n^{d/2} * n^{2d} Z u^-2 * K^{s-2}
    rhs = {'d': Q(1, 2)+2+(s-2)*K['d'], 'w': (s-2)*K['w'], 'u': -2+(s-2)*K['u'], 'Z': Q(1)}
    # move w, u to the left: w^{1-(s-2)/s} << n^{..} Z u^{-3-2(s-2)/s}
    wl = 1 - rhs['w']
    check(f"s={s}: w exponent 2/s", wl == Q(2, s))
    check(f"s={s}: delta coefficient 5/2+2(s-2)/s", rhs['d'] == Q(5, 2)+Q(2*(s-2), s))
    uexp = rhs['u'] - 1
    check(f"s={s}: u exponent -3-2(s-2)/s", uexp == -3-Q(2*(s-2), s))
    # raise to s/2
    check(f"s={s}: final u exponent -(5s-4)/2", uexp*Q(s, 2) == -Q(5*s-4, 2))
    check(f"s={s}: final Z exponent s/2", rhs['Z']*Q(s, 2) == Q(s, 2))
    dl = rhs['d']*Q(s, 2)
    check(f"s={s}: delta loss {dl} <= 3s", dl <= 3*s and dl == Q(9*s, 4)-2)

# ---------- Section 3 ----------
for (s, j) in [(8, 0), (6, 1), (5, 2)]:
    e = Q(5*s-4, 2) - 1 - j   # exponent of 1/v in the last-term cost
    check(f"(s,j)=({s},{j}): cost exponent in u is negative ({-e})", e > 0)
    # with v = (Z^4/n^3)^{1/17}:   Z^{s/2} v^{-e} = Z^{s/2-4e/17} n^{3e/17}
    zexp = Q(s, 2) - 4*e/17
    nexp = 3*e/17
    print(f"   (s,j)=({s},{j}): Z^{zexp} n^{nexp};  at Z=n^2 total exponent {2*zexp+nexp}, at Z=n: {zexp+nexp}")
    check(f"(s,j)=({s},{j}): <= n^3 for n <= Z <= n^2", zexp >= 0 and 2*zexp+nexp <= 3 and zexp+nexp <= 3)
    # first two terms: n u^j <= n^3 ; u^{3+j} <= n^{11(3+j)/20}
    check(f"(s,j)=({s},{j}): u^(3+j) <= n^3 for u<=n^(11/20)", Q(11, 20)*(3+j) <= 3)
check("s=6 closed form n^{33/17} Z^{7/17}", (Q(3) - 4*Q(11)/17, 3*Q(11)/17) == (Q(7, 17), Q(33, 17)))
check("s=5 closed form n^{45/34} Z^{25/34}", (Q(5, 2) - 4*Q(15, 2)/17, 3*Q(15, 2)/17) == (Q(25, 34), Q(45, 34)))
check("s=8: Z^4 v^-17 = n^3 exactly", (Q(4) - 4*Q(17)/17, 3*Q(17)/17) == (Q(0), Q(3)))

# rich range: (wu)^2/n <= 2wu + 36 w^2  => w (u^2/n - 36) <= 2u
# for u > n^{11/20}: u^2/n = n^{1/10} -> infinity
check("u>n^(11/20) gives u^2/n -> infinity", 2*Q(11, 20) - 1 > 0)

# pivots Theorem 1: V = (u^3 B)^{1/4}, u = 6 n^{2d} v, B << n^{24 d} log
check("V delta loss 30/4", Q(3*2 + 24, 4) == Q(30, 4))

# ---------- headline numbers ----------
rho = Q(59, 205)
check("19/4+3rho/4 = 1018/205", Q(19, 4)+3*rho/4 == Q(1018, 205))
check("15/4+3rho/4 = 813/205", Q(15, 4)+3*rho/4 == Q(813, 205))
check("5/4-3rho/4 = 212/205", Q(5, 4)-3*rho/4 == Q(212, 205))
check("1/4-3rho/20 = 212/1025", Q(1, 4)-3*rho/20 == Q(212, 1025))
mexp, hexp = Q(21, 50), Q(567, 2050)
zexp = 1 + mexp + 2*hexp
check("(4 z - 3)/17 = 59/205 at m=n^(21/50), H=n^(567/2050)", (4*zexp-3)/17 == rho)
check("mH^2 exponent 399/410 < 1", mexp + 2*hexp == Q(399, 410) and mexp+2*hexp < 1)
check("v <= n^{rho - 8c/17}: coefficient of c", Q(4*2, 17) == Q(8, 17))
# single group: m=n, H=1 -> Z=n^2, v = n^{5/17}
v1 = (4*Q(2)-3)/17
check("single group: v=n^(5/17), energy 169/34, alpha 7/34", v1 == Q(5, 17) and Q(19, 4)+3*v1/4 == Q(169, 34) and Q(1, 4)-3*v1/20 == Q(7, 34))
# disk example: m = n^{0.42}, H=O(1): v = (n m^4)^{1/17}
vd = (4*(1+mexp)-3)/17
print("   disk example v exponent:", vd, float(vd), " energy:", Q(19, 4)+3*vd/4, float(Q(19, 4)+3*vd/4))
# per-group Sharir-Zahl (first referee V3): cutoff (m^7 H^18/n^2)^{1/17}
vt = (7*mexp - 2)/17
print("   per-group S-Z cutoff exponent at H=O(1):", vt, float(vt))
# crossover H: m^7 H^18 / n^2 = n m^4 H^8  <=> H^10 = n^3/m^3
check("crossover H = (n/m)^{3/10}", Q(3, 10)*(1-mexp) == Q(87, 500))
print("   crossover H exponent", float(Q(3, 10)*(1-mexp)), " vs hypothesis limit (n/m)^(1/2):", float((1-mexp)/2))

# ---------- corollary ----------
# u = n^{rho - c/10}, H = n^{567/2050 - c}, A = n^{rho - c}, delta = c/100, s = 8
# last term exponent: 24 delta + 4 z - 18 u
const = 4*(1 + mexp + 2*hexp) - 18*rho
ccoef = Q(24, 100) - 8 + Q(18, 10)
check("corollary constant 556/205", const == Q(556, 205))
check("corollary c-coefficient -149/25 = -5.96", ccoef == -Q(149, 25))
# hypothesis u >= n^{2 delta} A: rho - c/10 >= rho - c + c/50
check("u >= n^{2 delta} A", -Q(1, 10) >= -1 + Q(1, 50))
# pivots Thm 2: eta = c/100: sextics have >= n^{rho - 4 eta} = n^{rho - c/25} >= n^{rho - c/10} pivots
check("n^{rho-4eta} >= u", -Q(4, 100) >= -Q(1, 10))
# eta <= 1e-4 needs c <= 1/100
check("eta=c/100 <= 1e-4 for c<1/100", Q(1, 100)/100 <= Q(1, 10000))
# first two terms n/u, u^2 negligible vs 556/205
check("n/u, u^2 << n^{556/205}", 1 - rho + Q(1, 1000) < Q(556, 205) and 2*rho < Q(556, 205))
# pivots constants
d0 = Q(66, 205)
check("pivots: 4+3d0 = 1018/205, rho=4d0-1, omega=4-4d0", 4+3*d0 == Q(1018, 205) and 4*d0-1 == rho and 4-4*d0 == Q(556, 205))

# ---------- crossing exponent ----------
for s in range(2, 13):
    for d in range(2, s+1):
        check(f"s={s},d={d}: s(d-2)/d <= s-2", Q(s*(d-2), d) <= s-2) if (s, d) in [(8, 2), (8, 5), (8, 8), (5, 3)] else None
        assert Q(s*(d-2), d) <= s-2
print("ALL OK" if ok else "SOME FAILED")
