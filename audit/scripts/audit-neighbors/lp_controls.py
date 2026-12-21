#!/usr/bin/env python3
"""Controls for the LP test: (1) a FALSE bound must be detected as violated,
(2) margins of the claimed bound against the densest known construction,
(3) the hypothetical exponent thresholds at which the grid construction would bite."""
from fractions import Fraction as F
from itertools import combinations
import lp_constructions as L
from lp_constructions import LP, add, mul


def finish_with(lp, I, r, w, termlist):
    dp = lp.var('dp')
    dm = lp.var('dm')
    delta = add(dp, mul(-1, dm))
    lp.le(r, 1)
    lp.le({'1': F(1)}, r)
    for t in termlist:
        lp.le(add(delta, t), I)
    return lp.solve(delta)


def class_A_terms(S, termfun):
    lp = LP()
    a = lp.var('a')
    b = lp.var('b')
    gs = []
    for j in S:
        g = lp.var('g%d' % j)
        gs.append(g)
        lp.le(add(g, mul(j, a)), b)
    w = add(*gs)
    r = add(a, b)
    return finish_with(lp, add(w, a), r, w, termfun(r, w))


# (1) false bound: Szemeredi-Trotter shape for parabolas  I <~ r + w + (rw)^{2/3}
st, val, arg = class_A_terms((0, 1, 2), lambda r, w: [r, w, mul(F(2, 3), add(r, w))])
print("control 1 (false ST bound for parabolas): max delta =", val, "(must be > 0)",
      {k: str(v) for k, v in arg.items()})
assert val > 0

# (1b) false bound: claimed shape but with last-term exponent pushed below the grid construction
#      I <~ w (r^s/w)^theta with theta < 2/(s(s+1)) must be violated by the full-support grid
for s in (3, 4, 5, 8):
    theta = F(2, s * (s + 1)) - F(1, 1000)
    st, val, arg = class_A_terms(tuple(range(s)),
                                 lambda r, w: [r, w, add(mul(theta * s, r), mul(1 - theta, w))])
    print("control 1b s=%d theta=2/(s(s+1))-1/1000: max delta = %s (must be > 0)" % (s, val))
    assert val > 0
    theta = F(2, s * (s + 1))
    st, val, arg = class_A_terms(tuple(range(s)),
                                 lambda r, w: [r, w, add(mul(theta * s, r), mul(1 - theta, w))])
    print("            s=%d theta=2/(s(s+1)) exactly: max delta = %s (must be 0)" % (s, val))
    assert val == 0

# (2) margin of the claimed bound in the middle of the nontrivial range: fix w = r^omega
print("margins  (claimed exponent) - (best class-A construction exponent), r = N:")
for s in (3, 4, 5, 6, 8, 12):
    row = []
    for om in (F(1), F(3, 2), F(2), F(s, 2), F(s) - 1):
        if om >= s:
            continue
        best = None
        for size in range(1, s + 1):
            for S in combinations(range(0, s + 2), size):
                lp = LP()
                a = lp.var('a')
                b = lp.var('b')
                gs = []
                for j in S:
                    g = lp.var('g%d' % j)
                    gs.append(g)
                    lp.le(add(g, mul(j, a)), b)
                w = add(*gs)
                r = add(a, b)
                lp.le(r, 1)
                lp.le({'1': F(1)}, r)
                lp.le(w, om)
                lp.le({'1': om}, w)
                st, val, arg = lp.solve(add(w, a))
                if st == "optimal" and (best is None or val > best):
                    best = val
        claimed = max(F(1), om, F(2, 3) * (1 + om), (6 + 9 * om) / 11,
                      F(6 * s, 17 * s - 18) + (1 - F(6, 17 * s - 18)) * om)
        row.append("om=%s: claimed %s, constr %s, gap %s" % (om, claimed, best, claimed - best))
    print(" s=%d  " % s + " | ".join(row))
