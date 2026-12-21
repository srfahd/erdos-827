from fractions import Fraction as Fr
from itertools import combinations, product
from collections import Counter
import math, random

def collinear_free(pts):
    return all((b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0]) != 0 for a, b, c in combinations(pts, 3))

def concyclic_free(pts):
    # group triples by circumcircle (centre, R^2); a repeated circle means 4 concyclic points
    seen = set()
    for a, b, c in combinations(pts, 3):
        ax, ay, bx, by, cx, cy = *a, *b, *c
        dd = 2*(ax*(by-cy) + bx*(cy-ay) + cx*(ay-by))
        ux = Fr((ax*ax+ay*ay)*(by-cy) + (bx*bx+by*by)*(cy-ay) + (cx*cx+cy*cy)*(ay-by), dd)
        uy = Fr((ax*ax+ay*ay)*(cx-bx) + (bx*bx+by*by)*(ax-cx) + (cx*cx+cy*cy)*(bx-ax), dd)
        key = (ux, uy)
        if key in seen: return False
        seen.add(key)
    return True

def stats(pts):
    cnt = Counter()
    for a, b, c in combinations(pts, 3):
        ab = (a[0]-b[0])**2 + (a[1]-b[1])**2
        bc = (b[0]-c[0])**2 + (b[1]-c[1])**2
        ca = (c[0]-a[0])**2 + (c[1]-a[1])**2
        ar2 = ((b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0]))**2
        cnt[Fr(ab*bc*ca, 4*ar2)] += 1
    return len(cnt), sum(v*v for v in cnt.values()), max(cnt.values())

random.seed(5)
allv = [(random.randint(1, 10**6), random.randint(1, 10**6)) for _ in range(7)]
for dim in (3, 4, 5, 6):
    vecs = allv[:dim]
    pts = [(sum(e*v[0] for e, v in zip(ee, vecs)), sum(e*v[1] for e, v in zip(ee, vecs))) for ee in product((0, 1), repeat=dim)]
    n = len(pts)
    gp = collinear_free(pts) and concyclic_free(pts)
    h, en, mx = stats(pts)
    T = math.comb(n, 3)
    print(f"projected cube {{0,1}}^{dim}: n={n} general position={gp} C(n,3)={T} h={h} energy={en} max m_i={mx} "
          f"log_n h={math.log(h)/math.log(n):.3f} log_n energy={math.log(en)/math.log(n):.3f}  [theorem: >= {35/34:.3f}, <= {169/34:.3f}]")
for k in (4, 8, 12, 16):
    params = [Fr(j) for j in range(2, 2+k)]
    pts = [(t, 1/t) for t in params] + [(-t, -1/t) for t in params]
    n = len(pts)
    gp = collinear_free(pts) and concyclic_free(pts)
    h, en, mx = stats(pts)
    print(f"hyperbola xy=1 symmetric: n={n} general position={gp} C(n,3)={math.comb(n,3)} h={h} energy={en} max m_i={mx} "
          f"log_n h={math.log(h)/math.log(n):.3f} log_n energy={math.log(en)/math.log(n):.3f}")
for n in (16, 32, 64):
    pts = [(i, i*i) for i in range(1, n+1)]
    gp = collinear_free(pts) and concyclic_free(pts)
    h, en, mx = stats(pts)
    print(f"parabola: n={n} general position={gp} C(n,3)={math.comb(n,3)} h={h} energy={en} max m_i={mx} "
          f"log_n h={math.log(h)/math.log(n):.3f} log_n energy={math.log(en)/math.log(n):.3f}")
