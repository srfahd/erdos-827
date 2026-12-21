#!/usr/bin/env python3
"""Class B3: polynomially parametrised curves with FULL supports on a grid, with the
number of distinct curves modelled exactly (up to constants).

(x,y) = (sum_{i<=d1} p_i t^i, sum_{j<=d2} q_j t^j), p_i in [E_i], q_j in [F_j], t in [M],
E_i M^i <= A, F_j M^j <= B, points [A]x[B].
A generic parametrisation in the box (p_i ~ E_i, q_j ~ F_j) has n_C ~ max(1, min_l N^{nu_l})
shifted copies t -> t+c in the box, where the forms are
     nu_{j,i} = (e_j - e_i)/(i-j)  (0<=j<i<=d1)   and   (f_j - f_i)/(i-j)  (0<=j<i<=d2).
Hence   w = (prod boxes)/n_C,   points per curve ~ max(M, n_C),   I = w * max(M, n_C),
family dimension d1+d2.  For each designated minimiser l we solve exact LPs
  (a) nu_l >= 0 minimal:  w = tot - nu_l,  I = w + m
  (b) nu_l >= 0 minimal:  w = tot - nu_l,  I = w + nu_l
  (c) nu_l <= 0:          w = tot,         I = tot + m
and report the largest delta = I - max(claimed terms) (positive = violation)."""
from fractions import Fraction as F
import sys
from lp_constructions import LP, add, mul, finish


def build(d1, d2):
    lp = LP()
    a = lp.var('a')
    b = lp.var('b')
    m = lp.var('m')
    es = []
    for i in range(d1 + 1):
        e = lp.var('e%d' % i)
        es.append(e)
        lp.le(add(e, mul(i, m)), a)
    fs = []
    for j in range(d2 + 1):
        f = lp.var('f%d' % j)
        fs.append(f)
        lp.le(add(f, mul(j, m)), b)
    forms = []
    for j in range(d1 + 1):
        for i in range(j + 1, d1 + 1):
            forms.append(mul(F(1, i - j), add(es[j], mul(-1, es[i]))))
    for j in range(d2 + 1):
        for i in range(j + 1, d2 + 1):
            forms.append(mul(F(1, i - j), add(fs[j], mul(-1, fs[i]))))
    tot = add(*(es + fs))
    return lp, a, b, m, tot, forms


worst = None
count = 0
for d1 in range(1, 5):
    for d2 in range(d1, 6):
        sdim = max(3, d1 + d2)
        for s in (sdim, sdim + 1, 3 * sdim):
            nforms = len(build(d1, d2)[5])
            for l in range(nforms):
                for mode in "abc":
                    lp, a, b, m, tot, forms = build(d1, d2)
                    nu = forms[l]
                    if mode in "ab":
                        lp.le(mul(-1, nu), 0)                 # nu_l >= 0
                        for l2, other in enumerate(forms):
                            if l2 != l:
                                lp.le(nu, other)              # nu_l <= nu_l2
                        w = add(tot, mul(-1, nu))
                        I = add(w, m) if mode == "a" else add(w, nu)
                    else:
                        lp.le(nu, 0)                          # nu_l <= 0
                        w = tot
                        I = add(tot, m)
                    st, val, arg = finish(lp, I, add(a, b), w, s)
                    count += 1
                    if st != "optimal":
                        continue
                    if worst is None or val > worst[1]:
                        worst = ((d1, d2, s, l, mode), val, arg)
                    if val > 0:
                        print("VIOLATION", (d1, d2, s, l, mode), val, {k: str(v) for k, v in arg.items()})
print("class B3 LPs solved:", count)
print("largest delta:", worst[1], "at", worst[0])
print("argmax:", {k: str(v) for k, v in worst[2].items()})
