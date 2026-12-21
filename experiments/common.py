#!/usr/bin/env python3
"""A movable system for a common prescribed radius on one branch of xy=1."""
from itertools import combinations as choose, combinations_with_replacement as repeat
if __package__:
    from .witnesses import F, check, derivative, indices, inverse, q
else:
    from witnesses import F, check, derivative, indices, inverse, q


center = (891908240713, -503311385014, 467393940905, -93618231990,
          263086770690, -584640732339, 484914694793, 1141479358895,
          -589623996971, -589851433784, -787799876956)
words = "012 034 056 135 246 789 14a 25a 37a 68a 09a".split()
# The last triple is used only to vary the solution.
blocks = {1: "0", 2: "012", 4: "0123456", 5: "01234567a", 6: "0123456789a"}


def main():
    z = tuple(F(x, 10**12) for x in center)
    g = [indices(t) for t in words]
    jac = [[derivative(z, t, i) for i in range(len(z))] for t in g]
    a = inverse(jac)
    norm = max(sum(map(abs, row)) for row in a)
    error = max(abs(q(z, t) - 1) for t in g)
    speed = min(abs(row[-1]) for row in a)
    gap = min(min(abs(x-y) for x, y in choose(z, 2)),
              min(abs(sum(four)) for four in repeat(z, 4)))
    check(norm < 8 and error < F(2, 10**12), "Newton data")
    check(gap > F(2, 10**4) and speed > F(1, 50), "Separation or motion")
    rho = F(1, 10**10)
    factor = 12 * norm * rho
    check(norm*error + factor*rho < rho and factor < 1, "Contraction")
    check(norm*factor/(1-factor) < F(1, 10**6) < speed, "Motion at the root")
    print("Inverse norm, error, gap, last-column minimum", *map(float, (norm, error, gap, speed)))
    for cap, symbols in blocks.items():
        labels = indices(symbols)
        check(len(labels) == 11*cap//6, "Block size")
        tests = list(choose(labels, cap+1))
        for selection in tests:
            check(any(set(t).issubset(selection) for t in g[:-1]), "Missing triangle")
        print("Capacity without a marked triple", cap, "labels", len(labels), "tests", len(tests))
    # Every integer d >= 4 arises by adding sixes to one of these rows.
    for row in ((4,), (5,), (6,), (6, 1), (6, 2), (5, 4)):
        check(sum(len(blocks[x]) for x in row) == 11*sum(row)//6, "Rounding")


if __name__ == "__main__":
    main()
