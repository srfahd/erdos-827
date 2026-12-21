"""Second referee. Independent floating-point check of the 'equal base lengths' locus:
if |ab| = |cd| then F splits into two circular cubics, K = Im[(z-a)(z-d) conj((z-b)(z-c))] being one;
the same cubic K is a component of F for a ONE-parameter family of other quadruples
(a',b',c',d') = (root of P-lam Q, root of P-mu Q, other root of P-mu Q, other root of P-lam Q),
with mu tied to lam by the length condition |a'b'| = |c'd'|.
This tests the middle row of the table of incidences.md (dim B_G = 1, family dimension 6).
"""
import cmath, math, random

rnd = random.Random(2026)


def F(q, X):
    a, b, c, d = q
    def Qf(p):
        return abs(X - p)**2
    def l(p, r):  # signed distance to line pr
        u = (r - p)/abs(r - p)
        return ((X - p)*u.conjugate()).imag
    return Qf(a)*Qf(b)*l(c, d)**2 - Qf(c)*Qf(d)*l(a, b)**2


def roots2(p2, p1, p0):
    disc = cmath.sqrt(p1*p1 - 4*p2*p0)
    return (-p1 + disc)/(2*p2), (-p1 - disc)/(2*p2)


def pencil_roots(q, lam):
    a, b, c, d = q
    # P = (z-a)(z-d), Q = (z-b)(z-c); P - lam Q = 0
    return roots2(1 - lam, -(a + d) + lam*(b + c), a*d - lam*b*c)


def K(q, z):
    a, b, c, d = q
    return ((z - a)*(z - d)*((z - b)*(z - c)).conjugate()).imag

# base quadruple with |ab| = |cd|
a = complex(0.3, -0.2); b = complex(1.7, 0.9)
c = complex(-0.8, 1.1)
ang = 2.1
d = c + abs(b - a)*cmath.exp(1j*ang)
q0 = (a, b, c, d)
print('|ab|, |cd| =', abs(a - b), abs(c - d))

# sample points on K through the pencil
pts = []
for _ in range(40):
    lam = rnd.uniform(-5, 5)
    pts.extend(pencil_roots(q0, lam))
scale = max(abs(F(q0, X + 0.37)) for X in pts)  # typical size off the curve
print('max |K| on pencil points      :', max(abs(K(q0, X)) for X in pts))
print('max |F_q0| on pencil points   :', max(abs(F(q0, X)) for X in pts), ' (typical off-curve size %.3g)' % scale)

# other members of the fibre: choose lam, solve for mu
def defect(lam, mu, swap):
    r1 = pencil_roots(q0, lam); r2 = pencil_roots(q0, mu)
    a1, d1 = r1
    b1, c1 = r2 if not swap else r2[::-1]
    return abs(a1 - b1) - abs(c1 - d1), (a1, b1, c1, d1)

found = 0
for lam in (0.37, -1.3, 2.2, 0.05, -4.0, 7.5):
    for swap in (False, True):
        # scan mu for sign changes of the length defect
        grid = [(-30 + 60*i/6000) for i in range(6001)]
        prev = None
        for mu in grid:
            if abs(mu - lam) < 1e-6 or abs(mu - 1) < 1e-3:
                prev = None; continue
            try:
                val, _ = defect(lam, mu, swap)
            except ZeroDivisionError:
                prev = None; continue
            if prev is not None and prev[1]*val < 0 and abs(prev[1]) < 5 and abs(val) < 5:
                lo, hi = prev[0], mu
                flo = prev[1]
                for _ in range(200):
                    mid = (lo + hi)/2
                    fm, _ = defect(lam, mid, swap)
                    if flo*fm <= 0:
                        hi = mid
                    else:
                        lo, flo = mid, fm
                mu0 = (lo + hi)/2
                val0, q1 = defect(lam, mu0, swap)
                if abs(val0) < 1e-9:   # genuine root (not a branch jump of the square root)
                    onK = max(abs(F(q1, X)) for X in pts)
                    typ = max(abs(F(q1, X + 0.37)) for X in pts)
                    found += 1
                    print('lam=%6.2f mu=%10.6f swap=%d: |a\'b\'|-|c\'d\'|=%.1e  max|F_q\'| on K = %.2e (off-curve %.2e)'
                          % (lam, mu0, swap, val0, onK, typ))
            prev = (mu, val)
print('members of the fibre found:', found)
# negative control: generic (lam, mu) violating the length condition
_, qbad = defect(0.37, -2.0, False)
print('control (length condition violated): max|F| on K = %.3e' % max(abs(F(qbad, X)) for X in pts))
