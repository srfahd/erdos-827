#!/usr/bin/env python3
"""Second referee: independent check of the CONCLUSION of cutting.md section 1 in a
special case where it can be proved by hand.

Wall H(s,t)=0 = image of x -> (phi'(x), phi''(x)).  Wall graphs = all translates
y = phi(x-a)+b.  Claim (provable by a first-order comparison in the (s,t)-plane):
after cutting every translate at the inflection points of phi and at the preimages of
the self-intersections (nodes) of the plane curve (phi',phi''), two pieces of distinct
translates share at most two points.

Here phi = x^5-5x^3+4x.  Nodes: phi'(x)=phi'(x'), phi''(x)=phi''(x'), x!=x'  <=>
x'=-x, x^2=3/2 (computed below with a resultant), which are inflection points anyway.
"""
import random
import sympy as sp
from flint import fmpq_poly, fmpq

x, xp, a, b = sp.symbols('x xp a b')
phi = x**5 - 5*x**3 + 4*x
d1 = sp.diff(phi, x)
d2 = sp.diff(phi, x, 2)

# nodes of (phi', phi'')
e1 = sp.cancel((d1 - d1.subs(x, xp)) / (x - xp))
e2 = sp.cancel((d2 - d2.subs(x, xp)) / (x - xp))
res = sp.factor(sp.resultant(e1, e2, xp))
print("resultant for node preimages:", res)
node_x = sorted(set(r for r in sp.real_roots(sp.Poly(res, x))))
print("real node preimage candidates:", node_x)
infl = sorted(sp.real_roots(sp.Poly(d2, x)))
print("inflection points:", infl)
cuts = sorted(set([float(v) for v in infl] + [float(v) for v in node_x]))
print("cut abscissae (relative to the translate):", cuts)


def piece(u):
    k = 0
    for c in cuts:
        if u > c:
            k += 1
    return k


def real_roots_of_difference(av, bv):
    # phi(x-a)+b-phi(x) as an exact rational polynomial in x
    expr = sp.Poly(sp.expand(phi.subs(x, x - av) + bv - phi), x)
    coeffs = [fmpq(int(c.p), int(c.q)) for c in reversed(expr.all_coeffs())]
    P = fmpq_poly(coeffs)
    out = []
    for r, m in P.complex_roots():
        if r.imag.contains(0) and abs(float(r.imag.mid())) < 1e-12:
            out.extend([float(r.real.mid())] * m)
    return sorted(out)


def run(cutset, trials, seed):
    global cuts
    cuts = cutset
    rng = random.Random(seed)
    worst = 0
    witness = None
    three_root_cases = 0
    for _ in range(trials):
        av = sp.Rational(rng.randint(-4000, 4000), 1000)
        if av == 0:
            continue
        bv = sp.Rational(rng.randint(-12000, 12000), 1000)
        roots = real_roots_of_difference(av, bv)
        if len(roots) >= 3:
            three_root_cases += 1
        count = {}
        for r in roots:
            key = (piece(r), piece(r - float(av)))
            count[key] = count.get(key, 0) + 1
        m = max(count.values()) if count else 0
        if m > worst:
            worst = m
            witness = (av, bv, roots)
    return worst, witness, three_root_cases


full = sorted(set([float(v) for v in infl] + [float(v) for v in node_x]))
w, wit, n3 = run(full, 6000, 1)
print("cuts at inflections+nodes: max common points of two pieces =", w,
      "| translates with >=3 common points in total:", n3)
assert w <= 2
# control: with no cuts at all the same sample must contain violations
w0, wit0, _ = run([], 6000, 1)
print("control without cuts: max =", w0, "witness (a,b,roots):", wit0)
assert w0 >= 3
# control: cutting only at the critical points of phi (not at inflections)
crit = sorted(float(v) for v in sp.real_roots(sp.Poly(d1, x)))
w1, wit1, _ = run(crit, 6000, 1)
print("control with cuts only at critical points", crit, ": max =", w1, "witness:", wit1)
