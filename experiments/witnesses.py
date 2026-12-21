#!/usr/bin/env python3
"""Exact contraction certificates for rainbow obstructions on xy=1.

No external packages. Decimal strings are exact rationals. A row is
Q(triple) - Q(first triple in class), for each non-first triple.
"""
from fractions import Fraction as F
from itertools import combinations as choose
from math import comb

# Label indices 10, 11, ... are a, b, ... . Freeze the specified columns.
# These are centers, not the claimed roots. The ambient radii are
# obtained only after applying the analytic implicit function theorem.
def orbit(n, pattern, step=1):
    alphabet = "0123456789abcdefghijklmnopqrstuvwxyz"
    return " ".join("".join(alphabet[(i+j) % n] for i in indices(t))
                    for t in pattern.split() for j in range(0, n, step))


def indices(s):
    return tuple(sorted(int(d, 36) for d in s))


cases = {
    5: ("-67 -75 33 5 53 -3", "345", ["024 035 125 134"]),
    6: (".3158986698 -.4783747585 -.3554446988 .0369122047 "
        ".3526621473 -.2239977089 .4874477847 -.3626448256", "01",
        ["012 034 056 135 147 237 246"]),
    7: (".4508566105 .2881793552 -.4128511944 -.3324397885 .0771500453 "
        "-.2443052463 -.4147633683 .0733953449 .2788280905 -.3345457205", "0",
        ["047 058 069 129 136 178 238 257 349 456"]),
    8: (".1420667158 -.2796704243 -.3224269912 .4372264005 -.2943283492 "
        "-.1576507762 -.0905229949 -.0514535211 .5143083254 -.1910642232 "
        "-.3358689185 -.2651868565", "8", [orbit(12, "012 035", 2)]),
    9: (".6202839018 .3281943624 -.7397765817 .0656194100 -.4208997097 "
        "-.2737996402 -.6225439351 -.3708902766 -.1266849603 1 -.5410745288 "
        "-.6894172868 -.4815497427", "9", [orbit(13, "013")]),
    10: ("-.6722771106 -.5407112183 .3724637592 .3689285495 .8416258232 "
         ".3515231741 -.6938973744 -.4397856473 .8528021551 .1957978864 "
         "-.7482166957 -.1518211828 -.3726827337 1 -.5419171938", "d", [orbit(15, "013")]),
    11: (".4584900168 .9223852196 -1 -.4004294972 .4442816175 .8445754910 "
         "-.9768956346 -.1746653268 -.4369492937 .0586993279 -.6360409617 "
         "-.7898332399 -.6079812397 .9753127353 .3731735879 .4465258441 "
         "-.3718162464", "2", [orbit(17, "013")]),
}


def check(test, why):
    if not test:
        raise ValueError(why)


def inverse(a):
    n = len(a)
    aug = [list(row) + [F(i == j) for j in range(n)] for i, row in enumerate(a)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if aug[i][j])
        aug[j], aug[pivot] = aug[pivot], aug[j]
        aug[j] = [x / aug[j][j] for x in aug[j]]
        for i in range(n):
            if i != j:
                aug[i] = [x - aug[i][j]*y for x, y in zip(aug[i], aug[j])]
    inv = [row[n:] for row in aug]
    check(all(sum(x*y for x, y in zip(row, col)) == (i == j)
              for i, row in enumerate(inv) for j, col in enumerate(zip(*a))),
          "Inverse identity failed")
    return inv


def q(z, t):
    return sum((z[i]+z[j])**2 for i, j in choose(t, 2)) / 2


def derivative(z, t, i):
    return (sum(z[j] for j in t) + z[i]) if i in t else F(0)


def verify(k, data):
    center, frozen, classes = data
    z = tuple(map(F, center.split()))
    n = len(z)
    free = sorted(set(range(n)) - set(indices(frozen)))
    groups = [[indices(t) for t in s.split()] for s in classes]
    triples = [t for g in groups for t in g]
    check(len(set(triples)) == len(triples) and
          all(len(t) == len(set(t)) == 3 and max(t) < n for t in triples), "Bad triples")
    pairs = [(t, g[0]) for g in groups for t in g[1:]]
    check(len(pairs) == len(free), "Not square")
    jac = [[derivative(z, t, i) - derivative(z, b, i) for i in free] for t, b in pairs]
    norm = max(sum(map(abs, row)) for row in inverse(jac))
    error = max(abs(q(z, t) - q(z, b)) for t, b in pairs)
    gap = min(min(map(abs, z)), min(abs(a-b) for a, b in choose(z, 2)),
              min(abs(sum(four)) for four in choose(z*2, 4)))
    radius = F(1, 10**7)
    contraction = 24 * radius * norm
    check(gap > 4*radius, "General position not certified")
    check(contraction < 1 and norm*error + contraction*radius < radius, "No contraction")
    supports = [set(a+b) for g in groups for a, b in choose(g, 2)]
    count = 0
    for target in choose(range(n), k):
        check(any(s.issubset(target) for s in supports), f"Uncovered {target}")
        count += 1
    check(count == comb(n, k), "Enumeration failed")
    # The following floats only format the report. All tests are rational.
    print(f"k={k}, labels={n}, equations={len(free)}, tests={count}, "
          f"error={float(error):.6g}, norm={float(norm):.7g}, gap={float(gap):.7g}, "
          f"n_{k} >= {2*n+1}")
    return error, norm, gap


if __name__ == "__main__":
    for k, case in cases.items():
        error, norm, gap = verify(k, case)
        check(error < F(1, 2*10**9) and norm < 80 and gap > F(1, 10000),
              "Outside the bounds in the paper")

