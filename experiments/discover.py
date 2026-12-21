#!/usr/bin/env python3
"""Numerical search on the lists in hyperbola.md, without their coordinates.

Uses only the labels and incidences. Reruns can find different roots.
The exact certificates in witnesses.py and common.py are independent of this
heuristic. No result or lack of a result here constitutes a proof.
"""
from argparse import ArgumentParser
from itertools import combinations, combinations_with_replacement
from math import hypot, sqrt
from random import Random

from common import words
from witnesses import cases, indices, q, derivative


def step(x, equations):
    n = len(x)
    rows = []
    for t, u in equations:
        rows.append([derivative(x, t, j) - derivative(x, u, j) for j in range(n)]
                    + [q(x, t) - q(x, u)])
    # Fix scale to first order by an update orthogonal to the current vector.
    rows.append(x + [0.0])
    for j in range(n):
        best = max(range(j, n), key=lambda i: abs(rows[i][j]))
        rows[j], rows[best] = rows[best], rows[j]
        if abs(rows[j][j]) < 1e-10:
            return None
        for i in range(j+1, n):
            factor = rows[i][j]/rows[j][j]
            for k in range(j+1, n+1):
                rows[i][k] -= factor * rows[j][k]
    delta = [0.0]*n
    for j in reversed(range(n)):
        delta[j] = (rows[j][-1] - sum(rows[j][i]*delta[i] for i in range(j+1, n)))/rows[j][j]
    y = [u-v for u, v in zip(x, delta)]
    norm = hypot(*y)
    return [v/norm for v in y]


def search(pattern, seed, trials, moving):
    rng = Random(seed)
    triples = [indices(t) for t in pattern]
    n = max(max(t) for t in triples) + 1
    eq = [(t, triples[0]) for t in triples[1:]]
    if n == 8:  # an auxiliary constraint to cut down the search dimension
        eq.append((indices("013"), indices("025")))
    if len(eq) != n-1:
        raise ValueError("Wrong dimension")
    for trial in range(1, trials+1):
        x = [rng.gauss(0, 1) for _ in range(n)]
        norm = hypot(*x)
        x = [v/norm for v in x]
        for _ in range(32):
            x = step(x, eq)
            if x is None:
                break
            if max(abs(q(x, a) - q(x, b)) for a, b in eq) > 1e-13:
                continue
            if min(abs(a-b) for a, b in combinations(x, 2)) < 1e-6:
                break
            sums = combinations_with_replacement(x, 4) if moving else combinations(x*2, 4)
            if min(abs(sum(t)) for t in sums) < 1e-6:
                break
            scale = sqrt(q(x, triples[0])) if moving else max(map(abs, x))
            return trial, [v/scale for v in x]
    return None


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--trials", type=int, default=300)
    parser.add_argument("--seed", type=int, default=1207381)
    args = parser.parse_args()
    patterns = {str(k): group[0].split() for k, (_, _, group) in cases.items() if k >= 6}
    patterns["moving"] = words
    for name, pattern in patterns.items():
        print(name, search(pattern, args.seed, args.trials, name == "moving"), flush=True)
