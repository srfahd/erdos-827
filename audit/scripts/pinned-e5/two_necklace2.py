"""two_necklace2.py -- angular formulation (no trivial coincident-point solutions).
Inverted picture, pivot = origin.  Point i has polar coordinates (r_i, th_i), r_i > 1.
Its two tangents to the circle of radius c touch it at angles th_i -/+ arccos(c/r_i).
Cycle 1 (0,1,..,N-1), c=1:   th_{i+1} - b_{i+1} = th_i + b_i  (mod 2pi),  b_i = arccos(1/r_i)
Cycle 2 (given permutation), c=c2<1:  th_{next} - b'_{next} = th_cur + b'_cur (mod 2pi), b'_i = arccos(c2/r_i)
2N unknowns (th_1..th_{N-1}, r_0..r_{N-1}, c2), 2N equations.
A general-position solution has two radius classes of size N at the pivot.
usage: two_necklace2.py N tries seed"""
import sys, random, itertools
from mpmath import mp, mpf, findroot, acos, cos, sin, pi, fabs, floor

mp.dps = 30
N = int(sys.argv[1]) if len(sys.argv) > 1 else 7
tries = int(sys.argv[2]) if len(sys.argv) > 2 else 40
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
rnd = random.Random(seed)
TWO_PI = 2 * pi

def wrap(x):
    return x - TWO_PI * floor((x + pi) / TWO_PI)

def random_cycle2(N):
    for _ in range(100000):
        perm = list(range(1, N)); rnd.shuffle(perm); cyc = [0] + perm
        if all((cyc[k] - cyc[(k + 1) % N]) % N not in (1, N - 1) for k in range(N)):
            return cyc
    return None

def unpack(v):
    th = [mpf(0)] + [v[i] for i in range(N - 1)]
    r = [v[N - 1 + i] for i in range(N)]
    return th, r, v[2 * N - 1]

def make_F(cyc2):
    def F(*v):
        th, r, c2 = unpack(v)
        out = []
        b = [acos(1 / ri) for ri in r]
        bp = [acos(c2 / ri) for ri in r]
        for i in range(N):
            j = (i + 1) % N
            out.append(wrap(th[j] - b[j] - th[i] - b[i]))
        for k in range(N):
            i, j = cyc2[k], cyc2[(k + 1) % N]
            out.append(wrap(th[j] - bp[j] - th[i] - bp[i]))
        return out
    return F

def initial():
    w = [rnd.uniform(0.5, 1.5) for _ in range(N)]
    s = sum(w)
    b = [mpf(x) * pi / s for x in w]            # sum of 2 b_i = 2 pi
    r = [1 / cos(x) for x in b]
    th = [mpf(0)]
    for i in range(N - 1):
        th.append(th[-1] + b[i] + b[i + 1])
    return th[1:] + r + [mpf(rnd.uniform(0.15, 0.9))]

def cart(th, r):
    return [(ri * cos(t), ri * sin(t)) for ri, t in zip(r, th)]

def degenerate(pts, tol=mpf(10) ** (-9)):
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

found = 0; conv = 0; kinds = {}
for t in range(tries):
    cyc2 = random_cycle2(N)
    F = make_F(cyc2)
    try:
        sol = findroot(F, initial(), solver="mdnewton", tol=mpf(10) ** (-22), maxsteps=60)
    except Exception as e:
        continue
    v = [sol[i] for i in range(2 * N)]
    th, r, c2 = unpack(v)
    try:
        res = max(fabs(x) for x in F(*v))
    except Exception:
        continue
    if res > mpf(10) ** (-18): continue
    if any((ri.imag != 0 if hasattr(ri, "imag") else False) for ri in r): continue
    if min(r) <= 1 or not (0 < c2 < 1): continue
    conv += 1
    pts = cart(th, r)
    dg = degenerate(pts)
    vals = sorted(((pts[i][0]*pts[j][1]-pts[i][1]*pts[j][0])**2 / ((pts[i][0]-pts[j][0])**2 + (pts[i][1]-pts[j][1])**2))
                  for i in range(N) for j in range(i + 1, N))
    classes = []; cur = 1
    for a, b in zip(vals, vals[1:]):
        if fabs(a - b) < mpf(10) ** (-12) * (1 + fabs(a)): cur += 1
        else: classes.append(cur); cur = 1
    classes.append(cur)
    E = sum(c * c for c in classes)
    kinds[dg] = kinds.get(dg, 0) + 1
    print("N=%d cyc2=%s c2=%s res=%s degenerate=%s E=%d E/N^2=%.3f classes=%s r=%s" % (
        N, cyc2, mp.nstr(c2, 8), mp.nstr(res, 3), dg, E, E / N**2, sorted(classes, reverse=True)[:4],
        ["%.4f" % float(x) for x in sorted(r)]), flush=True)
    if dg is None:
        found += 1
        print("   polar points (r,theta):", [(mp.nstr(a, 18), mp.nstr(b, 18)) for a, b in zip(r, th)], flush=True)
    if found >= 3: break
print("converged real solutions: %d ; by degeneracy type: %s ; general-position solutions: %d" % (conv, kinds, found))
