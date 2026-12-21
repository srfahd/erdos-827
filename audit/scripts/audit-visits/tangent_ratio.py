#!/usr/bin/env python3
"""Sanity experiments for the 'two independent evaluations' step of visits.md Lemma 2,
on the actual family of comparison sextics F_{abcd}=Q_a Q_b l_cd^2 - Q_c Q_d l_ab^2.

(1) the parameter map (a,b,c,d) -> [F] has projective rank 8 at random rational points
    (exact arithmetic), so the family really has dimension 8 there (consistent with s=8);
(2) for two tangent forms F1,F2 the ratio F1/F2 restricted to real branches of F=0
    is non-constant and piecewise strictly monotone with few pieces;
(3) for consecutive marks x,y inside one monotone piece the 2x2 determinant
    F1(x)F2(y)-F1(y)F2(x) is non-zero.
No numpy in this venv: sympy (exact) + mpmath (roots) + plain floats.
"""
import random
from fractions import Fraction
import sympy as sp
import mpmath as mp

X, Y = sp.symbols('X Y')
P = sp.symbols('a1 a2 b1 b2 c1 c2 d1 d2')
a1, a2, b1, b2, c1, c2, d1, d2 = P

def Qf(p1, p2):
    return (X-p1)**2 + (Y-p2)**2
def det2(p1, p2, q1, q2):
    return (q1-p1)*(Y-p2) - (q2-p2)*(X-p1)
# cleared denominators: |a-b|^2 |c-d|^2 F
Fsym = sp.expand(Qf(a1, a2)*Qf(b1, b2)*((a1-b1)**2+(a2-b2)**2)*det2(c1, c2, d1, d2)**2
                 - Qf(c1, c2)*Qf(d1, d2)*((c1-d1)**2+(c2-d2)**2)*det2(a1, a2, b1, b2)**2)
mons = [(i, j) for i in range(7) for j in range(7-i)]
Fpoly = sp.Poly(Fsym, X, Y)
coeffs = [Fpoly.coeff_monomial(X**i*Y**j) for (i, j) in mons]
dcoeffs = [[sp.diff(c, p) for p in P] for c in coeffs]      # 28 x 8

def evalpoly(c, x, y):
    return sum(ck * x**i * y**j for ck, (i, j) in zip(c, mons))

random.seed(827)
for trial in range(5):
    pt = [sp.Rational(random.randint(-30, 30), 10) for _ in range(8)]
    sub = dict(zip(P, pt))
    c0 = [sp.Rational(c.subs(sub)) for c in coeffs]
    Jn = [[sp.Rational(e.subs(sub)) for e in row] for row in dcoeffs]
    M = sp.Matrix([[c0[r]] + Jn[r] for r in range(28)])
    rank = M.rank()
    # two tangent forms: random integer combinations of the 8 partials
    comb = [[random.randint(-5, 5) for _ in range(8)] for _ in range(2)]
    f1 = [float(sum(comb[0][k]*Jn[r][k] for k in range(8))) for r in range(28)]
    f2 = [float(sum(comb[1][k]*Jn[r][k] for k in range(8))) for r in range(28)]
    c0f = [float(c) for c in c0]
    # trace real branches on a grid of abscissae
    NX = 3000
    xs = [-6 + 12*k/NX for k in range(NX+1)]
    def yroots(x):
        cy = [0.0]*7
        for ck, (i, j) in zip(c0f, mons):
            cy[j] += ck * x**i
        while len(cy) > 1 and abs(cy[-1]) < 1e-14*max(abs(v) for v in cy):
            cy.pop()
        try:
            r = mp.polyroots(cy[::-1], maxsteps=300, extraprec=80)
        except mp.libmp.libhyper.NoConvergence:
            return None
        return sorted(float(z.real) for z in r if abs(z.imag) < 1e-8*(1+abs(z)))
    prev = None
    branches, cur = [], None
    for x in xs:
        r = yroots(x)
        if r is None:
            continue
        if prev is None or len(r) != len(prev):
            if cur is not None:
                branches.extend(cur)
            cur = [[] for _ in r]
        for k, y in enumerate(r):
            cur[k].append((x, y))
        prev = r
    if cur is not None:
        branches.extend(cur)
    branches = [b for b in branches if len(b) > 60]
    tot_changes, min_det, narcs, ncharged = 0, float('inf'), 0, 0
    for b in branches:
        v1 = [evalpoly(f1, x, y) for x, y in b]
        v2 = [evalpoly(f2, x, y) for x, y in b]
        rho = [p/q if abs(q) > 1e-12 else float('nan') for p, q in zip(v1, v2)]
        d = [rho[k+1]-rho[k] for k in range(len(rho)-1)]
        sg = [1 if t > 0 else -1 for t in d if t == t and t != 0]
        tot_changes += sum(1 for k in range(len(sg)-1) if sg[k] != sg[k+1])
        idx = list(range(10, len(b)-10, 25))
        for i0, i1 in zip(idx, idx[1:]):
            seg = d[i0:i1]
            narcs += 1
            if any(t != t for t in seg) or not (all(t > 0 for t in seg) or all(t < 0 for t in seg)):
                ncharged += 1
                continue
            dd = v1[i0]*v2[i1] - v1[i1]*v2[i0]
            scale = (v1[i0]**2+v2[i0]**2)**.5*(v1[i1]**2+v2[i1]**2)**.5
            min_det = min(min_det, abs(dd)/scale)
    print(f"trial {trial}: exact rank[F|dF]={rank} (9 <=> projective dim 8); branches={len(branches)}; "
          f"sign changes of d(F1/F2) along branches={tot_changes}; arcs={narcs}, touching a cut={ncharged}; "
          f"min normalised |det| over the other arcs={min_det:.2e}")
