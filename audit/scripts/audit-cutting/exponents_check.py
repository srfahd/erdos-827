#!/usr/bin/env python3
"""Independent exact-rational recomputation of every exponent in cutting.md.

Nothing here certifies the comparison theorem (triples.md Theorem 1); it only
re-derives the bookkeeping.
"""
from fractions import Fraction as Q
from itertools import product


def recursion_threshold():
    # Node recursion in the j-jet space R^{j+2}: O(b^{j+2}) chambers, each
    # meeting <= A m / b^{j+1} lifted curves.  sum_i m_i^alpha <=
    # C b^{j+2} (A m / b^{j+1})^alpha = C A^alpha b^{(j+2)-(j+1) alpha} m^alpha.
    # This is <= m^alpha/2 for large b iff (j+2)-(j+1) alpha < 0.
    out = {}
    for j in range(1, 7):
        d = j + 2
        thr = Q(d, d - 1)
        assert thr == Q(j + 2, j + 1)          # Zahl's exponent (k+2)/(k+1), k=j
        for eps in [Q(1, 10), Q(1, 1000)]:
            alpha = thr + eps
            assert d - (d - 1) * alpha == -(d - 1) * eps < 0
        # at the threshold itself the b-power is 0: no gain, hence the +eps
        assert d - (d - 1) * thr == 0
        out[j] = thr
    print("jet order -> critical exponent d/(d-1):", {j: str(v) for j, v in out.items()})
    # k=1 (first jets, R^3): 3/2  = Sharir-Zahl / AAEZ Thm 5.4 (n^{3/2+eps})
    # k=2 (second jets, R^4): 4/3 = claimed theorem
    assert out[1] == Q(3, 2) and out[2] == Q(4, 3)
    # consistency with the Omega(n^{4/3}) lower bound for cutting circles
    # into pseudo-segments: the first-jet scheme gives 3/2 >= 4/3.
    assert out[1] >= Q(4, 3)


def recursion_sum(alpha, A, Cc, b, m, K=1):
    """Solve T(m) <= K m + sum_i T(m_i) in the worst case allowed by the
    partition bounds (Cc b^4 children, each with A m / b^3 curves)."""
    if m <= 1:
        return 0
    child = A * m / b ** 3
    if child < 1:      # all lifts lie on the wall: node finishes here
        return K * m
    return K * m + Cc * b ** 4 * recursion_sum(alpha, A, Cc, b, child, K)


def recursion_numeric():
    # float sanity check that T(N) <= 2 K N^alpha once C A^alpha b^{-3 eps} <= 1/2
    import math
    A, Cc, eps = 5.0, 7.0, 0.05
    alpha = 4 / 3 + eps
    b = math.ceil((2 * Cc * A ** alpha) ** (1 / (3 * eps)))
    assert Cc * A ** alpha * b ** (4 - 3 * alpha) <= 0.5
    for N in [10.0 ** e for e in range(1, 60, 7)]:
        T = recursion_sum(alpha, A, Cc, b, N)
        assert T <= 2 * N ** alpha, (N, T)
    print("recursion T(N) <= 2K N^alpha verified numerically; b =", b)


def section3():
    # I <~ r + w T + r^3 T^-4 K^(s-3) + w^(4/3) K^(-s/3),  1<=T<=w, 1<=K<=w^(1/s)
    # r = n, w = n^a, T = n^t, K = n^k.  Exponent to minimise:
    #   E(t,k) = max(1, a+t, 3-4t+(s-3)k, 4a/3 - s k/3)
    # Claimed optimum:  max(1, a, (3+4a)/5, (3s+(8s-12)a)/(8s-9)).
    cases = 0
    for s in range(3, 25):
        for a in [Q(i, 12) for i in range(6, 12 * s + 13)]:   # a >= 1/2  (w >= sqrt r)
            claimed = max(Q(1), a, (3 + 4 * a) / 5, (3 * s + (8 * s - 12) * a) / (8 * s - 9))
            # the note's choice
            t = max(Q(0), (3 - a) / 5, 3 * (s - a) / (8 * s - 9))
            k = max(Q(0), (a - 3 * t) / s)
            assert 0 <= t <= a, (s, a, t)
            assert 0 <= k <= a / s
            E = max(Q(1), a + t, 3 - 4 * t + (s - 3) * k, 4 * a / 3 - s * k / 3)
            assert E == claimed, (s, a, E, claimed)
            # brute-force: no admissible (t,k) on a fine rational grid does better
            best = None
            den = 48
            for ti in range(0, int(a * den) + 1):
                tt = Q(ti, den)
                for ki in range(0, int(a / s * den) + 1):
                    kk = Q(ki, den)
                    val = max(Q(1), a + tt, 3 - 4 * tt + (s - 3) * kk, 4 * a / 3 - s * kk / 3)
                    if best is None or val < best:
                        best = val
            assert best >= claimed, (s, a, best, claimed)
            cases += 1
    print("section 3: note's (T,K) attains the claimed exponent and no grid point beats it;",
          cases, "cases")
    # s = 8 window and the 24/55, 52/55 exponents
    s = 8
    for a in [Q(9, 8), Q(2), Q(5), Q(8)]:
        claimed = max(Q(1), a, (3 + 4 * a) / 5, (3 * s + (8 * s - 12) * a) / (8 * s - 9))
        assert claimed == (24 + 52 * a) / 55
    assert Q(3 * 8, 8 * 8 - 9) == Q(24, 55) and Q(8 * 8 - 12, 8 * 8 - 9) == Q(52, 55)
    # r = w (a = 1): the bound is n^{7/5} for every s >= 3  (Zahl's remark after Conj. 5)
    for s in range(3, 200):
        a = Q(1)
        claimed = max(Q(1), a, (3 + 4 * a) / 5, (3 * s + (8 * s - 12) * a) / (8 * s - 9))
        assert claimed == Q(7, 5)
        # Sharir-Zahl Theorem 1.3 at r = w:
        sz = Q(2 * s + 5 * s - 6, 5 * s - 4)
        assert sz < Q(7, 5)
    print("r = w: claimed bound gives n^{7/5} for all s (matches Zahl's remark); "
          "Sharir-Zahl (7s-6)/(5s-4) is strictly smaller there")
    # comparison with Sharir-Zahl exponent 2s/(5s-4) + a (5s-6)/(5s-4)
    for s in range(3, 40):
        lo = Q(5 * s - 12, 5 * s - 14)
        for a in [lo + Q(1, 97), Q(3, 2), Q(s) - Q(1, 97), lo - Q(1, 97), Q(s) + Q(1, 97)]:
            sz = (2 * s + (5 * s - 6) * a) / (5 * s - 4)
            m1 = (3 + 4 * a) / 5
            m2 = (3 * s + (8 * s - 12) * a) / (8 * s - 9)
            both = m1 < sz and m2 < sz
            expect = (s > 6) and (lo < a < s)
            if a > 0:
                # sign identities derived by hand in the audit
                assert (m1 < sz) == (a > lo)
                assert (m2 < sz) == ((s - 6) * (s - a) > 0)
            assert both == expect or not expect, (s, a)
    print("comparison with Sharir-Zahl Theorem 1.3: improvement exactly for s>6, "
          "(5s-12)/(5s-14) < a < s")


def first_jet_analogue_of_section3():
    # Same scheme with pairs of marks and pseudo-segment cutting (exponent 3/2):
    #   I <~ r + wT + r^2 T^-2 K^(s-2) + w^(3/2) K^(-s/2)
    # must reproduce Sharir-Zahl's 2s/(5s-4), (5s-6)/(5s-4).
    for s in range(2, 30):
        for a in [Q(i, 6) for i in range(3, 6 * s + 7)]:
            t = max(Q(0), (2 * s - 2 * a) / (5 * s - 4), (2 - a) / 3)
            k = max(Q(0), (a - 2 * t) / s)
            E = max(Q(1), a + t, 2 - 2 * t + (s - 2) * k, 3 * a / 2 - s * k / 2)
            sz = max(Q(1), a, (2 + 2 * a) / 3, (2 * s + (5 * s - 6) * a) / (5 * s - 4))
            assert E == sz, (s, a, E, sz)
    print("first-jet analogue of section 3 reproduces Sharir-Zahl Theorem 1.3 exponents")


def general_k_analogue():
    # k-th analogue: arcs carry k+1 marks, U = r^{k+1}/T^{2k}, children K^{s-k-1},
    # leaf cutting exponent (k+2)/(k+1).  Mixed exponent:
    #   T^{(2k+1) + (k+1)(s-k-1)/s}... solve r^{k+1} T^{-2k} (w/T^{k+1})^{(s-k-1)/s} = wT
    for kk in (1, 2, 3):
        for s in range(kk + 1, 12):
            # exponent of T on the right: 1 + 2k + (k+1)(s-k-1)/s
            eT = 1 + 2 * kk + Q((kk + 1) * (s - kk - 1), s)
            # r^{k+1} w^{(s-k-1)/s - 1} = T^{eT}
            er = Q(kk + 1) / eT
            ew = (Q(s - kk - 1, s) - 1) / eT
            if kk == 1:
                assert er == Q(2 * s, 5 * s - 4) and 1 + ew == Q(5 * s - 6, 5 * s - 4)
            if kk == 2:
                assert er == Q(3 * s, 8 * s - 9) and 1 + ew == Q(8 * s - 12, 8 * s - 9)
    print("general-k bookkeeping: k=1 gives Sharir-Zahl, k=2 gives the note's exponents")


if __name__ == "__main__":
    recursion_threshold()
    recursion_numeric()
    section3()
    first_jet_analogue_of_section3()
    general_k_analogue()
