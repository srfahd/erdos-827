"""Symbolic regression tests of the two-base comparison in pencils.md."""

import sympy as sp

s, t, z, l, k, M, N, A, B = sp.symbols("s t z l k M N A B")
D = A**2-B**2
H = lambda a, b: a**2+2*l*a*b+k*b**2
Q = lambda a, b: H(a, b).subs(k, 1)


def top(p, deg):
    return sp.expand(p.subs({s: s*z, t: t*z})).coeff(z, deg)


def check(p):
    assert sp.cancel(p) == 0


def nonparallel():
    f = s*s*H(s-M-A, t)*H(s-M+A, t)-k*t*t*H(s, t-N-B)*H(s, t-N+B)
    check(top(f, 6)-H(s, t)**2*(s**2-k*t**2))
    q = f.subs(k, 1)
    check(q-s*s*(Q(s-M, t)-A*A)**2+t*t*(Q(s, t-N)-B*B)**2
          -4*(1-l*l)*D*s*s*t*t)
    for sign in [1, -1]:
        check(top(q, 5).subs({s: 1, t: sign})+2*(M-sign*N)*Q(1, sign)**2)
    conic = (s-M)**2-(t-N)**2-A*A+N*N
    target = 4*(1-l*l)*(A*A-M*M)*s*s*t*t
    # Substitute after expanding products in B.
    pn = sp.expand(q).subs(B**2, M**2+N**2-A**2).subs(B**4, (M**2+N**2-A**2)**2)
    check(sp.rem(pn-target, conic, s))
    print("Nonparallel case: leading parts, center and conic remainder passed")


def parallel():
    L = (s*s-A*A)/t+2*l*s+k*t
    R = (s*s-B*B)/(t-1)+2*l*s+k*(t-1)
    delta = L**2-R**2+4*(k-l*l)*D
    check((delta-delta.subs(k, 1))/(k-1)-4*l*s-(k+1)*(2*t-1)-2*D)
    f = sp.cancel(t**2*(t-1)**2*delta)
    check(top(f, 5)+2*t*H(s, t)*(s**2-k*t*t))
    check(f.subs(t, 0)-(s*s-A*A)**2)
    check(f.subs(t, 1)+(s*s-B*B)**2)
    hom = sp.cancel(z**5*f.subs({s: 1/z, t: t/z}))
    poly = sp.Poly(hom, t, z)
    jet = sum(c*t**i*z**j for (i, j), c in poly.terms() if i+j <= 2)
    check(jet+(2*t-z)+4*l*t*(t-z))
    check((L-R).subs(k, 1)*t*(t-1)+s*s-t*t+(1+D)*t-A*A)
    print("Parallel case: line, leading form, restrictions, local expansion and conic passed")


if __name__ == "__main__":
    nonparallel()
    parallel()
