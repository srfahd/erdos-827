"""Arithmetic of the density argument in notes/minimax.md."""
from fractions import Fraction as F

for t in (F('0.000001'), F('0.00000001')):
    eta = t/10
    d = F(66, 205)-t
    s, K = d/3, F(1, 2000)
    w = 4-4*d
    base = F(4, 9) + 17*w/18 - s/18
    assert base == 3+205*t/54
    assert 1-s-K > F('.87') and w-7*(s+K) > F('1.75')
    assert base-K/18 < 3 and base-5*K/24 < 3
    assert F(4, 9)+17*(w-F('.015'))/18 < 3
    loss = F('0.04')
    assert F('.02') + F('.04') + F('.003') + K - s < -loss
    assert 5-loss+t/5 < 4+3*F(66, 205)-eta
    a, b = 6*t/5, 11*t/10
    floor = 3+3*t-eta
    assert w-2*a-b-7*s > F('1.75')
    assert base-7*a/9 < floor
    assert 3+t/5+2*a < floor
    assert (F(43, 54)*t+eta)*18/17 + 2*a/17 == F(278, 255)*t < b
    assert floor-(2*a+base-17*(2*a+b)/18) == t/108
    for H in (F(0), s/2, s):
        padded = w-2*a-b+(H-s)/2-7*H
        assert padded >= w-2*a-b-7*s
        assert 4*(1-H)/9+17*(padded+7*H)/18+7*H/18 == (
            base-17*(2*a+b)/18+5*(H-s)/12)
print("Local density bound has slack t/108 before logarithmic losses.")
