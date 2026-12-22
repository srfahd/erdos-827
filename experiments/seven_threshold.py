"""Exact exponent checks for seven-threshold.md. These do not test geometry."""

from fractions import Fraction as Q


def check(ok):
    if not ok:
        raise ArithmeticError("invalid exponent comparison")


def main():
    # r = K T^t, w = K^8 T^4. All costs in the leaf argument have K^8.
    link = Q(2, 7)
    cost = link * 2
    check(cost == Q(6, 7) - link)
    m = (2 - cost) / 3
    high = 2 - m
    check(m == Q(10, 21))
    check(cost + m == high - m)
    check(high == Q(32, 21))
    check(4 - high == Q(52, 21))
    # For p=T^x, D=T^y. Both inequalities are affine on each side of m.
    for x in [0, m, 4 - high]:
        y = max(0, (x - m) * Q(3, 5))
        check(y <= 2 and cost + 2 * x - 4 * y <= high)
        check(y == 0 or 2 + y <= x + high)
    pair = 5 - cost - m
    t = (pair + 2) / 2
    check(pair == Q(83, 21) and t == Q(125, 42))
    check(pair + high - m == 5)
    b = 1 - 1 / (8 * t - 4)
    a = 8 * (1 - b)
    check((a, b) == (Q(168, 416), Q(395, 416)))
    check(a * t + 4 * b == 5 and 4 / t == Q(168, 125))
    loss = a - 7 * (1 - b)
    d = (a + 4 * b - 3) / (4 * b + loss / 3)
    v, w = 4 * d - 1, 4 - 4 * d
    check(d == Q(500, 1587) and w + v == 3 and 0 < v < 1)
    check(a + w * b - loss * d / 3 == 3)
    check(2 < w - d < 8 and a + (w - d) * b < 3)
    check(w - 7 * d / 3 > 2)
    # x = log_n(P'), y = u log_n(2). Check affine claims on the triangle.
    for x, y in [(0, 0), (d / 3, 0), (d / 3, d / 3)]:
        h, e = x - y, -Q(y, 2) + (x - d / 3) / 6
        pivot, weight = 1 - h, w + e - 7 * h
        check(w - 7 * d / 3 <= weight <= w <= 8 * pivot)
        check(Q(168, 125) * pivot <= weight)
        exponent = 7 * h + a * pivot + b * weight
        check(exponent == 3 - Q(353, 832) * y + Q(269, 2496) * (x - d / 3))
        check(exponent <= 3)
    for s, j, expected in [
        (7, 0, Q(27419, 9522)),
        (6, 1, Q(1522, 529)),
        (5, 2, Q(27373, 9522)),
    ]:
        for power, decay in [(1, 1), (2, 3), (3, Q(11, 2)), (s, Q(17 * s - 18, 6))]:
            maximum = max(power + (1 + j - decay) * u for u in (v, 1))
            check(maximum <= 3)
            if power == s:
                check(maximum == expected < 3)
        print(f"component s={s}, j={j}: last exponent {expected}")
    gamma = 2 - 3 * d
    check(gamma == Q(558, 529) and 4 * gamma / 5 < 1)
    check(5 / gamma == Q(2645, 558) < Q(375, 79))
    check(5 / (2 - 3 * Q(1, 4)) == 4)
    print(f"d={d}, energy={6 - gamma}, radii={gamma}, threshold={5 / gamma}")


if __name__ == "__main__":
    main()
