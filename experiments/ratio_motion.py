"""Exact scale and polynomial checks for notes/ratio-motion.md."""
from fractions import Fraction as F
from sympy import Poly, cancel, diff, symbols


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


# A pair (a,b) stands for the monomial n^a u^b.
lengths = [(F(107, 137), F(284, 137)), (F(268, 343), F(721, 343))]
scales = [(F(67, 274), F(69, 274)), (F(1, 4), F(3, 4))]
targets = [(F(351, 274), F(705, 274)), (F(879, 686), F(1785, 686))]
harmonic = F(0)
for i in range(1, 8):
    harmonic += F(1, i)
    d = i * harmonic - 1
    delta = 1 / (d + 1)
    check(5 * (1 - delta) + (6 - i) * delta >= 1, ("epsilon", i))
    if i < 7:
        (a, b), (x, y) = lengths[0], scales[0]
        margin = F([213, 126, 69, 32, 10, 0][i-1], 274)
        check(d + 3 - i + (i - 6)*x - d*a == margin, ("n", i))
        check(2*d + 1 + (i - 6)*y - d*b == -margin/3, ("u", i))
    else:
        check(delta / (1 - 2*delta) == F(20, 323), "failure cutoff")
        for (a, b), (x, y) in zip(lengths, scales):
            check((d + 3 - i + x, 2*d + 1 + y) == (d*a, d*b), "branch")
check(F(5, 6) + F(20, 323) < 1, "failure summability")
for (a, b), (p, q) in zip(lengths, targets):
    check((a + F(1, 2), b + F(1, 2)) == (p, q), "target")
check(p - q/5 <= F(4, 5) and q > 1, "low density")
check(targets[0][0] > F(23, 18), "improvement")
for h in range(12, 100000):
    step = h // 12
    check(10 * step <= F(5, 6)*h, "dyadic schedule")

# Quartic restricted to xy, normalized by x=(0,0), y=(1,0).
a, b, t, lam = symbols("a b t lam")
quartic = (a*a+b*b)*t*t*(b*(1-t))**2 - lam*((a-1)**2+b*b)*(1-t)**2*(b*t)**2
check(cancel(quartic - b*b*t*t*(1-t)**2*((a*a+b*b)-lam*((a-1)**2+b*b))) == 0,
      "restriction")
v, w, alpha, r, s, sigma, c, E = symbols("v w alpha r s sigma c E")
D = (a-v)*(s-w) - (b-w)*(r-v)
Q1, Q2 = (a-v)**2 + (b-w)**2, (r-v)**2 + (s-w)**2


def dot(f):
    return diff(f, v) + alpha*diff(f, w) + sigma*c*E*diff(f, E)


G = D*dot(Q1*Q2) - 2*(dot(D)+sigma*c*D)*Q1*Q2
check(Poly(G, r, s).total_degree() == 3, "cubic")
check(cancel(2*dot(E*D)*Q1*Q2 - E*D*dot(Q1*Q2) + E*G) == 0, "chain rule")
print("OK: quartic, derivative, scales, 7 harmonic terms and both product branches.")
