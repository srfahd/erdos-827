"""Audit of the leaf-overlap exponents in sample-trees.md.

The dynamic program maximizes over all masks of marked leaf positions.
It checks the exponents and the partitions of the six vertices in (3).
It does not check the geometric or field-theoretic parts of the proof.
"""
from fractions import Fraction as Q
from itertools import product


def check(ok):
    if not ok:
        raise ArithmeticError("sample-tree audit failed")


def directed_lists():
    # Keep one outgoing arrow per vertex. If every arrow crosses between
    # triangles, either two different targets are hit, or each side of the
    # bipartition has one target. The last case costs a product of indegrees.
    counts = [0, 0, 0]
    for targets in product(*[[j for j in range(6) if j != i] for i in range(6)]):
        if any((i < 3) == (j < 3) for i, j in enumerate(targets)):
            counts[0] += 1
        elif max(len(set(targets[:3])), len(set(targets[3:]))) > 1:
            counts[1] += 1
        else:
            x, y = targets[3], targets[0]
            check(x < 3 <= y and targets == (y,) * 3 + (x,) * 3)
            counts[2] += 1
    check(counts == [5**6 - 3**6, 3**6 - 9, 9])
    print("Directed choices, split into the three cases of (3)", counts)


def addmax(tab, key, value):
    if key not in tab or value > tab[key]:
        tab[key] = value


def next_masks(prev, savings):
    # State 0 = empty, 1 = unforced nonempty, 2 = forced.
    rows = {}
    for branch in product(prev, repeat=5):
        forced = branch.count(2)
        key = 2 if forced == 5 else int(any(branch))
        addmax(rows, key, sum(prev[k] for k in branch) - savings[forced])
    out = {}
    for i, j in product(rows, repeat=2):
        addmax(out, max(i, j), rows[i] + rows[j])
    return out

def audit(eps):
    nu = eps / 200
    a = nu / 100
    c, d, b = Q(5, 6) - eps / 2, Q(15, 4) - nu, Q(17, 20)
    check(0 < nu < Q(1, 1000) and nu < eps / 100)
    check(-Q(1, 4) + 7 * a < 0 and -Q(1, 34) + 9 * a < 0)
    energy = Q(19, 4) - 11 * a
    check(6 * (1 - a) - 5 * (Q(1, 4) + a) == energy)
    check(max(4 + Q(11, 17), 3 + 2 * b, 1 + d) < energy)
    check(Q(37, 10) < d and d - b < Q(37, 10))
    savings = (Q(0), b, d - 2, d - 1, d, d)
    check(all(savings[i] > i * c for i in range(1, 5)))
    check(c < 2 * d / 9 and 1 - c < Q(1, 6) + eps)
    h, bound, states = 0, c, {0: Q(0), 2: c}
    while True:
        states = next_masks(states, savings)
        h += 1
        check(states[0] == 0 and states[1] < 0)
        if not bound:
            check(states[2] < 0)
            break
        bound = 2 * max(Q(0), 5 * bound - d)
        check(states[2] <= bound)
        check(h < 200)
    leaves, choices = 2 * 10**h, 4 * (10**h - 1) // 9
    check(choices * d > leaves * c and (h != 2 or (leaves, choices) == (200, 44)))
    check(Q(2, 9) * Q(15, 4) == Q(5, 6))
    print(f"eps={eps} h={h} leaves={leaves} choices={choices} "
          f"worst nonempty overlap exponent={max(states[1], states[2])}")


if __name__ == "__main__":
    directed_lists()
    for denom in (101, 200, 500, 1000, 10**6, 10**12):
        audit(Q(1, denom))
