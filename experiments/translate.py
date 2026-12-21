#!/usr/bin/env python3
"""Exhaustive small-prime error-fiber checks for translate.md, §2.

Count all errors jointly for each relation space. The enumeration is over
prime fields, so no numerical approximations or real lattice tests enter.
"""
from collections import Counter
from itertools import combinations, permutations, product


def spaces(p):
    """The unique reduced row echelon matrices for 2-planes in F_p^4."""
    for i, j in combinations(range(4), 2):
        cells = [(r, t) for r, k in enumerate([i, j])
                 for t in range(k+1, 4) if t != j]
        for values in product(range(p), repeat=len(cells)):
            rows = [[0]*4, [0]*4]
            rows[0][i] = rows[1][j] = 1
            for (r, t), v in zip(cells, values):
                rows[r][t] = v
            yield tuple(map(tuple, rows))


def permutations_of_offsets(p):
    vertices = [(0, 0), (1, 0), (0, 1)]
    for a, b, c in permutations(vertices):
        yield tuple((v[j]-a[j]) % p for v in (b, c) for j in (0, 1))


def alternating(p, M):
    """Compare coefficients in F(Mx) = det(M) F(x)."""
    a, b, c, d = M
    det = (a*d-b*c) % p
    if not det:
        return False
    poly = (a*c*(c-a), a*c*(d-b)+(a*d+b*c)*(c-a),
            b*d*(c-a)+(a*d+b*c)*(d-b), b*d*(d-b))
    return tuple(i % p for i in poly) == (0, -det % p, det, 0)


def verify(p):
    relabel = set(permutations_of_offsets(p))
    assert len(relabel) == 6
    assert {M for M in product(range(p), repeat=4) if alternating(p, M)} == relabel
    triples = [((a-t) % p, (b-t) % p, (a*a-t*t) % p, (b*b-t*t) % p)
               for t, a, b in permutations(range(p), 3)]

    def block(row1, row2):
        a, b = row1
        c, d = row2
        return Counter(((a*x+b*y) % p, (c*x+d*y) % p,
                        (a*u+b*v) % p, (c*u+d*v) % p)
                       for x, y, u, v in triples)

    pairs = count = exceptions = worst = 0
    for r, s in spaces(p):
        count += 1
        a, b, c, d = r
        e, f, g, h = s
        if not (a or b or e or f) or not (c or d or g or h):
            continue
        if any(not any(v % p for v in (a+c*i+d*k, b+c*j+d*l,
                                        e+g*i+h*k, f+g*j+h*l))
               for i, j, k, l in relabel):
            exceptions += 1
            continue
        left = block(r[:2], s[:2])
        right = block(r[2:], s[2:])
        error = Counter()
        for (i, j, k, l), n in left.items():
            for (x, y, z, t), m in right.items():
                key = ((x+i) % p, (y+j) % p, (z+k) % p, (t+l) % p)
                error[key] += n*m
        assert sum(error.values()) == len(triples)**2
        worst = max(worst, max(error.values()))
        assert worst <= 4*p*p
        pairs += 1
    assert count == (1+p*p)*(p*p+p+1)
    assert exceptions == 6 and pairs == count-8
    print("p =", p, "rank-two spaces", count, "tested", pairs,
          "largest error fiber", worst, "bound", 4*p*p)


if __name__ == "__main__":
    for prime in (3, 5, 7):
        verify(prime)
