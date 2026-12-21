"""Rational exponent identities from notes/resistance.md, not a proof of the geometry."""
from fractions import Fraction as F


for eta in [F(0), F('0.0001')]:
    d = F(66, 205)-eta
    s, h = d/3, 76*eta
    w, k = 4-4*d, h/34
    base = F(4, 9)+17*w/18-s/18
    assert base == 3+205*eta/54
    assert w+k < F('2.8')
    assert w+k-7*(s+h) > F('1.90')
    assert 1-s-h > F('.88')
    # Terminal sums for H below and above the threshold.
    for scale in [F(0), s-5*eta]:
        mass = w+(scale-s)/2
        assert mass-7*scale >= w-7*s
        cost = 4*(1-scale)/9+17*mass/18+7*scale/18
        assert cost == base+5*(scale-s)/12 <= base-25*eta/12
    for scale in [s-5*eta, s]:
        t = scale+h
        cost = 4*(1-t)/9+17*(w+k)/18+7*t/18
        assert cost == base+(s-t+17*k)/18 <= base-33*eta/18
    if eta:
        assert base-25*eta/12 < base-33*eta/18 < 3+2*eta
        assert 3+2*eta-(base-33*eta/18) == eta/27

print("The smaller saving before subpolynomial losses is eta/27.")
