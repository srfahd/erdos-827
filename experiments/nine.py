#!/usr/bin/env python3
"""Barrier for certificates on nine labels with independent score equations.

Only relabel and merge identical families. No graph library or test for
nonisomorphism is needed. One class of size h costs h-1 equations.
"""
from itertools import combinations as choose

labels = range(9)
triples = list(choose(labels, 3))
pairs = {t: frozenset(choose(t, 2)) for t in triples}
# A six-set is specified by the three labels left out.
inside = {t: sum(1 << i for i, d in enumerate(triples) if set(t).isdisjoint(d))
          for t in triples}


def relabel(family):
    """Only a permutation. Isomorphic families may survive as distinct rows."""
    adj = [[] for _ in labels]
    for a, b, c in family:
        adj[a].append((b, c))
        adj[b].append((a, c))
        adj[c].append((a, b))
    degree = [len(v) for v in adj]
    def signature(i):
        return degree[i], sorted(tuple(sorted((degree[j], degree[k]))) for j, k in adj[i])
    perm = {x: i for i, x in enumerate(sorted(labels, key=signature, reverse=True))}
    return tuple(sorted(tuple(sorted(perm[j] for j in t)) for t in family))


def covered(family):
    once = twice = 0
    for t in family:
        twice |= once & inside[t]
        once |= inside[t]
    return twice.bit_count()


def main():
    level = {((0, 1, 2),)}
    maxima = {}
    for h in range(2, 10):
        next_level = set()
        for family in level:
            used = set().union(*(pairs[t] for t in family))
            for t in triples:
                if used.isdisjoint(pairs[t]):
                    next_level.add(relabel(family + (t,)))
        level = next_level
        maxima[h] = max(map(covered, level))
        print(f"{h} triples, {len(level)} families retained, at most {maxima[h]} six-sets",
              flush=True)
    opt = [0]
    for budget in range(1, 9):
        opt.append(max(opt[budget-h+1] + maxima[h] for h in range(2, budget+2)))
    if opt[-1] != 81 or len(triples) != 84:
        raise ValueError("Unexpected coverage")
    print("Sum of separate maxima for budget 8 is at most 81 < 84.")


if __name__ == "__main__":
    main()
