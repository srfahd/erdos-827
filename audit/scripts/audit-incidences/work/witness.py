# Independent recomputation of the Section 2 witness (no code shared with the repo).
from fractions import Fraction as Fr
import sympy as sp
x, y = sp.symbols('x y')
a, b, c, d = (1, 1), (5, 4), (0, 5), (2, 2)

def det2(u, v):
    return u[0]*v[1] - u[1]*v[0]
def sub(u, v):
    return (u[0]-v[0], u[1]-v[1])
# signed double areas in lexicographic order of triples abc, abd, acd, bcd
areas = [det2(sub(b, a), sub(c, a)), det2(sub(b, a), sub(d, a)), det2(sub(c, a), sub(d, a)), det2(sub(c, b), sub(d, b))]
print("areas", areas)
Q = lambda p: (x-p[0])**2 + (y-p[1])**2
lab = det2(sub(b, a), (x-a[0], y-a[1]))   # |a-b| * signed distance to line ab
lcd = det2(sub(d, c), (x-c[0], y-c[1]))
print("l_ab*|ab| =", sp.expand(lab), "  l_cd*|cd| =", sp.expand(lcd))
dab = sum(t*t for t in sub(a, b)); dcd = sum(t*t for t in sub(c, d))
print("|a-b|^2, |c-d|^2 =", dab, dcd)
# F = Qa Qb lcd^2/dcd - Qc Qd lab^2/dab ; multiply by dab*dcd
H = sp.expand(dab*Q(a)*Q(b)*lcd**2 - dcd*Q(c)*Q(d)*lab**2)
H_note = sp.expand(25*Q(a)*Q(b)*(3*x+2*y-10)**2 - 13*Q(c)*Q(d)*(4*y-3*x-1)**2)
print("H equals the note's H:", sp.expand(H-H_note) == 0)
P = sp.Poly(H, x, y)
print("total degree", P.total_degree())
Hx0 = sp.Poly(H.subs(y, 0), x)
print("H(x,0) =", Hx0.as_expr())
h = sp.Poly(Hx0.as_expr(), x, modulus=7)
print("H(x,0) mod 7 (symmetric reps):", h.as_expr())
h_claim = sp.Poly(3*x**6+5*x**5+5*x**4+6*x**3+x+2, x, modulus=7)
print("matches note's h:", h == h_claim, " leading coeff of H(x,0):", Hx0.LC(), "mod 7 =", Hx0.LC() % 7)

# own modular arithmetic: polynomials over F_7 as lists (low->high)
p = 7
hc = [int(cf) % p for cf in reversed(Hx0.all_coeffs())]
def trim(f):
    f = f[:]
    while f and f[-1] % p == 0: f.pop()
    return f
def polymod(f, g):
    f = trim([v % p for v in f]); g = trim(g)
    inv = pow(g[-1], p-2, p)
    while len(f) >= len(g):
        q = f[-1]*inv % p; s = len(f)-len(g)
        for i, gv in enumerate(g):
            f[s+i] = (f[s+i] - q*gv) % p
        f = trim(f)
    return f
def polymul(f, g):
    r = [0]*(len(f)+len(g)-1)
    for i, fv in enumerate(f):
        for j, gv in enumerate(g):
            r[i+j] = (r[i+j] + fv*gv) % p
    return r
def powx(e, g):
    # x^e mod g
    result = [1]; base = [0, 1]
    while e:
        if e & 1: result = polymod(polymul(result, base), g)
        base = polymod(polymul(base, base), g); e >>= 1
    return result
def polysub(f, g):
    n = max(len(f), len(g)); f = f+[0]*(n-len(f)); g = g+[0]*(n-len(g))
    return trim([(u-v) % p for u, v in zip(f, g)])
def polygcd(f, g):
    f = trim(f); g = trim(g)
    while g:
        f, g = g, polymod(f, g)
    inv = pow(f[-1], p-2, p)
    return [v*inv % p for v in f]
def sym(f):
    return [v if v <= p//2 else v-p for v in f]
for j in (1, 2, 3):
    r = polysub(powx(p**j, hc), [0, 1])
    g = polygcd(hc, r)
    print(f"x^(7^{j}) - x mod h (low->high, symmetric):", sym(r), " gcd with h:", g)
# note's remainders: -2x^5+3x^3-x^2-2x+2 ; x^5-3x^4+x^3-3x^2+1
print("note remainder 49 :", [2, -2, -1, 3, 0, -2])
print("note remainder 343:", [1, 0, -3, 1, -3, 1])
# Smooth rational point
print("H(20,1) =", H.subs({x: 20, y: 1}), " H_x(20,1) =", sp.diff(H, x).subs({x: 20, y: 1}), " H_y(20,1) =", sp.diff(H, y).subs({x: 20, y: 1}))
# Full factorization over Q and over Q(i), Q(sqrt2), Q(sqrt3), Q(sqrt5) etc.
print("factor over Q:", [(f.total_degree(), k) for f, k in sp.Poly(H, x, y).factor_list()[1]])
for ext in (sp.I, sp.sqrt(2), sp.sqrt(3), sp.sqrt(5), sp.sqrt(13)):
    fl = sp.factor_list(H, x, y, extension=ext)
    print("factor over Q(%s):" % ext, [(sp.Poly(f, x, y).total_degree(), k) for f, k in fl[1]])
