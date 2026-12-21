"""Checks for projection.md. Run with the Python standard library.

The pi and e bounds and finite primal/dual certificates use rational arithmetic.
The Chebyshev tuples from Ten Advances, Ch. 2 (106)-(108), are illustrative.
They do not prove the passage to the large-dimension limit.
"""

from fractions import Fraction as Q
import math


def arctan_interval(invx, terms=24):
    value = sum(Q((-1) ** i, (2 * i + 1) * invx ** (2 * i + 1)) for i in range(terms))
    endpoint = value + Q((-1) ** terms, (2 * terms + 1) * invx ** (2 * terms + 1))
    return min(value, endpoint), max(value, endpoint)


def interval_certificate():
    alo, ahi = arctan_interval(5)
    blo, bhi = arctan_interval(239)
    plo, phi = 16 * alo - 4 * bhi, 16 * ahi - 4 * blo
    elo = sum(Q(1, math.factorial(i)) for i in range(40))
    ehi = elo + Q(2, math.factorial(40))
    assert (
        Q("1.315489246958913") ** 2
        < 2 * elo / phi
        < 2 * ehi / plo
        < Q("1.315489246958915") ** 2
    )
    assert (
        Q("0.308909319651716") ** 2
        < 27 * plo**3 / (8 * ehi**7)
        < 27 * phi**3 / (8 * elo**7)
        < Q("0.308909319651717") ** 2
    )
    print("Rational enclosures passed")


def moment_example():
    """Uniform marginals on seven integers, with signed differences in Z."""
    X = range(7)
    # k=3. Average the seven outer products for shifts modulo 7.
    # This proves the covariance inequality by a sum of squares.
    subsets = [{(a + t) % 7 for a in (0, 1, 3)} for t in X]
    Y = [[Q(sum(i in S and j in S for S in subsets), 7) for j in X] for i in X]
    for i in X:
        assert Y[i][i] == Q(3, 7) and sum(Y[i]) == Q(9, 7)
        assert all(Y[i][j] == (Q(3, 7) if i == j else Q(1, 7)) for j in X)
    shifts = set(range(-6, 7)) - {0}
    for w in shifts:
        assert sum(Y[i][j] for i in X for j in X if i - j == w) <= 1

    # k=4. A nonuniform integral solution exists, but uniform f is impossible.
    chosen = [0, 1, 4, 6]
    assert len({i - j for i in chosen for j in chosen if i != j}) == 12
    v = [1, 0, 0, 0, 0, 0, -1]
    M = [[1 + v[i] * v[j] for j in X] for i in X]
    delta = Q(sum(map(sum, M)), 49)
    beta = [Q(sum(row), 7) - delta for row in M]
    assert sum(beta) == 0 and sum(v) == 0
    assert all(M[i][j] == delta + beta[i] + beta[j] + v[i] * v[j] for i in X for j in X)
    charge = Q(4, 7) * sum(M[i][i] for i in X)
    charge += sum(
        max(0, max(M[i][j] for i in X for j in X if i - j == w)) for w in shifts
    )
    assert 16 * delta == 16 and charge == Q(106, 7) < 16 * delta
    print("Seven-point primal and separating matrix checks passed")


def estimate(nodes, top):
    def entropy(x):
        a = 2 * x / (1 + math.sqrt(1 + 4 * x))
        return math.log1p(a) + a * math.log1p(1 / a)

    def x(i):
        return top * math.cos(math.pi * i / (2 * nodes)) ** 2

    xs = [x(i + 0.5) for i in range(nodes)]
    ys = [x(i + 1) for i in range(nodes - 1)] + [0.0]
    exponent = math.fsum(entropy(a) - (entropy(b) if b else 0) for a, b in zip(xs, ys))
    one_minus_s = (
        math.fsum(0.25 / (a + 0.25 + math.sqrt(a * (a + 0.25))) for a in xs) / nodes
    )
    m = math.exp(exponent) * math.sqrt(2 * one_minus_s)
    coeff = (6 / math.e) ** 1.5 / (2 * math.sqrt(math.pi) * m**4)
    assert m > math.sqrt(2 * math.e / math.pi)
    return m, coeff


if __name__ == "__main__":
    interval_certificate()
    moment_example()
    for nodes, top in [
        (1, 0.13),
        (2, 0.4),
        (4, 0.6),
        (8, 1),
        (32, 4),
        (256, 16),
        (4096, 128),
    ]:
        m, coeff = estimate(nodes, top)
        print(f"nodes={nodes:4d}, R={top:5}, m={m:.12f}, coefficient={coeff:.12f}")
