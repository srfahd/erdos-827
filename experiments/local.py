"""Exact finite checks for local.md, using two disjoint squares.

Here a full law is available, so we can test all the local equations against
a known answer. The independent-label projection and product normalization
are checked separately. Neither test establishes the asymptotic estimates.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod

n, k, t = 8, 5, 4
X = range(n)
coordinates = [(i, j, 0, 0, 0) for i, j in product(range(2), repeat=2)] + [
    (0, 0, i, j, 1) for i, j in product(range(2), repeat=2)
]
pairs = defaultdict(list)
for i, j in product(X, repeat=2):
    if i != j:
        w = tuple(a - b for a, b in zip(coordinates[i], coordinates[j]))
        pairs[w].append(frozenset((i, j)))


def sidon(A):
    return all(sum(B <= A for B in group) <= 1 for group in pairs.values())


def subsets(A, s):
    return map(frozenset, combinations(A, s))


def baseline(s):
    return Q(comb(k, s), comb(n, s))


def check_laws():
    full = [A for A in subsets(X, k) if sidon(A)]
    assert len(full) == 48
    moments = {}
    weights = {}
    for s in range(t + 1):
        for A in subsets(X, s):
            moments[A] = Q(sum(A <= S for S in full), len(full))
            weights[A] = moments[A] / baseline(s)
            if s == 1:
                assert weights[A] == 1
    assert {weights[A] for A in subsets(X, 2)} == {Q(14, 15), Q(21, 20)}

    h = {}
    for B in subsets(X, t):
        W = prod(weights[A] for A in subsets(B, 2)) if sidon(B) else 0
        h[B] = weights[B] / W if W else Q(1)
        assert h[B] > 0 and W * h[B] == weights[B]
    assert len(set(h.values())) >= 3
    scale = Q(n ** (t - 2), (n - 2) * (n - 3))
    for u, v in product(X, repeat=2):
        total = Q(0)
        for a, b in product(X, repeat=2):
            B = frozenset([u, v, a, b])
            if len(B) == t and sidon(B):
                W = prod(weights[A] for A in subsets(B, 2))
                total += scale * W * h[B]
        assert total / n**2 == (weights[frozenset((u, v))] if u != v else 0)

    def atom(A, B):
        return sum(
            (-1) ** s * moments[A | U] for s in range(len(B) + 1) for U in subsets(B, s)
        )

    count = 0
    for s in range(t + 1):
        for U in subsets(X, s):
            for m in range(s + 1):
                for A in subsets(U, m):
                    B = U - A
                    nu = atom(A, B)
                    assert nu == Q(sum(A <= S and not B & S for S in full), len(full))
                    if s < t:
                        assert sum(atom(A | {i}, B) for i in X if i not in B) == k * nu
                    if s <= t - 2:
                        for group in pairs.values():
                            assert sum(atom(A | C, B) for C in group if not B & C) <= nu
                    count += 1
    print(
        count,
        "assignments, all size equations and conditioned difference bounds passed",
    )


def check_projection():
    e = [[Q((i * j + 3 * i + 3 * j) % 7 - 3) for j in X] for i in X]
    e0 = sum(map(sum, e)) / n**2
    e1 = [sum(row) / n - e0 for row in e]

    def e2(i, j):
        return e[i][j] - e1[i] - e1[j] - e0

    def lift(labels):
        return (
            e0
            + sum(e1[i] for i in labels)
            + sum(e2(i, j) for i, j in combinations(labels, 2))
        )

    for i, j in product(X, repeat=2):
        assert (
            sum(lift((i, j, a, b)) for a, b in product(X, repeat=2)) / n**2 == e[i][j]
        )
    print("Conditional projection passed on all 64 ordered rows")


if __name__ == "__main__":
    check_laws()
    check_projection()
