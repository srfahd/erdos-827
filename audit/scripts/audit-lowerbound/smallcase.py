"""End-to-end small-case test of the qualitative chain (exact integer/rational arithmetic):
   X subset of Z^d with no three collinear  --generic linear projection-->  planar set in general position;
   a subset that is not Sidon upstairs contains a parallelogram, hence two triangles with equal circumradius.
   So  (largest rainbow subset of the projection) <= (largest Sidon subset of X)."""
from fractions import Fraction as Q
from itertools import combinations, product
import random, sys

def collinear(p, q, r):
    return (q[0]-p[0])*(r[1]-p[1]) - (r[0]-p[0])*(q[1]-p[1]) == 0

def det(m):
    if len(m) == 1: return m[0][0]
    return sum((-1)**j*m[0][j]*det([row[:j]+row[j+1:] for row in m[1:]]) for j in range(len(m)) if m[0][j])

def concyclic(p, q, r, s):
    return det([[1, x, y, x*x+y*y] for (x, y) in (p, q, r, s)]) == 0

def collinear_d(x, y, z):
    u = [b-a for a, b in zip(x, y)]; v = [b-a for a, b in zip(x, z)]
    return all(u[i]*v[j] - u[j]*v[i] == 0 for i in range(len(u)) for j in range(i+1, len(u)))

def run(X, name, seed=0):
    rnd = random.Random(seed)
    d = len(X[0]); n = len(X)
    assert not any(collinear_d(*t) for t in combinations(X, 3)), "X has a collinear triple"
    while True:
        T = [[rnd.randint(-60, 60) for _ in range(d)] for _ in range(2)]
        P = [tuple(sum(T[i][j]*x[j] for j in range(d)) for i in range(2)) for x in X]
        if len(set(P)) < n: continue
        if any(collinear(*t) for t in combinations(P, 3)): continue
        if any(concyclic(*t) for t in combinations(P, 4)): continue
        break
    print(f"{name}: |X|={n}; integer projection {T}: no three collinear, no four concyclic (exact check)")
    # circumradius^2 of every triple, as exact fraction -> integer label
    lab = {}
    R = {}
    for (i, j, k) in combinations(range(n), 3):
        p, q, r = P[i], P[j], P[k]
        a2 = (q[0]-r[0])**2 + (q[1]-r[1])**2
        b2 = (p[0]-r[0])**2 + (p[1]-r[1])**2
        c2 = (p[0]-q[0])**2 + (p[1]-q[1])**2
        ar = (q[0]-p[0])*(r[1]-p[1]) - (r[0]-p[0])*(q[1]-p[1])
        val = Q(a2*b2*c2, 4*ar*ar)
        R[(i, j, k)] = lab.setdefault(val, len(lab))
    diff = {}
    for i in range(n):
        for j in range(n):
            if i != j:
                diff[(i, j)] = tuple(a-b for a, b in zip(X[i], X[j]))
    # parallelograms: non-Sidon quadruples
    npar = 0
    for c in combinations(range(n), 4):
        ds = [diff[(i, j)] for i in c for j in c if i != j]
        if len(set(ds)) < len(ds):
            npar += 1
            rs = [R[t] for t in combinations(c, 3)]
            assert len(set(rs)) < 4, "parallelogram with four distinct circumradii?!"
    print(f"   {npar} quadruples with a repeated difference (parallelograms): each has two equal circumradii")
    # incremental backtracking for the largest Sidon / rainbow subsets
    sys.setrecursionlimit(10000)
    def largest_sidon():
        best = [0]
        def ext(cur, used, start):
            if len(cur) > best[0]: best[0] = len(cur)
            if len(cur) + (n - start) <= best[0]: return
            for i in range(start, n):
                new = []
                okk = True
                for j in cur:
                    for dd in (diff[(i, j)], diff[(j, i)]):
                        if dd in used or dd in new: okk = False; break
                        new.append(dd)
                    if not okk: break
                if okk:
                    ext(cur + [i], used | set(new), i+1)
        ext([], frozenset(), 0)
        return best[0]
    def largest_rainbow():
        best = [0]
        def ext(cur, used, start):
            if len(cur) > best[0]: best[0] = len(cur)
            if len(cur) + (n - start) <= best[0]: return
            for i in range(start, n):
                new = set(); okk = True
                for a in range(len(cur)):
                    for b in range(a+1, len(cur)):
                        r = R[(cur[a], cur[b], i)]
                        if r in used or r in new: okk = False; break
                        new.add(r)
                    if not okk: break
                if okk:
                    ext(cur + [i], used | new, i+1)
        ext([], frozenset(), 0)
        return best[0]
    ms = largest_sidon(); mr = largest_rainbow()
    print(f"   largest Sidon subset of X = {ms}; largest rainbow subset of the projection = {mr}  -> "
          f"{'consistent (rainbow <= Sidon)' if mr <= ms else 'CONTRADICTION'}; so n_{ms+1} >= {n+1}")

run([tuple(p) for p in product((0, 1), repeat=4)], "{0,1}^4")
run([(a, b, a*a+b*b) for a in range(3) for b in range(3)], "paraboloid lift of the 3x3 grid", seed=2)
Y = [p for p in product(range(-2, 3), repeat=4) if sum(c*c for c in p) in (5, 6) and (p[0]+2*p[1]+3*p[2]+4*p[3]) % 5 == 1]
if not any(collinear_d(*t) for t in combinations(Y, 3)):
    Y = Y[:20]
    run(Y, "20 points of a shell of a sublattice of Z^4", seed=1)
else:
    print("Z^4 shell example has collinear triples; skipped")
