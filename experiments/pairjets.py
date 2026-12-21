"""Exact margins and formal-series elimination tests for pairjets.md."""
from fractions import Fraction as Q
from itertools import product


def thresholds():
    q = Q(8675, 10000)
    baseline = 2-Q(3, 2)*q**3
    bonus = Q(0)
    low = []
    for a, end, b in ((20, 30, 58), (30, 80, 79), (80, 90, 58)):
        a, end, b = [Q(t, 1000) for t in (a, end, b)]
        assert 3*a > b
        bonus += 3*(1-end)*(end-a)*b
        for x in (a, end):
            start = 4*x+Q(5, 10000)
            stop = Q(398, 1000)+x-b-Q(5, 10000)
            assert start < stop
            low.append((stop**3-start**3)/2)
    assert baseline+min(bonus, min(low)) > Q(10348, 10000) > Q(212, 205)
    assert Q(398, 1000) > 3*(1-q)+Q(2, 10000)
    print("High and low savings", baseline+bonus, baseline+min(low))


def mul(x, y, m):
    return [sum(x[j]*y[i-j] for j in range(i+1)) for i in range(m)]


def order(x):
    return next((i for i, t in enumerate(x) if t), len(x))


def compensate():
    # The leading index of Bi can be positive. Truncate the
    # compensating series only after the final row being tested.
    m = 20
    count = 0
    for v, w, a, b in product(range(4), range(4), (-3, 1, 2), (-2, 1, 3)):
        def poly(delay, *args):
            return ([Q(0)]*delay + list(map(Q, args)) + [Q(0)]*m)[:m]

        bi = poly(v, a, b, 2)
        bj = poly(v+w, b, -1, a)
        wi = poly(0, 3, 1, a)
        wj = poly(0, 2, b, 4)
        ratio = poly(0)
        for i in range(m-v):
            prev = sum(ratio[j]*bi[v+i-j] for j in range(i))
            ratio[i] = (bj[v+i]-prev)/bi[v]
        assert mul(bi, ratio, m) == bj
        rem = [x-y for x, y in zip(wj, mul(wi, ratio, m))]
        minor = [x-y for x, y in zip(mul(bi, wj, m), mul(bj, wi, m))]
        z = order(rem)
        assert v+z == order(minor)
        for s in range(5, m-z):
            coeff = [Q(0)]*s+ratio[:m-s]
            assert mul(bi, coeff, m) == [Q(0)]*s+bj[:m-s]
            target = [Q(0)]*s+wj[:m-s]
            assert order([x-y for x, y in zip(target, mul(wi, coeff, m))]) == s+z
            count += 1
    print("Compensated columns", count)


if __name__ == "__main__":
    thresholds()
    compensate()
