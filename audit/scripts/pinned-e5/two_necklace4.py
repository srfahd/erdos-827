"""two_necklace3.py -- global numerical search for single-pivot 'two-necklace' configurations.
Inverted picture, pivot = origin O.  N tangent lines of the unit circle at angles phi_0<...<phi_{N-1};
p_i = L_i ^ L_{i+1}  (so the N chords p_{i-1}p_i lie on the tangent lines: one full radius class, size N).
Second Hamiltonian cycle cyc2 (edge-disjoint from the first): require all N chords p_a p_b, (a,b) in cyc2,
to be at the same distance c2 from O  ->  N-1 equations in the N-1 free gaps.
Pure-float Levenberg-Marquardt from many random starts; solutions are classified as
'concyclic' (all |p_i| equal up to tolerance) / 'degenerate' (other GP violation) / 'GP'.
usage: two_necklace3.py N starts seed [all|random] """
import sys, math, random, itertools

N = int(sys.argv[1]) if len(sys.argv) > 1 else 6
STARTS = int(sys.argv[2]) if len(sys.argv) > 2 else 300
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
rnd = random.Random(seed)

def points(phi):
    # phi: N tangent angles (phi[0]=0), arbitrary; p_i = L_i ^ L_{i+1}
    pts = []
    for i in range(N):
        a = phi[i]; b = phi[(i + 1) % N]
        d = (b - a) / 2; m = (a + b) / 2
        c = math.cos(d)
        if abs(c) < 1e-9: return None
        pts.append((math.cos(m) / c, math.sin(m) / c))
    return pts

def D(p, q):
    cr = p[0] * q[1] - p[1] * q[0]
    return cr * cr / ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)

def residual(x, edges):
    # x: N-1 free gaps; last gap = 2pi - sum
    g = [0.0] + list(x)
    pts = points(g)
    if pts is None: return None
    for a, b in edges:
        if (pts[a][0] - pts[b][0]) ** 2 + (pts[a][1] - pts[b][1]) ** 2 < 1e-18: return None
    vals = [D(pts[a], pts[b]) for a, b in edges]
    mean = sum(vals) / len(vals)
    return [v - mean for v in vals[:-1]], g, pts, mean

def solve_lin(A, b):
    n = len(b); M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        piv = max(range(c, n), key=lambda r: abs(M[r][c]))
        if abs(M[piv][c]) < 1e-300: return None
        M[c], M[piv] = M[piv], M[c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            for k in range(c, n + 1): M[r][k] -= f * M[c][k]
    x = [0.0] * n
    for r in range(n - 1, -1, -1):
        x[r] = (M[r][n] - sum(M[r][k] * x[k] for k in range(r + 1, n))) / M[r][r]
    return x

def lm(x, edges, iters=200):
    lam = 1e-3
    res = residual(x, edges)
    if res is None: return None
    f = res[0]; cost = sum(v * v for v in f)
    n = len(x)
    for it in range(iters):
        if cost < 1e-26: break
        J = [[0.0] * n for _ in range(n)]
        h = 1e-7
        for j in range(n):
            xp = x[:]; xp[j] += h
            rp = residual(xp, edges)
            if rp is None: return None
            for i in range(n): J[i][j] = (rp[0][i] - f[i]) / h
        JTJ = [[sum(J[k][i] * J[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
        JTf = [sum(J[k][i] * f[k] for k in range(n)) for i in range(n)]
        improved = False
        for _ in range(12):
            A = [[JTJ[i][j] + (lam * (JTJ[i][i] + 1e-12) if i == j else 0.0) for j in range(n)] for i in range(n)]
            dx = solve_lin(A, [-v for v in JTf])
            if dx is None: lam *= 10; continue
            xn = [x[i] + dx[i] for i in range(n)]
            rn = residual(xn, edges)
            if rn is not None:
                cn = sum(v * v for v in rn[0])
                if cn < cost:
                    x, f, cost = xn, rn[0], cn; lam = max(lam / 5, 1e-12); improved = True; break
            lam *= 10
        if not improved: break
    return x, cost

def classify(pts, tol=1e-6):
    rr = [p[0] ** 2 + p[1] ** 2 for p in pts]
    if max(rr) - min(rr) < tol: return "concyclic-about-pivot"
    n = len(pts)
    for i in range(n):
        for j in range(i + 1, n):
            if abs(pts[i][0] - pts[j][0]) + abs(pts[i][1] - pts[j][1]) < tol: return "coincident"
            if abs(pts[i][0] * pts[j][1] - pts[i][1] * pts[j][0]) < tol: return "pair collinear with pivot"
    for i, j, k in itertools.combinations(range(n), 3):
        a, b, c = pts[i], pts[j], pts[k]
        if abs((b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])) < tol: return "three collinear"
        na, nb, nc = a[0]**2+a[1]**2, b[0]**2+b[1]**2, c[0]**2+c[1]**2
        if abs(a[0]*(b[1]*nc-c[1]*nb) - a[1]*(b[0]*nc-c[0]*nb) + na*(b[0]*c[1]-b[1]*c[0])) < tol: return "three on circle through pivot"
    for q in itertools.combinations(range(n), 4):
        a, b, c, d = [pts[i] for i in q]
        rows = [(p[0]-d[0], p[1]-d[1], (p[0]-d[0])**2 + (p[1]-d[1])**2) for p in (a, b, c)]
        (a1,a2,a3),(b1,b2,b3),(c1,c2,c3) = rows
        if abs(a1*(b2*c3-b3*c2) - a2*(b1*c3-b3*c1) + a3*(b1*c2-b2*c1)) < tol: return "four concyclic"
    return "GP"

def cycles2(N):
    """all Hamiltonian cycles on Z_N edge-disjoint from (0,1,..,N-1), up to reversal"""
    out = []
    for perm in itertools.permutations(range(1, N)):
        if perm[0] > perm[-1]: continue
        cyc = (0,) + perm
        if all((cyc[k] - cyc[(k + 1) % N]) % N not in (1, N - 1) for k in range(N)):
            out.append(cyc)
    return out

mode = sys.argv[4] if len(sys.argv) > 4 else ("all" if N <= 7 else "random")
if mode == "all":
    cyc_list = cycles2(N)
else:
    cyc_list = []
    while len(cyc_list) < 40:
        perm = list(range(1, N)); rnd.shuffle(perm); cyc = [0] + perm
        if all((cyc[k] - cyc[(k + 1) % N]) % N not in (1, N - 1) for k in range(N)): cyc_list.append(tuple(cyc))
print("N=%d: %d second-cycle types, %d random starts each" % (N, len(cyc_list), STARTS), flush=True)
summary = {}
gp_examples = []
for cyc in cyc_list:
    edges = [(cyc[k], cyc[(k + 1) % N]) for k in range(N)]
    sols = {}
    for s in range(STARTS):
        g = [rnd.uniform(0, 2 * math.pi) for _ in range(N - 1)]
        out = lm(g, edges)
        if out is None: continue
        x, cost = out
        if cost > 1e-22: continue
        res = residual(x, edges)
        if res is None: continue
        _, gg, pts, mean = res
        kind = classify(pts)
        key = (kind, tuple(sorted(round(math.hypot(*p), 5) for p in pts)))
        if key not in sols:
            sols[key] = (kind, gg, pts, mean)
    kinds = {}
    for (kind, _), val in sols.items():
        kinds[kind] = kinds.get(kind, 0) + 1
        summary[kind] = summary.get(kind, 0) + 1
        if kind == "GP":
            gp_examples.append((cyc, val))
    if kinds:
        print("cyc2=%s distinct solutions by type: %s" % (cyc, kinds), flush=True)
print("TOTAL distinct solutions by type:", summary)
for cyc, (kind, gg, pts, mean) in gp_examples[:5]:
    vals = sorted(D(pts[i], pts[j]) for i in range(N) for j in range(i + 1, N))
    classes = []; cur = 1
    for a, b in zip(vals, vals[1:]):
        if abs(a - b) < 1e-9 * (1 + abs(a)): cur += 1
        else: classes.append(cur); cur = 1
    classes.append(cur)
    E = sum(c * c for c in classes)
    print("GP example: cyc2=%s c2^2=%.12f gaps=%s E=%d E/N^2=%.3f classes=%s |p|=%s" % (
        cyc, mean, ["%.9f" % (v % (2 * math.pi)) for v in gg], E, E / N ** 2, sorted(classes, reverse=True)[:5],
        ["%.5f" % math.hypot(*p) for p in pts]))
