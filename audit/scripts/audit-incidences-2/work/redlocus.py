"""Second referee. Structure of the reducible locus of the comparison sextic, exact over Q via FLINT.
Purpose: (i) confirm generic irreducibility (the proof needs only one witness),
(ii) see which special loci produce proper divisors, as a sanity check on the dimension table.
"""
import random, sys
from collections import Counter
from flint import fmpz_mpoly_ctx, Ordering

ctx = fmpz_mpoly_ctx.get(['x', 'y'], Ordering.deglex)
x, y = ctx.gens()


def Q(p):
    return (x - p[0])**2 + (y - p[1])**2


def L(p, q):  # unnormalised line form through p,q
    return (q[0]-p[0])*(y - p[1]) - (q[1]-p[1])*(x - p[0])


def len2(p, q):
    return (p[0]-q[0])**2 + (p[1]-q[1])**2


def Ft(a, b, c, d):
    return len2(a, b)*Q(a)*Q(b)*L(c, d)**2 - len2(c, d)*Q(c)*Q(d)*L(a, b)**2


def det3(p, q, r):
    return (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])


def concyclic(a, b, c, d):
    rows = [[p[0], p[1], p[0]**2+p[1]**2, 1] for p in (a, b, c, d)]
    # 4x4 determinant
    def det(m):
        if len(m) == 1:
            return m[0][0]
        s = 0
        for j in range(len(m)):
            minor = [row[:j]+row[j+1:] for row in m[1:]]
            s += (-1)**j * m[0][j] * det(minor)
        return s
    return det(rows) == 0


def classify(a, b, c, d):
    tags = []
    if (b[0]-a[0])*(d[1]-c[1]) - (b[1]-a[1])*(d[0]-c[0]) == 0:
        tags.append('parallel')
    if len2(a, b) == len2(c, d):
        tags.append('equal-length')
    if concyclic(a, b, c, d):
        tags.append('concyclic')
    return tuple(tags)


def valid(a, b, c, d):
    pts = (a, b, c, d)
    if len(set(pts)) < 4:
        return False
    for i in range(4):
        for j in range(i+1, 4):
            for k in range(j+1, 4):
                if det3(pts[i], pts[j], pts[k]) == 0:
                    return False
    return True


def degs(F):
    cont, facs = F.factor()
    return tuple(sorted(f.total_degree() for f, e in facs for _ in range(e)))


def main(N=20000, box=7, seed=12345):
    rnd = random.Random(seed)
    stats = Counter()
    unexplained = []
    n = 0
    while n < N:
        pts = [(rnd.randint(-box, box), rnd.randint(-box, box)) for _ in range(4)]
        if not valid(*pts):
            continue
        n += 1
        F = Ft(*pts)
        assert not F.is_zero()
        dg = degs(F)
        tags = classify(*pts)
        stats[(tags, dg)] += 1
        if dg != (6,) and not tags:
            unexplained.append((pts, dg))
        if dg == (6,) and tags:
            pass
    for k in sorted(stats, key=lambda k: (k[0], k[1])):
        print(k, stats[k])
    print('reducible (over Q) with none of the three tags:', len(unexplained))
    for u in unexplained[:20]:
        print('   ', u)

if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    box = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    main(N, box)
