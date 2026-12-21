# Sanity data: number of distinct circumradii h and 'energy' sum m_i^2 for structured general-position sets
# (exact rational arithmetic).  Purpose: check that known structured sets are far from violating
# h >> n^{35/34} and sum m_i^2 << n^{169/34}.
from fractions import Fraction as Fr
from itertools import combinations, product
from collections import Counter
import math

def general_position(pts):
    n = len(pts)
    for a, b, c in combinations(pts, 3):
        if (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0]) == 0:
            return False
    # no four concyclic (only feasible for small n)
    if n <= 40:
        for a, b, c, d in combinations(pts, 4):
            rows = [(p[0], p[1], p[0]*p[0]+p[1]*p[1], 1) for p in (a, b, c, d)]
            # 4x4 determinant
            def det3(m):
                return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0]) + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))
            det = 0
            for i in range(4):
                minor = [[rows[r][cc] for cc in range(4) if cc != 3] for r in range(4) if r != i]
                det += (-1)**(i+3) * rows[i][3] * det3(minor)
            if det == 0:
                return False
    return True

def stats(pts):
    cnt = Counter()
    for a, b, c in combinations(pts, 3):
        ab = (a[0]-b[0])**2 + (a[1]-b[1])**2
        bc = (b[0]-c[0])**2 + (b[1]-c[1])**2
        ca = (c[0]-a[0])**2 + (c[1]-a[1])**2
        ar2 = ((b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0]))**2   # (2*Area)^2
        cnt[Fr(ab*bc*ca, 4*ar2)] += 1                                  # R^2
    h = len(cnt)
    energy = sum(v*v for v in cnt.values())
    mx = max(cnt.values())
    return h, energy, mx

def lattice(m, vecs):
    pts = []
    for e in product(range(m), repeat=len(vecs)):
        pts.append((sum(ei*v[0] for ei, v in zip(e, vecs)), sum(ei*v[1] for ei, v in zip(e, vecs))))
    return pts

print("family, n, h, energy, max multiplicity, log_n(h), log_n(energy)")
vec3 = [(1, 0), (17, 101), (1009, 257)]
vec2 = [(1, 13), (97, 5)]
vec4 = [(1, 0), (17, 101), (1009, 257), (10007, 30011)]
for name, m, vecs in (("proj Z^3", 2, vec3), ("proj Z^3", 3, vec3), ("proj Z^3", 4, vec3), ("proj Z^4", 2, vec4), ("proj Z^4", 3, vec4)):
    pts = lattice(m, vecs)
    n = len(pts)
    gp = general_position(pts)
    h, en, mx = stats(pts)
    print(f"{name} m={m}: n={n} general_position(checked if n<=40 for circles)={gp} h={h} energy={en} max m_i={mx} "
          f"log_n h={math.log(h)/math.log(n):.3f} log_n energy={math.log(en)/math.log(n):.3f}")
# symmetric points on the rectangular hyperbola xy = 1
for k in (4, 8, 12, 16):
    params = [Fr(j) for j in range(2, 2+k)]
    pts = [(t, 1/t) for t in params] + [(-t, -1/t) for t in params]
    n = len(pts)
    h, en, mx = stats(pts)
    print(f"hyperbola xy=1, symmetric: n={n} h={h} C(n,3)={math.comb(n,3)} energy={en} max m_i={mx} "
          f"log_n h={math.log(h)/math.log(n):.3f} log_n energy={math.log(en)/math.log(n):.3f}")
# parabola
for n in (16, 32, 64):
    pts = [(i, i*i) for i in range(1, n+1)]
    h, en, mx = stats(pts)
    print(f"parabola: n={n} h={h} C(n,3)={math.comb(n,3)} energy={en} max m_i={mx} log_n h={math.log(h)/math.log(n):.3f} log_n energy={math.log(en)/math.log(n):.3f}")
