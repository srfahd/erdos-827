"""Exact exponent checks for notes/pivot-tail.md. No third-party modules."""
from fractions import Fraction as F
from itertools import product


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


A, B = F(280, 761), F(726, 761)
Z = F(21, 25)
LOW = F(9, 10)
RANGE = F(980, 503)
DROP = A - 7*(1-B)
K = (4*B + DROP/3)/3


def main():
    check(K == F(8747, 6849), "incidence exponent")
    check(B/2 - DROP == F(328, 761), "loss decay")
    check(B/6 - DROP == F(86, 761), "degree decay")
    check(F(17, 9) > F(8, 9)*RANGE, "minimum padded mass")
    check(8*(Z - F(1, 9)) > 4, "maximum padded mass")
    check(Z*A + 4*(B-1) - DROP/9 > 0, "exceptional pivots")
    gaps = []
    for z, l in product((Z, F(1)), (LOW, F(1))):
        target = z*A + 4*B - l*K
        errors = (z+F(5, 2)-l, z+1+2*l/3, F(7, 2)-2*l/3, 4-4*l/3)
        gaps.extend(target-error for error in errors)
        check(z*RANGE < 4-5*l/3 < 8*z, "overlap range")
        check(z+2+2*LOW < z*A+4*B+2-K, "small multiplicities")
    check(min(gaps) == F(1003, 68490), "minimum margin")
    theta = (4*B-2-K)/(1-A)
    check(2*A < 1 and Z < theta < 1 and K < 2, "summation ranges")
    first = A + 4*B + 2 - K
    full = 8 + theta
    small = 2*first - 1
    check(full == 2*(4*B+2-K)+theta*(2*A-1), "balance")
    check(first == F(33607, 6849), "sum of cubes")
    check(full == F(38323, 4329), "all pivots")
    check(small == F(60365, 6849), "half of the pivots")
    check(8 < small < full < 5+F(34350, 8747), "comparison")
    print("minimum gap", min(gaps), "pivot rank exponent", theta)
    print("third moment", first, "W full", full, "W on half", small)


if __name__ == "__main__":
    main()
