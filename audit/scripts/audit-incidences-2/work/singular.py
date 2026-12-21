"""Second referee. Singular points of the witness sextic H and the fibre B_H.
Checks: (1) the affine singular locus of H is finite and contains a,b,c,d and p = ab ∩ cd;
(2) among ordered quadruples of real singular points, exactly the 8 symmetric relabelings of
(a,b,c,d) reproduce H up to scale -> B_H is finite (class 'dim B_G = 0').
"""
import itertools
import sympy as sp
from fractions import Fraction as Fr

x, y = sp.symbols('x y')
a, b, c, d = (1, 1), (5, 4), (0, 5), (2, 2)


def Ft(a, b, c, d):
    Q = lambda p: (x-p[0])**2 + (y-p[1])**2
    L = lambda p, q: (q[0]-p[0])*(y-p[1]) - (q[1]-p[1])*(x-p[0])
    l2 = lambda p, q: (p[0]-q[0])**2 + (p[1]-q[1])**2
    return sp.expand(l2(a, b)*Q(a)*Q(b)*L(c, d)**2 - l2(c, d)*Q(c)*Q(d)*L(a, b)**2)

H = Ft(a, b, c, d)
Hx, Hy = sp.diff(H, x), sp.diff(H, y)
# resultant of Hx, Hy w.r.t. y, then gcd with resultant of H, Hx: x-coordinates of singular points
R1 = sp.Poly(sp.resultant(Hx, Hy, y), x)
R2 = sp.Poly(sp.resultant(H, Hx, y), x)
g = sp.gcd(R1, R2)
print('deg res(Hx,Hy)=%d, deg res(H,Hx)=%d, deg gcd=%d' % (R1.degree(), R2.degree(), g.degree()))
assert g.degree() > 0 and not R1.is_zero and not R2.is_zero
sing = set()
for (fac, mult) in sp.factor_list(g.as_expr())[1]:
    fp = sp.Poly(fac, x)
    if fp.degree() == 1:
        x0 = sp.Rational(-fp.all_coeffs()[1], fp.all_coeffs()[0])
        # find y with H=Hx=Hy=0
        gy = sp.gcd(sp.gcd(sp.Poly(H.subs(x, x0), y), sp.Poly(Hx.subs(x, x0), y)), sp.Poly(Hy.subs(x, x0), y))
        for r in sp.roots(gy.as_expr(), y):
            if r.is_rational:
                sing.add((x0, r))
            else:
                print('  non-rational singular y over x0 =', x0, ':', r)
    else:
        print('  non-linear factor of gcd (degree %d): %s  real roots: %d' % (fp.degree(), fac, len(sp.real_roots(fp))))
print('rational affine singular points:', sorted(sing))
p = (sp.Rational(19, 9), sp.Rational(11, 6))
for name, pt in (('a', a), ('b', b), ('c', c), ('d', d), ('p', p)):
    vals = [f.subs({x: pt[0], y: pt[1]}) for f in (H, Hx, Hy)]
    print(name, pt, 'H,Hx,Hy =', vals)
    assert all(v == 0 for v in vals)

# which ordered quadruples of these 5 real singular points reproduce H up to scale?
pts = [a, b, c, d, p]
hits = []
Hp = sp.Poly(H, x, y)
for qd in itertools.permutations(range(5), 4):
    q = [pts[i] for i in qd]
    # validity: no three collinear
    def det3(u, v, w):
        return (v[0]-u[0])*(w[1]-u[1]) - (v[1]-u[1])*(w[0]-u[0])
    if any(det3(q[i], q[j], q[k]) == 0 for i, j, k in itertools.combinations(range(4), 3)):
        continue
    Fq = sp.Poly(Ft(*q), x, y)
    # proportional?
    lam = sp.Rational(Fq.LC(), Hp.LC()) if Fq.monoms()[0] == Hp.monoms()[0] else None
    if lam is not None and (Fq - lam*Hp).is_zero:
        hits.append(qd)
print('ordered quadruples among {a,b,c,d,p} giving the same sextic:', len(hits), hits)
