"""Exact exponent checks for five-threshold.md. These do not test geometry."""

from fractions import Fraction as Q


def check(ok):
    if not ok:
        raise ArithmeticError("invalid exponent comparison")


def main():
    # In a second label let p=q^x and L=q^y. Check both endpoints
    # of the range where the degree-L point partition is used.
    for x in (Q(1, 5), Q(2)):
        y = (5 * x - 1) / 9
        check(0 <= y <= 1)
        check(1 + y == 5 * x - 8 * y <= x + Q(4, 5))

    # r = K T^t, w = K^8 T^4. All costs in the leaf argument have K^8.
    link = Q(2, 5)
    cost = link
    check(cost == Q(4, 5) - link)
    m = (2 - cost) / 3
    high = 2 - m
    check(m == Q(8, 15))
    check(cost + m == high - m)
    check(high == Q(22, 15))
    check(4 - high == Q(38, 15))
    # For p=T^x, D=T^y. Both inequalities are affine on each side of m.
    for x in [0, m, 4 - high]:
        y = max(0, (x - m) * Q(3, 5))
        check(y <= Q(6, 5) and cost + 2 * x - 4 * y <= high)
        check(y == 0 or 2 + y <= x + high)
    pair = 5 - cost - m
    t = (pair + 2) / 2
    check(pair == Q(61, 15) and t == Q(91, 30))
    check(pair + high - m == 5)
    b = 1 - 1 / (8 * t - 4)
    a = 8 * (1 - b)
    check((a, b) == (Q(15, 38), Q(289, 304)))
    check(a * t + 4 * b == 5 and 4 / t == Q(120, 91))
    check(a + 8 * b == 8 and 1 - b == Q(15, 304))
    print(f"incidence powers a={a}, b={b}, minimum log_r w={4/t}")
    loss = a - 7 * (1 - b)
    d = (a + 4 * b - 3) / (4 * b + loss / 3)
    v, w = 4 * d - 1, 4 - 4 * d
    check(d == Q(364, 1161) and w + v == 3 and 0 < v < 1)
    check(a + w * b - loss * d / 3 == 3)
    check(2 < w - d < 8 and a + (w - d) * b < 3)
    check(v == Q(295, 1161) and w - d == Q(2824, 1161))
    check(w - 7 * d / 3 == Q(7016, 3483) > 2)
    check(w == Q(3188, 1161) < 3)
    # x = log_n(P'), y = u log_n(2). Check affine claims on the triangle.
    for x, y in [(0, 0), (d / 3, 0), (d / 3, d / 3)]:
        h, e = x - y, -Q(y, 2) + (x - d / 3) / 6
        pivot, weight = 1 - h, w + e - 7 * h
        check(Q(3119, 3483) <= pivot <= 1)
        check(w - 7 * d / 3 <= weight <= w <= 8 * pivot)
        check(Q(120, 91) * pivot <= weight)
        exponent = 7 * h + a * pivot + b * weight
        check(exponent == 3 - Q(259, 608) * y + Q(199, 1824) * (x - d / 3))
        check(exponent <= 3)
    for s, j, expected in [
        (7, 0, Q(20737, 6966)),
        (6, 1, Q(1142, 387)),
        (5, 2, Q(20375, 6966)),
    ]:
        for power, decay in [(1, 1), (2, 3), (3, Q(11, 2)), (s, Q(17 * s - 18, 6))]:
            maximum = max(power + (1 + j - decay) * u for u in (v, 1))
            check(maximum <= 3)
            if power == s:
                check(maximum == expected < 3)
        print(f"component s={s}, j={j}: last exponent {expected}")
    gamma = 2 - 3 * d
    check(gamma > Q(242, 229) and 6 - gamma == 4 + 3 * d)
    check(gamma == Q(410, 387) and 4 * gamma / 5 < 1)
    check(5 / gamma == Q(387, 82) < Q(1145, 242))
    check(5 / Q(242, 229) == Q(1145, 242))
    print(f"d={d}, energy={6 - gamma}, radii={gamma}, threshold={5 / gamma}")


if __name__ == "__main__":
    main()
