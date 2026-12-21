"""Exact checks for nested.md. These do not prove the geometric lemmas."""
from fractions import Fraction as F
from itertools import product


def hierarchy(exponent):
    # Take D=2^(3*exponent). All variables below are binary logarithms.
    depth = 0
    prefix = 0
    while exponent - prefix >= 6:
        local = (exponent - prefix) // 6
        assert local > 0
        # The final obstruction and failure bounds use the upper bound Q <= S.
        assert 10 * local <= 2 * exponent
        failed = 2 * prefix + exponent + 10 * local - 3 * exponent
        assert failed <= F(prefix - exponent, 3)
        prefix += local
        depth += 1
    assert 0 <= exponent - prefix < 6
    assert depth <= 6 + 8 * exponent.bit_length()
    return depth


def incidence():
    # The inequalities in a,b are affine, so the four corners suffice.
    for a, b in product(map(F, ('.87', '1.02')), map(F, ('1.75', '2.8'))):
        e = 5 * b / 36 - a / 9
        v = 4 * a / 9 + 17 * b / 18
        assert e > 0
        assert v == (2 * a + 2 * b) / 3 + 2 * e == 3 * b / 2 - 4 * e
        assert v > max(a, b, a + 7 * e, 8 * e + a / 2)
    for s, power, limit in [(7, 1, '2.9085'), (6, 2, '2.903'), (5, 3, '2.8975')]:
        assert F('1.01') * s - (F(5 * s - 4, 2) - power) * F('.287') == F(limit)
    # Padded weight is minimized at H'=P'=S.
    assert -F(1, 2) + 7 > 0 and F(1, 6) - 7 < 0
    assert 4 - 2 * F('.667') - 7 * F('.667') / 6 > F('1.75')
    assert 1 - F('.667') / 6 > F('.87')
    # Sum over the pivot labels and then the fallback levels.
    assert -F(4, 9) + 7 * (1 - F(17, 18)) == -F(1, 18)
    assert F(1, 18) - F(17, 36) == -F(5, 12)
    assert -F(1, 18) + F(17, 108) == F(11, 108)


def balance():
    gamma = F(212, 205)
    for theta in (F(1), F('1.01')):
        t = (192 - 60 * theta) / 205
        w = 4 - 2 * t
        assert F('.640') < t < F('.667')
        assert w < F('2.8') and theta + 2 - w == (85 * theta - 26) / 205
        assert theta + 2 - w > F('.287')
        assert 4 * theta / 9 + 17 * w / 18 - t / 108 == theta + 2
        ranks = theta + 1 + 3 * t / 4
        assert ranks == 3 - gamma / 2 + F(32, 41) * (theta - 1)
    assert gamma / 5 < F(1, 4)
    assert 5 / gamma == F(1025, 212) < F(455, 94)


if __name__ == '__main__':
    incidence()
    balance()
    trials = list(range(4097)) + [2**i for i in range(13, 513)]
    print('All exponent checks passed. Maximum depth:', max(map(hierarchy, trials)))
