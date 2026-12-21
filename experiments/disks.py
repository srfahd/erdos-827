"""Exact finite checks of the circumdisk sampling and pencil steps of disks.md.

Python 3.9+, standard library. These do not test the asymptotic incidence bound.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product


# The first four points give repeated radii on a shared chord. Some triangles
# are right-angled, so the pencil parameter can also be zero.
P = [(0, 0), (2, 0), (0, 2), (2, -2)] + [(i, i*i) for i in range(5, 17)]
labels = range(len(P))


def sub(a, b):
    return a[0]-b[0], a[1]-b[1]


def dot(a, b):
    return a[0]*b[0] + a[1]*b[1]


def det(a, b):
    return a[0]*b[1] - a[1]*b[0]


def sq(a):
    return dot(a, a)


def disk(triple):
    """Solve two linear equations for the center independently of the pencil."""
    x, b, z = (P[i] for i in triple)
    v, w = sub(b, x), sub(z, x)
    den = 2*det(v, w)
    assert den  # no three collinear
    h = sq(v)*w[1] - sq(w)*v[1], sq(w)*v[0] - sq(v)*w[0]
    # The center is x + h/den. Use a common denominator den^2.
    r = sq(h)
    distances = [sq(sub((den*u, den*v), h))
                 for u, v in (sub(p, x) for p in P)]
    assert {i for i in labels if distances[i] == r} == set(triple)
    inside = tuple(d < r for d in distances)
    assert inside == tuple(2*d < 2*r - 1 for d in distances)  # strict shrink
    return Fraction(r, den**2), inside


disks = {t: disk(t) for t in combinations(labels, 3)}


def sample_pairs(patterns, sep, size):
    """Enumerate all ordered pairs of independent disk tests, including repeats."""
    successes = Counter()
    balls = [[c for c in labels if 2*sep[a, c] <= size] for a in labels]
    for (p, wp), (q, wq) in product(patterns.items(), repeat=2):
        bits = [2*u+v for u, v in zip(p, q)]
        for a in labels:
            retained = sum(bits[a] == bits[c] for c in balls[a])
            if 8*retained >= len(balls[a]):
                successes[a] += wp*wq
    # t=2. Expected retained fraction >= 1/4, so probability >= 1/7
    # of retaining >= 1/8 of the ball of radius 1/2.
    worst = Fraction(min(successes[a] for a in labels), size**2)
    assert worst >= Fraction(1, 7)
    return worst


def check_row(x, b, row, totals, stats):
    """Test every replacement label, including those outside the selected row."""
    keys = [a for a in labels if a not in (x, b)]
    v = sub(P[b], P[x])
    area, lam, radius = {}, {}, {}
    for a in keys:
        w = sub(P[a], P[x])
        area[a] = det(v, w)
        lam[a] = Fraction(sq(w)-dot(v, w), 2*area[a])
        radius[a] = sq(v)*(Fraction(1, 4)+lam[a]**2)
        assert radius[a] == disks[tuple(sorted((x, b, a)))][0]
    assert len(set(lam.values())) == len(keys)
    stats["right"] += 0 in lam.values()
    stats["tie"] += len(set(radius.values())) < len(keys)
    mask = {a: 0 for a in labels}
    for i, (z, inside) in enumerate(row.items()):
        for a in labels:
            if a in lam:
                assert inside[a] == (area[a]*(lam[a]-lam[z]) < 0)
            mask[a] |= int(inside[a]) << i

    sep = {(a, c): bin(mask[a] ^ mask[c]).count("1")
           for a, c in product(labels, repeat=2)}
    totals.update(sep)
    for a, c in permutations(keys, 2):
        lo, hi = sorted((lam[a], lam[c]))
        opposite = area[a]*area[c] < 0
        arc = sum((lam[z] <= lo or lam[z] >= hi) if opposite
                  else lo <= lam[z] <= hi for z in row)
        assert sep[a, c] <= arc <= sep[a, c]+2
        stats["opposite" if opposite else "same"] += 1
        stats["both_endpoints"] += arc == sep[a, c]+2

    # Every nonconstant radius cut corresponds to one split of these levels.
    # At most k interior row atoms can lie on the arc to a replacement
    # separated by <= k tests. On either side of either boundary this leaves
    # at most k+1 true witnesses. Keep the minimum over ALL replacements.
    for cut in sorted(set(radius.values()))[:-1]:
        low = {a: radius[a] <= cut for a in keys}
        hist = Counter(min(sep[a, c] for c in keys if low[a] != low[c])
                       for a in row)
        count = 0
        for k in range(len(row)+1):
            count += hist[k]
            assert count <= 4*(k+1)
            stats["nontrivial"] += 4*(k+1) < len(row)
            stats["cuts"] += 1


def check(name, family):
    patterns = Counter(disks[t][1] for t in family)
    sep = {(a, c): sum(w for p, w in patterns.items() if p[a] != p[c])
           for a, c in product(labels, repeat=2)}
    worst = sample_pairs(patterns, sep, len(family))
    stats, totals = Counter(), Counter()
    for x, b in permutations(labels, 2):
        row = {}
        for z in labels:
            t = tuple(sorted((x, b, z)))
            if t in family:
                row[z] = disks[t][1]
        if row:
            check_row(x, b, row, totals, stats)
    # Weighted row distances agree with the random circumdisk metric.
    assert all(totals[key] == 6*sep[key] for key in sep)
    assert all(stats[k] for k in ("opposite", "same", "right", "tie",
                                  "both_endpoints", "nontrivial"))
    print(f"{name}, {len(family)} triangles, minimum sampling success {worst}")
    print(dict(stats))


if __name__ == "__main__":
    check("full", set(disks))
    check("restricted", {t for t in disks if sum(t) % 5 in (0, 1, 3)})
