"""Independent exact reference implementation (referee). No code shared with the report."""
from fractions import Fraction as Fr
from itertools import combinations
from collections import defaultdict, Counter


def R2(p, q, r):
    """squared circumradius via side lengths: R^2 = a^2 b^2 c^2 / (16 Area^2); 16 Area^2 = 4*cross^2"""
    a2 = (q[0]-r[0])**2 + (q[1]-r[1])**2
    b2 = (p[0]-r[0])**2 + (p[1]-r[1])**2
    c2 = (p[0]-q[0])**2 + (p[1]-q[1])**2
    cr = (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
    if cr == 0:
        return None
    return Fr(a2*b2*c2) / (4*cr*cr)


def general_position(pts):
    n = len(pts)
    for i, j, k in combinations(range(n), 3):
        p, q, r = pts[i], pts[j], pts[k]
        if (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0]) == 0:
            return False, ("collinear", i, j, k)
    lift = [(p[0], p[1], p[0]*p[0]+p[1]*p[1]) for p in pts]
    for i, j, k, l in combinations(range(n), 4):
        a, b, c, d = lift[i], lift[j], lift[k], lift[l]
        m = [[a[t]-d[t] for t in range(3)], [b[t]-d[t] for t in range(3)], [c[t]-d[t] for t in range(3)]]
        det = (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
               + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))
        if det == 0:
            return False, ("concyclic", i, j, k, l)
    return True, None


def stats(pts):
    """returns dict with PE, E4u, E5u (unordered), Q, class histograms"""
    n = len(pts)
    PE = 0; E4u = 0; E5u = 0
    glob = Counter()
    hist = Counter()
    maxE = 0
    for x in range(n):
        cl = defaultdict(list)
        for a in range(n):
            if a == x: continue
            for b in range(a+1, n):
                if b == x: continue
                r = R2(pts[x], pts[a], pts[b])
                cl[r].append((a, b))
                if x < a:
                    glob[r] += 1
        E = 0
        for r, lst in cl.items():
            m = len(lst); E += m*m; hist[m] += 1
            if m >= 2:
                for (u, v) in combinations(lst, 2):
                    if u[0] in v or u[1] in v: E4u += 1
                    else: E5u += 1
        PE += E; maxE = max(maxE, E)
    Q = sum(v*v for v in glob.values())
    return dict(n=n, PE=PE, E4u=E4u, E5u=E5u, E5ord=8*E5u, Q=Q, distinct=len(glob), hist=dict(hist), maxE=maxE,
                Thist=dict(Counter(glob.values())))
