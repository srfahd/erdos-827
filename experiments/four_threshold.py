"""Exact exponent checks for four-threshold.md. Geometry needs proof separately."""

from fractions import Fraction as Q


def check(ok):
    if not ok:
        raise ArithmeticError("invalid exponent comparison")


def main():
    # Vertex link with a edges gives at most O(a^{3/2}) triangles.
    link = Q(1, 2)
    charge = link / 2
    check(charge == Q(3, 4) - link == Q(1, 4))
    # p=q^x in the second label. The exponents are affine on this segment.
    for x in (Q(1, 4), Q(2)):
        y = (4 * x - 1) / 7
        check(0 <= y <= 1 and 1 + y == 4 * x - 6 * y <= x + Q(3, 4))
    m = (2 - charge) / 3
    high = 2 - m
    check(m == Q(7, 12) and charge + 2 * m == high == Q(17, 12))
    check(4 - high == m + 2)
    # p=T^x in the first label, with D=T^y.
    for x in (0, m, m + 2):
        y = max(0, (x - m) * Q(3, 5))
        check(y <= Q(6, 5) and charge + 2 * x - 4 * y <= high)
        check(y == 0 or 2 + y <= x + high)
    pair = 5 - charge - m
    rho = (pair + 2) / 2
    check(rho == Q(37, 12) and pair - 4 == Q(1, 6) and pair + high - m == 5)
    for s in range(5, 9):
        A = s * rho - 4
        a, b = s / A, 1 - 1 / A
        check(a * rho + 4 * b == 5 and a + s * b == s and 4 / rho == Q(48, 37))
        print(f"dimension {s} incidence powers {a}, {b}")
    check((a, b) == (Q(12, 31), Q(59, 62)))
    loss = a - 7 * (1 - b)
    d = (a + 4 * b - 3) / (4 * b + loss / 3)
    v, w = 4 * d - 1, 4 - 4 * d
    check(d == Q(74, 237) and w + v == 3 and v == Q(59, 237))
    check(a + w * b - loss * d / 3 == 3 and loss == Q(3, 62))
    check(w - d == Q(578, 237) and 4 / rho < w - d < 8 and a + (w - d) * b < 3)
    check(w - 7 * d / 3 == Q(1438, 711) > 2 and w == Q(652, 237) < 3)
    # x=log_n(P'), y=u log_n(2). Test affine claims at every vertex.
    for x, y in [(0, 0), (d / 3, 0), (d / 3, d / 3)]:
        h, e = x - y, -Q(y, 2) + (x - d / 3) / 6
        pivot, weight = 1 - h, w + e - 7 * h
        check(Q(637, 711) <= pivot <= 1)
        check(w - 7 * d / 3 <= weight <= w <= 8 * pivot)
        check(4 / rho * pivot <= weight)
        rate = 7 * h + a * pivot + b * weight
        check(rate == 3 - Q(53, 124) * y + Q(41, 372) * (x - d / 3) <= 3)
    check(4 / rho + Q(3, 2) == Q(207, 74) < 3)
    for s, j, expected in [
        (7, 0, Q(8167, 2844)),
        (6, 1, Q(1369, 474)),
        (5, 2, Q(8261, 2844)),
    ]:
        A = s * rho - 4
        check(w < s and 0 < v < Q(1, 2))
        check(s - (A - 1 - j) * v == expected < 3 and A > 1 + j)
        check(36 < 10**2 and 1 + j <= 3)
        print(f"component s={s}, j={j}: medium richness exponent {expected}")
    gamma = 2 - 3 * d
    check(gamma == Q(84, 79) and 6 - gamma == 4 + 3 * d == Q(390, 79))
    check(4 * gamma / 5 < 1 and 5 / gamma == Q(395, 84) < Q(387, 82) < Q(1145, 242))
    check(5 / (2 - 3 * Q(1, 4)) == 4)
    print(f"d={d}, energy={6 - gamma}, radii={gamma}, threshold={5 / gamma}")


if __name__ == "__main__":
    main()
