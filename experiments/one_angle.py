"""Exact finite checks for notes/one-angle.md and notes/galois-labels.md."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import gcd

from sympy import Matrix, sqrt


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def norm(p):
    return sum(i*i for i in p)


def sub(p, q):
    return tuple(i-j for i, j in zip(p, q))


def dot(p, q):
    return sum(i*j for i, j in zip(p, q))


def line(normal, w):
    c = (*normal, -dot(normal, w))
    g = gcd(*c)
    d = g if next(i for i in c if i) > 0 else -g
    return ("line", *(i//d for i in c))


def perp(v):
    return (-v[1], v[0])


def circle(center, w):
    r2 = norm(sub(center, w))
    check(r2 > 0, "positive radius")
    return "circle", *center, r2


def curves(tag, a, b, w, q):
    if tag == "area":
        return line(perp(sub(b,a)), w)
    if tag == "angle":
        if q != w:
            return line(perp(sub(q,w)), w)
        (i,j), (k,l) = sub(a,w), sub(b,w)
        u, v = norm((i,j)), norm((k,l))
        d = 2*(i*l - k*j)
        center = (w[0]+F(u*l-v*j,d), w[1]+F(i*v-k*u,d))
        check(norm(sub(a,center)) == norm(sub(b,center)) == norm(sub(w,center)),
              "circumcenter")
        return circle(center, w)
    if q != w:
        return circle(q, w)
    s = F(norm(sub(w,a)), norm(sub(w,b)))
    if s == 1:
        return line(sub(a,b), w)
    center = tuple((i-s*j)/(1-s) for i,j in zip(a,b))
    check(norm(sub(w,center)) == s*norm(sub(a,b))/(1-s)**2, "Apollonius")
    return circle(center, w)


count = 0
for a, b, w in permutations(product(range(4), repeat=2), 3):
    d = dot(perp(sub(a,w)), sub(b,w))
    if d:
        count += 1
        curves("ratio", a, b, w, w)
        center_r2 = curves("angle", a, b, w, w)[-1]
        sine_sq = F(d*d, norm(sub(a,w))*norm(sub(b,w)))
        check(sine_sq*4*center_r2 == norm(sub(a,b)), "sine law")
check(count == 3096, "grid")

# A positive branch of a parabola. Verify general position directly.
P = {(j,j*j) for j in range(1,11)}
for p,q,r in combinations(P, 3):
    check(dot(perp(sub(q,p)), sub(r,p)), "collinearity")
for t in combinations(P, 4):
    check(Matrix([[1, *p, norm(p)] for p in t]).det(), "concyclicity")

for w,tag in product(P, ("area","angle","ratio")):
    by_curve, stars = defaultdict(set), defaultdict(set)
    for a,b in permutations(P-{w}, 2):
        for q in (a,b,w):
            c = curves(tag, a, b, w, q)
            by_curve[c].add(frozenset((a,b)))
            if tag == "area" or q != a:
                stars[a,c].add(b)
    check(max(map(len, by_curve.values())) <= len(P), (tag, "all"))
    check(max(map(len, stars.values())) == 1, (tag, "eligible"))

# A finite orbit with a nontrivial stabilizer. The first two columns
# define a plane through half the orbit. Its translates have two
# annihilators obtained by sign change of sqrt(2).
orbit = [Matrix([1,i*sqrt(2),j*sqrt(3)]) for i,j in product((-1,1), repeat=2)]
basis = [Matrix.hstack(*orbit[h:h+2]).T.nullspace()[0] for h in (0,2)]
for v in basis:
    check(sum(v.dot(y)==0 for y in orbit) == 2, "orbit slice")
    check(v[0]**2 == 2 and v[1] == 1 and v[2] == 0, "annihilator")
print(f"OK: {count} grid triples, eligible stars and curve counts on 10 points, 4 conjugates.")
