#!/usr/bin/env python3
"""Second referee: independent test of the two-evaluation step of Lemma 2
on the comparison-sextic family (no numpy; sympy + mpmath only).

For a curve F_theta=0 and tangent forms F1,F2 (derivatives in parameter directions),
g = F1/F2 restricted to a real x-graph.  Claims under test:
  (a) the family has projective dimension 8 at a random point (rank of [F, dF/dtheta_i] = 9);
  (b) F does not divide F2 nor the numerator N of dg/dx along the curve (exact resultants),
      so the number of cut points is finite and bounded by Bezout;
  (c) inside a piece between consecutive cuts g is strictly monotone, hence no two points of a
      piece form a rank-deficient pair for span{F1,F2};
  (d) for the full 8-dimensional tangent space, random same-piece pairs have rank 2.
"""
import random, math
import sympy as sp
import mpmath as mp

x, y = sp.symbols('x y')
pars = sp.symbols('a1 a2 b1 b2 c1 c2 d1 d2')
A1, A2, B1, B2, C1, C2, D1, D2 = pars

def Qf(p1, p2):
    return (x-p1)**2 + (y-p2)**2

def L(p1, p2, q1, q2):
    return (q1-p1)*(y-p2) - (q2-p2)*(x-p1)

def n2(p1, p2, q1, q2):
    return (p1-q1)**2 + (p2-q2)**2

Fsym = sp.expand(Qf(A1, A2)*Qf(B1, B2)*L(C1, C2, D1, D2)**2*n2(A1, A2, B1, B2)
                 - Qf(C1, C2)*Qf(D1, D2)*L(A1, A2, B1, B2)**2*n2(C1, C2, D1, D2))
dF = [sp.diff(Fsym, p) for p in pars]
monos = [(i, j) for i in range(7) for j in range(7-i)]

def coeffvec(e):
    P = sp.Poly(e, x, y)
    d = {m: c for m, c in P.terms()}
    return [d.get(m, 0) for m in monos]

def real_roots_in_y(coeff_funcs, xv):
    cs = [float(cf(xv)) for cf in coeff_funcs]
    while cs and abs(cs[0]) < 1e-12*max(1.0, max(abs(c) for c in cs)):
        cs = cs[1:]
    if len(cs) < 2:
        return None
    try:
        rts = mp.polyroots(cs, maxsteps=200, extraprec=60)
    except mp.libmp.libhyper.NoConvergence:
        return None
    return sorted(float(r.real) for r in rts if abs(r.imag) < 1e-8*(1+abs(r)))

rng = random.Random(20261221)
for trial in range(2):
    vals = {p: sp.Rational(rng.randint(-9, 9), rng.randint(1, 4)) for p in pars}
    F = sp.expand(Fsym.subs(vals))
    G = [sp.expand(g.subs(vals)) for g in dF]
    M = sp.Matrix([coeffvec(F)] + [coeffvec(g) for g in G])
    rk = M.rank()
    print(f"trial {trial}: anchors {[str(vals[p]) for p in pars]}  rank[F,dF] = {rk} (expect 9)", flush=True)
    assert rk == 9
    c1 = [rng.randint(-5, 5) for _ in pars]
    c2 = [rng.randint(-5, 5) for _ in pars]
    F1 = sp.expand(sum(c*g for c, g in zip(c1, G)))
    F2 = sp.expand(sum(c*g for c, g in zip(c2, G)))
    Fx, Fy = sp.diff(F, x), sp.diff(F, y)
    N = sp.expand((sp.diff(F1, x)*F2 - F1*sp.diff(F2, x))*Fy - (sp.diff(F1, y)*F2 - F1*sp.diff(F2, y))*Fx)
    degN = sp.Poly(N, x, y).total_degree()
    # exact: F does not divide F2 or N.  Evaluate at a rational abscissa and take a univariate gcd.
    x0 = sp.Rational(7, 3)
    Fu = sp.Poly(F.subs(x, x0), y); Nu = sp.Poly(N.subs(x, x0), y); F2u = sp.Poly(F2.subs(x, x0), y)
    assert Fu.degree() == 6
    gN = sp.gcd(Fu, Nu); g2 = sp.gcd(Fu, F2u)
    assert gN.degree() == 0 and g2.degree() == 0
    print(f"   deg N = {degN} (<= 5e-2 = 28); gcd(F,N)=gcd(F,F2)=1 on the line x=7/3 -> F does not divide N or F2", flush=True)
    fF = sp.lambdify((x, y), F, 'math')
    f1 = sp.lambdify((x, y), F1, 'math'); f2 = sp.lambdify((x, y), F2, 'math')
    fN = sp.lambdify((x, y), N, 'math')
    Py = sp.Poly(F, y)
    coeff_funcs = [sp.lambdify(x, c, 'math') for c in Py.all_coeffs()]
    allG = [sp.lambdify((x, y), g, 'math') for g in G]
    # exceptional abscissae: real roots of the leading coefficient and of the y-discriminant
    disc = sp.Poly(sp.discriminant(F, y), x)
    lead = sp.Poly(Py.all_coeffs()[0], x)
    exc = set()
    for pol in (disc, lead):
        if pol.degree() > 0:
            for r in pol.nroots(n=30, maxsteps=500):
                if abs(sp.im(r)) < 1e-12:
                    exc.add(float(sp.re(r)))
    exc = sorted(e for e in exc if -10.0 < e < 10.0)
    print(f"   exceptional abscissae in (-10,10): {len(exc)} (disc degree {disc.degree()})", flush=True)
    bounds = [-10.0] + exc + [10.0]
    cuts = 0
    pieces = []
    for lo, hi in zip(bounds, bounds[1:]):
        if hi - lo < 1e-6:
            continue
        nloc = max(40, int(400*(hi-lo)))
        xs = [lo + (hi-lo)*(i+0.5)/nloc for i in range(nloc)]
        prev = None
        cur = {}
        for xv in xs:
            real = real_roots_in_y(coeff_funcs, xv)
            if real is None:
                continue
            if prev is None:
                cur = {k: [] for k in range(len(real))}
            elif len(real) != len(prev[1]):
                # should not happen inside an interval free of exceptional abscissae
                print("   WARNING: root count changed inside a regular interval at x=", xv)
                for k in cur: pieces.append(cur[k])
                cur = {k: [] for k in range(len(real))}
                prev = None
            if prev is not None:
                for k, yv in enumerate(real):
                    if prev[2][k]*fN(xv, yv) < 0 or prev[3][k]*f2(xv, yv) < 0:
                        cuts += 1
                        pieces.append(cur[k]); cur[k] = []
            for k, yv in enumerate(real):
                v2 = f2(xv, yv)
                if v2 != 0.0:
                    cur[k].append((xv, yv, f1(xv, yv)/v2))
            prev = (xv, real, [fN(xv, yv) for yv in real], [f2(xv, yv) for yv in real])
        for k in cur: pieces.append(cur[k])
    cur = {}
    for k in cur: pieces.append(cur[k])
    pieces = [p for p in pieces if len(p) >= 8]
    bad = 0; tested = 0; rankdef = 0
    for p in pieces:
        gs = [t[2] for t in p]
        dg = [b-a for a, b in zip(gs, gs[1:])]
        core = dg[2:-2]
        if core and not (all(v > 0 for v in core) or all(v < 0 for v in core)):
            bad += 1
        for _ in range(20):
            i, j = sorted(rng.sample(range(len(p)), 2))
            vi = [g(p[i][0], p[i][1]) for g in allG]
            vj = [g(p[j][0], p[j][1]) for g in allG]
            ni = math.sqrt(sum(v*v for v in vi)); nj = math.sqrt(sum(v*v for v in vj))
            dot = sum(a*b for a, b in zip(vi, vj))
            sin2 = 1.0 - (dot/(ni*nj))**2 if ni > 0 and nj > 0 else 0.0
            tested += 1
            if sin2 < 1e-12:
                rankdef += 1
    print(f"   graph pieces: {len(pieces)}, cut events (sign changes of N or F2 along graphs): {cuts} (Bezout bound 6*28+36)", flush=True)
    print(f"   pieces where g is not monotone in the interior: {bad} (expect 0)")
    print(f"   rank-deficient same-piece pairs for the full tangent space: {rankdef} of {tested} (expect 0)", flush=True)
    assert bad == 0 and rankdef == 0
print("tangent2: all checks passed")
