"""Exact sanity checks for label-degree.md, independent of U5."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
from random import Random

from sympy import Matrix, expand, prod, symbols


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def det(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])


def q(a, b):
    return sum((x-y)**2 for x, y in zip(a, b))


def label(a, b, c):
    return F(q(a,b)*q(b,c)*q(c,a), det(a,b,c)**2)


x, y, z, w = (0, 0), (4, 0), (3, 3), (3, 1)
points = [x, y, z, w]
check(all(det(*t) for t in combinations(points, 3)), "no three collinear")
check(Matrix([[i, j, i*i+j*j, 1] for i, j in points]).det(), "no four concyclic")
check(label(x,y,w) == label(x,z,w) == label(x,y,z) == 20, "equal labels")
# Both bases admit the SAME auxiliary center, hence infinitely many
# spurious completions if one retains that choice. Verify the true pair.
for center, triangle in [((2,1), (x,y,z)), ((2,-1), (x,y,w)), ((1,2), (x,z,w))]:
    check(all(q(center, u) == 5 for u in triangle), ("center", center))

# Two lists for which selection of the roots needs to be correlated.
# A lone list of roots +/-a allows the opposite choice in the other list.
a, Y = symbols("a Y")
product = expand(prod(Y-(r-s) for r in [a,-a] for s in [a,-a]))
check(product == Y**4 - 4*a*a*Y**2, "multiplicity of zero")
check(product.subs(a, 0) == Y**4, "exceptional specialization")


def pair(a, b):
    return min(a, b), max(a, b)


def check_expansion(n, k, rng):
    # Stronger numerical requirement k^3>=4n^2 for this finite check.
    # Take random triples, then strip all low-codegree pairs.
    from collections import defaultdict
    adj = defaultdict(set)
    for t in combinations(range(n), 3):
        if rng.randrange(100) < 87:
            for a, b, c in [t, (t[0],t[2],t[1]), (t[1],t[2],t[0])]:
                adj[a,b].add(c)
    todo = [e for e in adj if len(adj[e]) < k]
    while todo:
        a, b = todo.pop()
        for c in adj.pop((a,b), ()):
            for e, v in [(pair(a,c), b), (pair(b,c), a)]:
                adj[e].remove(v)
                if len(adj[e]) == k-1:
                    todo.append(e)
    check(adj and min(map(len, adj.values())) >= k, "pruning")
    x = min(adj)[0]
    link = {b:s for (a,b),s in adj.items() if a == x}
    V = max((link[y]&link[z] for y,z in combinations(link,2)), key=len)
    check(n*len(V) >= k*(k-1), "common neighbors")
    active = {pair(x,b) for b in V}
    sizes = [len(active)]
    for i in range(14):
        by = defaultdict(list)
        for e in active:
            for v in adj[e]:
                by[v].append(e)
        additions = {pair(v,w) for v,es in by.items() if len(es)>=2
                     for e in es for w in e}
        active |= additions
        sizes.append(len(active))
        if i == 0:
            check(2*sum(x in e for e in active) >= k, "star")
        if not additions or sizes[-1] == sizes[-2]:
            sizes.extend([len(active)]*(14-len(sizes)+1))
            break
    check(2*sizes[2] >= F(k*k,2)-n, "opposite edge")
    growth = min(F(y,x) for x,y in zip(sizes[2:], sizes[3:]))
    check(growth**12 <= F(comb(n,2), sizes[2]), "pigeonhole")
    return sizes[:4]


rng = Random(827)
for n, k in [(48, 22), (64, 30), (86, 45)]:
    check(k**3 >= 4*n*n, "parameter range")
    print(n, k, check_expansion(n, k, rng))

growth = F(2, 12)
slope = growth/4
check((slope/(1+slope), F(3,4)/(1+slope)) == (F(1,25), F(18,25)), "first term")
check(F(3,5) + growth/3 == F(59,90) < F(2,3), "comparison term")
for Lexp in (F(0), F(1), F(4,3)):
    check((1+Lexp)/3 <= max(F(2,3), F(1,25) + Lexp*F(18,25)), "label error")
target = F(14,3)
check(4 + F(2,3) == F(16,3) - F(2,3) == target, "initial ranges")
check(4 + F(2,25) + F(4,3)*(1 - F(14,25)) == 6 - F(4,3) == target, "tail")
check(3 + 3*F(901,2904) == F(3805,968), "short version")
gap = F(59,15) - F(3805,968)
check(gap == F(37,14520) > F(1,400), "pinned margin")
check(6 - 5*F(4,15) == target and 5 - 4*F(4,15) == F(59,15), "selection")
print("OK: coincident circles, ordered roots, pruning, growth, energy and selection.")
