"""Exact finite checks for asynchronous.md. Uses only Python's standard library."""
from fractions import Fraction
from itertools import combinations, product
from math import prod


def bands():
    k = 10**7
    f = 10**16
    cases = 0
    for j in range(6, 201):
        a = Fraction(1, 10**j)
        g = 2*10**9/a
        u = a/(2*10**14)
        assert a/f < u
        # If T <= n^(-a/10), the following absorbs n^(-10(K-1)).
        assert (g-k)*a/10 >= 10*(k-1)
        assert g > k
        cases += 1
    return cases


# A tree is a leaf coordinate or a pair (split magnitude, children).
def tree(pattern, power, origin=0):
    if pattern == 1:
        return origin
    step = 10**power
    return step, tuple(tree(s, power-12-i, origin+i*step)
                       for i, s in enumerate(pattern))


def leaves(t):
    if isinstance(t, int):
        return [t]
    return [p for child in t[1] for p in leaves(child)]


def pruning(t, mass=Fraction(1)):
    if isinstance(t, int):
        return [(t, mass)]
    size = len(leaves(t))
    return [s for child in t[1] for s in
            pruning(child, mass*Fraction(len(leaves(child)), size))]


def subsets(xs):
    return [set(s) for k in range(1, len(xs)+1) for s in combinations(xs, k)]


def verify(relation, alphabets):
    for i in range(4):
        assert len({x[:i]+x[i+1:] for x in relation}) == len(relation)
    for sets in product(*(subsets(range(len(a))) for a in alphabets)):
        if all(len(s) == 1 for s in sets):
            continue
        rel = [x for x in relation if all(z in s for z, s in zip(x, sets))]
        # Uniqueness means that a full triple projection has exactly
        # as many tuples as its product of three alphabet sizes.
        assert any(len(rel) < prod(len(s) for j, s in enumerate(sets) if j != i)
                   for i in range(4))

def blocks(nodes, stats):
    active = sorted(((t[0], i) for i, t in enumerate(nodes)
                     if not isinstance(t, int)), reverse=True)
    if not active:
        return int(nodes[0]+nodes[1] == nodes[2]+nodes[3])
    chosen = {active[0][1]}
    for (prev, _), (step, i) in zip(active, active[1:]):
        if prev > step*100:
            break
        chosen.add(i)
    alphabets = [t[1] if i in chosen else (t,) for i, t in enumerate(nodes)]
    relation = []
    total = 0
    for indices in product(*(range(len(a)) for a in alphabets)):
        sub = [a[i] for i, a in zip(indices, alphabets)]
        count = blocks(sub, stats)
        if count:
            relation.append(indices)
            total += count
    verify(relation, alphabets)
    stats[len(chosen)] += 1
    return total


if __name__ == "__main__":
    print("Band parameters", bands())
    stats = [0]*5
    x = tree(((1, 1, (1, 1)), 1, (1, (1, 1))), 100)
    assert all(p == Fraction(1, len(leaves(x))) for _, p in pruning(x))
    for j in (73, 87, 100, 101, 111):
        y = tree((1, ((1, 1), 1), (1, 1)), j)
        assert all(p == Fraction(1, len(leaves(y))) for _, p in pruning(y))
        expected = sum(a+b == c+d for a, b, c, d in
                       product(leaves(x), leaves(y), repeat=2))
        assert blocks([x, y, x, y], stats) == expected
        print("Root powers", 100, j, "equal sums", expected)
    assert min(stats[1:]) > 0
    print("Blocks by arity", stats[1:])
