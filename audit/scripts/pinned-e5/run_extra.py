"""run_extra.py -- extra structured families + check of the 4-point-conflict lemma."""
import random, time
from fractions import Fraction as Fr
from e5lib import analyze, fmt, R2_exact
import families as F

# ---- (1) extra families ----
def hyp_signed(expsigns, q=Fr(3, 2)):
    pts = []
    for k, e in expsigns:
        t = e * Fr(q) ** k
        pts.append((t, 1 / t))
    return pts

mp = 40
ortho = [(-k, -1) for k in range(1, mp + 1)] + [(k, +1) for k in range(mp + 1, 3 * mp + 1)]   # orthocentric-closed
two_hyp = F.hyp_geo(40, Fr(3, 2)) + F.hyp_x2y2([Fr(5, 3) ** k for k in range(1, 41)])       # two concentric rectangular hyperbolas
two_hyp_shift = F.hyp_geo(40, Fr(3, 2)) + [(x + 7, y - 3) for (x, y) in F.hyp_geo(40, Fr(5, 3))]  # two hyperbolas, different centres
jobs = [
    ("hyp orthocentric-closed (single signs)", hyp_signed(ortho)),
    ("two concentric antipodal rect. hyperbolas", two_hyp),
    ("two antipodal rect. hyperbolas, different centres", two_hyp_shift),
    ("antipodal hyp + 40 random integer points", F.hyp_geo(40, Fr(3, 2)) + F.random_int(40, box=50, seed=5)),
]
for name, pts in jobs:
    pts = list(dict.fromkeys(pts))
    t0 = time.time()
    d = analyze(pts, tag="extra")
    print("%-50s %s  [%.1fs]" % (name, fmt(d), time.time() - t0), flush=True)

# ---- (2) lemma: R(x,a,b)=R(x,a,b') (non-concyclic)  <=>  the conic centred at (b+b')/2 through x,a,b is a rectangular hyperbola
def reflect(p, u, v):
    # reflect point p in the line through u,v
    dx, dy = v[0] - u[0], v[1] - u[1]
    t = ((p[0] - u[0]) * dx + (p[1] - u[1]) * dy) / (dx * dx + dy * dy)
    fx, fy = u[0] + t * dx, u[1] + t * dy
    return (2 * fx - p[0], 2 * fy - p[1])

def circumcenter(p, q, r):
    ax, ay = q[0] - p[0], q[1] - p[1]; bx, by = r[0] - p[0], r[1] - p[1]
    d = 2 * (ax * by - ay * bx)
    A = ax * ax + ay * ay; B = bx * bx + by * by
    return (p[0] + (A * by - B * ay) / d, p[1] + (B * ax - A * bx) / d)

def solve3(M, rhs):
    # Cramer for 3x3 over Fractions
    def det(m): return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0]) + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))
    D = det(M)
    if D == 0: return None
    out = []
    for j in range(3):
        Mj = [row[:] for row in M]
        for i in range(3): Mj[i][j] = rhs[i]
        out.append(det(Mj) / D)
    return out

rnd = random.Random(11)
ok = 0; tot = 0; conv = 0; convtot = 0
for trial in range(300):
    x, a, b = [(Fr(rnd.randint(-30, 30)), Fr(rnd.randint(-30, 30))) for _ in range(3)]
    if R2_exact(x, a, b) is None: continue
    c = circumcenter(x, a, b); c2 = reflect(c, x, a)            # centre of the mirror circle
    s = Fr(rnd.randint(-9, 9), rnd.randint(1, 9))                # rational slope through x
    # second intersection of line x + lam*(1,s) with the circle centred c2 through x
    lam = 2 * ((c2[0] - x[0]) + s * (c2[1] - x[1])) / (1 + s * s)
    if lam == 0: continue
    bp = (x[0] + lam, x[1] + lam * s)
    if bp in (x, a, b) or R2_exact(x, a, bp) is None: continue
    assert R2_exact(x, a, bp) == R2_exact(x, a, b)
    m = ((b[0] + bp[0]) / 2, (b[1] + bp[1]) / 2)
    # conic A X^2 + B XY + C Y^2 = 1 in coordinates centred at m through x,a,b
    rows = [];
    for p in (x, a, b):
        X, Y = p[0] - m[0], p[1] - m[1]; rows.append([X * X, X * Y, Y * Y])
    sol = solve3(rows, [Fr(1)] * 3)
    if sol is None: continue
    tot += 1
    if sol[0] + sol[2] == 0: ok += 1
    # converse sample: random b'' NOT on the mirror circle -> conic centred at midpoint should not be rectangular
    bq = (Fr(rnd.randint(-30, 30)), Fr(rnd.randint(-30, 30)))
    if bq in (x, a, b) or R2_exact(x, a, bq) is None or R2_exact(x, a, bq) == R2_exact(x, a, b): continue
    m = ((b[0] + bq[0]) / 2, (b[1] + bq[1]) / 2)
    rows = []
    for p in (x, a, b):
        X, Y = p[0] - m[0], p[1] - m[1]; rows.append([X * X, X * Y, Y * Y])
    sol = solve3(rows, [Fr(1)] * 3)
    if sol is None: continue
    convtot += 1
    if sol[0] + sol[2] != 0: conv += 1
print("4-point-conflict lemma: mirror-circle points giving a rectangular hyperbola centred at the midpoint: %d/%d ; "
      "non-conflict points giving non-rectangular conic: %d/%d" % (ok, tot, conv, convtot))
