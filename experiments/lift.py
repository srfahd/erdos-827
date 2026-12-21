#!/usr/bin/env python3
"""Certify a local hyperbola construction by exact integer calculations.

Run with SymPy and distinct integer labels as positional arguments.
The default target is k=6. Label indices in the certificate start at zero.
The default test uses independent equations on five labels. With --transitive,
equations may use six labels and all equalities within a connected class count.
Both tests give sufficient conditions only.

For abscissae u_i = ±exp(t z_i) on xy=1, R²/2 is the product of
cosh(t(z_i+z_j)) over the three pairs, independently of the signs.
Its coefficient of t² is Q. Dividing a difference by t² gives an
analytic equation at zero to which the implicit function theorem applies.
"""

import argparse
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from math import comb

from sympy import Matrix, symbols


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def check_position(z):
    """Four distinct points on xy=1 are concyclic iff their abscissae multiply to 1."""
    if len(set(z)) != len(z):
        raise ValueError("Labels must be distinct")
    # The two signed copies of each label permit repetitions of multiplicity two.
    gap = min(abs(sum(four)) for four in combinations(z * 2, 4))
    if not gap:
        raise ValueError("A four-label sum vanishes with at most two copies per label")
    return gap


def score(z, triple):
    a, b, c = (z[i] for i in triple)
    return a*a + b*b + c*c + a*b + a*c + b*c


def gradient(z, triple):
    total = sum(z[i] for i in triple)
    return tuple(total + v if i in triple else 0 for i, v in enumerate(z))


def collisions(z, transitive=False):
    groups = defaultdict(list)
    for triple in combinations(range(len(z)), 3):
        groups[score(z, triple)].append(triple)
    for group in groups.values():
        for a, b in combinations(group, 2):
            if len(set(a + b)) == 5 or transitive:
                yield a, b


def closure(pairs):
    """All pairs of triples connected by imposed equations, never just equal Q."""
    groups = {}
    for a, b in pairs:
        merged = groups.get(a, frozenset([a])) | groups.get(b, frozenset([b]))
        for t in merged:
            groups[t] = merged
    return {edge for g in set(groups.values()) for edge in combinations(sorted(g), 2)}


def forest(pairs):
    """A spanning forest preferring equations on five labels.

    Every other row telescopes along a path. Thus changing spanning trees
    preserves the row space, rank and equalities for all nearby parameters.
    """
    selected = []
    for edge in sorted(pairs, key=lambda e: (len(set(e[0] + e[1])), e)):
        if edge not in closure(selected):
            selected.append(edge)
    return tuple(sorted(selected))


def find_cover(z, k=6, transitive=False):
    """Return a shortest independent cover or None if this criterion fails."""
    n = len(z)
    if not 5 <= k <= n:
        raise ValueError("Require 5 <= k <= number of labels")
    check_position(z)
    # Euler's identity puts every gradient difference in the orthogonal
    # complement of z. Each support covers at most C(n-5,k-5) targets.
    capacity = comb(n - 5, k - 5)
    target_count = comb(n, k)
    lower = (target_count + capacity - 1) // capacity
    # A forest of r equations can imply at most C(r+1,2) equalities.
    if lower > (comb(n, 2) if transitive else n - 1):
        return None

    pairs = sorted(collisions(z, transitive))
    indices = {edge: i for i, edge in enumerate(pairs)}
    rows = [tuple(u - v for u, v in zip(gradient(z, a), gradient(z, b))) for a, b in pairs]
    targets = list(map(frozenset, combinations(range(n), k)))
    covers = [frozenset(s for s in targets if set(a + b) <= s) for a, b in pairs]
    options = {s: [i for i, covered in enumerate(covers) if s in covered] for s in targets}
    if any(not opts for opts in options.values()):
        return None

    @lru_cache(maxsize=None)
    def extend(chosen, i):
        merged = tuple(sorted((*chosen, i)))
        if transitive:
            implied = closure(pairs[j] for j in merged)
            merged = tuple(indices[e] for e in forest(implied))
            gains = frozenset().union(*(covers[indices[e]] for e in implied))
        else:
            gains = covers[i]
        if Matrix([rows[j] for j in merged]).rank() != len(merged):
            return None
        return merged, gains

    @lru_cache(maxsize=None)
    def search(chosen, remaining, budget):
        if not remaining:
            return tuple(pairs[i] for i in chosen)
        if not budget or (not transitive and len(remaining) > budget * capacity):
            return None
        # A solution must connect two triples inside this target. Even if
        # their old path used other labels, we may include the direct edge
        # in a spanning tree and replace another edge of that path.
        target = min(remaining, key=lambda s: (len(options[s]), sorted(s)))
        for i in sorted(options[target], key=lambda j: (-len(remaining & covers[j]), j)):
            step = extend(chosen, i)
            if step is not None:
                extended, gains = step
                result = search(extended, remaining - gains, budget - 1)
                if result is not None:
                    return result
        return None

    for size in range(1 if transitive else lower, min(n - 1, len(pairs)) + 1):
        if transitive and comb(size + 1, 2) < lower:
            continue
        result = search((), frozenset(targets), size)
        if result is not None:
            return result
    return None


def certify(z, k, cover, transitive=False):
    """Recheck the chosen equalities, a full row minor and every signed k-set."""
    variables = symbols(f"z0:{len(z)}")
    values = dict(zip(variables, z))
    rows = []
    for a, b in cover:
        support = set(a + b)
        check(5 <= len(support) <= 5 + transitive and score(z, a) == score(z, b),
              "Invalid collision")
        # Differentiate the symbolic Q independently of the search's gradient code.
        f = score(variables, a) - score(variables, b)
        rows.append([f.diff(v).subs(values) for v in variables])
        print(f"  {a} = {b}, Q = {score(z, a)}, support = {sorted(support)}")
    jac = Matrix(rows)
    columns = jac.rref()[1]
    check(len(columns) == len(rows), "Dependent gradients")
    determinant = jac[:, columns].det()
    check(determinant != 0 and jac * Matrix(z) == Matrix.zeros(len(rows), 1), "Invalid minor")
    print("Jacobian:", jac.tolist())
    print("Minor columns:", columns, "determinant:", determinant)

    usable = closure(cover) if transitive else set(cover)
    for a, b in sorted(usable - set(cover)):
        print(f"  Implied: {a} = {b}, support = {sorted(set(a + b))}")
    supports = [set(a + b) for a, b in usable]
    # Two opposite copies give equal radii with any two other points.
    # With all labels distinct, a selected collision works for all sign choices.
    opposite = covered = 0
    for selected in combinations(range(len(z) * 2), k):
        distinct = {i // 2 for i in selected}
        if len(distinct) < k:
            opposite += 1
        else:
            check(any(s <= distinct for s in supports), f"Uncovered labels {sorted(distinct)}")
            covered += 1
    check(covered == comb(len(z), k) * 2**k, "Incorrect signed count")
    check(covered + opposite == comb(2 * len(z), k), "Incomplete enumeration")
    print(f"Signed {k}-sets: {opposite} with opposite copies, {covered} covered by equations.")
    print(f"Local construction on {2 * len(z)} points gives n_{k} >= {2 * len(z) + 1}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("labels", nargs="+", type=int)
    parser.add_argument("--k", type=int, default=6)
    parser.add_argument("--transitive", action="store_true",
                        help="allow six-label equations and use transitive equality")
    args = parser.parse_args()
    z = tuple(args.labels)
    try:
        cover = find_cover(z, args.k, args.transitive)
    except ValueError as exc:
        parser.error(str(exc))
    print("Labels:", z, "minimum absolute four-label sum:", check_position(z))
    if cover is None:
        parser.exit(1, "No independent cover for these inputs in this mode.\n")
    print(f"Independent cover of size {len(cover)}:")
    certify(z, args.k, cover, args.transitive)


if __name__ == "__main__":
    main()
