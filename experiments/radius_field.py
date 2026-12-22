"""Affine exponent audit of the two sampling arguments in radius-field.md.

The table covers both endpoints and the kink of the degree bound.
Constants, geometry and the argument with field embeddings require proof.
"""

from fractions import Fraction as Q
from itertools import product


def check(ok):
    if not ok:
        raise ArithmeticError("sampling exponent failed")


def test(s, u):
    # s = sigma, u = log_n t. All expressions are exponents of n.
    target = u + Q(11, 4) + s
    conic = (Q(3, 4) + 2 * s) / 2 + 2 + Q(11, 34)
    check(conic == target - u - Q(7, 136) < target)
    delta = min(1, Q(3, 4) + 2 * s)
    d, m = target - 1, u + 2 - s
    check(d > 1 + Q(7, 10))
    p = -u - Q(7, 8)
    check(p < 0 and -d - 2 * p <= 0 and delta - d - p <= 0)
    p0 = -u - Q(3, 4)
    check(p0 < 0 and d + m == Q(15, 4) + 2 * u)
    base = (d, delta, 0)
    witness = (m, 1, 0)
    for i, j in product(range(3), range(4)):
        if not (i or j):
            continue
        overlap = base[i] + witness[j] if j < 3 else int(i == 0)
        check(overlap - d - m - (i + j) * p0 <= 0)
    check(max(1 - s / 2, Q(7, 8) + s / 2) >= Q(15, 16))
    print(f"sigma={s}, log_n(t)={u}, exponent of Delta <= {delta}, all checks passed")


def main():
    for s, u in product((Q(0), Q(1, 8), Q(1, 4)), (-Q(1, 100), Q(0))):
        test(s, u)
    # A two-endpoint test with p=n^{-1} would have vanishing
    # expected count at the minimum allowed edge count when sigma=u=0.
    check(Q(7, 4) - 2 == -Q(1, 4))


if __name__ == "__main__":
    main()
