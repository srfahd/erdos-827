#!/usr/bin/env python3
"""Wall clause of Theorem 1 and section 1 of cutting.md on a non-linear multi-branch wall.

Wall:  H(s,t) = 108 s^2 - (t+2)(t-4)^2   (nodal cubic in the (y',y'')-plane), which is the
second-order ODE of the two-parameter family  w_{a,b}(x) = phi(x-a)+b,  phi = x^4-x^2.
Any two members can meet three times, a member and an off-wall quartic can meet 3-4 times.

Candidate cut rule (depends on one graph and on H only):
  wall graph w_{a,b}:   a + {0, +-1/sqrt6, +-1/sqrt2}       (critical / inflection points)
  any graph g:          wall points (H(j^2 g)=0) and the points where g' in {0, +-s*},
                        s* = 4/(3 sqrt6)   (cells of the cylindrical decomposition in s)
We then list every triple of consecutive common points of two graphs that is NOT stabbed by
a cut of either graph and whose two pieces are (wall, wall), (wall, off-wall) or
(off-wall, off-wall with different sign of H).  Theorem 1 + cutting.md section 1 predict that a
bounded rule exists; the slope first integral predicts that this particular rule already works."""
import math, sys
import numpy as np
from numpy.polynomial import Polynomial as P
from lib_cut import X, real_roots

rng = np.random.default_rng(12345)
phi = P([0, 0, -1.0, 0, 1.0])
SSTAR = 4.0 / (3.0 * math.sqrt(6.0))

def Hpoly(p):
    s, t = p.deriv(), p.deriv(2)
    return 108.0 * s * s - (t + 2.0) * (t - 4.0) * (t - 4.0)

def cuts_for(p, lo, hi, wall_center=None):
    c = []
    if wall_center is None:
        r = real_roots(Hpoly(p), lo, hi)
        c.extend([] if r is None else r.tolist())
    else:
        a = wall_center
        c.extend([a, a - 1 / math.sqrt(6), a + 1 / math.sqrt(6), a - 1 / math.sqrt(2), a + 1 / math.sqrt(2)])
    s = p.deriv()
    for v in (0.0, SSTAR, -SSTAR):
        r = real_roots(s - v, lo, hi)
        if r is not None:
            c.extend(r.tolist())
    return np.sort(np.array(c))

def experiment(nw, ng, eps, lo=-6.0, hi=6.0):
    walls, offs = [], []
    for _ in range(nw):
        a, b = rng.uniform(-1.5, 1.5), rng.normal() * 0.3
        walls.append((phi(X - a) + b, a))
    for _ in range(ng):
        a, b = rng.uniform(-1.5, 1.5), rng.normal() * 0.3
        pert = P(rng.normal(size=5) / np.array([1, 1, 2, 6, 24.0]))
        if eps == 0.0:
            walls.append((phi(X - a) + b, a))
        else:
            offs.append((phi(X - a) + b + eps * pert, None))
    allc = walls + offs
    cuts = [cuts_for(p, lo, hi, wc) for p, wc in allc]
    forced = []
    for p, wc in allc:
        r = np.array([]) if wc is not None else real_roots(Hpoly(p), lo, hi)
        forced.append(np.array([]) if r is None else r)
    stats = dict(triples=0, relevant=0, unstabbed=0, natural_cut_needed=0)
    worst = []
    n = len(allc)
    for i in range(n):
        for j in range(i + 1, n):
            pi, wi = allc[i]
            pj, wj = allc[j]
            r = real_roots(pi - pj, lo, hi)
            if r is None or r.size < 3:
                continue
            for k in range(r.size - 2):
                x1, x3 = r[k], r[k + 2]
                if x3 - x1 < 1e-7:
                    continue
                stats['triples'] += 1
                # forced wall points inside -> pieces are separated anyway
                if any(np.any((f >= x1) & (f <= x3)) for f in (forced[i], forced[j])):
                    continue
                xm = 0.5 * (r[k] + r[k + 1])
                kind_i = 'wall' if wi is not None else int(np.sign(Hpoly(pi)(xm)))
                kind_j = 'wall' if wj is not None else int(np.sign(Hpoly(pj)(xm)))
                if kind_i != 'wall' and kind_j != 'wall' and kind_i == kind_j:
                    continue          # same sign of H: possibly same component, no claim
                stats['relevant'] += 1
                stab = np.any((cuts[i] >= x1) & (cuts[i] <= x3)) or np.any((cuts[j] >= x1) & (cuts[j] <= x3))
                stats['natural_cut_needed'] += 1
                if not stab:
                    stats['unstabbed'] += 1
                    worst.append((i, j, x1, x3, kind_i, kind_j))
    return stats, worst

if __name__ == '__main__':
    for eps in (0.0, 0.02, 0.2, 1.0):
        for nw, ng in ((60, 60), (120, 120)):
            st, worst = experiment(nw, ng, eps)
            print(f"eps={eps:5.2f} walls={nw} offwall={ng}: triples of consecutive common points={st['triples']}, "
                  f"triples that must be cut (no wall point inside, different labels)={st['relevant']}, "
                  f"NOT stabbed by the 1-graph rule={st['unstabbed']}")
            for w in worst[:5]:
                print("    unstabbed example:", w)
            sys.stdout.flush()
