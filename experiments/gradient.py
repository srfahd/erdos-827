"""Exact finite tests and exponent checks for gradient.md.

Python 3.9+, standard library. These checks do not prove the geometric estimates.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import ceil, comb


@lru_cache(None)
def middle(a, r, j):
    """Central coefficient for j chains of length a+1 and r-j of length a."""
    m = (r*(a-1) + j)//2
    # Expand (1-X^a)^(r-j) (1-X^(a+1))^j / (1-X)^r.
    return sum((-1)**(x+y)*comb(r-j, x)*comb(j, y)*comb(m-s+r-1, r-1)
               for x in range(r-j+1) for y in range(j+1)
               for s in [a*x + (a+1)*y] if s <= m)


def counts(B, k):
    a, b = divmod(B, k)
    return tuple(sum(comb(r, j)*b**j*(k-b)**(r-j)*middle(a, r, j)
                     for j in range(r+1)) for r in range(1, 5))


def enumerate_counts(B, k):
    """Independently count all B^r digit choices at the lower middle rank."""
    digits = [(i//k, (B-1-i%k)//k) for i in range(B)]  # rank and maximum
    return tuple(sum(sum(rank for rank, _ in row) == sum(m for _, m in row)//2
                     for row in product(digits, repeat=r)) for r in range(1, 5))


def finite_test():
    # P(t) is the sum of exp(i*(2*rank-maximum)*t) over all B digits,
    # real by symmetry. Its r-th moment under (1+cos t)dt/(2*pi) is C_r:
    # each chain tuple contributes frequency 0 or the mean at +/-1.
    # Thus Holder gives C_r^4 <= C_4^r. Only C_4 needs testing.
    assert counts(3, 2) == (2, 5, 13, 35)
    assert counts(4, 3) == (3, 10, 35, 126)
    for B in range(3, 129):
        passing = []
        previous = 0
        for k in range(2, B):
            C = counts(B, k)
            if B <= 10:
                assert C == enumerate_counts(B, k)
            a, b = divmod(B, k)
            c = k-b
            # Closed form from the five types of four-chain products.
            error = a*c**3*(c-2*b) + (a+1)*b**3*(b-2*c)
            assert 3*C[3] == 2*k*B**3 + error and abs(error) <= k**3*B
            # For fixed a and B the derivative of 3*C_4 in k is
            # 2a(a+1)[(a+2)(c^3+3cb^2)+(a-1)(3c^2b+b^3)].
            assert previous < C[3]
            previous = C[3]
            for r, value in enumerate(C, 1):
                assert value <= k*B**(r-1) and value**4 <= C[3]**r
            passed = all(value**8 < B**(7*r) for r, value in enumerate(C, 1))
            assert passed == (C[3]**2 < B**7)
            if k*k <= B:
                assert C[3] < k*B**3 and passed
            if passed:
                passing.append(k)
        if B in (3, 4, 5, 9, 16, 25, 64, 128):
            print(f"B={B}, largest passing k={passing[-1]}, C={counts(B, passing[-1])}")


def exponents():
    gamma, beta = F(212, 205), F(43, 205)
    # Certify kappa > 1/8 + eta by clearing denominators in the two examples.
    D = 512
    eta = F(1, D)
    for B, k in ((3, 2), (4, 3)):
        for r, value in enumerate(counts(B, k), 1):
            assert value**D < B**((7*D//8 - 1)*r)
    assert 4*(F(1, 8)+eta)*(1-2*eta) > F(1, 2)+eta

    delta = F(1, 10**6)

    def v(j):
        return delta**j/1000

    I = 20*D
    assert (1-eta)**I <= delta
    j0 = 2
    while 2**j0 <= 200*I or v(j0) >= eta*v(1)/10:
        j0 += 1
    q = v(j0)
    T = ceil(100/q)
    j1 = j0 + (100*T).bit_length()
    p = v(j1)
    p0 = delta*p
    h = p0/10**7
    assert 2**j0 > 200*I and 2**(j1-j0) > 100*T
    assert v(0)/T < q/16 and 0 < h < p0 < p < q < v(1)
    assert F(2**j0, 2*I) - F(20*T, 2**(j1-j0)) > 50

    # Rapid contraction. The pair intersection bound and its square root.
    assert min(7*q/16, (p-p0)/8)/2 > p/20
    assert min(p0-h, p/20, q/4) > p0/2
    # Check endpoints of the monotone bounds on M in [v(1),v(0)].
    for M in (v(1), v(0)):
        assert q < eta*M/10
        rich = M/2 - 3*q/4
        assert rich > 0 and M-q/16-q-2*rich == 7*q/16
        power = M/2 + q/8
        eps = q/(8*M)
        assert 0 < power/(1-h) <= F(1, 1000) and 0 < eps <= 1
        assert q-h+rich > power
        assert M/2 + eta*M - power > q/4
        assert power*(2-eps) - M == 3*q/16 - q*q/(64*M) > 0
        assert power*eps/100 >= q/1600 > p0/2

    # Slow variation. The smallest w tested in the proof is v(j1-1).
    for w in (v(j1-1), v(0)):
        u = delta*w
        assert 0 < w/16 <= F(1, 1000)
        assert (w-u)/8 > w/16 and u + w/16 < F(3, 2)*w/16
        assert beta*w/3200 - 6*u > beta*h

    # Energy, selection, and the gain in the exponent over gamma/5.
    target = (gamma + beta*h/2)/5
    assert gamma*(1-h) + beta*p0/2 > gamma + beta*h > 5*target
    assert gamma/5 < target < F(21, 100)*(1-h)
    assert 4*target < 1-h  # also implies 3*target < 1-h
    power = 3 + 6*j1 + 6 + 7
    assert target - gamma/5 == F(43, 2050*10**power)
    print(f"Both examples: eta={eta}, I={I}, j0={j0}, j1={j1}, h=10^(-{power})")
    print(f"Selection exponent gain = (43/2050) * 10^(-{power})")


if __name__ == "__main__":
    finite_test()
    exponents()
