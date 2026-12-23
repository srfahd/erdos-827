"""Exact finite checks for notes/four-seeds.md and notes/side-lists.md.

The ten points test reconstruction and multiplicities. They do not model
the asymptotic density hypotheses or enumerate all complex solutions.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt


def check(condition, name):
    if not condition:
        raise ArithmeticError(name)


def exponents():
    critical = F(19, 4)
    harmonic = F(43097, 8747)
    check(1 - (critical - 2) / 3 == F(1, 12), "elementary seed count")
    check(1 - (critical - 2) / (harmonic - 2) == F(6195, 102412),
          "harmonic seed count")
    for sigma in (F(0), F(1, 8), F(1, 4)):
        check(2 * (F(11, 4) + sigma) - (F(3, 4) + 2 * sigma) == critical,
              "radius-field normalization")
    check(critical - F(2, 100) > F(14, 3) + F(1, 25), "radius-field slack")
    rich = F(11, 20)
    check(2 * rich > 1 and F(23, 9) - (2 + rich) == F(1, 180),
          "rich-curve margins")
    # Include the limiting tau=0 to test the smallest margins.
    for tau, xi in product((F(0), F(1, 25), F(1, 12)), (F(0), F(1, 1000))):
        a = F(14, 3) + tau
        t = a - 2
        k, degree = t - 2, t - 1
        size = (a - 2 - 2 * xi) / 3
        check(3 * k - 1 == 1 + 3 * tau, "link activation")
        check(k + degree == F(7, 3) + 2 * tau > 2, "four-pivot records")
        check(size >= F(8, 9) - 2 * xi / 3, "stable block size")
        check(size + degree - xi > 2 + rich, "ambiguous records")
    # The three costs in the side-list proof are affine on either side
    # of the crossover in log_n L. Test both endpoints and the crossover.
    crossover = (F(2, 3) - F(1, 25)) * F(25, 18)
    for ell in (F(0), crossover, F(1), F(4, 3)):
        k = max(F(2, 3), F(1, 25) + F(18, 25) * ell)
        check(k + F(1, 2) - ell >= F(1, 6), "unmarked round margin")
        check((1 - k) / 24 + 3 * ell / 4 <= k, "determined records")
        check((1 - k) / 6 + F(3, 5) <= F(59, 90) < k, "comparison curves")
        check(max(1 + ell, 2) - 2 * k <= k, "remaining costs")
    check(F(16, 3) - F(2, 3) == 4 + F(2, 25) + F(4, 3) * F(11, 25)
          == 6 - F(4, 3) == F(14, 3), "rank summation")
    check(2 * F(9, 4) == F(9, 2) and 2 * (F(1, 2) - 1) == -1,
          "extra harmonic sum")
    for delta in (F(1, 100), F(1, 12), F(1, 4)):
        energy = max(F(14, 3), F(9, 2) + F(1, 4) - delta)
        check((6 - energy) / 5 == F(1, 4) + min(F(1, 60), delta / 5),
              "selection exponent")
    print("Seed, activation, energy and selection exponents checked.")


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def sub(a, b):
    return a[0] - b[0], a[1] - b[1]


def scale(a, k):
    return a[0] * k, a[1] * k


def turn(a):
    return -a[1], a[0]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def norm2(a):
    return dot(a, a)


def area2(a, b, c):
    return dot(turn(sub(b, a)), sub(c, a))


def label(a, b, c):
    area = area2(a, b, c)
    if not area:
        return None
    return norm2(sub(b, a)) * norm2(sub(c, a)) * norm2(sub(b, c)) / area**2


def example():
    # Central symmetry repeats every label. The first side also has two
    # distinct pairs of equal labels at the next four vertices.
    points = [(F(x), F(y)) for x, y in (
        (-1, 0), (1, 0), (-1, 2), (1, -2), (2, 3), (-2, -3),
        (2, -8), (-2, 8), (3, -8), (-3, 8))]
    check(len(set(points)) == len(points), "repeated point")
    for triple in combinations(points, 3):
        check(area2(*triple), "collinear triple")
    for a, b, c, d in combinations(points, 4):
        circle = (norm2(a) * area2(b, c, d) - norm2(b) * area2(a, c, d)
                  + norm2(c) * area2(a, b, d) - norm2(d) * area2(a, b, c))
        check(circle, "concyclic quadruple")
    return points


def centers(a, b, u):
    chord = sub(b, a)
    r = u / norm2(chord) - 1
    root = F(isqrt(r.numerator), isqrt(r.denominator))
    check(root**2 == r, "nonrational offset in example")
    return {scale(add(add(a, b), scale(turn(chord), sign * root)), F(1, 2))
            for sign in (-1, 1)}


def two_circle_list(x, y, z, u, v):
    candidates = set()
    for p, q in product(centers(x, y, u), centers(x, z, v)):
        if p == q:
            continue
        # Both circles contain x. Follow their radical axis to the other root.
        direction = turn(sub(p, q))
        step = 2 * dot(sub(p, x), direction) / norm2(direction)
        w = add(x, scale(direction, step))
        if label(x, y, w) == u and label(x, z, w) == v:
            candidates.add(w)
    return candidates


def four_seeds(points):
    x, y, z, a = points[6:]
    lists = {b: two_circle_list(x, y, z, label(x, y, b), label(x, z, b))
             for b in points[:6]}
    check(all(b in choices and len(choices) == 4 for b, choices in lists.items()),
          "two-circle lists")
    for b, c in combinations(points[:6], 2):
        target = label(a, b, c)
        answers = [(r, s) for r, s in product(lists[b], lists[c])
                   if label(a, r, s) == target]
        check(answers == [(b, c)], "ordered pair not uniquely recovered")
    print("Six lists of four positions. All 15 pairs recovered by the fourth seed.")


def determinant(matrix):
    rows = [list(row) for row in matrix]
    answer = F(1)
    for i in range(len(rows)):
        pivot = next((j for j in range(i, len(rows)) if rows[j][i]), None)
        if pivot is None:
            return F(0)
        if i != pivot:
            rows[i], rows[pivot] = rows[pivot], rows[i]
            answer *= -1
        answer *= rows[i][i]
        for j in range(i + 1, len(rows)):
            ratio = rows[j][i] / rows[i][i]
            rows[j] = [v - ratio * w for v, w in zip(rows[j], rows[i])]
    return answer


def four_pivots(points):
    b, c = points[:2]
    pivots = points[2:6]
    labels = [label(p, b, c) for p in pivots]
    check(labels == [8, 8, 20, 20], "opposite offsets")

    def equations(variables):
        m, normal, ts = variables[:2], variables[2:4], variables[4:]
        values = [norm2(normal) - 1]
        for i in range(1, 4):
            values.append(ts[i]**2 - ts[0]**2 - (labels[i] - labels[0]) / 4)
        for p, t, u in zip(pivots, ts, labels):
            v = sub(m, p)
            values.append(norm2(v) + 2 * t * dot(normal, v) + t**2 - u / 4)
        return values

    for sign in (1, -1):
        normal = (F(0), F(sign))
        m = scale(add(b, c), F(1, 2))
        ts = [F(sign * t) for t in (1, -1, 2, -2)]
        variables = [*m, *normal, *ts]
        check(len(set(ts)) == 4 and not any(equations(variables)), "center equations")
        check(labels[0] / 4 - ts[0]**2 == 1, "squared half length")
        check({add(m, turn(normal)), sub(m, turn(normal))} == {b, c}, "endpoints")
        # Each equation has degree at most two in any one variable.
        # Exact central differences therefore give the transpose Jacobian.
        columns = []
        for i in range(8):
            plus, minus = variables.copy(), variables.copy()
            plus[i] += 1
            minus[i] -= 1
            columns.append([(u - v) / 2 for u, v in zip(equations(plus), equations(minus))])
        check(abs(determinant(columns)) == 55296, "four-pivot Jacobian")
    print("Four pivots, labels 8, 8, 20, 20. Both orientations have |det J| = 55296.")


def label_uses(points):
    n = len(points)
    values = {t: label(*(points[i] for i in t)) for t in combinations(range(n), 3)}
    multiplicity = Counter(values.values())
    check(Counter(multiplicity.values()) == {2: 56, 4: 2}, "label multiplicities")
    cap = Counter((e, u) for t, u in values.items() for e in combinations(t, 2))
    check(max(cap.values()) == 2, "pair and label capacity")
    energy = sum(m * m for m in multiplicity.values())
    check(len(values)**2 <= len(multiplicity) * energy, "energy Cauchy bound")
    for slots in (1, 2, 3):
        assigned = defaultdict(Counter)
        for (i, j, k), u in values.items():
            slot = ((i + 1) * k // 2) % slots
            assigned[(i, j), slot][u] += 1
        check(max(max(group.values()) for group in assigned.values()) == 2,
              "saturated list slot")
        appearances = Counter(u for group in assigned.values() for u in group)
        check(all(m <= 2 * appearances[u] for u, m in multiplicity.items()),
              "a label must occur on at least half as many indices")
        uses = [sum(multiplicity[u] for u in group) for group in assigned.values()]
        check(sum(uses) == sum(multiplicity[u] * appearances[u] for u in multiplicity),
              "double counting all uses")
        check(sum(uses) > len(values) and sum(uses) < energy,
              "cross-list uses and duplicate assignments")
        check(F(len(values)**2, 8 * len(multiplicity)) <= F(energy, 2)
              <= sum(uses) <= slots * comb(n, 2) * max(uses), "slot budget")
        print(f"B={slots}, {len(values)} triangles, {len(multiplicity)} labels,"
              f" energy {energy}, sum q_i {sum(uses)}, maximum q_i {max(uses)}.")


if __name__ == "__main__":
    exponents()
    data = example()
    four_seeds(data)
    four_pivots(data)
    label_uses(data)
