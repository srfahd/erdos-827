"""Exact interval certificates for trace-candidates.md, Python 3.10+.

Centers are represented by integers scaled by 2*D. Each coordinate has
a certified absolute error bound in these same units. Uncertain tests
are omitted. No floating-point numbers or Python assertions are used.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import isqrt
from random import Random

from cube import check, radius_table, certify_position, distance2, radius2


D = 1 << 160


def disks(points, a, b, u):
    # u = 4 R^2. The two centers are midpoint plus or minus
    # perp(b-a) sqrt(u/|b-a|^2 - 1)/2.
    x, y = points[a]
    v, w = points[b]
    t = u/distance2(points[a], points[b])-1
    if t <= 0:
        return
    root = isqrt(D*D*t.numerator//t.denominator)
    err = max(abs(v-x), abs(w-y))
    for sign in (-1, 1):
        center = ((x+v)*D-sign*(w-y)*root, (y+w)*D+sign*(v-x)*root)
        mask = 0
        for i, (p, q) in enumerate(points):
            if i in (a, b):
                continue
            r = abs(2*D*p-center[0])
            s = abs(2*D*q-center[1])
            upper = (r+err)**2+(s+err)**2
            lower = max(0, r-err)**2+max(0, s-err)**2
            if upper*u.denominator < D*D*u.numerator:
                mask |= 1 << i
            elif lower*u.denominator <= D*D*u.numerator:
                break
        else:
            yield center, err, mask


def crossed(c1, c2, u):
    (x, y), e, _ = c1
    (v, w), f, _ = c2
    r, s = abs(x-v), abs(y-w)
    return (max(r, s) > e+f and
            ((r+e+f)**2+(s+e+f)**2)*u.denominator < 4*D*D*u.numerator)


def candidates():
    rng = Random(827)
    n = 12
    pts = [(rng.randrange(10000), rng.randrange(10000)) for _ in range(n)]
    certify_position(pts)
    table = radius_table(pts)
    check(len(set(table.values())) == len(table), "original ties")
    check(len({distance2(p, q) for p, q in combinations(pts, 2)}) == n*(n-1)//2, "distances")
    total = [0]*n
    triples = 0
    for c in range(n):
        order = sorted(range(n), key=lambda i: distance2(pts[c], pts[i]))
        for a in order[-n//2:]:
            for b in range(n):
                if b in (a, c):
                    continue
                triples += 1
                u = 4*radius2(pts[a], pts[b], pts[c])+F(1, 1 << 60)
                left = list(disks(pts, a, b, u))
                costs = []
                for d in range(n):
                    if d in (a, b, c):
                        continue
                    keep = sum(1 << i for i in range(n) if i not in (a, b, c, d))
                    costs.append(min((((l[2]^r[2]) & keep).bit_count()
                                      for r in disks(pts, c, d, u) for l in left
                                      if crossed(l, r, u)), default=n+1))
                for h in range(n):
                    count = sum(x <= h for x in costs)
                    check(count >= min(h+1, n//4), (a, b, c, h, count))
                    total[h] += count
    print(triples, "ordered starting triples, zero original ties")
    print("Certified numbers of ordered candidates at h=0,1,2", total[:3])


def private_pivots():
    def on_circle(i, offset, t):
        x, y = 200*i*i, 600*i
        return (x+i*(offset+5*(1-t*t)/(1+t*t)), y+i*10*t/(1+t*t))

    pts = []
    pivots = []
    for i in range(1, 5):
        pts.extend([on_circle(i, 0, F(2+i)), on_circle(i, 0, F(9+i)),
                    on_circle(i, 6, F(1, 3+i)), on_circle(i, 6, F(1, 10+i))])
        pivots.append((200*i*i+3*i, 600*i+4*i))
    for i in range(1, 5):
        for off in (0, 6):
            center = 200*i*i+i*off, 600*i
            on = {j for j, p in enumerate(pts) if distance2(center, p) == 25*i*i}
            start = 4*(i-1)+(2 if off else 0)
            check(on == {start, start+1}, "anchors")
            check(all(distance2(center, p) >= 25*i*i for p in pts), "empty trace")
    check(all(v == 1 for v in Counter(radius_table(pts).values()).values()), "rainbow")
    certify_position(pts+pivots)
    table = radius_table(pts+pivots)
    counts = Counter(table.values())
    check({r: m for r, m in counts.items() if m > 1} == {25*i*i: 2 for i in range(1, 5)}, "ties")
    for i, p in enumerate(pivots):
        for j in (4*i, 4*i+2):
            check(radius2(pts[j], pts[j+1], p) == 25*(i+1)**2, "wrong pivot")
    print("16 original points, four new pivots,", len(table), "triangles, four isolated ties")


if __name__ == "__main__":
    candidates()
    private_pivots()
