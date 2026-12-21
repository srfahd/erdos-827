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

# Coefficients of t in the fixed-anchor variant.
a, b, confidence, threshold = F('.3'), 1, F('2.2'), F('.18')
assert 2*a + confidence < F('2.9')
assert F(18, 17)*(F(43, 54)+F('.1'))+2*a/17 == F(251, 255) < b
assert threshold + F('.11') < a
assert 2*threshold + 2*F('.11') + b == F('1.58') < F('1.8') - F('.2')
assert confidence-F('1.8') == F('.4') > threshold > F('.11')
print("Fixed-anchor variant has exceptional-leaf exponent -0.4t.")

a, b, confidence, eta = F('.15'), F('.98'), F('2.6'), F('.02')
assert 2*a + confidence < 3-eta
assert F(18, 17)*(F(43, 54)+eta)+2*a/17 < b
assert F('.1') + F('.03') < a
assert 2*F('.03')+b == F('1.04') < F('1.05')
assert F('1.04') + 2*F('.1') < F('1.25') < confidence - F('1.05')
assert confidence - F('1.05') - F('1.04') - 2*F('.025') == F('.46')
print("Fixed-pair variant has average loss exponent -0.46t.")
