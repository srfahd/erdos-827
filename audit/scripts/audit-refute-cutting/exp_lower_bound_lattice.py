#!/usr/bin/env python3
"""Hunt (2): lower bounds for the number of cuts needed to make N curves pairwise
2-intersecting, to be compared with the claimed upper bound N^{4/3+eps}.

Lattice family of cubic graphs.  q_j(x) = (x-3j)^3 - (x-3j) has the three roots 3j-1,3j,3j+1.
For the lattice  L = { sum_j n_j q_j },  two members differing by a multiple of q_j share
exactly the three points over 3j-1, 3j, 3j+1, so in each 'bundle' f + Z q_j all members but
one need a cut inside the window [3j-1,3j+1]; windows with different j are disjoint.

 (a) small brute-force instances: exact LP lower bound / greedy upper bound on the cuts;
 (b) the asymptotic count: coefficients (S0,S1,S2,S3) of a lattice cubic are the power sums
     sum n_j (3j)^k; a box |S_k| <= m (3X)^k contains N ~ m^4 X^6 cubics, almost all of which
     have their whole bundle (at least 2 members) in the box for every j <= X.  So
     cuts >= c N X ~ N^{7/6}  (fixed m), well below N^{4/3}.
"""
import itertools, math, sys
import numpy as np
from numpy.polynomial import Polynomial as P
from fractions import Fraction as Q
from lib_cut import X as XX, real_roots, greedy_cuts, lp_lower_bound

def q(j):
    return (XX - 3.0 * j) ** 3 - (XX - 3.0 * j)

def brute(Xn, m):
    js = list(range(1, Xn + 1))
    qs = [q(j) for j in js]
    curves = []
    for n in itertools.product(range(m), repeat=Xn):
        p = P([0.0])
        for c, qq in zip(n, qs):
            p = p + c * qq
        curves.append(p)
    N = len(curves)
    windows = []
    for i in range(N):
        for k in range(i + 1, N):
            r = real_roots(curves[i] - curves[k], -1e3, 1e3, tol=1e-7)
            if r is not None and r.size >= 3:
                windows.append((i, k, float(r[0]), float(r[2])))
    cuts = greedy_cuts(windows, N)
    tot = sum(len(v) for v in cuts.values())
    lb = lp_lower_bound(windows, N, 'total') if len(windows) <= 6000 else float('nan')
    pred = N * Xn * (1 - 1 / m)
    print(f"X={Xn} m={m}: N={N} curves, {len(windows)} pairs with three common points, "
          f"LP lower bound on cuts={lb:.1f}, greedy={tot}, bundle count N*X*(1-1/m)={pred:.0f}; "
          f"N^(7/6)={N ** (7 / 6):.0f}, N^(4/3)={N ** (4 / 3):.0f}")

def asymptotic():
    # exact count of lattice points and of 'bundle incidences' for small boxes, by enumeration
    print("box-lattice family: N = #cubics, cuts >= sum over (cubic, window j) of (1 - 1/bundle size)")
    for Xn, m in [(2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (4, 3), (8, 2)]:
        B = [m * (3 * Xn) ** k for k in range(4)]
        # enumerate reachable power-sum vectors with multiplicities n_j in a small range by DP
        reach = {(0, 0, 0, 0)}
        for j in range(1, Xn + 1):
            t = 3 * j
            new = set()
            for (s0, s1, s2, s3) in reach:
                for nj in range(-m, m + 1):
                    v = (s0 + nj, s1 + nj * t, s2 + nj * t * t, s3 + nj * t ** 3)
                    if all(abs(v[k]) <= B[k] for k in range(4)):
                        new.add(v)
            reach = new
        N = len(reach)
        need = Q(0)
        for j in range(1, Xn + 1):
            t = 3 * j
            seen = set()
            for v in reach:
                if v in seen:
                    continue
                # bundle of v in direction (1,t,t^2,t^3)
                bundle = [v]
                for sgn in (1, -1):
                    w = v
                    while True:
                        w = (w[0] + sgn, w[1] + sgn * t, w[2] + sgn * t * t, w[3] + sgn * t ** 3)
                        if w in reach:
                            bundle.append(w)
                        else:
                            break
                seen.update(bundle)
                need += len(bundle) - 1
        print(f"  X={Xn} m={m}: N={N}, forced cuts >= {need} = N^{math.log(float(need)) / math.log(N):.3f}"
              f"   (7/6={7 / 6:.3f}, 4/3={4 / 3:.3f})")

if __name__ == '__main__':
    brute(2, 3)
    brute(3, 3)
    brute(4, 2)
    brute(4, 3)
    asymptotic()
