"""Referee: misc independent checks (Prop 3 numerics, Result 7 examples, orthocentric count)."""
import sys, math, itertools
from fractions import Fraction as Fr
from collections import Counter

# ---------- Prop 3 numerics: u-equation coincidences ----------
def h(u): return u + 1/u

def nontrivial(U):
    U = list(U); m = len(U); tot = 0; classes = 0
    for iw, w in enumerate(U):
        cnt = Counter()
        for i in range(m):
            for j in range(i, m):
                if i == iw and j == iw: continue
                cnt[h(U[i]) + h(U[j]) + h(w*U[i]*U[j])] += 1
        classes += len(cnt)
        tot += sum(c*(c-1)//2 for c in cnt.values())
    return tot, classes

m = 50
print("u=2..51:", nontrivial([Fr(k) for k in range(2, m+2)]))
print("u=k^2, k=2..51:", nontrivial([Fr(k*k) for k in range(2, m+2)]))
print("u=2^k:", nontrivial([Fr(2)**k for k in range(1, m+1)]))
vals = sorted({Fr(a, b) for a in range(2, 41) for b in range(1, a)}, key=lambda q: (max(q.numerator, q.denominator), q))[:m]
print("small-height rationals:", nontrivial(vals))
print("u=2^i 3^j:", nontrivial(sorted({Fr(2)**i*Fr(3)**j for i in range(30) for j in range(30) if i+j > 0})[:m]))

# ---------- Result 7: degenerate single-pivot examples ----------
def R2f(p, q, r):
    a2 = (q[0]-r[0])**2 + (q[1]-r[1])**2
    b2 = (p[0]-r[0])**2 + (p[1]-r[1])**2
    c2 = (p[0]-q[0])**2 + (p[1]-q[1])**2
    cr = (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
    return a2*b2*c2/(4*cr*cr)

for N in (7, 11, 15, 21):
    pts = [(math.cos(2*math.pi*i/N), math.sin(2*math.pi*i/N)) for i in range(N)]
    vals = sorted(R2f((0.0, 0.0), pts[i], pts[j]) for i in range(N) for j in range(i+1, N))
    cl = []; cur = 1
    for a, b in zip(vals, vals[1:]):
        if abs(a-b) < 1e-9*(1+abs(a)): cur += 1
        else: cl.append(cur); cur = 1
    cl.append(cur)
    print("regular N-gon N=%d: classes=%s E=%d trivial bound N^2(N-1)/2=%d" % (N, Counter(cl), sum(c*c for c in cl), N*N*(N-1)//2))

# collinear example, exact: points on the line y = h with |a_i| = q^i  (use squared quantities: |a_i|^2 = q^(2i))
# choose h=1 and x_i with x_i^2 + 1 = 4^i -> not rational; use R^2 = |a_i|^2 |a_j|^2 /(4 h^2) directly via exact squared norms
for N in (10, 20, 40):
    # squared norms 4^i, i=1..N ; R^2(x,a_i,a_j) = 4^(i+j)/4
    cnt = Counter(i+j for i in range(1, N+1) for j in range(i+1, N+1))
    E = sum(c*c for c in cnt.values())
    print("collinear N=%d: E=%d  E/N^3=%.4f (claim ~1/6=0.1667)" % (N, E, E/N**3))
# numeric confirmation of the formula R = |xa||xb|/(2h) for collinear a,b at distance h from x
x = (0.0, 0.0); hh = 1.3; a = (0.7, hh); b = (-2.2, hh)
print("collinear formula check:", math.sqrt(R2f(x, a, b)), math.hypot(*a)*math.hypot(*b)/(2*hh))

# ---------- orthocentric-closed set: predicted number of size-3 classes ----------
cnt = 0
for k2, k3, k4 in itertools.combinations(range(1, 41), 3):
    if 41 <= k2+k3+k4 <= 120: cnt += 1
print("orthocentric quadruples:", cnt, " -> size-3 classes 4*cnt =", 4*cnt, "(report: 33676), E4u = 12*cnt =", 12*cnt, "(report 101028)")
