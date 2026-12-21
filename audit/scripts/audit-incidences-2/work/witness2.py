"""Independent re-verification of the explicit witness of incidences.md Section 2.
Second referee. Uses sympy for polynomial algebra over Q and own modular checks.
"""
from fractions import Fraction as Fr
import sympy as sp

x, y = sp.symbols('x y')
a, b, c, d = (1, 1), (5, 4), (0, 5), (2, 2)


def det2(u, v):
    return u[0]*v[1] - u[1]*v[0]


def sub(u, v):
    return (u[0]-v[0], u[1]-v[1])

# signed double areas in lexicographic order abc, abd, acd, bcd
areas = [det2(sub(b, a), sub(c, a)), det2(sub(b, a), sub(d, a)),
         det2(sub(c, a), sub(d, a)), det2(sub(c, b), sub(d, b))]
print('areas', areas)
assert areas == [19, 1, -5, 13]

Q = lambda p: (x-p[0])**2 + (y-p[1])**2
# unnormalised line forms
Lab = det2(sub(b, a), (x-a[0], y-a[1]))   # (4,3) x (x-1,y-1) = 4(y-1)-3(x-1) = 4y-3x-1
Lcd = det2(sub(d, c), (x-c[0], y-c[1]))   # (2,-3) x (x, y-5) = 2(y-5)+3x = 3x+2y-10
print('Lab', sp.expand(Lab), ' Lcd', sp.expand(Lcd))
assert sp.expand(Lab - (4*y-3*x-1)) == 0 and sp.expand(Lcd - (3*x+2*y-10)) == 0
lab2 = (b[0]-a[0])**2 + (b[1]-a[1])**2  # 25
lcd2 = (d[0]-c[0])**2 + (d[1]-c[1])**2  # 13
assert (lab2, lcd2) == (25, 13)
# F = Qa Qb Lcd^2/lcd2 - Qc Qd Lab^2/lab2 ; H = lab2*lcd2*F
H = sp.expand(lab2*Q(a)*Q(b)*Lcd**2 - lcd2*Q(c)*Q(d)*Lab**2)
Hnote = sp.expand(25*Q(a)*Q(b)*(3*x+2*y-10)**2 - 13*Q(c)*Q(d)*(4*y-3*x-1)**2)
assert sp.expand(H - Hnote) == 0
PH = sp.Poly(H, x, y)
print('total degree', PH.total_degree())
assert PH.total_degree() == 6
# top-degree form
top = sum(coef*x**i*y**j for (i, j), coef in PH.terms() if i+j == 6)
print('top form factor:', sp.factor(top))

# section y=0
h0 = sp.Poly(H.subs(y, 0), x)
print('H(x,0) =', h0.as_expr())
assert h0.degree() == 6
coeffs = [int(cf) % 7 for cf in h0.all_coeffs()]
print('mod 7 coeffs (high->low):', coeffs)
assert coeffs == [3, 5, 5, 6, 0, 1, 2]

# --- own F_7[x] arithmetic (lists low->high) ---
P7 = 7


def trim(p):
    while p and p[-1] % P7 == 0:
        p.pop()
    return p


def padd(p, q):
    n = max(len(p), len(q))
    return trim([((p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0)) % P7 for i in range(n)])


def pmul(p, q):
    if not p or not q:
        return []
    r = [0]*(len(p)+len(q)-1)
    for i, u in enumerate(p):
        for j, v in enumerate(q):
            r[i+j] = (r[i+j] + u*v) % P7
    return trim(r)


def pmod(p, m):
    p = p[:]
    inv = pow(m[-1], -1, P7)
    while len(p) >= len(m):
        f = p[-1]*inv % P7
        s = len(p)-len(m)
        for i, v in enumerate(m):
            p[s+i] = (p[s+i] - f*v) % P7
        trim(p)
        if not p:
            break
    return p


def ppow_x(e, m):
    # x^e mod m
    res, base = [1], [0, 1]
    while e:
        if e & 1:
            res = pmod(pmul(res, base), m)
        base = pmod(pmul(base, base), m)
        e >>= 1
    return res


def pgcd(p, q):
    p, q = p[:], q[:]
    while q:
        p, q = q, pmod(p, q)
    inv = pow(p[-1], -1, P7)
    return [v*inv % P7 for v in p]

h = coeffs[::-1]
for j in (1, 2, 3):
    r = padd(ppow_x(7**j, h), [0, P7-1])   # x^(7^j) - x mod h
    g = pgcd(h, r)
    sym = [v if v <= 3 else v-7 for v in r]
    print(f'x^(7^{j})-x mod h (low->high, symmetric reps):', sym, ' gcd:', g)
    assert g == [1], 'factor of degree dividing %d' % j
print('=> h has no irreducible factor of degree 1,2,3 over F_7, hence irreducible of degree 6')
# compare to note's residues
r2 = padd(ppow_x(49, h), [0, 6])
r3 = padd(ppow_x(343, h), [0, 6])
note_r2 = [2, -2, -1, 3, 0, -2]   # -2x^5+3x^3-x^2-2x+2
note_r3 = [1, 0, -3, 1, -3, 1]    # x^5-3x^4+x^3-3x^2+1
assert [v % 7 for v in note_r2] == (r2 + [0]*6)[:6], (r2, note_r2)
assert [v % 7 for v in note_r3] == (r3 + [0]*6)[:6], (r3, note_r3)
print('note residues match')

# sympy cross-check
fl = sp.Poly(H.subs(y, 0), x, modulus=7).factor_list()
print('sympy factor mod 7 of H(x,0):', [(f.as_expr(), k) for f, k in fl[1]])
fq = sp.factor_list(H)
print('sympy factor over Q: number of factors', len(fq[1]), 'content', fq[0])
assert len(fq[1]) == 1 and fq[1][0][1] == 1

# smooth rational point
pt = {x: 20, y: 1}
print('H(20,1) =', H.subs(pt), ' Hx =', sp.diff(H, x).subs(pt), ' Hy =', sp.diff(H, y).subs(pt))
assert H.subs(pt) == 0 and sp.diff(H, x).subs(pt) == 209382888
# direct check of two summands
t1 = 25*Q(a)*Q(b)*(3*x+2*y-10)**2
t2 = 13*Q(c)*Q(d)*(4*y-3*x-1)**2
print('summands at (20,1):', t1.subs(pt), t2.subs(pt))

# Additional independent evidence of absolute irreducibility: reduce mod primes p and
# factor over F_p; if H mod p (degree preserved) is irreducible over F_p AND has a smooth
# F_p-point, then it is absolutely irreducible mod p, hence over Qbar.
for p in (7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43):
    Pp = sp.Poly(H, x, y, modulus=p)
    if Pp.total_degree() < 6:
        print(p, 'degree drops'); continue
    facs = Pp.factor_list()[1]
    degs = sorted(f.total_degree() for f, k in facs for _ in range(k))
    # count smooth points
    Hx = sp.Poly(sp.diff(H, x), x, y, modulus=p); Hy = sp.Poly(sp.diff(H, y), x, y, modulus=p)
    smooth = 0
    for u in range(p):
        for v in range(p):
            if Pp.eval({x: u, y: v}) % p == 0 and (Hx.eval({x: u, y: v}) % p or Hy.eval({x: u, y: v}) % p):
                smooth += 1
    print(p, 'factor degrees over F_p:', degs, ' smooth F_p points:', smooth)
