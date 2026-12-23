"""Tests for notes/several-lists.md. No GPU or external modules."""
from fractions import Fraction as F
from itertools import combinations
from random import Random


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def seed_steps(adj, seed):
    n = len(adj)
    d = min(map(len, adj))
    seen = {seed}
    V = set(range(n))
    count = 1
    while 2*len(seen) < d:
        s = len(seen)
        many = {u for u in V if len(adj[u]&seen) >= 2}
        if 2*len(many) >= d:
            seen |= many
            break
        once = {u for u in V if len(adj[u]&seen) == 1}
        require(2*len(once) >= s*d, "singletons")
        y = max(V-seen, key=lambda a:len(once & adj[a]))
        hits = once & adj[y]
        require(2*n*len(hits) >= s*d*(d-1), "averaging")
        seen |= hits | {y}
        count += 1
        require(len(seen)>s, "new seed added")
    new = seen | {u for u in V if len(adj[u]&seen) >= 2}
    edges = sum(len(adj[v]&new) for v in new)//2
    require(2*edges >= len(seen)*d-n, "edge supply")
    return count


rng = Random(827)
summaries = []
for n in (100, 256, 512):
    for density in (25, 50, 80):
        adj = [set() for _ in range(n)]
        for u,v in combinations(range(n), 2):
            if rng.randrange(100)<density:
                adj[u].add(v)
                adj[v].add(u)
        summaries.append(max(seed_steps(adj,v) for v in range(10)))
print("Seed maxima on nine samples:", summaries)

for q in (2,3,5,7,11,13,17,19):
    adj = [set() for _ in range(2*q*q)]
    for a in range(q):
        for s in range(q):
            for t in range(q):
                v = a*q + (a*s+t)%q
                u = q*q + s*q+t
                adj[u].add(v)
                adj[v].add(u)
    require(set(map(len,adj)) == {q}, "regularity")
    require(max(len(a&b) for a,b in combinations(adj,2)) == 1, "codegree")

require(F(2,25)+F(4,3)*F(11,25) == F(2,3), "upper range")
require(F(2,3)-F(1,2)/3 == F(1,2) and F(4,3)-F(1,3)==1, "middle range")
for delta in (F(1,100), F(1,12), F(1,4)):
    energy = max(F(14,3), F(9,2)+F(1,4)-delta)
    require((6-energy)/5 == F(1,4)+min(F(1,60),delta/5), "threshold")
print("OK: 8 incidence graphs, energy and rainbow exponents.")
