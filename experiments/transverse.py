"""Finite integer checks of Sections 1-2 of transverse.md (Python 3.9+).

We test b = 7/10 on particular graphs and child weights. These examples
neither identify b_* nor prove the uniform inequality or geometric bounds.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from math import prod


@lru_cache(None)
def upper(n, total):
    """Round (n/total)^(7/10) up to millionths, using only integers."""
    lo, hi = 0, 10**6
    while lo < hi:
        mid = (lo + hi)//2
        if mid**10 * total**7 >= n**7 * 10**60:
            hi = mid
        else:
            lo = mid + 1
    return lo


def relation(R, children):
    reps = [{i: min(v) for i, v in c.items()} for c in children]
    sums = [sum(t[i]*sign for t, i, sign in zip(reps, a, (1, 1, -1, -1)))
            for a in R]
    for t in reps:
        for x, y in combinations(t.values(), 2):
            assert 4*(max(sums)-min(sums)) < abs(x-y)
    for i in range(4):
        assert len({a[:i]+a[i+1:] for a in R}) == len(R)
    # Under uniqueness, full triple coverage requires |R in box| = k^3
    # and all four sizes equal to k (equate the four triple products).
    for k in range(2, min(map(len, children))+1):
        for box in product(*(combinations(c, k) for c in children)):
            assert sum(a in R for a in product(*box)) < k**3
    total = prod(sum(map(len, c.values())) for c in children)
    weights = [prod(len(c[i]) for c, i in zip(children, a)) for a in R]
    assert sum(upper(w, total) for w in weights) <= 10**6


def descend(nodes, pairs, scales):
    """Group actual ordered coincidences by the next four child choices."""
    if not scales:
        assert all(len(node) == 1 for node in nodes) and len(pairs) == 1
        return
    step = scales[0]
    children = []
    for node in nodes:
        parts = defaultdict(list)
        for x in node:
            parts[x//step].append(x)  # a singleton alphabet if inactive
        children.append(parts)
    groups = defaultdict(list)
    for row in pairs:
        groups[tuple(x//step for x in row)].append(row)
    relation(groups, children)
    for a, group in groups.items():
        descend([c[i] for c, i in zip(children, a)], group, scales[1:])
    assert len(pairs)**10 <= prod(map(len, nodes))**7


def graph(edges, scales=()):
    rows, cols = defaultdict(set), defaultdict(set)
    for x, y in edges:
        rows[y].add(x)
        cols[x].add(y)
    m = len(edges)
    K = max(len(rows), len(cols), len(set(edges.values())))
    visits = 0
    for X, Y in product(rows.values(), cols.values()):
        cells = [a for a in product(X, Y) if a in edges]
        counts = Counter(edges[a] for a in cells)
        energy = sum(n*n for n in counts.values())
        assert energy**5 <= (len(X)*len(Y))**7
        assert len(cells)**2 <= K*energy
        visits += len(cells)
        if scales and cells:
            pairs = [a+b for a in cells for b in cells if edges[a] == edges[b]]
            assert len(pairs) == energy
            descend((X, Y, X, Y), pairs, scales)
    assert visits == sum(len(cols[x])*len(rows[y]) for x, y in edges)
    # K stands for the actual maximum list size in place of 2L.
    assert m**3 <= K**2 * visits
    assert visits**10 <= K**11 * m**14
    assert m**16 <= K**31


def examples():
    grid = list(product(range(3), range(4)))
    for mask in range(1, 1 << len(grid)):
        graph({a: sum(a) for i, a in enumerate(grid) if mask >> i & 1})
    print("Rectangle sums passed on all 4095 nonempty 3 by 4 addition graphs.")

    # Two irregular trees. Shift Y one digit in the second example so
    # the first and last blocks have only two active variables each.
    base = 10**8
    for shift in (0, 1):
        X = [base*i+j for i, j in product(range(3), repeat=2) if (i, j) != (1, 0)]
        Y = [base**shift*y for y in X]
        edges = {(x, y): x+y+(x//base)*(y//base**(1+shift))
                 for x, y in product(X, Y) if (x+y) % 7 != 3}
        err = {(x, y): x+y-z for (x, y), z in edges.items()}
        assert len(set(err.values())) > 1
        assert any(edges[a] == edges[b] and err[a] != err[b]
                   for a, b in combinations(edges, 2))
        for (x, y), (u, v) in combinations(edges, 2):
            assert 10**6*abs(err[x, y]-err[u, v]) <= max(abs(x-u), abs(y-v))
        graph(edges, [base**i for i in range(1+shift, -1, -1)])
        print(f"Child relations and rectangle sums passed: shift={shift}, edges={len(edges)}.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    examples()
