"""Independent finite checks for block-colors.md, using integer arithmetic."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

from paired_pivots import check


def powers():
    g = F(9385, 8747)
    w = g - F(1, 2)
    check(w > F(1, 2) and F(3, 2)-2*w > 0, "palette and pair growth")
    check(3+3*g+40*(F(3, 2)-3*w) < 0, "triple union")
    check(6-g == F(43097, 8747) and 5-g == F(34350, 8747), "energies")
    check(3*g/5 > F(1, 2), "rainbow pair count")
    check(5-2*w == 6-2*g, "second moment")
    check(6-2*g < F(319811, 78723), "second moment upper bound")
    check(1+g+F(5, 2)-2*g-3 == -w, "row mass")
    check(10**4 * F(2, 100)**3 < 1 and 100*w > 15, "pattern union")
    geometry = F(280+3*726, 761)
    model = F(9, 2)-g
    check(geometry < model, "geometric separation")
    print("rainbow exponent", g/5, "geometric separation", model-geometry)


def bucket(i, j, k, N):
    return (i*j+j*k+k*i)//N


def bins(N):
    labels = range(N, 2*N)
    for i, j in product(labels, repeat=2):
        check(len({bucket(i, j, k, N) for k in labels}) == N, "monotonicity")
    # Count ordered sextuples allowing coincident indices, by two methods.
    total = 0
    for i, l in product(labels, repeat=2):
        counts = Counter((bucket(i, j, k, N), bucket(l, j, k, N))
                         for j, k in product(labels, repeat=2))
        total += sum(v*v for v in counts.values())
    if N <= 9:
        direct = 0
        for i, l, j, k, a, b in product(labels, repeat=6):
            if (bucket(i, j, k, N) != bucket(i, a, b, N)
                    or bucket(l, j, k, N) != bucket(l, a, b, N)):
                continue
            s, u, z, v = j+k, a+b, j-k, a-b
            check(abs(s-u)*(1+abs(i-l)) <= 4*N, "sums")
            check(abs(z*z-v*v-(s-u)*(4*i+s+u)) < 4*N, "differences")
            direct += 1
        check(direct == total, "index census")
    print("N", N, "coarse sextuples", total, "normalized", F(total, N**4))


def test_graph():
    # Complete enumeration on a small constraint graph with six colors.
    # This checks the update of conditional laws, with no asymptotic claim.
    edges = [(0, 1), (2, 3), (4, 5)]
    tests = [(0, 2), (1, 4), (3, 5)]
    colors = list(range(6))
    states = [a for a in product(colors, repeat=6)
              if all(a[i] != a[j] for i, j in edges)]
    for x, y in tests:
        by_others = Counter()
        direct = Counter()
        for a in states:
            key = tuple(z for i, z in enumerate(a) if i not in (x, y))
            by_others[key] += 1
            if a[x] == a[y]:
                direct[key] += 1
        for key in by_others:
            fixed = dict(zip([i for i in range(6) if i not in (x, y)], key))

            def allowed(i):
                return set(colors)-{fixed[j] for e in edges if i in e
                                    for j in e if j != i}

            A, B = allowed(x), allowed(y)
            check(by_others[key] == len(A)*len(B), "conditional product")
            check(direct[key] == len(A & B), "conditional overlap")
        states = [a for a in states if a[x] != a[y]]
        edges.append((x, y))
        print("after inequality", (x, y), len(states), "colorings")


if __name__ == "__main__":
    powers()
    for N in [2, 5, 9, 16, 32]:
        bins(N)
    test_graph()
