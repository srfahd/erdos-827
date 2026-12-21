#!/usr/bin/env python3
"""Integer stage of reconstruction.md, Section 4 (Python 3.9+, standard library).

Inputs are already decoded tables. The examples do not generate the full list
of realizable tables and therefore cannot determine the geometric threshold.
"""

from collections import defaultdict
from functools import lru_cache
from itertools import accumulate, combinations, zip_longest
from math import comb

if __package__:
    from . import cube
else:
    import cube


class Table:
    """Pack slots into bits. Optional one-based block numbers follow enabled order."""

    def __init__(self, enabled, forbidden=(), conflicts=(), blocks=None):
        labels = tuple(enabled)
        bit = {label: 1 << i for i, label in enumerate(labels)}
        if len(bit) != len(labels):
            raise ValueError("Enabled indices must be distinct")
        self.slots = tuple(bit.values())
        self.blocks = None if blocks is None else tuple(blocks)
        if self.blocks is not None:
            if len(self.blocks) != len(labels) or any(type(b) is not int or b < 1 for b in self.blocks):
                raise ValueError("Supply one positive integer block number per enabled slot")
            ordered = sorted(zip(self.blocks, self.slots))
            self.ordered_slots = tuple(slot for _, slot in ordered)
            self.prefix = tuple(accumulate((b for b, _ in ordered), initial=0))

        def pack(edge, sizes):
            indices = tuple(edge)
            if (len(indices) not in sizes or len(set(indices)) != len(indices)
                    or not all(i in bit for i in indices)):
                raise ValueError(f"Invalid edge {indices}")
            return sum(bit[i] for i in indices)

        self.forbidden = {pack(e, (2, 3, 4)) for e in forbidden}
        self.conflicts = {pack(e, (4, 5, 6)) for e in conflicts}

    def candidates(self, j):
        """Size-j subsets for the witness scan only. Each slot is a single bit."""
        if self.blocks is None:
            yield from combinations(self.slots, j)
            return

        # Depth-first include/exclude recursion with an explicit stack for large j.
        # The cheapest completion uses the next 'need' slots in block order.
        stack = [(0, j, 2 * j, ())]
        while stack:
            i, need, budget, chosen = stack.pop()
            if need == 0:
                yield chosen
                continue
            if i + need > len(self.slots) or self.prefix[i + need] - self.prefix[i] > budget:
                continue
            cost = self.prefix[i + 1] - self.prefix[i]
            stack.append((i + 1, need, budget, chosen))
            stack.append((i + 1, need - 1, budget - cost, chosen + (self.ordered_slots[i],)))

    def edges(self, k):
        """Include valid rainbow k-sets. Conflicts prevent these edges."""
        edges = self.forbidden.copy()
        for chosen in combinations(self.slots, k):
            mask = sum(chosen)
            if avoids(mask, self.forbidden) and avoids(mask, self.conflicts):
                edges.add(mask)
        return edges


def avoids(mask, edges):
    return all(mask & edge != edge for edge in edges)


def coefficients(table, k):
    """Count edge-free subsets by size, including trailing zeros."""
    edges = table.edges(k)
    return tuple(sum(avoids(sum(s), edges) for s in combinations(table.slots, j))
                 for j in range(len(table.slots) + 1))


def inclusion_exclusion(table, k):
    """Expand B_T by edge families. Exponential in edge count, for tiny tables."""
    edges = table.edges(k)
    n = len(table.slots)
    result = [0] * (n + 1)
    for size in range(len(edges) + 1):
        for family in combinations(edges, size):
            union = 0
            for edge in family:
                union |= edge
            u = bin(union).count("1")
            for j in range(u, n + 1):
                result[j] += (-1)**size * comb(n - u, j - u)
    return tuple(result)


def combined_coefficients(tables, k, method=coefficients):
    """Coefficients of the sum of B_T, retaining duplicate tables."""
    total = (0,)
    for table in tables:
        total = tuple(a + b for a, b in zip_longest(total, method(table, k), fillvalue=0))
    return total


def first_missing(tables, k, U):
    """First j in 0..U with no witness, or None. Where supplied, block sums must be ≤2j."""
    tables = tuple(tables)

    @lru_cache(maxsize=16384)
    def has_conflict(table, mask):
        return not avoids(mask, table.conflicts)

    def has_witness(table, j):
        for s in table.candidates(j):
            if avoids(sum(s), table.forbidden) and all(
                    has_conflict(table, sum(t)) for t in combinations(s, k)):
                return True
        return False

    for j in range(U + 1):
        if not any(has_witness(table, j) for table in tables):
            return j
    return None


def cube_table():
    points = tuple(map(cube.project, cube.CUBE))
    cube.certify_position(points)
    groups = defaultdict(list)
    for triple, r2 in cube.radius_table(points).items():
        groups[r2].append(triple)
    supports = (set(a + b) for group in groups.values() for a, b in combinations(group, 2))
    return Table(range(len(points)), conflicts=supports)


def check_budget():
    blocks = (4, 1, 1, 3, 2, 6)
    table = Table([14, 2, 6, 0, 9, 7], blocks=blocks)
    counts = []
    for j in range(len(blocks) + 2):
        expected = [sum(table.slots[i] for i in s) for s in combinations(range(len(blocks)), j)
                    if sum(blocks[i] for i in s) <= 2 * j]
        actual = [sum(s) for s in table.candidates(j)]
        cube.check(sorted(actual) == sorted(expected), f"Block budget mismatch at size {j}")
        counts.append(len(actual))
    cube.check(first_missing([table], 7, 7) == 5, "Budget ignored in witness scan")
    full = tuple(comb(6, j) for j in range(7))
    cube.check(coefficients(table, 7) == inclusion_exclusion(table, 7) == full,
               "Block budget changed the polynomial")
    print("Block budget, exhaustive and pruned counts agree:", counts)


def main():
    check_budget()
    # Abstract test. Slot 6 is disabled. Slots 7 and 8 coincide, lie on the
    # line through 0,1 and on the circle through 2,3,4.
    toy = Table([0, 1, 2, 3, 4, 5, 7, 8, 9],
                [(7, 8), (0, 1, 7), (0, 1, 8), (2, 3, 4, 7), (2, 3, 4, 8)],
                [(0, 2, 5, 9), (1, 2, 3, 5, 9), (0, 1, 2, 3, 4, 5)])
    direct = coefficients(toy, 6)
    cube.check(direct == inclusion_exclusion(toy, 6) == (1, 9, 35, 75, 93, 63, 11, 0, 0, 0),
               "Abstract table mismatch")
    tables = [Table([]), toy]
    cube.check(combined_coefficients(tables, 6) == combined_coefficients(tables, 6, inclusion_exclusion)
               == (2,) + direct[1:], "Sum of table polynomials")
    cube.check(first_missing(tables, 6, 7) == 7, "Multiple tables")
    cube.check(first_missing([toy], 6, 6) is None, "Premature termination")
    print("Abstract table, k=6, both methods agree:", direct)

    projected = cube_table()
    cube.check(len(projected.conflicts) == 460, "Cube conflict supports")
    expected7 = (1, 16, 120, 560, 1820, 4368, 8008, 11200, 11190,
                 7200, 2776, 560, 40, 0, 0, 0, 0)
    expected8 = tuple(comb(16, j) for j in range(17))
    for k, expected, missing in ((7, expected7, 13), (8, expected8, 17)):
        counts = coefficients(projected, k)
        cube.check(counts == expected, "Cube coefficients")
        cube.check(first_missing((projected,), k, 17) == missing, "Cube scan")
        print(f"Cube only, k={k}, first missing size {missing}, B_T coefficients:", counts)
    print("These examples do not determine n_k for arbitrary planar sets.")


if __name__ == "__main__":
    main()
