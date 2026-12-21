"""two_necklace.py -- numerical search (mpmath Newton) for single-pivot configurations with TWO full radius classes.
Inverted picture (pivot = origin): N points p_0..p_{N-1}; a pair {p,q} has 1/(2R)^2 = (p x q)^2/|p-q|^2.
We ask for two Hamiltonian cycles C1 (consecutive indices) and C2 (given permutation) such that all N chords of C1
are tangent to the circle of radius 1 and all N chords of C2 are tangent to the circle of radius c2 (unknown).
Unknowns: p_0=(x0,0), p_1..p_{N-1} (2 each), c2  -> 2N unknowns ; equations: 2N.
A solution with the points in general position gives E(x) >= 2 N^2 + (C(N,2)-2N) at the pivot.
usage: two_necklace.py N tries seed"""
import sys, random, itertools
from mpmath import mp, mpf, matrix, findroot, sqrt, cos, sin, pi, fabs

mp.dps = 30
N = int(sys.argv[1]) if len(sys.argv) > 1 else 7
tries = int(sys.argv[2]) if len(sys.argv) > 2 else 40
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
rnd = random.Random(seed)

def random_cycle2(N):
    # random Hamiltonian cycle edge-disjoint from the cycle (0,1,...,N-1)
    for _ in range(100000):
        perm = list(range(1, N)); rnd.shuffle(perm); cyc = [0] + perm
        ok = True
        for k in range(N):
            a, b = cyc[k], cyc[(k + 1) % N]
            if (a - b) % N in (1, N - 1): ok = False; break
        if ok: return cyc
    return None

def unpack(v):
    pts = [(v[0], mpf(0))]
    for i in range(1, N):
        pts.append((v[2 * i - 1], v[2 * i]))
    return pts, v[2 * N - 1]

def make_F(cyc2):
    def F(*v):
        pts, c2 = unpack(v)
        out = []
        for i in range(N):
            p, q = pts[i], pts[(i + 1) % N]
            cr = p[0] * q[1] - p[1] * q[0]
            out.append(cr * cr - ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2))
        for k in range(N):
            p, q = pts[cyc2[k]], pts[cyc2[(k + 1) % N]]
            cr = p[0] * q[1] - p[1] * q[0]
            out.append(cr * cr - c2 * c2 * ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2))
        return out
    return F

def initial():
    # tangent polygon of the unit circle at random increasing angles, rotated so that p_0 is on the x-axis
    ang = sorted(rnd.uniform(0, 2 * 3.141592653589793) for _ in range(N))
    pts = []
    for i in range(N):
        a, b = ang[i], ang[(i + 1) % N]
        # intersection of tangents at angles a,b: (cos((a+b)/2), sin((a+b)/2))/cos((b-a)/2)
        d = (b - a) / 2 if i < N - 1 else (b + 2 * 3.141592653589793 - a) / 2
        m = a + d
        pts.append((cos(m) / cos(d), sin(m) / cos(d)))
    # rotate so p_0 on positive x-axis
    from mpmath import atan2
    t = atan2(pts[0][1], pts[0][0])
    rot = [(p[0] * cos(t) + p[1] * sin(t), -p[0] * sin(t) + p[1] * cos(t)) for p in pts]
    v = [rot[0][0]]
    for i in range(1, N): v += [rot[i][0], rot[i][1]]
    v.append(mpf(rnd.uniform(0.2, 0.9)))
    return v

def degenerate(pts, tol=mpf(10) ** (-8)):
    n = len(pts)
    for i in range(n):
        for j in range(i + 1, n):
            if fabs(pts[i][0] - pts[j][0]) + fabs(pts[i][1] - pts[j][1]) < tol: return "coincident points"
            if fabs(pts[i][0] * pts[j][1] - pts[i][1] * pts[j][0]) < tol: return "two points collinear with pivot"
    for i, j, k in itertools.combinations(range(n), 3):
        a, b, c = pts[i], pts[j], pts[k]
        if fabs((b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])) < tol: return "three collinear"
        na, nb, nc = a[0]**2+a[1]**2, b[0]**2+b[1]**2, c[0]**2+c[1]**2
        d3 = a[0]*(b[1]*nc-c[1]*nb) - a[1]*(b[0]*nc-c[0]*nb) + na*(b[0]*c[1]-b[1]*c[0])
        if fabs(d3) < tol: return "three on a circle through pivot"
    for q in itertools.combinations(range(n), 4):
        a, b, c, d = [pts[i] for i in q]
        rows = [(p[0]-d[0], p[1]-d[1], (p[0]-d[0])**2 + (p[1]-d[1])**2) for p in (a, b, c)]
        (a1,a2,a3),(b1,b2,b3),(c1,c2,c3) = rows
        if fabs(a1*(b2*c3-b3*c2) - a2*(b1*c3-b3*c1) + a3*(b1*c2-b2*c1)) < tol: return "four concyclic"
    return None

found = 0
for t in range(tries):
    cyc2 = random_cycle2(N)
    F = make_F(cyc2)
    try:
        sol = findroot(F, initial(), solver="mdnewton", tol=mpf(10) ** (-22), maxsteps=80)
    except Exception as e:
        continue
    v = [sol[i] for i in range(2 * N)]
    pts, c2 = unpack(v)
    res = max(fabs(x) for x in F(*v))
    if res > mpf(10) ** (-18) or fabs(c2) < mpf(10) ** (-6) or fabs(fabs(c2) - 1) < mpf(10) ** (-6): continue
    dg = degenerate(pts)
    # energy at the pivot (numerical classes with tolerance)
    vals = sorted(((pts[i][0]*pts[j][1]-pts[i][1]*pts[j][0])**2 / ((pts[i][0]-pts[j][0])**2 + (pts[i][1]-pts[j][1])**2))
                  for i in range(N) for j in range(i + 1, N))
    classes = []; cur = 1
    for a, b in zip(vals, vals[1:]):
        if fabs(a - b) < mpf(10) ** (-12) * (1 + fabs(a)): cur += 1
        else: classes.append(cur); cur = 1
    classes.append(cur)
    E = sum(c * c for c in classes)
    radii2 = sorted(float(p[0]**2 + p[1]**2) for p in pts)
    print("N=%d cyc2=%s c2=%s residual=%s degenerate=%s  E=%d  E/N^2=%.3f  class sizes=%s  |p|^2=%s" % (
        N, cyc2, mp.nstr(fabs(c2), 8), mp.nstr(res, 3), dg, E, E / N**2, sorted(classes, reverse=True)[:4],
        ["%.3f" % r for r in radii2]), flush=True)
    if dg is None:
        found += 1
        print("   points:", [(mp.nstr(p[0], 15), mp.nstr(p[1], 15)) for p in pts], flush=True)
    if found >= 3: break
print("general-position two-necklace solutions found:", found)
