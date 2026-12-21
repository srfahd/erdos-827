#!/usr/bin/env python3
"""Exact exponent arithmetic for thresholds.md, independent of geometry."""
from fractions import Fraction as Q


def parameters():
    a, b = Q(24, 59), Q(56, 59)
    loss = a-7*(1-b)
    assert loss == Q(3, 59)
    d = (a+4*b-3)/(4*b+loss/3)
    v = 4*d-1
    w = 4-4*d
    assert (d, v) == (Q(71, 225), Q(59, 225))
    assert w+v == 3 and a+w*b-loss*d/3 == 3
    assert Q(18, 17) < w-d == Q(109, 45) < 8
    assert a+(w-d)*b < 3
    assert w-7*d/3 == Q(1351, 675)
    assert 1-d/3 == Q(604, 675)
    assert Q(18, 17) < w-7*d/3 and w < 8*(1-d/3)
    assert b/2-loss == Q(25, 59) and b/6-loss == Q(19, 177)
    # Test the whole chain of inequalities on a triangular grid.
    # x=log_n P', y=u log_n 2. Thus 0<=y<=x<=d/3.
    tests = 0
    for i in range(101):
        for j in range(i+1):
            x = i*d/300
            y = j*d/300
            h = x-y
            e = -y/2+(x-d/3)/6
            r = 1-h
            padded = w+e-7*h
            assert 1-d/3 <= r <= 1
            assert w-7*d/3 <= padded <= w
            assert 18*r/17 <= padded and w <= 8*r
            cost = 7*h+a*r+b*padded
            assert cost == 3-Q(25, 59)*y+Q(19, 177)*(x-d/3)
            assert cost <= 3
            tests += 1
    print("position exponent", d, "richness cutoff", v, "motion tests", tests)

    for (s, j), expected in zip([(7, 0), (6, 1), (5, 2)],
                                [Q(769, 270), Q(214, 75), Q(3859, 1350)]):
        # Each term n^alpha * w^beta yields n^alpha/(1-beta) / u^1/(1-beta).
        rows = [(1, Q(0)), (Q(2, 3), Q(2, 3)), (Q(6, 11), Q(9, 11)),
                (Q(6*s, 17*s-18), 1-Q(6, 17*s-18))]
        estimates = [(alpha/(1-beta), 1/(1-beta)) for alpha, beta in rows]
        assert estimates == [(1, 1), (2, 3), (3, Q(11, 2)), (s, Q(17*s-18, 6))]
        costs = [max(p+(1+j-z)*u for u in (v, Q(1))) for p, z in estimates]
        assert max(costs) <= 3 and costs[-1] == expected < 3
        old_cost = s-(Q(5*s-4, 2)-1-j)*v
        assert old_cost > 3
        print("dimension", s, "multiplicity exponent", j,
              "last term, previous and current", old_cost, costs[-1])

    gamma = 2-3*d
    assert gamma == Q(79, 75) and 4+3*d == 6-gamma
    assert 5/gamma == Q(375, 79) < Q(1045, 217)
    # Conflicts divided by expected sample size, with a small power slack.
    for delta in [Q(1, 10), Q(1, 1000), Q(1, 10**6)]:
        rate = gamma/5-1-delta
        assert 0 < 1+rate < 1
        assert 3+4*rate < 1+rate and 4+5*rate < 1+rate
        assert 6-gamma+6*rate == 1+rate-5*delta
    print("radius exponent", gamma, "threshold exponent", 5/gamma)


if __name__ == "__main__":
    parameters()
