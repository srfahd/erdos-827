"""Referee: high-precision re-derivation of the 'classes N and N-2 in general position' single-pivot examples."""
import sys, itertools
from mpmath import mp, mpf, cos, sin, pi, findroot, matrix, sqrt

mp.dps = 50


def points(phi):
    N = len(phi); pts = []
    for i in range(N):
        a = phi[i]; b = phi[(i+1) % N]
        d = (b-a)/2; m = (a+b)/2
        pts.append((cos(m)/cos(d), sin(m)/cos(d)))     # intersection of tangent lines at angles a and b
    return pts


def dist2(p, q):   # squared distance from the origin to the line pq
    cr = p[0]*q[1] - p[1]*q[0]
    return cr*cr/((p[0]-q[0])**2 + (p[1]-q[1])**2)


def run(N, drop=2):
    cyc = [(2*k) % N for k in range(N)]
    edges = [(cyc[k], cyc[(k+1) % N]) for k in range(N)][:N-drop]
    pert = [mpf('0.05'), mpf('-0.03'), mpf('0.02')][:drop]
    fixed = [2*pi*(i+1)/N + pert[i] for i in range(drop)]

    def F(*x):
        phi = [mpf(0)] + fixed + list(x)
        pts = points(phi)
        vals = [dist2(pts[a], pts[b]) for a, b in edges]
        return [vals[i] - vals[-1] for i in range(len(vals)-1)]

    x0 = [2*pi*i/N for i in range(drop+1, N)]
    sol = findroot(F, x0, tol=mpf(10)**(-40), maxsteps=200)
    phi = [mpf(0)] + fixed + list(sol)
    pts = points(phi)
    res = max(abs(v) for v in F(*sol))
    # classes of chord distances
    vals = sorted(dist2(pts[i], pts[j]) for i in range(N) for j in range(i+1, N))
    classes = []; cur = 1; gaps = []
    for a, b in zip(vals, vals[1:]):
        if abs(a-b) < mpf(10)**(-30): cur += 1
        else: classes.append(cur); cur = 1; gaps.append(abs(a-b))
    classes.append(cur)
    E = sum(c*c for c in classes)
    # original configuration: invert, add pivot O
    orig = [(mpf(0), mpf(0))] + [(p[0]/(p[0]**2+p[1]**2), p[1]/(p[0]**2+p[1]**2)) for p in pts]
    # normalised degeneracy measures
    def coll(a, b, c):
        cr = (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
        sc = sqrt(((b[0]-a[0])**2+(b[1]-a[1])**2)*((c[0]-a[0])**2+(c[1]-a[1])**2))
        return abs(cr)/sc
    def conc(a, b, c, d):
        rows = [(p[0]-d[0], p[1]-d[1], (p[0]-d[0])**2+(p[1]-d[1])**2) for p in (a, b, c)]
        (a1, a2, a3), (b1, b2, b3), (c1, c2, c3) = rows
        return abs(a1*(b2*c3-b3*c2) - a2*(b1*c3-b3*c1) + a3*(b1*c2-b2*c1))
    mc = min(coll(*[orig[i] for i in t]) for t in itertools.combinations(range(N+1), 3))
    m4 = min(conc(*[orig[i] for i in q]) for q in itertools.combinations(range(N+1), 4))
    mind = min((orig[i][0]-orig[j][0])**2 + (orig[i][1]-orig[j][1])**2 for i in range(N+1) for j in range(i+1, N+1))
    print("N=%d drop=%d residual=%s classes(top)=%s E=%d E/N^2=%.3f | min class gap=%s | min collinearity=%s min concyclicity det=%s min dist^2=%s" % (
        N, drop, mp.nstr(res, 3), sorted(classes, reverse=True)[:4], E, E/N**2, mp.nstr(min(gaps), 3),
        mp.nstr(mc, 3), mp.nstr(m4, 3), mp.nstr(mind, 3)), flush=True)
    return pts


for N in (7, 9, 11, 13):
    run(N, 2)
for N in (7, 9):
    run(N, 1)
