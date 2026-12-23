"""Exact power checks and finite counting examples for notes/local-blocks.md."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def check(condition, name):
    if not condition:
        raise ArithmeticError(name)


def powers():
    g = F(9385, 8747)
    beta = g - F(1, 2)
    linear = (2 * beta - 1) / 7
    almost_all = (4 * beta - 1) / 18
    check(linear == F(1276, 61229) < F(1, 24), "ordered forest saving")
    # k/t between 0 and 2. At larger ratios the shared positions suffice.
    for shared in (F(0), F(2)):
        loss = (1 - shared / 2) / 12 + shared * linear
        check(loss >= 2 * linear, "forest interpolation")
    check(linear < min(beta / 4, F(1, 6)), "sampling interval")
    check(1 - 2 * beta + 7 * linear == 0, "ordered union and growth")
    check(5 * linear < beta, "ordered geometric series")
    check(5 + 35 - 70 * beta == -F(925, 8747), "common pivots")
    check(1 < 2 * beta < F(5, 4), "one-block converse")
    check(linear < almost_all == F(11299, 157446) < (2 * g - 1) / 9,
          "ordered upper bound for almost all")
    # M has exponent 2-beta. The conditional moment terms are decreasing
    # when d decreases, so test the upper endpoint of the sampling interval.
    d = min(beta / 4, F(1, 6))
    p = d - F(1, 2)
    check(2 - beta > 1, "disjoint supports")
    check(2 - beta + 4 * p == 4 * d - beta <= 0, "Mp^4")
    check(1 + 3 * p == 3 * d - F(1, 2) <= 0, "N^2 p^3")
    check(F(1, 2) + 2 * p < 0 and p < 0, "N p^2 and p")
    print("Ordered model, linear threshold", linear, "almost-all upper", almost_all)

    # The margins here are affine on 1 <= s <= 5/4. Use endpoints,
    # the harmonic exponent and the single-block exponent.
    for s in (F(1), g, 2 * beta, F(5, 4)):
        delta = (2 * s - 1) / 9
        check(1 - 2 * s + 9 * delta == 0 and 5 * delta < s,
              "uniform union and geometric series")
        check(12 - 12 * s <= 0 and (12 - 12 * s == 0) == (s == 1),
              "uniform common pivots")
        check(5 - s + 5 * (s / 5 - 1) == 0, "five-vertex deletions")
        check(6 - s + 6 * (s / 5 - 1) == s / 5, "six-vertex deletions")
        check((3 - s) / 2 - 2 * (5 - s) / 9 == (7 - 5 * s) / 18 > 0,
              "unperturbed list interval")
        for epsilon in (F(1, 200), F(1, 100000)):
            nu = epsilon / 200
            a = nu / 100
            c = 2 * (5 - s) / 9 - epsilon / 2
            d = 5 - s - nu
            b = (c + (3 - s - 6 * a) / 2) / 2
            check(1 - c == delta + epsilon / 2, "seed exponent")
            check(max(1 + d, 3 + 2 * b, 4) < 6 - s - 6 * a,
                  "short lists and overlapping records")
            check(d > F(18, 5) and 0 < c < 2 * d / 9, "tree initial gap")
            for j, saving in enumerate((b, d - 2, d - 1, d), start=1):
                check(saving > j * c, "partial row overlap")
            gap = 2 * d / 9 - c
            for _ in range(20):
                if c == 0:
                    break
                c = 2 * max(F(0), 5 * c - d)
                gap *= 10
                check(c == max(F(0), 2 * d / 9 - gap), "tree recurrence")
            check(c == 0 and 5 * c - d < 0, "forced row at top")
    print("Uniform exponents, short lists, overlap margins and recurrence checked.")


def forest_example(t, colors, nblocks=4):
    """Check a minimal violation and enumerate every block assignment."""
    triples = list(combinations(range(t), 3))
    groups = defaultdict(list)
    for triple in triples:
        groups[colors[triple]].append(triple)
    forest = [(group[0], e) for group in groups.values() for e in group[1:]]
    for group in groups.values():
        check(all(len(set(e) & set(f)) <= 1 for e, f in combinations(group, 2)),
              "proper color class")
    lam = F(199, 100)
    check(len(forest) >= lam * t, "violation")
    for size in range(1, t):
        for subset in combinations(range(t), size):
            used = {colors[e] for e in combinations(subset, 3)}
            check(comb(size, 3) - len(used) < lam * size, "minimal violation")
    supports = [(set(e) | set(f), set(e) ^ set(f)) for e, f in forest]
    k = sum(len(all_slots) == 5 for all_slots, _ in supports)
    for v in range(t):
        check(sum(v in slots for slots, _ in supports) >= 2, "deletion loss")
    unshared = set().union(*(single for _, single in supports))
    check(2 * (t - len(unshared)) <= k, "shared slots")
    assigned = set()
    steps = 0
    for slots, single in supports:
        if single - assigned:
            steps += 1
            assigned.update(slots)
    check(12 * steps >= 2 * t - k and unshared <= assigned, "greedy saving")

    def bin_index(i, j, l):
        return (i * j + j * l + l * i) // nblocks

    indices = range(nblocks, 2 * nblocks)
    count = 0
    for assignment in product(indices, repeat=t):
        def entry(e):
            return bin_index(*(assignment[i] for i in e))
        count += all(entry(e) == entry(f) for e, f in forest)
    check(nblocks <= count <= nblocks ** (t - steps), "admissible assignments")
    print("Forest slots", t, "comparisons", len(forest), "shared", k,
          "assignments", count, "upper", nblocks ** (t - steps))


def forests():
    for modulus in (6, 7):
        forest_example(6, {e: sum(e) % modulus for e in combinations(range(6), 3)})
    # Four translation orbits give fourteen comparisons of disjoint triples.
    colors = {e: e for e in combinations(range(7), 3)}
    for first, second in (((0, 1, 2), (3, 4, 6)), ((0, 1, 4), (3, 5, 6))):
        for i in range(7):
            e, f = (tuple(sorted((v + i) % 7 for v in triple))
                    for triple in (first, second))
            colors[f] = e
    forest_example(7, colors)


def supports_example():
    """Enumerate one pivot's additive coloring and all samples of its block."""
    n, t = 12, 9
    groups = defaultdict(list)
    for a, b in combinations(range(n), 2):
        groups[(a + b) % n].append(frozenset((a, b)))
    pairs = [(e, f) for g in groups.values() for e, f in combinations(g, 2)]
    check(2 * len(pairs) >= F(comb(n, 2) ** 2, len(groups)) - comb(n, 2),
          "within-block Cauchy")
    family = {e | f for e, f in pairs}
    check(all(len(e) == 4 for e in family) and len(pairs) <= 3 * len(family),
          "four-vertex supports")
    # Thin the family so the small sample gives a nontrivial probability.
    family = sorted(family, key=sorted)[::4]
    degrees = Counter(triple for e in family for triple in combinations(sorted(e), 3))
    check(max(degrees.values()) <= 3, "three fixed vertices")
    unions = Counter(e | f for e, f in combinations(family, 2) if e.isdisjoint(f))
    samples = {}
    for subset in combinations(range(n), t):
        s = frozenset(subset)
        samples[s] = sum(m for q, m in unions.items() if q <= s)
    mean = F(sum(samples.values()), len(samples))
    second = F(sum(x * x for x in samples.values()), len(samples))
    check(mean == F(sum(unions.values()) * comb(t, 8), comb(n, 8)) > 0,
          "support pair expectation")
    p = F(t, n)
    total = F(0)
    for q, multiplicity in unions.items():
        conditional = F(sum(x for s, x in samples.items() if q <= s), comb(n - 8, t - 8))
        check(conditional <= sum(p ** (4 - len(e & q)) for e in family) ** 2,
              "conditional disjoint pair count")
        total += multiplicity * conditional * F(comb(t, 8), comb(n, 8))
    check(total == second, "conditional second moment")
    success = F(sum(x > 0 for x in samples.values()), len(samples))
    check(1 > success >= mean ** 2 / second, "sampling Cauchy")
    print("Block supports", len(family), "samples", len(samples),
          "first and second moments", mean, second, "success probability", success)


if __name__ == "__main__":
    powers()
    forests()
    supports_example()
