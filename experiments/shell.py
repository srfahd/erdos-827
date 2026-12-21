"""Exact finite illustration of the translates argument, standard library only.

Use X in a shell of Z^6 where sum(i*x_i) = 1 mod 13. Count points by
squared norm and residue. A separate direct enumeration tests the recurrence
at a smaller cutoff. No generic projection needs to be numerically rounded.
"""
from itertools import product
from math import isqrt


def frequencies(coeffs, modulus, limit):
    rows = [[0] * modulus for _ in range(limit + 1)]
    rows[0][0] = 1
    for a in coeffs:
        nxt = [[0] * modulus for _ in rows]
        for s, row in enumerate(rows):
            radius = isqrt(limit - s)
            for x in range(-radius, radius + 1):
                target = nxt[s + x*x]
                for residue, count in enumerate(row):
                    target[(residue + a*x) % modulus] += count
        rows = nxt
    return rows


def direct(coeffs, modulus, limit):
    result = [[0] * modulus for _ in range(limit + 1)]
    radius = isqrt(limit)
    for point in product(range(-radius, radius + 1), repeat=len(coeffs)):
        s = sum(x*x for x in point)
        if s <= limit:
            j = sum(x*a for x, a in zip(point, coeffs)) % modulus
            result[s][j] += 1
    return result


def main():
    a, p = (1, 2, 3, 4, 5, 6), 13
    # The kernel has squared minimum 3. Consecutive shells are safe
    # if their squared-norm range is strictly less than that minimum.
    top, shift = 196, 32
    counts = frequencies(a, p, top + shift)
    if counts[:10] != direct(a, p, 9):
        raise AssertionError("small ball count disagrees with enumeration")
    minimum = next(s for s in range(1, len(counts)) if counts[s][0])
    bottom = top - minimum + 1
    x_size = sum(row[1] for row in counts[bottom:top+1])
    y_size = sum(row[0] for row in counts[:shift+1])
    support = sum(row[1] for row in counts)
    k = isqrt(8 * support) + 1
    if not (minimum == 3 and top-bottom < minimum and
            k <= min(x_size, y_size) and (k-1)**2 <= 8*support < k*k):
        raise AssertionError("shell, energy or strict threshold check failed")
    print(f"Squared minimum {minimum}. X uses squared norms {bottom}..{top}.")
    print(f"|X|={x_size}, |Y|={y_size}, support bound={support}, k={k}.")
    print(f"{(k-1)**2} <= 8*support = {8*support} < {k*k}.")
    print(f"By the translates argument, n_{k} >= {x_size + 1}.")


if __name__ == "__main__":
    main()
