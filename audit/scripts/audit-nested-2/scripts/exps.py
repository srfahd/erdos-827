from fractions import Fraction as F

def show(name, val):
    print(f"{name:55s} = {val}  ~ {float(val):.6f}")

# (2): q^{4/9} W^{17/18} D^{-1/54} = q n^2 with W = n^4/t^2, D = t^{1/2}
# exponent of t: -2*17/18 - 1/108
et = -2*F(17,18) - F(1,2)*F(1,54)
show("exponent of t in (2)", et)
assert et == -F(205,108)
# solve: (4/9) th + 34/9 + et*tau = th + 2  -> tau = (34/9 - 2 - 5 th/9)/(205/108)
def tau(th):
    return (F(34,9) - 2 - F(5,9)*th) / F(205,108)
for th in (F(1), F(101,100)):
    t = tau(th)
    show(f"tau(theta={th})", t)
    assert t == (192 - 60*th)/205
    Dd = t/2; S = Dd/3; W = 4 - 2*t; N = 2 - t
    show("  log D", Dd); show("  log S", S); show("  log W", W); show("  log N", N)
    # main bound check
    assert F(4,9)*th + F(17,18)*W - Dd/54 == th + 2
    # (1): T <~ q n t^{3/4} sqrt L
    J = th + 1 + F(3,4)*t
    show("  log J_q", J)
    # group count term: sqrt(q L D^3 q n^2) = q n D^{3/2} L^{1/2}
    assert th + 1 + F(3,2)*Dd == J
    # ranges for (3)
    show("  log(W/S^7)", W - 7*S)
    show("  log(q/S)", th - S)
    show("  log(W/D)", W - Dd)
    show("  log(qn^2/W)", th + 2 - W)
    assert th + 2 - W == (85*th - 26)/205

th = F(1)
t = tau(th)
gamma = 6 - 2*(2 + F(3,4)*t)
show("gamma = 6 - 2 log J_n", gamma)
assert gamma == F(212,205)
show("5/gamma", 5/gamma)
assert 5/gamma == F(1025,212)
# deletion: p = n^{gamma/5 - 1}
p = gamma/5 - 1
show("3+4p", 3+4*p); show("4+5p", 4+5*p); show("6-gamma+6p", 6-gamma+6*p); show("1+p", 1+p)
assert 3+4*p < 1+p and 4+5*p < 1+p and 6-gamma+6*p == 1+p

# incidences (3): b0 = w^{5/36} r^{-1/9}
import itertools
for a,b in itertools.product((F(87,100),F(102,100)),(F(175,100),F(28,10))):
    e = F(5,36)*b - a/9
    v = F(4,9)*a + F(17,18)*b
    t1 = F(2,3)*a + F(2,3)*b + 2*e
    t2 = a + 7*e
    t3 = F(3,2)*b - 4*e
    wall = 8*e + a/2
    assert t1 == v and t3 == v and t2 < v and wall < v and a < v and b < v and e > 0, (a,b)
    assert v - t2 == (8*a-b)/36 and v - wall == (5*a-b)/6
print("(3) balance OK on corners (affine)")

# Hoelder: labels (H')^7, pivots q/H', weight W E
show("(H')-exponent: 7*(1/18) - 4/9", 7*F(1,18) - F(4,9))
# E = 2^{-u/2} (P'/S)^{1/6}, H' = P' 2^{-u}
# (H')^{-1/18} E^{17/18}: exponent of 2^u: 1/18 - 17/36 ; exponent of P': -1/18 + 17/108 ; exponent of S: -17/108
show("2^u exponent", F(1,18) - F(17,36))
show("P' exponent", -F(1,18) + F(17,108))
show("S exponent", -F(17,108))
assert -F(17,108) == -F(1,18) - F(11,108)
# failed mass: (P')^4 (Q/P')^2 k^10 R0 n^2/D^4, R0=D/Q, Q<=S, k^10 <= (S/P')^{5/3}, D=S^3
# exponents in P' and S (in units of N = n^2/D^2)
# = (P')^2 Q^2 k^10 (D/Q) / D^2 = (P')^2 Q k^10 / D
eP = 2 - F(5,3); eS = 1 + F(5,3) - 3
show("failed mass exponent of P'", eP); show("failed mass exponent of S", eS)
assert eP == F(1,3) and eS == -F(1,3)

# smaller components
for th in (F(1), F(101,100)):
    for s, power in [(7,1),(6,2),(5,3)]:
        val = th*s - (F(5*s-4,2) - power)*F(287,1000)
        show(f"smaller comps: theta={th}, s={s}, cost u^{power}: first term", val)
        assert val < th + 2
    # what if s=8 with multiplicity O(1)
    val8 = th*8 - (F(36,2)-1)*F(287,1000)
    show(f"   (hypothetical s=8, cost u) theta={th}", val8)
# sigma-general: saving S = D^sigma: gamma(sigma)
import sympy as sp
sig, tt = sp.symbols('sigma tau')
# q=n: 4/9 + (17/18)(4 - 2 tau) - sigma*tau/2/18 = 3
sol = sp.solve(sp.Eq(sp.Rational(4,9) + sp.Rational(17,18)*(4-2*tt) - sig*tt/36, 3), tt)[0]
g = sp.simplify(6 - 2*(2 + sp.Rational(3,4)*sol))
print("gamma(sigma) =", sp.factor(g), " at 0:", g.subs(sig,0), " at 1/3:", g.subs(sig,sp.Rational(1,3)))
