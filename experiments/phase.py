"""Finite rational checks for sections 3 and 4 of phase.md."""

from fractions import Fraction
from math import factorial


def verify_plateau():
    a, b = Fraction(25, 12), Fraction(29, 12)
    v = (b-a)/4
    assert (a+b)/2 == Fraction(9, 4)
    assert a + 2*v == Fraction(9, 4)
    assert 4/(b+1+2*v) == Fraction(48, 43)
    q = 6*((a-1)*v+v*v)
    assert q == Fraction(7, 12)
    exp_lower = sum(q**j / factorial(j) for j in range(10))
    assert 1 + Fraction(5, 43)*(1-1/exp_lower) > Fraction(105139, 100000)


def verify_table():
    upper_milli = (1076, 1143, 1204, 1261, 1312, 1356, 1387, 1398, 1398)
    result = []
    for i in range(1, 430):
        c = Fraction(i, 1000)
        left = Fraction(i - 1, 1000)
        a = 4*c/(1-2*c)
        q = c/(1+c)
        bound = Fraction(1)
        for j in range(10):
            bound *= 1+a*q**j
        tail = a*q**10/(1-q)
        assert tail < 1
        bound /= 1-tail
        z = (bound-1)/(bound+1)
        lower = 2*sum(z**(2*j+1)/(2*j+1) for j in range(12))/(bound-1)
        fact = 1+(1-left)/(1+left)*(1-1/bound)/(1+lower+lower**2/2)
        assert fact < Fraction(upper_milli[(i-1)//50], 1000) < Fraction(7, 5)
        result.append((fact, i))
    assert Fraction(2000, 1429) < Fraction(7, 5)
    print("Maximum rational upper bound", float(max(result)[0]), "at", max(result)[1])
    for j in range(0, len(result), 50):
        print(j+1, j+len(result[j:j+50]), float(max(result[j:j+50])[0]))


if __name__ == '__main__':
    verify_plateau()
    verify_table()
