#!/usr/bin/env python3
"""Shared tools for the counterexample hunt against Theorem 1 of triples.md
(three-point comparison theorem) and the cutting theorem of cutting.md.

Graphs are polynomial graphs y = p(x) on a closed x-interval (regular branches of
absolutely irreducible curves y - p(x) = 0).  A wall is a list of polynomial factors
H_1,...,H_r in (x,y,s,t);  H = prod H_k.  Two points of jet space with different sign
vectors (sign H_1,...,sign H_r) lie in different connected components of {H != 0}
(the converse may fail, so we only ever use the rigorous direction).

A 'bad window' for a pair (f,g) is an interval [x1,x3] spanned by three consecutive
common points x1<x2<x3 such that neither f nor g meets the wall for x in [x1,x3] and the
sign vectors of f and g differ there.  By Theorem 1 every bad window must contain a cut
of f or a cut of g, and the cuts of a graph may depend only on that graph and on H.
"""
import numpy as np
from numpy.polynomial import Polynomial as P

X = P([0.0, 1.0])
TOL_IM = 1e-9
LP_MAX_WINDOWS = 4000


def real_roots(poly, lo, hi, tol=TOL_IM):
    c = np.array(poly.coef, dtype=float)
    scale = np.max(np.abs(c)) if c.size else 0.0
    if scale == 0.0:
        return None  # identically zero
    c = np.trim_zeros(c / scale, 'b')
    # drop numerically-zero leading coefficients
    while c.size > 1 and abs(c[-1]) < 1e-14:
        c = c[:-1]
    if c.size <= 1:
        return np.array([])
    r = np.roots(c[::-1])
    r = r[np.abs(r.imag) < tol * (1 + np.abs(r.real))].real
    r = r[(r >= lo) & (r <= hi)]
    return np.sort(r)


def wall_data(p, H, lo, hi):
    """forced cuts (all real points where some factor vanishes on the graph) and a
    function giving the sign vector at an abscissa."""
    y, s, t = p, p.deriv(), p.deriv(2)
    comps = H(X, y, s, t)
    forced = []
    for h in comps:
        r = real_roots(h, lo, hi)
        if r is None:      # graph lies in this factor of the wall
            return None
        forced.extend(r.tolist())
    forced = np.sort(np.array(forced))

    def label(x):
        return tuple(int(np.sign(h(x))) for h in comps)
    return forced, label


def bad_windows(curves, H, lo, hi, pairs=None):
    """curves: list of Polynomial.  returns list of (i, j, x1, x3)."""
    data = [wall_data(p, H, lo, hi) for p in curves]
    out = []
    n = len(curves)
    it = pairs if pairs is not None else ((i, j) for i in range(n) for j in range(i + 1, n))
    for i, j in it:
        if data[i] is None or data[j] is None:
            continue
        d = curves[i] - curves[j]
        r = real_roots(d, lo, hi)
        if r is None or r.size < 3:
            continue
        fi, li = data[i]
        fj, lj = data[j]
        for k in range(r.size - 2):
            x1, x3 = r[k], r[k + 2]
            if x3 - x1 < 1e-7:
                continue
            if np.any((fi >= x1) & (fi <= x3)) or np.any((fj >= x1) & (fj <= x3)):
                continue
            xm = 0.5 * (r[k] + r[k + 1])
            if li(xm) != lj(xm):
                out.append((i, j, float(x1), float(x3)))
    return out


def piercing_number(intervals):
    """minimum number of points stabbing all closed intervals (= max disjoint subfamily)."""
    if not intervals:
        return 0, []
    iv = sorted(intervals, key=lambda ab: ab[1])
    pts = []
    last = -np.inf
    for a, b in iv:
        if a > last:
            last = b
            pts.append(b)
    return len(pts), pts


def greedy_cuts(windows, ncurves):
    """Greedy hitting set: repeatedly pick the (curve, point) stabbing most unstabbed
    windows.  Returns cuts per curve (an upper bound on what is needed)."""
    from collections import defaultdict
    W = len(windows)
    alive = [True] * W
    by_curve = defaultdict(list)
    for idx, (i, j, a, b) in enumerate(windows):
        by_curve[i].append(idx)
        by_curve[j].append(idx)

    def best_for(c):
        live = [k for k in by_curve[c] if alive[k]]
        if not live:
            return (0, None, [])
        ev = sorted([(windows[k][2], 0) for k in live] + [(windows[k][3], 1) for k in live])
        depth = best = 0
        bestx = None
        for x, typ in ev:
            if typ == 0:
                depth += 1
                if depth > best:
                    best, bestx = depth, x
            else:
                depth -= 1
        cover = [k for k in live if windows[k][2] <= bestx <= windows[k][3]]
        return (len(cover), bestx, cover)

    best = {c: best_for(c) for c in by_curve}
    cuts = {c: [] for c in range(ncurves)}
    remaining = W
    while remaining:
        c = max(best, key=lambda q: best[q][0])
        cnt, x, cover = best[c]
        cuts[c].append(x)
        touched = {c}
        for k in cover:
            alive[k] = False
            touched.add(windows[k][0])
            touched.add(windows[k][1])
        remaining -= cnt
        for q in touched:
            best[q] = best_for(q)
    return cuts


def lp_lower_bound(windows, ncurves, objective='total'):
    """LP relaxation of the hitting-set problem.  Valid lower bound on the minimum total
    number of cuts ('total') or on the minimum over cut-systems of the maximum number of
    cuts on one curve ('max')."""
    from scipy.optimize import linprog
    from scipy.sparse import lil_matrix
    cand = {}
    for (i, j, a, b) in windows:
        cand.setdefault(i, set()).add(b)
        cand.setdefault(j, set()).add(b)
    index = {}
    for c, pts in cand.items():
        for p_ in sorted(pts):
            index[(c, p_)] = len(index)
    nv = len(index)
    extra = 1 if objective == 'max' else 0
    A = lil_matrix((len(windows) + (ncurves if extra else 0), nv + extra))
    bvec = np.zeros(len(windows) + (ncurves if extra else 0))
    pts_sorted = {c: np.array(sorted(pts)) for c, pts in cand.items()}
    for r, (i, j, a, b) in enumerate(windows):
        for c in (i, j):
            ps = pts_sorted[c]
            for p_ in ps[(ps >= a) & (ps <= b)]:
                A[r, index[(c, p_)]] = -1.0
        bvec[r] = -1.0
    cost = np.ones(nv + extra)
    if extra:
        cost[:] = 0.0
        cost[-1] = 1.0
        for c in range(ncurves):
            row = len(windows) + c
            for p_ in pts_sorted.get(c, []):
                A[row, index[(c, p_)]] = 1.0
            A[row, nv] = -1.0
    res = linprog(cost, A_ub=A.tocsr(), b_ub=bvec, bounds=[(0, None)] * (nv + extra), method='highs')
    return res.fun if res.status == 0 else float('nan')


def summarize(windows, ncurves, tag=''):
    if not windows:
        print(f"{tag}: no bad windows")
        return None
    cuts = greedy_cuts(windows, ncurves)
    tot = sum(len(v) for v in cuts.values())
    mx = max(len(v) for v in cuts.values())
    if len(windows) <= LP_MAX_WINDOWS:
        lb_tot = lp_lower_bound(windows, ncurves, 'total')
        lb_max = lp_lower_bound(windows, ncurves, 'max')
    else:
        lb_tot = lb_max = float('nan')
    npairs = len(set((w[0], w[1]) for w in windows))
    print(f"{tag}: curves={ncurves} bad_windows={len(windows)} bad_pairs={npairs} "
          f"greedy_total_cuts={tot} greedy_max_per_curve={mx} "
          f"LP_lower_total={lb_tot:.2f} LP_lower_max_per_curve={lb_max:.2f}")
    return dict(n=ncurves, windows=len(windows), pairs=npairs, greedy_total=tot,
                greedy_max=mx, lp_total=lb_tot, lp_max=lb_max)
