"""Rational endpoint checks for scales.md, including the previous degree-five alternative."""
from fractions import Fraction as F
from itertools import product

for degree in (5,4):
    slope = F(1,4*degree)
    beta = F(17,9)+slope/18
    first = beta+F(3,2)
    tx = F(16,9)/beta
    tq = -F(5,9)/beta
    tk = F(1,3)/beta
    lo = F(29,9)-first*F(2,3)
    gamma = 2-F(3,2)*(tx+tq)
    A = F(3,2)*tk
    eta = 1+F(3,4)*tq
    print('degree', degree, 'beta', beta, 'threshold', 5/gamma, float(5/gamma), 'log', A/gamma, -1/gamma)
    print('gamma',gamma,'A', A, 'eta',eta,'algorithmic ratio',gamma/(1-eta))
    print('q mixed',tx,tq,tk)
    print('list',F(29,9)/first,-1/first,F(1,3)/first,'lower',lo)
    print('T(L)',1+F(3,2)*F(29,9)/first,1-F(3,2)/first,F(1,2)/first)
    assert 1-F(3,2)/first>F(1,2)
    print('dyadic',F(2*degree,degree+1)*F(17,18)-F(1,18))
    def valid(q,t,b,logt,logb):
        w = 4-2*t
        assert F('.642')<t<F('.667')
        assert F('.29')<b-w<F('.35')
        assert F('2.65')<w<F('2.73')
        assert b == (4*q+34)/9-beta*t > F('2.94')
        assert logb == F(1,3)-beta*logt
        print('  parameters',float(t),float(b-w),float(b),float(w))
    for ell,logell in ((lo,F(1,3)),(gamma,-A)):
        t=(F(29,9)-ell)/first
        lt=(F(1,3)-logell)/first
        b,lb=1+ell+3*t/2,logell+3*lt/2
        assert (b,lb) in ((2+ell,logell),(3,0))
        assert b>2+t and ell>t/2
        valid(F(1),t,b,lt,lb)
    for q in (F(1),F('1.01')):
        t=tx+tq*q
        valid(q,t,q+2,tk,F(0))
        assert q+1+3*t/4+3-gamma/2==6-gamma+eta*(q-1)
        assert 3*tk/4+A/2==A
        assert F('.209')>gamma/5
    for q,t in product((F(1),F('1.01')),(F('.642'),F('.667'))):
        assert q-slope*t > F('.95')
        assert F('2.35') < 4-2*t-7*slope*t < 4-2*t < F('2.8')
        assert 4*q/9+17*(4-2*t)/18-slope*t/18>4-2*t
    for a,b in product((F('.95'),F('1.02')),(F('2.35'),F('2.8'))):
        e=5*b/36-a/9
        v=4*a/9+17*b/18
        assert e>0 and max(a,b,8*e+a/2,a+7*e)<v
        assert v-a-7*e==(8*a-b)/36 and v-8*e-a/2==(5*a-b)/6
        assert v==2*(a+b)/3+2*e==3*b/2-4*e

    if degree==4:
        assert (beta, gamma, A, eta)==(F(545,288),F(562,545),F(144,545),F(85,109))
        assert (5/gamma,A/gamma,1/gamma)==(F(2725,562),F(144,562),F(545,562))
        assert gamma/(1-eta)==F(281,60)
        assert F(2*degree,degree+1)*F(17,18)-F(1,18)==F(131,90)
        assert (tx,tq,tk)==(F(512,545),-F(160,545),F(96,545))
        assert (lo,F(29,9)/first,1/first,F(1,3)/first)==(F(415,432),F(928,977),F(288,977),F(96,977))
        assert (1+F(3,2)*F(29,9)/first,1-F(3,2)/first,F(1,2)/first)==(F(2369,977),F(545,977),F(144,977))
