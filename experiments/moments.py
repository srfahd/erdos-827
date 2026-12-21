"""Rational small-instance checks for moments.md, not the asymptotic proof.

Run with uv run --with python-flint==0.9.0 python -B experiments/moments.py
Each instance has one forbidden quartet and small row-balanced perturbations.
The continuous term in (7) is modeled by one atom of rational positive mass.
"""

from itertools import combinations
from math import comb, prod

from flint import fmpq as Q, fmpq_mat as Matrix


def subsets(s, r):
    return [frozenset(c) for c in combinations(sorted(s), r)]


def forests(r):
    """Enumerate all labelled simple forests by the subgraph criterion."""
    nodes = set(range(r))
    edges = subsets(nodes, 2)
    for size in range(r):
        for graph in combinations(edges, size):
            if all(sum(e <= s for e in graph) < m
                   for m in range(3, r + 1) for s in subsets(nodes, m)):
                yield [tuple(sorted(e)) for e in graph]


graphs = {r: list(forests(r)) for r in range(2, 5)}
assert [len(f) for f in graphs.values()] == [2, 7, 38]


def check(n):
    def forest(labels):
        return sum(prod(A[labels[i], labels[j]] for i, j in g)
                   for g in graphs[len(labels)])

    k = 5
    p = Q(k, n)
    vertices = set(range(n))
    sets = [subsets(vertices, r) for r in range(5)]
    forbidden = frozenset(range(4))
    A = Matrix(n, n)
    for i in vertices:
        A[i, i] = -1
    for a, b, c, d in [(0, 1, 2, 3), (0, 3, 5, 6), (0, 4, 8, 7)]:
        for i, j, sign in [(a, b, 1), (b, c, -1), (c, d, 1), (d, a, -1)]:
            A[i, j] += Q(sign, 200)
            A[j, i] = A[i, j]
    assert A == A.transpose() and all(sum(A[i, j] for j in vertices) == -1 for i in vertices)
    assert all(forest([i, j, i]) == A[i, j] ** 2 for i in vertices for j in vertices)

    def weight(s):
        return prod(1 + A[i, j] for i, j in combinations(sorted(s), 2))

    def star(s):
        products = [prod(A[i, u] for i in s) for u in vertices]
        atom = Q(1, 50) if s <= {0, 2, 4, 6, 8} else 0
        return p * (10 * sum(v + abs(v) for v in products) + atom)


    D = {s: weight(s) for level in sets[:3] for s in level}
    for r in (2, 3):
        # Incidence from r-sets to allowed (r+1)-sets, clearing denominators
        # in the equations for gamma and u from (6) and (9).
        rows = sets[r]
        cols = [s for s in sets[r + 1] if s != forbidden]
        incidence = Matrix([[int(s <= t) for t in cols] for s in rows])
        base = Matrix([[forest(sorted(t)) + (star(t) if r == 3 else 0)] for t in cols])
        weights = Matrix(len(cols), len(cols))
        for j, t in enumerate(cols):
            weights[j, j] = weight(t)
        rhs = (n - r) * Matrix([[D[s]] for s in rows]) - incidence * base
        operator = incidence * weights * incidence.transpose()
        correction = operator.solve(rhs)
        assert operator * correction == rhs and any(correction.entries())
        D.update(zip(cols, (base + weights * incidence.transpose() * correction).entries()))
    D[forbidden] = Q(0)
    assert all(value > 0 or s == forbidden for s, value in D.items())

    moment = {s: Q(comb(k, len(s)), comb(n, len(s))) * value for s, value in D.items()}
    for s in moment:
        if len(s) <= 3:
            assert sum(moment[s | {i}] for i in vertices) == k * moment[s]
    negative = []
    for window in sets[4]:
        total = 0
        for r in range(5):
            for selected in subsets(window, r):
                probability = sum((-1) ** j * moment[selected | extra]
                                  for j in range(5 - r)
                                  for extra in subsets(window - selected, j))
                if probability < 0:
                    negative.append((window, selected))
                total += probability
        assert total == 1

    # Test the whole matrix using the inertia of a principal block and
    # exact reconstruction, including the nullspace of the size identities.
    basis = sets[2] + sets[1] + sets[0]
    gram = Matrix([[moment[s | t] for t in basis] for s in basis])
    m = len(sets[2])
    block = Matrix([[gram[i, j] for j in range(m)] for i in range(m)])
    lift = Matrix(len(basis), m)
    for i in range(m):
        lift[i, i] = 1
    for i, s in enumerate(basis[m:], m):
        for j, t in enumerate(sets[2]):
            if s <= t:
                lift[i, j] = Q(1, k - 1 if s else comb(k, 2))
    assert lift * block * lift.transpose() == gram

    def test_pivots(mat):
        # Positive diagonal elimination, taking a Schur complement at each step.
        a = mat.tolist()
        for i in range(len(a)):
            if a[i][i] <= 0:
                return i, a[i][i]
            for j in range(i + 1, len(a)):
                q = a[j][i] / a[i][i]
                for b in range(i + 1, j + 1):
                    a[j][b] -= q * a[b][i]
        return len(a), Q(1)


    pivots, value = test_pivots(block)
    if n == 9:
        assert len(negative) == 4 and (forbidden, frozenset()) in negative
        assert pivots == 30 and value < 0
        print("n=9 control has four negative assignments and a negative pivot.")
    else:
        assert not negative and pivots == m
        print(f"n={n} has {16 * len(sets[4])} nonnegative assignments.")
        print(f"Order-{len(basis)} moment matrix PSD with rank {m}.")

    # The disjoint-pair bound uses the tensor factorization of a 3-edge path.
    array = Matrix(n, n, [(i * i + 2 * i + 5) % 17 - 8 for i in range(n * n)])
    middle = A * array
    for i in vertices:
        for j in vertices:
            middle[i, j] *= A[i, j]
    factored = middle * A.transpose()
    for i in vertices:
        for j in vertices:
            assert factored[i, j] == sum(A[i, h] * A[i, l] * A[j, l] * array[h, l]
                                          for h in vertices for l in vertices)


if __name__ == "__main__":
    check(9)
    check(10)
    print("Labelled forests 2, 7, 38. Exact size equations and tensor identity passed.")
