"""Exact endpoint checks and a finite model of the history bounds in motions.md."""

from fractions import Fraction as F
from itertools import product


def balance():
    beta = F(17, 9)+F(1, 144)
    total = beta+F(3, 2)
    tx, tq, tb = F(16, 9)/beta, -F(5, 9)/beta, 1/beta
    gamma = 2-F(3, 2)*(tx+tq)
    A = F(3, 2)*tb  # coefficient of the logarithmic exponent B
    eta = 1+F(3, 4)*tq
    assert (beta, gamma, A, eta) == (F(91, 48), F(94, 91), F(72, 91), F(71, 91))
    assert gamma/5 < F(".209") and 5/gamma == F(455, 94)
    assert gamma/(1-eta) == F(47, 10)
    assert (tx, tq, tb) == (F(256, 273), -F(80, 273), F(48, 91))
    assert (F(29, 9)/total, 1/total) == (F(464, 489), F(48, 163))
    x, y = 1+F(29, 6)/total, 1-F(3, 2)/total
    assert (x, y) == (F(395, 163), F(91, 163)) and y > F(1, 2)
    print("gamma", gamma, "upper power", 5/gamma, float(5/gamma), "log coefficients", A/gamma, -1/gamma)
    def verify(q, t, lt, mass, lm):
        W = 4-2*t
        assert F(".641") < t < F(".667")
        assert F(".289") < mass-W < F(".294")
        assert F("2.65") < W < F("2.73")
        assert mass == (4*q+34)/9-beta*t > F("2.94")
        assert lm == 1-beta*lt
        print("q,t,u,B0", q, t, mass-W, mass)

    for ell, logell in [(F(23, 24), 1), (gamma, -A)]:
        t, lt = (F(29, 9)-ell)/total, (1-logell)/total
        mass, lm = 1+ell+3*t/2, logell+3*lt/2
        assert (mass, lm) in [(2+ell, logell), (3, 0)]
        assert mass == x+ell*y and mass > 2+t and ell > t/2
        verify(F(1), t, lt, mass, lm)
    for q in (F(1), F("1.01")):
        t = tx+tq*q
        verify(q, t, tb, q+2, 0)
        assert q+1+3*t/4+3-gamma/2 == 6-gamma+eta*(q-1)
        assert 3*tb/4+A/2 == A


def incidence():
    for a, b in product((F(".91"), F("1.02")), (F(2), F("2.8"))):
        e, v = 5*b/36-a/9, 4*a/9+17*b/18
        assert e > 0 and max(a, b, 8*e+a/2, a+7*e) < v
        assert v-a-7*e == (8*a-b)/36 and v-8*e-a/2 == (5*a-b)/6
        assert v == 2*(a+b)/3+2*e == 3*b/2-4*e
    assert 1-F(".667")/8 > F(".91")
    assert 4-2*F(".667")-7*F(".667")/8-F(1, 64) > 2
    assert F(17, 128) > F(".667")/8
    assert F(17, 36)-F(1, 18) == F(5, 12)
    for dim, cost in [(7, 1), (6, 2), (5, 3)]:
        assert F("1.01")*dim-F(".289")*(F(5*dim-4, 2)-cost) < F("2.94")
    print("Sextics, padding, tails and lower-dimensional costs passed")


def histories():
    # Powers of two, starting at log_2 T = log_2 D. Enumerate a finite
    # subfamily containing retries, small children and early termination.
    count = 0
    for logD in [8, 15, 16, 33, 57, 65]:
        rounds = logD.bit_length()
        active = {(logD, 0, 0)}
        for _ in range(rounds):
            records = set()
            for T, total, z in active:
                K = max(0, T//8)
                for retry in sorted({0, K//2, K}):
                    k = K-retry
                    for loss in sorted({0, k//2, k}):
                        for d in ([0, 1, 9, 127] if K else [0]):
                            records.add((T-4*k-d, total+k-loss, z+retry+loss+d))
            active = records
        for T, total, z in active:
            assert logD-4*(rounds+z)-1 <= 4*total <= logD
        count += len(active)
    print(count, "distinct terminal (log T, log P, z) states checked")


if __name__ == "__main__":
    balance()
    incidence()
    histories()
