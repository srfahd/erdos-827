"""Exact checks for the joint tail, two-cycle lemma and the obstruction.

Python 3.13 and SymPy 1.14.0. Assertions are not needed.
"""
from fractions import Fraction as Q
from sympy import I, Rational, cancel, expand, symbols

count = 0


def check(left, right, message):
    global count
    value = cancel(left - right)
    if value != 0:
        raise ArithmeticError(f"{message} has residual {value}")
    count += 1


# Poles and the parity test in three-exceptions.md
p, q, r, s, w, t, v, z, u = symbols("p q r s w t v z u")
a, b, c, d = z-r, w-s, t+u-r, 1/v-s
level = -4*a*b*c*d*(a-c)*(b-d)/(a*d-b*c)**2
limit = 4*(w-s)*(t-r)*(p-t)/(p-r)
check(cancel(level).subs({v: 0, u: 0, z: p}), limit, "pole specialization")
check((p-r)**2-4*(t-r)*(p-t), (p+r-2*t)**2, "reflection")
check(limit.subs(t, (p+r)/2), (p-r)*(w-s), "reflected level")

d1, d2, e1, e2 = symbols("d1 d2 e1 e2", real=True)
d, e = d1+I*d2, e1+I*e2
D, E = d.conjugate(), e.conjugate()
H = (2*e-d)*(2*E-D)
J = e*E+(e-d)*(E-D)
check(((e-d)/(2*e-d)-(E-D)/(2*E-D))*H, -(d*E-D*e), "imaginary parts")
check(d*E+H*(e-d)/(2*e-d), J, "real level")
check(2*J-d*D, H, "level relation")

# Relations for the two-cycle before normalizing K
x, y, X, Y = symbols("x y X Y")
wx, wy = Y+(x*X+y*Y)/(x-y), X+(x*X+y*Y)/(y-x)
K = (x+y)*(X+Y)
check(wx/x, -wy/y, "opposite v")
check(x*wx+y*wy, K, "complementary t")
check((x*x-y*y)*wx, K*x, "square of the partner")
check((x+y)*(wx+wy+X+Y), 2*K, "sum of roots")

# Paired coefficients are formal independent variables.
A, B, Bc, D, E, Ec, F, Fc, G, Z, W = symbols("A B Bc D E Ec F Fc G Z W")
curve = (A*(Z*W)**2+(B*Z+Bc*W)*Z*W+E*Z**2+D*Z*W
         +Ec*W**2+F*Z+Fc*W+G)
L, M = E/v+D+Ec*v, (B+Bc*v)**2/v
P = (A*t**2+L*t+G)**2-t/v*((B+Bc*v)*t+F+Fc*v)**2
line = curve.subs(W, v*Z)
for m in range(3):
    left = line/Z**m
    check(left*left.subs(Z, -Z), (-v)**m*(P/t**m).subs(t, v*Z**2),
          f"norm identity, m={m}")

quad = (A*t+L)**2-M*t
check(P.subs({G: 0, F: 0, Fc: 0}), t**2*quad, "quadratic")
diff = expand(quad-quad.subs({v: -v, t: 1-t}, simultaneous=True))
check(diff.coeff(t, 1).coeff(v, 0), 4*(A*(D+A/2)-B*Bc), "quadratic, t")
check(diff.coeff(t, 0).coeff(v, -1), 2*E*(A+2*D)-B**2, "quadratic, 1/v")
fact = A*(Z*W+B*(Z+W)/(2*A))**2+(A/4-B**2/(4*A))*(Z-W)**2
check(curve.subs({E: A/4, Ec: A/4, D: B**2/A-A/2, Bc: B,
                  F: 0, Fc: 0, G: 0}), fact, "factorization")
check(curve.subs({E: 0, Ec: 0, F: -B/2, Fc: -Bc/2, G: 0, D: -A/2}),
      (Z*W-Rational(1, 2))*(A*Z*W+B*Z+Bc*W), "pure cross terms")
cubic = t*(A*t+D)**2
check(expand(cubic+cubic.subs(t, 1-t)).coeff(t, 2), 3*A**2+4*A*D,
      "remaining quartic")
for eta in [1, -1]:
    check(Rational(3, 4)*(1+eta)*(1+Q(1, eta)), 3 if eta == 1 else 0,
          "limit in the last case")

print(f"{count} algebraic identities passed")

hs = {j: sum(Q(1, i) for i in range(1, j + 1)) for j in range(1, 10)}
tail = {j: j - Q(48, 149)*j*h for j, h in hs.items()}
for j in range(1, 9):
    check(tail[j+1]-tail[j], 1-Q(48, 149)*(hs[j]+1), "tail difference")
check(max(tail.values()), Q(197, 149), "joint tail")
check(tail[5], max(tail.values()), "maximizer")
check(tail[5]-3*Q(24, 149), Q(125, 149), "sample cost")
print("selection", max(tail, key=tail.get), max(tail.values()), Q(125, 149))
