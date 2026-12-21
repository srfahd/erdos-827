#!/usr/bin/env python3
"""Rational checks for shared.md. Standard Python 3.9+."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import islice

if __package__:
    from . import cube
else:
    import cube

check = cube.check
GAMMA = F(212, 205)
E = 6 - GAMMA
BETA = F(43, 205)
LAMBDA = F(90, 205)
CORNERS = ((F(0), F(0)), (F(0), F(7, 162)), (F(11, 5), F(0)))


def exponents():
    # The formulas are affine on each segment starting at (0,0).
    lower, upper, threshold, savings = [], [], [], []
    for r, delta in CORNERS:
        d0 = (66-30*r)/205
        d = d0+54*delta/205
        w = 4-4*d
        t = 3+r-delta
        rho = (59+85*r+11*delta)/205
        check(0 <= delta <= d <= F(1, 3), "Degree range")
        check(w+rho == t, "Richness cutoff")
        check((1+r)*4/9 + w*17/18 - d/54 == t, "Sextic cost")
        check(t+3*d == (1+r)+(E-2)-LAMBDA*r-BETA*delta, "Pinned cost")
        low = w-7*d/3-4*(1+r)/5
        high = 5*(1+r-d/3)-w
        lower.append(low)
        upper.append(high)
        check(low >= 1 and high >= 1, "Padding")
        for l in (5, 6, 7):
            j = 7-l
            L = F(5*l-4, 2)
            b = l/L
            threshold.append(rho-b*r)
            check(rho-b*r > F(".15"), "Anchor cutoff")
            first = l+(l-j*b)*r-(L-j-1)*rho
            check(first == l+(L-j)*b*r-(L-j-1)*rho, "Equal exponents")
            pivot = 2+(2-j*b)*r-(2-j)*rho
            anchor = 2+(3-j)*b*r-(2-j)*rho
            savings.extend([t-x for x in (first, pivot, anchor)])
            u = F(".95") if delta and j == 2 else 1
            check(1+r+j*u <= t and 1+b*r+j*u <= t, "Linear terms")
    check(min(savings) >= F(".1"), "Family estimates")
    print("Sextic margins", min(lower), min(upper))
    print("Smallest anchor cutoff and family saving", min(threshold), min(savings))
    check((1-3*F(66, 205))/(1-BETA) == F(7, 162), "Two-circle crossover")
    check(1/(2-BETA) == F(205, 367), "List exponent")
    check((2-BETA)/(1-BETA) == F(367, 162), "Moment exponent")
    check(5*BETA > 1, "Deletion exponent")
    check(E-3+LAMBDA == F(493, 205), "Support exponent")
    check(F(5, 2)-F(493, 205) == F(39, 410), "Partition gap")
    check(3-F(493, 205) == F(122, 205), "Marker concentration")
    check(F(11, 16) == F(11, 5)*(1-F(11, 16)), "Relative group size")


def partitions():
    # Reuse the known 16-point projection described in cube.py.
    points = tuple(map(cube.project, cube.CUBE))
    cube.certify_position(points)
    table = cube.radius_table(points)
    trials = 0
    masks = ((a, b) for a in range(1, 16) for b in range(a+1, 16) if b < (a ^ b))
    seen = set()
    for a0, b0 in islice(masks, 24):
        keys = [tuple(bin(mask & i).count("1") % 2 for mask in (a0, b0))
                for i in range(len(points))]
        blocks = frozenset(frozenset(i for i, key in enumerate(keys) if key == k)
                           for k in set(keys))
        check(blocks not in seen and len(blocks) == 4, "New partition")
        seen.add(blocks)
        for mode in range(3):
            by_type = defaultdict(Counter)
            by_radius = Counter()
            pinned = defaultdict(Counter)
            for triangle, radius in table.items():
                labels = tuple(sorted(keys[i] for i in triangle))
                if mode == 1 and len(set(labels)) < 3:
                    continue
                if mode == 2 and (sum(triangle) + a0) % 3:
                    continue
                by_type[labels][radius] += 1
                by_radius[radius] += 1
                if len(set(labels)) == 3:
                    a, b, x = sorted(triangle, key=lambda i: keys[i])
                    pinned[keys[a], keys[b], x][radius] += 1
            def energy(counts):
                return sum(v*v for v in counts.values())
            check(by_radius, "Nonempty collection")
            total, within = energy(by_radius), sum(map(energy, by_type.values()))
            degrees = Counter(r for group in by_type.values() for r in group)
            check(total <= max(degrees.values(), default=0)*within, "Support sum")
            if mode == 1:
                cap = max(Counter(keys).values())
                check(within <= cap*sum(map(energy, pinned.values())), "Pinned sum")
            trials += 1
    print(trials, "partition and subcollection checks passed.")


if __name__ == "__main__":
    exponents()
    partitions()
