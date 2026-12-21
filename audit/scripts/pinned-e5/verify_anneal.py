"""verify_anneal.py -- independent exact check of annealed single-pivot sets:
invert P* about the origin, add the pivot x=0, check general position exactly and recompute E(x)."""
import sys, glob, os
from fractions import Fraction as Fr
from collections import Counter
from e5lib import general_position_exact, R2_exact

here = os.path.dirname(os.path.abspath(__file__))
best = {}
for fn in sorted(glob.glob(os.path.join(here, "out_anneal_*_*.txt"))):
    lines = open(fn).read().splitlines()
    for i in range(0, len(lines) - 1, 2):
        hd = lines[i].split(); N, M, E = int(hd[1]), int(hd[3]), int(hd[5])
        pts = [tuple(int(c) for c in s.split(",")) for s in lines[i + 1].split()[1:]]
        if (N, M) not in best or E > best[(N, M)][0]:
            best[(N, M)] = (E, pts)
for (N, M), (E, pts) in sorted(best.items()):
    inv = [(Fr(0), Fr(0))] + [(Fr(x, x * x + y * y), Fr(y, x * x + y * y)) for x, y in pts]
    gp = general_position_exact(inv) if N <= 24 else ("skipped", None)
    cnt = Counter()
    for a in range(1, N + 1):
        for b in range(a + 1, N + 1):
            cnt[R2_exact(inv[0], inv[a], inv[b])] += 1
    E2 = sum(v * v for v in cnt.values())
    sizes = Counter(cnt.values())
    print("N=%d M=%d annealE=%d recomputedE=%d match=%s GP=%s E/N^2=%.3f class sizes=%s" % (
        N, M, E, E2, E == E2, gp[0], E2 / N ** 2, dict(sorted(sizes.items()))))
