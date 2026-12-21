#!/usr/bin/env python3
"""Enumerate bad point sets as in filter.md, Section 3 (Python 3.10+, standard library).

Run python3 -B experiments/filtering.py for exhaustive comparisons on small
inputs. These do not generate the full list of realizable tables.
"""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
from math import prod

if __package__:
    from . import cube, table
else:
    import cube
    import table


class Search:
    """Keep the first slot of each point, using the table's complete pair tests.

    All masks use the original slot bits. Block budgets belong to the separate
    witness scan and would break heredity here.
    """

    def __init__(self, t, k):
        if k < 0:
            raise ValueError("k must be nonnegative")
        duplicates = {e ^ (e & -e) for e in t.forbidden if e.bit_count() == 2}
        self.slots = tuple(x for x in t.slots if x not in duplicates)
        self.weights = {x: 1 for x in self.slots}
        for e in t.forbidden:
            if e.bit_count() == 2 and (e & -e) in self.weights:
                self.weights[e & -e] += 1
        self.forbidden = t.forbidden
        self.six = tuple(e for e in t.conflicts if e.bit_count() == 6)
        self.k = k
        self.levels = {}

        @lru_cache(maxsize=16384)
        def has_conflict(mask):
            return not table.avoids(mask, t.conflicts)

        self.has_conflict = has_conflict

    def is_bad(self, mask):
        if not table.avoids(mask, self.forbidden):
            return False
        if mask.bit_count() < self.k:
            return True
        chosen = (x for x in self.slots if x & mask)
        return all(self.has_conflict(sum(s)) for s in combinations(chosen, self.k))

    def coefficient(self, j):
        """Count original slot choices after restoring coincidence multiplicities."""
        return sum(prod(w for x, w in self.weights.items() if mask & x)
                   for mask in self.bad_sets(j))

    def minimum(self, h):
        """Minimum number of distinct six-point supports, or None if infeasible."""
        smaller = self.bad_sets(h)
        if not smaller:
            return None
        if h < 6 or not self.six:
            return 0
        return min(sum(mask & e == e for e in self.six) for mask in smaller)

    def candidates(self, core, h, minimum):
        """Count a support at x precisely when x is its sole point outside H."""
        degree = Counter()
        if minimum:
            for edge in self.six:
                outside = edge & ~core
                if outside.bit_count() == 1:
                    degree[outside] += 1
        return tuple(x for x in self.slots if not x & core
                     and h * degree[x] >= 6 * minimum
                     and table.avoids(core | x, self.forbidden))

    def proposals(self, j):
        if j > len(self.slots):
            return ()
        if j < 8:
            return map(sum, combinations(self.slots, j))

        b = j // 4
        h, s = (b + 1) // 2, (5 * j + 7) // 8
        minimum = self.minimum(h)
        if minimum is None:
            return ()
        # A solution may be generated from many cores. Verify each union once.
        return {core | sum(extra) for core in self.bad_sets(s)
                for extra in combinations(self.candidates(core, h, minimum), j - s)}

    def bad_sets(self, j):
        """All size-j point sets in general position without a rainbow k-set."""
        if j < 0:
            raise ValueError("j must be nonnegative")
        if j not in self.levels:
            self.levels[j] = frozenset(mask for mask in self.proposals(j) if self.is_bad(mask))
        return self.levels[j]


def sum_until_zero(tables, k, cutoff):
    """Return the sum's coefficients through its first zero (inclusive if found)."""
    searches = [Search(t, k) for t in tables]
    result = []
    for j in range(cutoff + 1):
        count = sum(search.coefficient(j) for search in searches)
        result.append(count)
        if count == 0:
            break
    return tuple(result)


def compare(t, k, slots=None):
    """Brute force uses explicit rainbow edges, independent of the recursive scan."""
    search = Search(t, k)
    if slots is None:
        slots = t.slots
    cube.check(search.slots == slots, "Wrong coincidence representatives")
    edges = t.edges(k)
    counts = {}
    for j in range(len(slots) + 2):
        direct = {sum(s) for s in combinations(slots, j) if table.avoids(sum(s), edges)}
        cube.check(search.bad_sets(j) == direct, f"Enumeration mismatch at k={k}, j={j}")
        counts[j] = len(direct)
    return counts


def check_filter():
    # The prescribed split first permits h >= 6 at j = 44. Exercise the same
    # filter directly on smaller cores, with exact geometric conflict data.
    points = ((0, 1), (4, -2), (-2, 5), (0, 0), (-3, -4),
              (-5, -1), (2, 8), (-4, 0), (-6, 1))
    cube.certify_position(points)
    groups = defaultdict(list)
    for triple, radius in cube.radius_table(points).items():
        groups[radius].append(triple)
    supports = [set(a + b) for group in groups.values() for a, b in combinations(group, 2)]
    cube.check(supports == [set(range(6)), {0, 1, 2, 3, 4, 6}], "Unexpected collisions")
    t = table.Table(range(len(points)), conflicts=supports)
    for h in (6, 7):
        search = Search(t, h)
        minimum = search.minimum(h)
        core = sum(t.slots[:6]) | (t.slots[7] if h == 7 else 0)
        cube.check(minimum == 1 and core in search.bad_sets(h), "Wrong calibration")
        actual = search.candidates(core, h, minimum)
        cube.check(actual == (t.slots[6],), "Wrong degree filter")
        print(f"Nine points, h={h}, m(h)={minimum}: kept slot 6 of {len(points)-h} candidates.")


def main():
    toy = table.Table(range(12),
                      [(8, 9), (8, 10), (9, 10), (0, 1, 2), (4, 5, 6, 7)],
                      [(0, 3, 4, 11), (2, 3, 5, 7, 11), (0, 1, 3, 4, 6, 11)],
                      blocks=[3] * 12)
    for k in (4, 8, 9):
        counts = compare(toy, k, toy.slots[:9] + toy.slots[11:])
        print(f"Coincidence table, k={k}, counts match brute force:", counts)
    # Use a table with all alias substitutions, as in the actual decoder.
    aliases = table.Table(range(7), [(0, 1), (0, 2), (1, 2)],
                          [(x, 3, 4, 5) for x in range(3)])
    for k in (4, 5, 6):
        direct = table.coefficients(aliases, k)
        pair = sum_until_zero([aliases, aliases], k, 8)
        cube.check(pair == tuple(2*c for c in direct[:direct.index(0)+1]),
                   "Weighted restoration failed")
    print("All weighted coefficients agree with direct slot counts.")
    counts = compare(table.cube_table(), 7)
    cube.check(counts[12] == 40 and counts[13] == 0, "Cube counts changed")
    print("Projected cube, k=7, counts match brute force:", counts)
    check_filter()


if __name__ == "__main__":
    main()
