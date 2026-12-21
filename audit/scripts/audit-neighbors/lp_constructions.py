#!/usr/bin/env python3
"""Exact LP test of the claimed bound of neighbors.md Theorem 1 against
lower-bound constructions (all quantities are exponents of a large parameter N).

Claimed:  I <~ r + w + (rw)^{2/3} + r^{6/11} w^{9/11} + r^{6s/(17s-18)} w^{1-6/(17s-18)}.
A construction VIOLATES the claim iff its incidence exponent exceeds ALL five terms.
For each construction family we maximise  delta = I - max(terms)  under the
normalisation (exponent of r) = 1, i.e. the LP
     max delta  s.t.  delta <= I - term_i  (i=1..5),  construction constraints.
A positive optimum would be a counterexample; optimum <= 0 means no violation.

Class A  (graphs of sparse polynomials on a grid)
   points  [A] x [B];  curves  y = sum_{j in S} a_j x^j,  a_j in [C_j],  C_j A^j <= B.
   r = AB, w = prod C_j, I ~ w A.   Family dimension |S|.
Class B  (polynomially parametrised rational curves on a grid)
   (x,y) = (sum_{i in S1} p_i t^i, sum_{j in S2} q_j t^j), t in [M], p_i in [E_i], q_j in [F_j],
   E_i M^i <= A, F_j M^j <= B.  Each parametrisation gives M grid points.
   B1: arbitrary supports, w = prod E prod F, I = w M, family dimension <= |S1|+|S2|-1.
   B2: full supports {0..d1},{0..d2}: shifts t -> t+c identify ~M parametrisations,
       w = prod E prod F / M, I = prod E prod F, family dimension d1+d2.
Class C  (curves through k common points + grid; sub-box of class A with shifted support)
   is covered by class A with support {k,...,k+d}.
"""
from fractions import Fraction as F
from itertools import combinations
import sys
from exactlp import lp_max


class LP:
    def __init__(self):
        self.names = []
        self.rows = []
        self.rhs = []

    def var(self, name):
        self.names.append(name)
        return {name: F(1)}

    def le(self, lhs, rhs=0):
        """lhs (dict) <= rhs (dict or number)"""
        if not isinstance(rhs, dict):
            rhs = {'1': F(rhs)}
        d = dict(lhs)
        for k, v in rhs.items():
            d[k] = d.get(k, F(0)) - v
        const = -d.pop('1', F(0))
        self.rows.append(d)
        self.rhs.append(const)

    def solve(self, objective):
        n = len(self.names)
        idx = {nm: i for i, nm in enumerate(self.names)}
        A = []
        for d in self.rows:
            row = [F(0)] * n
            for k, v in d.items():
                row[idx[k]] += v
            A.append(row)
        c = [F(0)] * n
        for k, v in objective.items():
            c[idx[k]] += v
        st, val, x = lp_max(c, A, self.rhs)
        return st, val, (dict(zip(self.names, x)) if x else None)


def add(*ds):
    out = {}
    for d in ds:
        for k, v in d.items():
            out[k] = out.get(k, F(0)) + v
    return out


def mul(c, d):
    return {k: F(c) * v for k, v in d.items()}


def terms(r, w, s):
    return [r, w, mul(F(2, 3), add(r, w)), add(mul(F(6, 11), r), mul(F(9, 11), w)),
            add(mul(F(6 * s, 17 * s - 18), r), mul(1 - F(6, 17 * s - 18), w))]


def finish(lp, I, r, w, s):
    dp = lp.var('dp')
    dm = lp.var('dm')
    delta = add(dp, mul(-1, dm))
    lp.le(r, 1)
    lp.le({'1': F(1)}, r)
    for t in terms(r, w, s):
        lp.le(add(delta, t), I)
    return lp.solve(delta)


def class_A(S, s):
    lp = LP()
    a = lp.var('a')
    b = lp.var('b')
    gs = []
    for j in S:
        g = lp.var('g%d' % j)
        gs.append(g)
        lp.le(add(g, mul(j, a)), b)
    w = add(*gs)
    return finish(lp, add(w, a), add(a, b), w, s)


def class_B(S1, S2, s, quotient):
    lp = LP()
    a = lp.var('a')
    b = lp.var('b')
    m = lp.var('m')
    es = []
    for i in S1:
        e = lp.var('e%d' % i)
        es.append(e)
        lp.le(add(e, mul(i, m)), a)
    fs = []
    for j in S2:
        f = lp.var('f%d' % j)
        fs.append(f)
        lp.le(add(f, mul(j, m)), b)
    tot = add(*(es + fs))
    if quotient:
        w = add(tot, mul(-1, m))
        I = tot
        lp.le(m, tot)
    else:
        w = tot
        I = add(tot, m)
    return finish(lp, I, add(a, b), w, s)


worst = None
count = 0


def record(tag, res):
    global worst, count
    st, opt, arg = res
    count += 1
    assert st == "optimal", (tag, st)
    if worst is None or opt > worst[1]:
        worst = (tag, opt, arg)
    if opt > 0:
        print("VIOLATION", tag, opt, arg)


if __name__ == "__main__":
    maxdeg = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    for size in range(1, maxdeg + 2):
        for S in combinations(range(0, maxdeg + 1), size):
            s0 = max(3, size)
            for s in sorted({s0, s0 + 1, 2 * s0, 5 * s0}):
                record(("A", S, s), class_A(S, s))
    print("class A LPs solved:", count, " largest delta:", worst[1], "at", worst[0])
    print("   argmax", {k: str(v) for k, v in worst[2].items()})
    cA = count
    dmax = min(maxdeg, 5)
    for d1 in range(1, dmax + 1):
        for d2 in range(d1, dmax + 1):
            S1 = tuple(range(d1 + 1))
            S2 = tuple(range(d2 + 1))
            sdim = max(3, d1 + d2)
            for s in (sdim, sdim + 1, 3 * sdim):
                record(("B2", S1, S2, s), class_B(S1, S2, s, True))
            for k1 in range(1, d1 + 2):
                for T1 in combinations(range(d1 + 1), k1):
                    if d1 not in T1:
                        continue
                    for k2 in range(1, d2 + 2):
                        for T2 in combinations(range(d2 + 1), k2):
                            if d2 not in T2:
                                continue
                            init1 = T1 == tuple(range(len(T1)))
                            init2 = T2 == tuple(range(len(T2)))
                            if init1 and init2:
                                # shift-invariant family: parametrisations are over-counted
                                # ~M-fold; this case is exactly class B2 (quotient), skip here
                                continue
                            sdim1 = max(3, len(T1) + len(T2) - 1)
                            record(("B1", T1, T2, sdim1), class_B(T1, T2, sdim1, False))
    print("class B LPs solved:", count - cA)
    print("overall largest delta:", worst[1], "attained by", worst[0])
    print("   argmax", {k: str(v) for k, v in worst[2].items()})
