#!/usr/bin/env python3
"""Parallel bases: the affine comparison curve is a quintic.  Check that it is generically absolutely
irreducible (so the 7-dimensional bounded-multiplicity class really occurs) and count its F_p points."""
import sympy as sp
from sympy import Rational as R
import random, flint

x, y = sp.symbols('x y')
def Q(a): return (x-a[0])**2+(y-a[1])**2
def A(a, b): return (b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0])
def len2(a, b): return (a[0]-b[0])**2+(a[1]-b[1])**2

random.seed(11)
done = 0
while done < 4:
    a = (random.randint(-6, 6), random.randint(-6, 6)); b = (random.randint(-6, 6), random.randint(-6, 6))
    c = (random.randint(-6, 6), random.randint(-6, 6)); lam = random.choice([2, 3, -2])
    e = (c[0]+lam*(b[0]-a[0]), c[1]+lam*(b[1]-a[1]))
    pts = [a, b, c, e]
    if len(set(pts)) < 4:
        continue
    # no three collinear
    bad = False
    for i in range(4):
        for j in range(i+1, 4):
            for k in range(j+1, 4):
                p, q, r = pts[i], pts[j], pts[k]
                if (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]) == 0:
                    bad = True
    if bad:
        continue
    F = sp.expand(Q(a)*Q(b)*A(c, e)**2*len2(a, b)-Q(c)*Q(e)*A(a, b)**2*len2(c, e))
    F = sp.Poly(F, x, y)
    g = sp.gcd_list(F.coeffs())
    F = sp.Poly(F.as_expr()/g, x, y)
    deg = F.total_degree()
    facQ = [(sp.Poly(f, x, y).total_degree(), m) for f, m in sp.factor_list(F.as_expr())[1]]
    out = {"quad": (a, b, c, e), "deg": deg, "factors over Q": facQ}
    if facQ != [(5, 1)]:
        print(out); done += 1; continue
    # F_p test: irreducible over F_p of prime degree 5 with more than one F_p-point => absolutely irreducible mod p
    found = None
    for p in [101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151]:
        ctx = flint.nmod_mpoly_ctx.get(('x', 'y'), p) if hasattr(flint.nmod_mpoly_ctx, 'get') else None
        if ctx is None:
            break
        d = {}
        for (i, j), cf in F.terms():
            v = int(cf) % p
            if v:
                d[(i, j)] = v
        f = ctx.from_dict(d)
        if f.total_degree() != 5:
            continue
        cst, fl = f.factor()
        degs = sorted(int(ff.total_degree()) for ff, m in fl for _ in range(m))
        if degs == [5]:
            cnt = 0
            Fl = sp.lambdify((x, y), F.as_expr(), 'math')
            for xx in range(p):
                for yy in range(p):
                    if int(F.as_expr().subs({x: xx, y: yy})) % p == 0 if False else (sum(int(cf)*pow(xx, i, p)*pow(yy, j, p) for (i, j), cf in F.terms()) % p == 0):
                        cnt += 1
            found = (p, cnt)
            break
    out["irreducible mod p with #F_p points"] = found
    print(out)
    done += 1
