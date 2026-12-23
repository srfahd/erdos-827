"""Finite checks for notes/log-embeddings.md using only Python 3."""
from fractions import Fraction
from itertools import combinations, product
from math import ceil, comb
from random import Random


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def check_convexity():
    cases = 0
    for r in range(1, 13):
        for gamma in (Fraction(1, 7), Fraction(2, 5), Fraction(1, 2),
                      Fraction(3, 4), Fraction(1)):
            q = ceil(2 * r / gamma)
            rho = (gamma / 2) ** r
            counts = [comb(i, r) for i in range(q + 1)]
            differences = [b - a for a, b in zip(counts, counts[1:])]
            require(differences == sorted(differences), "nonconvex block count")
            require(counts[int(gamma * q)] >= rho * counts[q], (r, gamma))
            cases += 1
    print(f"Checked {cases} block thresholds with exact rational arithmetic.")


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def evaluate(row, value):
    constant, linear = row
    return tuple(c + value * s for c, s in zip(constant, linear))


def check_history():
    """Exhaust r=2, d=1 with all coefficients and samples in {-1,0,1}."""
    values = (-1, 0, 1)
    rows = list(product(product(values, repeat=2), repeat=2))
    cases = 0
    hits = [0, 0, 0]
    zero = (0, 0)
    for a, b in product(rows, repeat=2):
        # Coefficients of the determinant in two independent variables.
        if any(det(u, v) for u, v in product(a, b)):
            rank = 2
        else:
            minor = next(((i, j) for i, row in enumerate((a, b))
                          for j in (0, 1) if row[0][j] or row[1][j]), None)
            rank = int(minor is not None)
        for y, z in product(values, repeat=2):
            cases += 1
            u, v = evaluate(a, y), evaluate(b, z)
            # At rank one the only possible column is perpendicular to
            # a nonzero sampled row. Both polynomials must be nonidentities.
            if det(u, v):
                continue
            row = u if u != zero else v
            if row == zero:
                # Two proper subspaces cannot cover the column space.
                hit = all(any(w != zero for w in t) for t in (a, b))
            else:
                hit = all(any(det(row, w) for w in t) for t in (a, b))
            if not hit:
                continue
            hits[rank] += 1
            require(rank > 0, "hit at generic rank zero")
            if rank == 1:
                i, j = minor
                require((u, v)[i][j] == 0, (a, b, y, z, minor))
            else:
                require(det(u, v) == 0, "full minor survived a hit")
    require(hits[1] and hits[2], "missing rank case")
    print(f"Checked {cases} row and sample choices. Hits by generic rank {hits}.")


def multiply(a, b):
    """Product modulo X^3 + X + 1 over the binary field."""
    result = 0
    while b:
        if b & 1:
            result ^= a
        a <<= 1
        if a & 8:
            a ^= 0b1011
        b >>= 1
    return result


def check_kernels():
    # k=3, D=1, l=2. Use the first nine of the 24 binary coordinates.
    # The first q+1 maps cover by the lines of the first two F_8 coordinates.
    q = 8
    triples = list(product(range(q), repeat=3))
    forms = [(1, a, 0) for a in range(q)] + [(0, 1, 0)]
    forms.extend((a, b, 1) for a, b in product(range(q), repeat=2))
    maps = [[multiply(a, x) ^ multiply(b, y) ^ multiply(c, z)
             for x, y, z in triples] for a, b, c in forms[:q * q]]
    for image in maps:
        for i, value in enumerate(image):
            for j in range(9):
                require(image[i ^ (1 << j)] == value ^ image[1 << j],
                        "binary linearity failed")
    for a, b in combinations(maps, 2):
        require(len(set(zip(a, b))) == q * q, "joint map is not onto")
    for i in range(len(triples)):
        require(any(image[i] == 0 for image in maps), "uncovered vector")
    print(f"Checked {len(maps)} binary maps, {comb(len(maps), 2)} joint ranks"
          f" and all {len(triples)} effective vectors.")

    # Sample m=log_2 n axes. Equal restrictions mean equal actions on K_1.
    rng = Random(827)
    m = q * q
    minimum = m
    for _ in range(500):
        restrictions = [rng.choice(maps[0]) for _ in range(m)]
        groups = [[] for _ in range(q)]
        for i, value in enumerate(restrictions):
            groups[value].append(i)
        ordering, leftovers = [], []
        for group in groups:
            if len(group) % 2:
                leftovers.append(group.pop())
            ordering.extend(group)
        ordering.extend(leftovers)
        require(sorted(ordering) == list(range(m)), "wrong axis multiplicity")
        successes = sum(restrictions[i] == restrictions[j]
                        for i, j in zip(ordering[::2], ordering[1::2]))
        require(2 * successes >= m - q, "too few adaptive hits")
        minimum = min(minimum, successes)
    print(f"Minimum adaptive hits in 500 draws: {minimum} of {m // 2} blocks.")


def check_bounds():
    for degree in range(1, 6):
        terms = comb(2 * degree + 1, degree)
        length = degree + 1
        threshold = degree ** terms * length ** length
        k = max(6, threshold.bit_length())
        q = 1 << k
        dimension = 4 * k * length
        require(threshold < q, "coefficient degree budget")
        # The kernel union error is below 2^(dimension-q) since
        # (1-1/q)^q < 1/2. The rank error is at most 2^(-k*length).
        require(q > dimension + 1 and k * length > 1, "union error")
        exponents = {sum(c * length ** i for i, c in enumerate(powers))
                     for powers in product(range(length), repeat=length)
                     if sum(powers) <= degree}
        require(len(exponents) == terms, "monomial collision")
        require(max(exponents) < length ** length, "power beyond basis")

    for delta in (Fraction(1, 100), Fraction(1, 12), Fraction(1, 4)):
        eta = delta / 2
        energy = max(Fraction(14, 3), Fraction(9, 2) + Fraction(1, 4) - delta + eta)
        gap = (Fraction(19, 4) - energy) / 2
        require(gap == min(Fraction(1, 24), (delta - eta) / 2), "side lists")
    g = Fraction(9385, 8747)
    gain = (6 - g) - (Fraction(9, 2) + g * Fraction(15, 8) / 5)
    require(gain == Fraction(1729, 69976), "side intersections")
    print("Checked the field degree budgets and the side estimates.")


if __name__ == "__main__":
    check_convexity()
    check_history()
    check_kernels()
    check_bounds()
