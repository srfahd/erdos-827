"""Exact exponent checks for seven-jet-threshold.md. Geometry needs proof separately."""

from fractions import Fraction as Q


def check(ok):
    if not ok:
        raise ArithmeticError("invalid exponent comparison")


def labels(last):
    # The number of marks needed and exponents at each stage.
    theta, length = Q(0), last
    for j, k in [(4, last), (3, 4), (2, 3)]:
        mu = (5 - j - theta) / k
        length = 2 * length - 1
        check(0 <= mu <= 5 - j and theta + k * mu == 5 - j)
        theta += (k - j) * mu
        check(theta == 5 - j - j * mu)
        if last == 7:
            check((length, mu, theta) == {
                4: (13, Q(1, 7), Q(3, 7)),
                3: (25, Q(11, 28), Q(23, 28)),
                2: (49, Q(61, 84), Q(65, 42)),
            }[j])
    rho = (8 - theta) / 2
    check(2 * rho - 2 - 5 + theta == 1)
    return rho


def main():
    rho = labels(7)
    check(rho == Q(271, 84) and 2 * rho - 7 == -Q(23, 42))
    check(labels(8) == Q(77, 24) and 8 * labels(8) - 5 == Q(62, 3))
    for s in range(5, 9):
        A = s * rho - 5
        a, b = s / A, 1 - 1 / A
        check(a * rho + 5 * b == 6 and a + s * b == s and 5 / rho == Q(420, 271))
        print(f"dimension {s} incidence powers {a}, {b}")
    check((a, b) == (Q(168, 437), Q(416, 437)))
    loss = a - 7 * (1 - b)
    d = (a + 4 * b - 3) / (4 * b + loss / 3)
    v, w = 4 * d - 1, 4 - 4 * d
    check(d == Q(521, 1671) and w + v == 3 and v == Q(413, 1671))
    check(a + w * b - loss * d / 3 == 3 and loss == Q(21, 437))
    check(w - d == Q(4079, 1671) and 5 / rho < w - d < 8 and a + (w - d) * b < 3)
    check(w - 7 * d / 3 == Q(10153, 5013) > 2 and w == Q(4600, 1671) < 3)
    # x=log_n(P'), y=v log_n(2). Test affine claims at every vertex.
    for x, y in [(0, 0), (d / 3, 0), (d / 3, d / 3)]:
        h, e = x - y, -Q(y, 2) + (x - d / 3) / 6
        pivot, weight = 1 - h, w + e - 7 * h
        check(Q(4492, 5013) <= pivot <= 1)
        check(w - 7 * d / 3 <= weight <= w <= 8 * pivot)
        check(5 / rho * pivot <= weight)
        rate = 7 * h + a * pivot + b * weight
        check(rate == 3 - Q(187, 437) * y + Q(145, 1311) * (x - d / 3) <= 3)
    check(6 / rho + 1 == Q(775, 271) < 3)
    for s, j, expected in [
        (7, 0, Q(58177, 20052)),
        (6, 1, Q(9845, 3342)),
        (5, 2, Q(59963, 20052)),
    ]:
        A = s * rho - 5
        check(w < s and 0 < v < Q(1, 2))
        check(s - (A - 1 - j) * v == expected < 3 and A > 1 + j)
        check(36 < 10**2 and 1 + j <= 3)
        print(f"component s={s}, j={j}: medium richness exponent {expected}")
    gamma = 2 - 3 * d
    check(gamma == Q(593, 557) and 6 - gamma == 4 + 3 * d == Q(2749, 557))
    check(4 * gamma / 5 < 1 and 5 / gamma == Q(2785, 593) < Q(395, 84))
    check(5 / (2 - 3 * Q(1, 4)) == 4)
    print(f"d={d}, energy={6 - gamma}, radii={gamma}, threshold={5 / gamma}")


if __name__ == "__main__":
    main()
