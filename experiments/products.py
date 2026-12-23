"""Exact checks for cosets.md, products.md and sums.md. No assertion flags required."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from sympy import I, cancel, discriminant, symbols


def require(test, label):
    if not test:
        raise ArithmeticError(label)


def equal(x, y, label):
    require(cancel(x-y) == 0, label)


p, q, s, t, lam = symbols("p q s t lam")
c, d = (1+s*s)*(1+p*p), lam*(s-p)**2*(1+q*q)
f = (t-q)**2*c - d*(1+t*t)
equal(discriminant(f, t), 4*d*((1+q*q)*c-d), "first discriminant")
equal(discriminant(c-lam*(s-p)**2, s), 4*(1+p*p)**2*(lam-1),
      "second discriminant")


def phase(a):
    return (1+I*a)/(1-I*a)


equal(2-phase(s)/phase(p)-phase(p)/phase(s),
      4*(s-p)**2/((1+s*s)*(1+p*p)), "slope to phase")
equal(f.subs(lam, 1),
      ((t-q)*(1+s*p)-(s-p)*(1+t*q))*((t-q)*(1+s*p)+(s-p)*(1+t*q)),
      "excluded ratio one")
require(101**3 > comb(1202, 2), "plane dimension")
# The dimension gap in the curve calculation has positive coefficients.
m = symbols("m")
hilbert = ((160*m+2)*(160*m+1)-(159*m+2)*(159*m+1))/2
require(all(a > 0 for a in ((20*m+1)**2-hilbert).as_poly(m).all_coeffs()),
        "restriction to a plane curve")
for a, b in product(range(1, 21), repeat=2):
    require(2*a+2*b-2*max(a,b) > 0, "double pole")
for signs in product([-1, 1], repeat=3):
    require(any(sum(1 for i in signs if i*j < 0) in (0, 2)
                for j in [1, -1]), "choice of generator")
print("Angular identities, relation dimensions and sign choices passed")

a, b = Q(15, 11), Q(9, 11)
rho, sigma = (2-a)/b + Q(1,2), 2/b + Q(1,2)
require((rho,sigma) == (Q(23,18), Q(53,18)), "gap exponents")
require(6-rho == Q(85,18) and 2-sigma == -Q(17,18), "energy")
require(Q(19,4)-(6-rho)==Q(1,36), "critical slack")
require(Q(19,4)-Q(14,3)==Q(1,12), "rank slack")
for j, cost, saving in [(4,Q(3),Q(1,5)),(5,Q(34350,8747),Q(823,131205)),
                        (6,Q(14,3),0)]:
    require((j-1)*Q(-11,15)+cost-1 == -saving, "sampling exponent")
require(1-Q(11,15)==Q(4,15), "rainbow")
print("Doubling, density and sampling exponents passed")


def d2(a,b):
    return sum((i-j)**2 for i,j in zip(a,b))


def radius4(x,a,b):
    dx,dy = a[0]-x[0], a[1]-x[1]
    ex,ey = b[0]-x[0], b[1]-x[1]
    return Q(d2(x,a)*d2(x,b)*d2(a,b), (dx*ey-dy*ex)**2)


def slope(x,a):
    return Q(x[1]-a[1],x[0]-a[0])

# y=t² on the positive branch. Four points on one circle would give
# four distinct positive roots of a quartic with zero cubic term.
points = [(i,i*i) for i in range(1,15)]
R = set()
pairs = []
for a,b in combinations(points,2):
    entries = [(radius4(x,a,b),x) for x in points if x not in (a,b)]
    require(max(Counter(r for r,x in entries).values()) <= 2, "multiplicity")
    R.update(r for r,x in entries)
    for (r,x),(v,y) in combinations(entries,2):
        ps,qs,ss,ts = slope(x,a),slope(y,a),slope(x,b),slope(y,b)
        require((ts-qs)**2*(1+ss*ss)*(1+ps*ps) ==
                (r/v)*(ss-ps)**2*(1+ts*ts)*(1+qs*qs), "orientation")
    rr = sorted(set(r for r,x in entries))
    pairs.extend(zip(rr[::2],rr[1::2]))
print("Rational tests on",len(points),"points and",len(R),"distinct radii")

# Use 4R² to preserve order, equality and products up to a common factor.
for B in [set(range(1,12)), set(sorted(R)[:13]), {Q(1,r) for r in sorted(R)[::13]}]:
    rank = {v:i for i,v in enumerate(sorted({a*b for a in R for b in B}))}
    gaps = [(sum(rank[c*b]-rank[a*b] for b in B), a,c) for a,c in pairs]
    cutoff = Q(2*sum(w for w,a,c in gaps),len(gaps)*len(B))
    good = {a/c:(a,c) for w,a,c in gaps if w <= cutoff*len(B)}
    short = {(a*b,c*b) for a,c in good.values() for b in B
             if rank[c*b]-rank[a*b] <= 2*cutoff}
    require(len(good)*len(B) <= 2*len(short) <= 4*len(rank)*cutoff, "gap count")
    print("B, product size, good ratios, short witnesses:",
          len(B),len(rank),len(good),len(short))

# Difference of unsquared radii, and the common-zero fiber test.
z, w, u, v, k, i1, i2 = symbols("z w u v k i1 i2")
x1, x2 = (z+w)/2, (z-w)/(2*I)
norm = (x1-u)**2+(x2-v)**2
det = (x1-i1)*(v-i2)-(x2-i2)*(u-i1)
equal(norm.subs(z,u+I*v), 0, "common isotropic zero")
equal(det.subs(z,u+I*v), (w-u+I*v)*(v-i2-I*(u-i1))/2,
      "intersection with a real line")
equal((4*s*s+4*t*t-4*(s-t)**2)**2-4*(4*s*s)*(4*t*t),0,"radius difference")
for B in [{0}, set(range(-4,7)), {-r for r in sorted(R)[::13]}]:
    rank = {v:i for i,v in enumerate(sorted({a+b for a in R for b in B}))}
    gaps = [(sum(rank[c+b]-rank[a+b] for b in B), a,c) for a,c in pairs]
    cutoff = Q(2*sum(w for w,a,c in gaps),len(gaps)*len(B))
    good = {a-c:(a,c) for w,a,c in gaps if w <= cutoff*len(B)}
    short = {(a+b,c+b) for a,c in good.values() for b in B
             if rank[c+b]-rank[a+b] <= 2*cutoff}
    require(len(good)*len(B) <= 2*len(short) <= 4*len(rank)*cutoff,"sum gaps")
    print("B, sum size, good differences, short witnesses:",
          len(B),len(rank),len(good),len(short))
