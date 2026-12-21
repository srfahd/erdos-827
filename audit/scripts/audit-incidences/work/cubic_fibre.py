# Numerical test of the middle row of the Section 2 table (dim B_G = 1, multiplicity O(r))
# on the 'isoptic' cubics K = { z : Im( p(z) * conj(q(z)) ) = 0 },  p,q monic complex quadratics.
# Pure Python (no numpy available).
import itertools, cmath, math, random

def make(seed):
    r = random.Random(seed)
    return tuple(complex(r.gauss(0, 1), r.gauss(0, 1)) for _ in range(4))

def Kval(z, P):
    p1, p0, q1, q0 = P
    return ((z*z + p1*z + p0)*(z*z + q1*z + q0).conjugate()).imag

def circle_points(P, z0, rho, n_grid=20000):
    f = lambda t: Kval(z0 + rho*cmath.exp(1j*t), P)
    out = []
    h = 2*math.pi/n_grid
    prev = f(0.0)
    for i in range(n_grid):
        cur = f((i+1)*h)
        if prev*cur < 0:
            lo, hi, flo = i*h, (i+1)*h, prev
            for _ in range(70):
                mid = 0.5*(lo+hi); fm = f(mid)
                if flo*fm <= 0: hi = mid
                else: lo, flo = mid, fm
            out.append(z0 + rho*cmath.exp(1j*0.5*(lo+hi)))
        prev = cur
    return out

def F(a, b, c, d, X):
    Qa, Qb, Qc, Qd = abs(X-a)**2, abs(X-b)**2, abs(X-c)**2, abs(X-d)**2
    lcd = ((X-c)*(d-c).conjugate()).imag/abs(d-c)
    lab = ((X-a)*(b-a).conjugate()).imag/abs(b-a)
    return Qa*Qb*lcd*lcd - Qc*Qd*lab*lab

def roots2(c1, c0):
    disc = cmath.sqrt(c1*c1 - 4*c0)
    return [(-c1 + disc)/2, (-c1 - disc)/2]

for seed in (1, 2, 3):
    P = make(seed)
    p1, p0, q1, q0 = P
    z0 = -(q0-p0)/(q1-p1)
    kappa = z0*z0 + p1*z0 + p0
    sigma = lambda zz: z0 + kappa/(zz - z0)
    pts = []
    for rho in (0.6, 0.9, 1.3, 1.9):
        for zz in circle_points(P, z0, rho*math.sqrt(abs(kappa))):
            pts.append(zz); pts.append(sigma(zz))
    uniq = []
    for zz in pts:
        if all(abs(zz-w) > 1e-7 for w in uniq): uniq.append(zz)
    pts = uniq
    r = len(pts)
    assert max(abs(Kval(zz, P)) for zz in pts) < 1e-6
    test = []
    for lamv in (-2.3, -0.7, 0.31, 0.77, 1.9, 3.4):
        test += roots2((1-lamv)*p1 + lamv*q1, (1-lamv)*p0 + lamv*q0)
    assert max(abs(Kval(zz, P)) for zz in test) < 1e-8
    scale = max(1.0, max(abs(zz) for zz in pts + test))
    tol = 1e-7*scale**6
    hits = []
    tested = 0
    for i, j in itertools.permutations(range(r), 2):
        for k, l in itertools.permutations(range(r), 2):
            if i == k or i == l or j == k or j == l: continue
            tested += 1
            a, b, c, d = pts[i], pts[j], pts[k], pts[l]
            good = True
            for X in test:
                if abs(F(a, b, c, d, X)) > tol:
                    good = False; break
            if good: hits.append((i, j, k, l))
    def is_pair(u, v): return abs(sigma(pts[u]) - pts[v]) < 1e-6
    explained = sum(1 for (i, j, k, l) in hits if (is_pair(i, l) and is_pair(j, k)) or (is_pair(i, k) and is_pair(j, l)))
    bases = {}
    for hgt in hits: bases[hgt[:2]] = bases.get(hgt[:2], 0) + 1
    print(f"seed {seed}: r = {r} points on K; ordered quadruples tested {tested}; with K | F: {len(hits)} "
          f"(compare r = {r}, r^2 = {r*r}); of pencil form: {explained}; max partners per base: {max(bases.values(), default=0)}")
