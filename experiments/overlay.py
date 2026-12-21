#!/usr/bin/env python3
"""A local obstruction to using abstract pair counts. See RESEARCH.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb


def exponents():
    # log_n exponents in the local lists of contact.md
    r, w, t, z = Q(183,205), Q(402,205), Q(59,205), Q(71,410)
    q, b = Q(59,410), Q(12,410)
    assert 2*q == t and q+b == z
    assert 2*q+b == r-2*t
    assert 2*t+2*q+2*z == 2*r-2*t == Q(248,205)
    assert 2*t+2*q+8*z == w+t


def local(q, b):
    # q prime. Every block has b labeled vertices.
    blocks = [(x,y) for x in range(q) for y in range(q)]
    labels = [[(x,(a*x+c)%q) for x in range(q)] for a in range(q) for c in range(q)]
    labels.extend([[(c,y) for y in range(q)] for c in range(q)])
    pair = Counter()
    for line in labels:
        pair.update(combinations(sorted(line), 2))
    assert len(labels) == q*q+q
    assert len(pair) == comb(q*q, 2) and max(pair.values()) == 1
    # Label vertices by (block, copy) with copies indexed from 0 to b-1.
    # One clique takes at most one copy per block on a line.
    degree = Counter(block for line in labels for block in line)
    assert set(degree.values()) == {q+1}
    counts = [len(labels)*comb(q,j)*b**j for j in (2,8)]
    assert counts[0] == comb(q*q*b,2)-q*q*comb(b,2)
    for j in range(2, 9):
        # Number of octuples over a fixed j-set of distinct collinear blocks
        # and a prescribed copy in each. Otherwise the count is zero.
        extension = comb(q-j,8-j)*b**(8-j)
        assert extension <= (q*b)**(8-j)
        assert counts[1]*comb(8,j) == len(labels)*comb(q,j)*b**j*extension
    print("q", q, "copies", b, "blocks", len(blocks), "labels", len(labels),
          "vertex pairs", counts[0], "octuples", counts[1])


if __name__ == "__main__":
    exponents()
    for q in (11, 17, 31):
        b = 1
        while (b+1)**59 <= q**12:
            b += 1
        local(q, b)
    local(11, 3)
