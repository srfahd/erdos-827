#!/usr/bin/env python3
"""Independent exact re-derivation of every exponent used in visits.md."""
from fractions import Fraction as Q

ok = True
def check(name, cond):
    global ok
    print(("OK   " if cond else "FAIL ") + name)
    ok = ok and cond

# ---------- Lemma 2 -> (3) ------------------------------------------------
# L >= wu/2 ; L <= n^{d/2}(w + U K^{s-2} + w^{3/2} K^{-s/2}),
# U <= n^{2d} Z/u^2, K^{s/2} = n^d sqrt(w)/u.
# exponents as linear forms in (delta, log Z, log u, log w): tuples
def lin(d=0, z=0, u=0, w=0):
    return (Q(d), Q(z), Q(u), Q(w))
def add(a, b): return tuple(x+y for x, y in zip(a, b))
def scal(c, a): return tuple(Q(c)*x for x in a)

for s in range(2, 13):
    K = scal(Q(2, s), lin(d=1, w=Q(1, 2), u=-1))        # log K
    third = add(lin(w=Q(3, 2)), scal(-Q(s, 2), K))       # w^{3/2}K^{-s/2}
    check(f"s={s}: w^(3/2)K^(-s/2) = w u n^(-delta)", third == lin(w=1, u=1, d=-1))
    # main: w u <= n^{d/2} * n^{2d} Z u^{-2} * K^{s-2}
    rhs = add(add(lin(d=Q(1, 2)), lin(d=2, z=1, u=-2)), scal(s-2, K))
    # move w's to the left: w^{1-(s-2)/s} = w^{2/s}
    lhs_w = 1 - rhs[3]
    check(f"s={s}: exponent of w on left is 2/s", lhs_w == Q(2, s))
    note_d = Q(5, 2) + Q(2*(s-2), s)
    note_u = -3 - Q(2*(s-2), s)
    check(f"s={s}: delta coefficient {note_d}", rhs[0] == note_d)
    check(f"s={s}: u exponent {note_u}", rhs[2] - 1 == note_u)
    # raise to s/2
    d_fin = Q(s, 2)*note_d
    u_fin = Q(s, 2)*note_u
    check(f"s={s}: final u exponent -(5s-4)/2", u_fin == -Q(5*s-4, 2))
    check(f"s={s}: final delta coeff {d_fin} <= 3s", d_fin <= 3*s)

# ---------- Section 3: cost bounds ---------------------------------------
for s, j in [(8, 0), (6, 1), (5, 2)]:
    e = Q(5*s-4, 2) - 1 - j
    check(f"(s,j)=({s},{j}): exponent (5s-4)/2-1-j = {e} > 0", e > 0)
    # need Z^{s/2} v^{-e} <= n^3 with v >= (Z^4/n^3)^{1/17}; affine in z=log_n Z in [1,2]
    for z in (Q(1), Q(2)):
        v = (4*z-3)/17
        val = Q(s, 2)*z - e*v
        check(f"   z={z}: {val} <= 3", val <= 3)
    # the closed forms quoted in the note
    zc = Q(s, 2) - e*Q(4, 17)
    nc = e*Q(3, 17)
    print(f"   left side <= n^{nc} Z^{zc}; at Z=n^2: n^{nc+2*zc}")
check("s=6 closed form n^{33/17} Z^{7/17}", (Q(11)*Q(3, 17), 3-Q(11)*Q(4, 17)) == (Q(33, 17), Q(7, 17)))
check("s=5 closed form n^{45/34} Z^{25/34}", (Q(15, 2)*Q(3, 17), Q(5, 2)-Q(15, 2)*Q(4, 17)) == (Q(45, 34), Q(25, 34)))
check("s=8 is the definition of v: Z^4 v^-17 = n^3", Q(8, 2) == 4 and Q(5*8-4, 2)-1 == 17)
# first two terms of (3): (n/u) u^{1+j} = n u^j <= n^3 ; u^2 u^{1+j} = u^{3+j} <= n^{11/4} for u<=n^{11/20}
for j in (0, 1, 2):
    check(f"j={j}: n u^j <= n^3 for u<=n", 1 + j <= 3)
    check(f"j={j}: u^(3+j) <= n^(11/4) for u<=n^(11/20)", Q(11, 20)*(3+j) <= Q(11, 4))
# the large-u case: (wu)^2/n <= 2wu+36w^2  =>  w(u^2-36n) <= 2un; for u^2>=72n, w<=4n/u
check("11/20*2 > 1 (so u^2 >> n)", Q(11, 20)*2 > 1)
# B and V
check("u0^3 B: delta exponent 6+24=30", 3*2+24 == 30)
check("3 s delta with s=8 gives 24 delta", 3*8 == 24)

# ---------- Theorem 1 numerology -----------------------------------------
rho = Q(59, 205)
check("19/4+3rho/4 = 1018/205", Q(19, 4)+Q(3, 4)*rho == Q(1018, 205))
check("15/4+3rho/4 = 813/205", Q(15, 4)+Q(3, 4)*rho == Q(813, 205))
check("1/4-3rho/20 = 212/1025", Q(1, 4)-Q(3, 20)*rho == Q(212, 1025))
check("5/4-3rho/4 = 212/205", Q(5, 4)-Q(3, 4)*rho == Q(212, 205))
mass = Q(21, 50)
Hexp = Q(567, 2050)
check("(4(1+mass+2H)-3)/17 = rho", (4*(1+mass+2*Hexp)-3)/17 == rho)
check("m H^2 <= n : 21/50+2*567/2050 < 1", mass+2*Hexp < 1)
print("   m H^2 exponent:", mass+2*Hexp, float(mass+2*Hexp))
# with H-> H n^{-c}: Z^4 loses n^{-8c}, v loses 8c/17
check("8c/17 < c", Q(8, 17) < 1)
# largest m exponent allowed when H=O(1):
print("   with H=O(1): need (1+4mu)/17 < 59/205, i.e. mu <", (17*rho-1)/4, float((17*rho-1)/4))
# unconditional sanity check: one group m=n, H=1 -> Z=n^2, v=n^{5/17}, energy n^{169/34}
v1 = (4*Q(2)-3)/17
check("one group: v=n^{5/17}", v1 == Q(5, 17))
check("one group: 19/4+3/4*5/17 = 169/34 (incidences.md)", Q(19, 4)+Q(3, 4)*v1 == Q(169, 34))

# ---------- 'What must happen near the general bound' --------------------
c = Q(1)  # coefficient bookkeeping: treat exponent as a0 + a1*c
u0, u1 = rho, -Q(1, 10)
H0, H1 = Hexp, -Q(1)
d1 = Q(1, 100)
a0 = 4*(1+mass+2*H0) - 18*u0
a1 = 24*d1 + 4*2*H1 - 18*u1
check("constant term 556/205", a0 == Q(556, 205))
check("c-coefficient -5.96", a1 == -Q(596, 100))
print("   last term exponent:", a0, "+", a1, "c")
# hypothesis u >= n^{2 delta} A : 59/205 - c/10 >= 2c/100 + 59/205 - c
check("u >= n^{2delta} A", -Q(1, 10) >= Q(2, 100) - 1)
# pivots Thm 2 with eta=c/100 gives n^{rho-4eta} = n^{rho - c/25} >= n^{rho - c/10} points
check("rho-4eta >= rho - c/10", -Q(4, 100) >= -Q(1, 10))
# pivots: 4+3 d0 = 1018/205 with d0=66/205, omega=556/205
d0 = Q(66, 205)
check("4+3d0 = 1018/205", 4+3*d0 == Q(1018, 205))
check("omega = 4-4d0 = 556/205", 4-4*d0 == Q(556, 205))
check("rho = 4 d0 - 1", 4*d0-1 == rho)
print("ALL OK" if ok else "SOME FAILED")
