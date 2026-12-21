"""Second referee: exact small-case test of the qualitative chain
   (no Sidon k-subset upstairs)  =>  (after a generic linear projection: general position and every k-subset
   contains two distinct triangles with equal circumradius).
Examples: {0,1}^4 (k=8, gives n_8 >= 17) and a thin shell of Z^3 / Z^4 points.  All arithmetic exact."""
from fractions import Fraction as Q
from itertools import combinations, product
import random

random.seed(827)


def project(points, rows):
    return [tuple(sum(r[i] * p[i] for i in range(len(p))) for r in rows) for p in points]


def general_position(P):
    n = len(P)
    for a, b, c in combinations(range(n), 3):
        (x1, y1), (x2, y2), (x3, y3) = P[a], P[b], P[c]
        if (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1) == 0:
            return False, ('collinear', a, b, c)
    for q in combinations(range(n), 4):
        M = [[P[i][0], P[i][1], P[i][0] ** 2 + P[i][1] ** 2, 1] for i in q]
        # 4x4 determinant (integers)
        def det3(m):
            return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                    + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
        d = 0
        for j in range(4):
            minor = [[M[i][c] for c in range(4) if c != j] for i in range(1, 4)]
            d += (-1) ** j * M[0][j] * det3(minor)
        if d == 0:
            return False, ('concyclic',) + q
    return True, None


def circumradius_sq(p, q, r):
    a2 = (q[0] - r[0]) ** 2 + (q[1] - r[1]) ** 2
    b2 = (p[0] - r[0]) ** 2 + (p[1] - r[1]) ** 2
    c2 = (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
    area2 = (q[0] - p[0]) * (r[1] - p[1]) - (r[0] - p[0]) * (q[1] - p[1])  # twice the signed area
    return Q(a2 * b2 * c2, 4 * area2 * area2)


def is_sidon(S):
    seen = set()
    for x in S:
        for y in S:
            if x != y:
                d = tuple(a - b for a, b in zip(x, y))
                if d in seen:
                    return False
                seen.add(d)
    return True


def max_sidon(points, limit):
    """largest Sidon subset size (simple DFS with difference bookkeeping), capped search."""
    best = 0
    pts = list(points)
    n = len(pts)

    def rec(start, chosen, diffs):
        nonlocal best
        best = max(best, len(chosen))
        if len(chosen) + (n - start) <= best:
            return
        for i in range(start, n):
            x = pts[i]
            new = set()
            ok = True
            for y in chosen:
                d1 = tuple(a - b for a, b in zip(x, y))
                d2 = tuple(-a for a in d1)
                if d1 in diffs or d2 in diffs or d1 in new or d2 in new:
                    ok = False
                    break
                new.add(d1)
                new.add(d2)
            if ok:
                rec(i + 1, chosen + [x], diffs | new)
    rec(0, [], set())
    return best


def analyse(name, pts, k, do_all_subsets=True):
    dim = len(pts[0])
    while True:
        rows = [[random.randint(-40, 40) for _ in range(dim)] for _ in range(2)]
        P = project(pts, rows)
        if len(set(P)) == len(P) and general_position(P)[0]:
            break
    ms = max_sidon(pts, k)
    R2 = {}
    for t in combinations(range(len(P)), 3):
        R2[t] = circumradius_sq(P[t[0]], P[t[1]], P[t[2]])
    # every non-Sidon quadruple gives two equal circumradii downstairs
    bad_quads = 0
    quads = 0
    for q in combinations(range(len(pts)), 4):
        if not is_sidon([pts[i] for i in q]):
            quads += 1
            vals = [R2[t] for t in combinations(q, 3)]
            if len(set(vals)) == len(vals):
                bad_quads += 1
    rainbow = None
    if do_all_subsets:
        rainbow = 0
        for S in combinations(range(len(P)), k):
            vals = [R2[t] for t in combinations(S, 3)]
            if len(set(vals)) == len(vals):
                rainbow += 1
    print(f'{name}: {len(pts)} points in R^{dim}, projection rows {rows}: general position OK; '
          f'max Sidon subset = {ms}; non-Sidon quadruples {quads}, of which without equal radii: {bad_quads}; '
          f'k={k}: number of k-subsets with all circumradii distinct = {rainbow}')


cube = list(product((0, 1), repeat=4))
analyse('{0,1}^4', cube, 8)
shell3 = [p for p in product(range(-3, 4), repeat=3) if sum(c * c for c in p) in (9,)]
analyse('Z^3 sphere |x|^2=9', shell3, 12, do_all_subsets=False)
shell4 = [p for p in product(range(-2, 3), repeat=4) if sum(c * c for c in p) == 4 and (p[0] + 2 * p[1] + 3 * p[2]) % 2 == 0]
analyse('Z^4 sphere |x|^2=4, sublattice', shell4, 9, do_all_subsets=len(shell4) <= 20)
