#!/usr/bin/env python3
"""Second referee: end-to-end exact test of the tangent-label bookkeeping of neighbors.md section 2.

Instance: integer points, polynomial graphs with integer coefficients (parabolas and cubics),
blocks = consecutive triples of integer-abscissa marks.  Two levels of walls H1, H2 in (x,y,p),
deliberately containing (a) a p-free factor that is one of the curves (J-divisor curve),
(b) a factor p - R(x) followed identically by a one-parameter family of the curves
(root-following curves).  The discards are those of the note:
   1. blocks on curves contained in J = 0            (charged to pairs)
   2. blocks whose closed arc meets J = 0
   3. blocks on curves whose lift follows H = 0      (charged to pairs, claim: <= 1 per pair)
   4. blocks whose closed lift meets H = 0
Claims tested (exactly, Sturm sequences):
   A. after the discards, all blocks sharing a pair of marks have the same sector index at
      level 1 and, among those, at level 2  (pair -> unique label, in any position of the triple);
   B. a used pair is contained in at most one root-following block per level;
   C. per curve and level, discards of type 2 and 4 are bounded by the Bezout numbers.
"""
import itertools
import random
import sys
from collections import defaultdict

import sympy as sp

x, y, p = sp.symbols('x y p')
OVERLAP = True


def curve_polys(kind, rng):
    cs = []
    if kind == 'parabola':
        for a, b, c in itertools.product(range(-2, 3), range(-3, 4), range(-4, 5)):
            if a == 0 and b == 0:
                continue
            cs.append(sp.expand(a * x ** 2 + b * x + c))
    else:
        for a, b, c, d in itertools.product(range(-1, 2), range(-1, 2), range(-2, 3), range(-2, 3)):
            if a == 0:
                continue
            cs.append(sp.expand(a * x ** 3 + b * x ** 2 + c * x + d))
    rng.shuffle(cs)
    return cs


def blocks_of(f, xs):
    marks = [(xi, f.subs(x, xi)) for xi in xs]
    out = []
    step = 1 if OVERLAP else 3
    for i in range(0, len(marks) - 2, step):
        out.append(tuple(marks[i:i + 3]))
    return out


def J_of(H):
    """planar projection polynomial: p-free factors * lc_p * disc_p of the rest"""
    fac = sp.factor_list(H)
    H0 = sp.Integer(1)
    H1 = sp.Integer(1)
    for g, e in fac[1]:
        if sp.degree(g, p) == 0:
            H0 *= g
        else:
            H1 *= g          # squarefree part only
    J = H0
    if H1 != 1:
        P1 = sp.Poly(H1, p)
        J = J * P1.LC()
        if P1.degree() >= 2:
            J = J * sp.discriminant(H1, p)
    return sp.expand(H0), sp.expand(H1), sp.expand(J)


def has_root(poly_expr, a, b):
    """exact: does the univariate polynomial (in x) vanish somewhere in [a,b]?  (None if identically 0)"""
    e = sp.expand(poly_expr)
    if e == 0:
        return None
    P = sp.Poly(e, x)
    if P.degree() == 0:
        return False
    return P.count_roots(a, b) > 0


def sector_index(H1, x0, y0, slope):
    q = sp.Poly(sp.expand(H1.subs({x: x0, y: y0})), p)
    if q.degree() <= 0:
        return 0
    return q.count_roots(-sp.oo, slope)


def level(blocks, H, stats, tag):
    """blocks: list of (curve_id, f, block).  Returns list of (curve_id, f, block, label)."""
    H0, H1, J = J_of(H)
    out = []
    by_curve = defaultdict(list)
    for cid, f, blk in blocks:
        by_curve[cid].append((f, blk))
    root_pairs = defaultdict(set)
    for cid, lst in by_curve.items():
        f = lst[0][0]
        fp = sp.diff(f, x)
        Jf = sp.expand(J.subs(y, f))
        Hf = sp.expand(H.subs({y: f, p: fp}))
        if Jf == 0:
            stats[tag + '_Jdivisor_blocks'] += len(lst)
            continue
        follows = (Hf == 0)
        nJ = nH = 0
        for f, blk in lst:
            a, b = blk[0][0], blk[2][0]
            if has_root(Jf, a, b):
                nJ += 1
                continue
            if follows:
                stats[tag + '_root_blocks'] += 1
                for pr in itertools.combinations(blk, 2):
                    root_pairs[pr].add(cid)
                continue
            if has_root(Hf, a, b):
                nH += 1
                continue
            lab = sector_index(H1, blk[0][0], blk[0][1], fp.subs(x, blk[0][0]))
            sgn = sp.sign(Hf.subs(x, blk[0][0]))
            # sanity: sector index is constant along the block (checked at the other two marks)
            for (xm, ym) in blk[1:]:
                assert sector_index(H1, xm, ym, fp.subs(x, xm)) == lab, "index not constant along block"
            out.append((cid, f, blk, (lab, sgn)))
        degJ = sp.Poly(Jf, x).degree()
        degH = sp.Poly(Hf, x).degree() if not follows else 0
        assert nJ <= (3 if OVERLAP else 1) * degJ and nH <= (3 if OVERLAP else 1) * degH   # claim C (Bezout)
        stats[tag + '_J_touch'] += nJ
        stats[tag + '_H_touch'] += nH
    if root_pairs:
        stats[tag + '_max_rootblocks_per_pair'] = max(stats[tag + '_max_rootblocks_per_pair'],
                                                       max(len(v) for v in root_pairs.values()))
    return out


def check_unique(labelled, stats, tag):
    by_pair = defaultdict(set)
    cnt = defaultdict(int)
    for cid, f, blk, lab in labelled:
        for pr in itertools.combinations(blk, 2):
            by_pair[pr].add(lab)
            cnt[pr] += 1
    shared = sum(1 for pr in cnt if cnt[pr] >= 2)
    viol = sum(1 for pr in by_pair if len(by_pair[pr]) > 1)
    stats[tag + '_pairs'] += len(by_pair)
    stats[tag + '_pairs_shared_by_2+_blocks'] += shared
    stats[tag + '_label_violations'] += viol


def main(seed, kind):
    rng = random.Random(seed)
    curves = curve_polys(kind, rng)[:300]
    xs = list(range(-4, 5))
    blocks = []
    for cid, f in enumerate(curves):
        for blk in blocks_of(f, xs):
            blocks.append((cid, f, blk))
    stats = defaultdict(int)
    stats['curves'] = len(curves)
    stats['blocks'] = len(blocks)
    # level 1: contains the curve y = x^2 - 1 as p-free factor, the root p = 2x + 1,
    # and a random quadratic factor in (x,y,p)
    r1 = (rng.randint(-2, 2) * x + rng.randint(-2, 2) * y + rng.randint(1, 2) * p + rng.randint(-3, 3))
    r2 = (p ** 2 + rng.randint(-2, 2) * x * p - y + rng.randint(-3, 3))
    H1 = sp.expand((y - x ** 2 + 1) * (p - 2 * x - 1) * r1 * r2)
    lev1 = level(blocks, H1, stats, 'L1')
    check_unique(lev1, stats, 'L1')
    # level 2: inside each level-1 label, another wall (same wall for all children; the lemma is per wall)
    r3 = (rng.randint(1, 2) * p * y + rng.randint(-2, 2) * x + rng.randint(-2, 2) * p + rng.randint(-3, 3))
    r4 = (p ** 2 - rng.randint(1, 3) * x ** 2 - rng.randint(0, 2) * y - rng.randint(1, 3))
    H2 = sp.expand(r3 * r4 * (p + x - 2))
    groups = defaultdict(list)
    for cid, f, blk, lab in lev1:
        groups[lab].append((cid, f, blk))
    for lab, lst in groups.items():
        lev2 = level(lst, H2, stats, 'L2')
        check_unique(lev2, stats, 'L2')
    print(kind, 'seed', seed, dict(stats))
    assert stats['L1_label_violations'] == 0 and stats['L2_label_violations'] == 0
    assert stats['L1_max_rootblocks_per_pair'] <= 1 and stats['L2_max_rootblocks_per_pair'] <= 1


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    for kind in ('parabola', 'cubic'):
        main(seed, kind)
