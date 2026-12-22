"""Exact exponents for robust-pairs.md and row-masses.md, plus a small example."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import comb

from paired_pivots import check, diameter2


def powers():
    H = [sum(F(1, i) for i in range(1, j + 1)) for j in range(10)]
    D = 9*H[9]-1
    check(D == F(6849, 280), "ninth tail")
    check(F(25, 4)/D*(H[8]+1) < 1, "ninth term dominates")
    check((F(5, 2)-6/D)/2 == F(10295, 9132), "density-free threshold")
    check(6/(D*F(3, 2)-1) == F(3360, 19987), "density at four")
    for r, b, goal in [(F(38, 1000), F(38, 1000), F(243, 1000)),
                       (F(2, 100), F(6, 100), F(282, 1000))]:
        for c in [F(0), F(2, 25)]:
            eta = F(1, 100000)
            tau = (6+c-b)/D
            U = tau+b+2*eta
            g = F(27, 25)
            first = 9+(tau+eta)*(2-9*H[9])-U
            check(first == 3-c-9*H[9]*eta, "spoiled power")
            h = r+eta+c
            L = g-2*c
            light = 1+h+L+eta+L+c-(1+h)/2+U-(3-c)
            check(light == 2*g-F(5, 2)-3*c/2+tau+b+r/2+7*eta/2,
                  "weighted pairs")
            check(light < -r and tau+b-r > goal, "numerical margins")
            print("groups", r, "excluded", b, "density", c, "slack",
                  -r-light, "witness exponent", tau+b-r)

    def estimate(j, power):
        return ((2+power)/(1+power), (j+1+power)/(1+power),
                power/(1+power))

    a = estimate(3, F(3))
    b = estimate(4, F(8, 3))
    L, u, V = [(4*x+11*y)/15 for x, y in zip(a, b)]
    check((L, u, V) == (F(19, 15), F(2), F(11, 15)), "row mix")
    check(6-L == F(71, 15) and 6-L > F(47, 10), "energy")
    check(3*L/5 < 1 and 4*L/5 < 5-F(34350, 8747), "overlaps")
    check((L-F(5, 4))/V == F(1, 44), "row threshold")
    check(F(3*2, 15) < 1-F(15, 32)-F(1, 16), "width sum")
    print("conditional threshold", 5/L, "critical exponent", (L-F(5, 4))/V)


def example(labels):
    # A line cuts the hyperbola in at most two points. Four parameters
    # on one circle would have product one by the circle equation.
    check(all(abs(t) >= 2 for t in labels), "general position")
    n = len(labels)
    points = [(F(t), F(1, t)) for t in labels]
    radius = {}
    frequency = Counter()
    for i, j, k in combinations(range(n), 3):
        value = diameter2(points[i], points[j], points[k])
        frequency[value] += 1
        radius[i, j, k] = radius[j, i, k] = radius[k, i, j] = value
    check(sum(frequency.values()) == comb(n, 3), "triangle count")
    for start in sorted({1 << (v.bit_length()-1) for v in frequency.values()}):
        levels = {x for x, v in frequency.items() if start <= v < 2*start}
        t = 3*sum(frequency[x] for x in levels)
        u = F(t, n**3)
        cap = int(64/u)
        # Once B reaches the maximum number of positive entries, S(B)
        # no longer increases, hence testing up to this number suffices.
        increments = defaultdict(Counter)
        most = 0
        for x in range(n):
            for y in range(n):
                if x == y:
                    continue
                rows = defaultdict(Counter)
                for a, b in combinations([i for i in range(n) if i not in (x, y)], 2):
                    first = radius[x, a, b]
                    if first in levels:
                        rows[first][radius[y, a, b]] += 1
                for counts in rows.values():
                    for j, v in enumerate(sorted(counts.values(), reverse=True), 1):
                        increments[x, y][j] += v
                        most = max(most, j)
        totals = Counter()
        scores = []
        for j in range(1, most+1):
            for xy, values in increments.items():
                totals[xy] += values[j]
            mass = sum(sum(sorted((totals[x, y] for y in range(n) if x != y),
                                  reverse=True)[:cap]) for x in range(n))
            if j == most and cap >= n-1:
                check(mass == (n-3)*t, "all other pivots")
            if j <= len(levels):
                scores.append((F(max(0, mass-3*t), j*t), j))
        print("n", n, "class", start, "L", len(levels), "u", u,
              "Psi and maximizing B", max(scores), "row support", most)


if __name__ == "__main__":
    powers()
    example([sign*i for i in range(2, 14) for sign in (-1, 1)])
