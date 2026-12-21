"""Finite exact checks for special.md. Run with Python 3.9+."""

from collections import Counter
from fractions import Fraction
from functools import reduce
from itertools import combinations, product
from math import factorial, prod
from operator import xor


def grid(d, base):
    axis = [sum(((x >> i) & 1) * base**i for i in range(d)) for x in range(2**d)]
    return [(x, y) for y in axis for x in axis]


def sub(a, b):
    return a[0] - b[0], a[1] - b[1]


def det(a, b):
    return a[0]*b[1] - a[1]*b[0]


def sq(a):
    return a[0]**2 + a[1]**2


def diameter2(a, b, c):
    u, v = sub(b, a), sub(c, a)
    if det(u, v):
        return Fraction(sq(u)*sq(v)*sq(sub(u, v)), det(u, v)**2)


def cyclic(a, b, c, d):
    u, v, w = sub(b, a), sub(c, a), sub(d, a)
    return sq(u)*det(v, w) - sq(v)*det(u, w) + sq(w)*det(u, v) == 0


def classify(a, b, c, d):
    e = (a[0]+b[0]-d[0], a[1]+b[1]-d[1])
    if e == c:
        return "parallelogram"
    if cyclic(a, b, c, d):
        return "circle"
    assert len({a, b, c, e}) == 4 and cyclic(a, b, c, e)
    return "half-turn"


def ties():
    grids = [grid(2, t) for t in (2, -2, 3)]
    # At d=2, eleven distinct regular evaluations suffice since deg F <= 10.
    probes = [grid(2, t) for t in range(5, 16)]
    radii, signatures = {}, {}
    for triple in combinations(range(16), 3):
        def measure(points):
            return diameter2(*(points[i] for i in triple))

        values = tuple(map(measure, grids))
        if None not in values:
            key = frozenset(triple)
            radii[key] = values
            signatures[key] = tuple(map(measure, probes))
            assert None not in signatures[key]

    counts, classes = Counter(), Counter()
    for t, u in combinations(radii, 2):
        if signatures[t] == signatures[u]:
            assert radii[t] == radii[u]
            counts[len(t | u)] += 1
        if len(t & u) != 2:
            continue
        a, b = t & u
        c, d = t ^ u
        parallel = 0
        for k in (0, 1):
            if radii[t][k] == radii[u][k]:
                case = classify(*(grids[k][i] for i in (a, b, c, d)))
                classes[(2, -2)[k], case] += 1
                parallel += case == "parallelogram"
        # AND and OR encode the two-bit sum in each position.
        assert (parallel == 2) == ((a & b, a | b) == (c & d, c | d))
        if parallel == 2:
            assert a ^ b ^ c ^ d == 0

    # (0,0)+(2,1)=(1,0)+(1,1) at base 2 uses a carry.
    t, u = frozenset([0, 6, 1]), frozenset([0, 6, 5])
    assert classify(*(grids[0][i] for i in (0, 6, 1, 5))) == "parallelogram"
    assert radii[t][0] == radii[u][0] and radii[t][1] != radii[u][1]
    assert len(radii) == 512 and counts == {4: 1084, 5: 1880, 6: 4220}
    print(f"d=2: {len(radii)} surviving triples, polynomial ties by union size {dict(counts)}")
    for base in (2, -2):
        cases = {case: v for (t, case), v in classes.items() if t == base}
        assert cases == {"circle": 1016, "half-turn": 560, "parallelogram": 316}
        print(f"Four-label ties at {base}: {cases}")


def shapes(d):
    # Include repetitions and collinearities in the upper bound.
    w = Counter((sub(b, a), sub(c, a)) for a, b, c in product(grid(d, 3), repeat=3))
    total = sum(v*v for v in w.values())
    assert len(w) == 7**(2*d) and total == 10**(2*d)
    print(f"d={d}: {len(w)} ordered shapes, squared multiplicities sum to {total}")


def sampling():
    # A size-eight example in six bits with exactly one dependent six-set.
    sample = (0, 1, 2, 4, 8, 15, 16, 32)
    q, n = len(sample), 64
    assert all(reduce(xor, group) for group in combinations(sample, 4))

    # Orbit size for an ordered affine-independent j-tuple.
    def orbit(j):
        return n * prod(n - 2**i for i in range(j-1))

    for j in range(3, 7):
        groups = list(combinations(sample, j))
        dependent = sum(j == 6 and reduce(xor, g) == 0 for g in groups)
        p = Fraction((len(groups)-dependent)*factorial(j), orbit(j))
        assert 0 < p <= Fraction(1, q**j)
        print(f"j={j}: independent inclusion probability {p}")
    assert dependent == 1
    # In a dependent sextuple any five determine the sixth.
    p = Fraction(dependent*factorial(6), orbit(5))
    assert 0 < p <= Fraction(2, q**6)
    print(f"j=6: dependent inclusion probability {p}")


if __name__ == "__main__":
    ties()
    shapes(2)
    shapes(3)
    sampling()
