"""Second referee: exact (rational) consistency tests of Ten Advances Ch.2 formula (76),
written independently of the first referee's scripts.

Tests, for random interlacing (lambda; mu), levels r = 0..4, dimensions n >= 2r+4 of both parities:
  (S)  sum rule (77):  sum_l (p_{l,+} + p_{l,-}) = 1
  (R)  reciprocity (78) against the *standard* Weyl dimension formula of so(n) (all N coordinates)
  (W)  TA formula (113) equals the standard Weyl formula
  (M1) first Casimir moment:  sum_nu p_nu (c(nu) - c(lambda) - (n-1)) = 0
       [because <e_n (x) Y, Omega (e_n (x) Y)> = 0 for the split Casimir Omega]
  (M2) second Casimir moment: sum_nu p_nu ((c(nu)-c(lambda)-(n-1))/2)^2 = c_n(lambda) - c_{n-1}(mu)
       [because |Omega (e_n (x) Y)|^2 = sum_a |L_{an} Y|^2 = <Y,(C_n - C_{n-1})Y>]
  (Z)  the formula vanishes automatically on every transition that leaves the interlacing region
  (T)  the special cases (81) (two-row graph) and the hand-derived one-row weights (68)-(71)
"""
from fractions import Fraction as Q
from math import factorial
import random

random.seed(20261221)


def hats(lam, mu, n):
    r = len(mu)
    lh = [Q(lam[i]) + Q(n, 2) - (i + 1) for i in range(r + 1)]
    mh = [Q(mu[m]) + Q(n - 1, 2) - (m + 1) for m in range(r)]
    rho = Q(n, 2) - r - 1
    return lh, mh, rho


def p76(lam, mu, n, l, sign):
    """formula (76); l is 0-based; sign = +1/-1.  No validity test is applied here."""
    lh, mh, rho = hats(lam, mu, n)
    num = lh[l] + sign * rho
    for m in mh:
        num *= (lh[l] + Q(sign, 2)) ** 2 - m ** 2
    den = 2 * lh[l]
    for q in range(len(lh)):
        if q != l:
            den *= lh[l] ** 2 - lh[q] ** 2
    return num / den


def interlaces(lam, mu):
    r = len(mu)
    if len(lam) != r + 1:
        return False
    if any(lam[i] < lam[i + 1] for i in range(r)) or lam[-1] < 0:
        return False
    return all(lam[i] >= mu[i] >= lam[i + 1] for i in range(r))


def weyl_std(weight, n):
    """Standard Weyl dimension formula for so(n), weight padded with zeros to rank N."""
    N = n // 2
    lam = list(weight) + [0] * (N - len(weight))
    if n % 2 == 1:
        rho = [Q(2 * (N - i) + 1, 2) for i in range(1, N + 1)]
        l = [lam[i] + rho[i] for i in range(N)]
        d = Q(1)
        for i in range(N):
            d *= l[i] / rho[i]
            for j in range(i + 1, N):
                d *= (l[i] ** 2 - l[j] ** 2) / (rho[i] ** 2 - rho[j] ** 2)
        return d
    rho = [Q(N - i) for i in range(1, N + 1)]
    l = [lam[i] + rho[i] for i in range(N)]
    d = Q(1)
    for i in range(N):
        for j in range(i + 1, N):
            d *= (l[i] ** 2 - l[j] ** 2) / (rho[i] ** 2 - rho[j] ** 2)
    return d


def weyl_113(lam, n):
    """TA formula (113) for at most r+1 nonzero rows, lam = (lam_1..lam_{r+1})."""
    r1 = len(lam)  # r+1
    r = r1 - 1
    d = Q(1)
    for i in range(1, r1 + 1):
        li = lam[i - 1]
        d *= Q(2 * li + n - 2 * i, n - 2 * i)
        d *= Q(factorial(li + n - i - r - 2), factorial(n - i - r - 2))
        d *= Q(factorial(r + 1 - i), factorial(li + r + 1 - i))
    for i in range(1, r1 + 1):
        for j in range(i + 1, r1 + 1):
            d *= Q((lam[i - 1] - lam[j - 1] + j - i) * (lam[i - 1] + lam[j - 1] + n - i - j), (j - i) * (n - i - j))
    return d


def casimir(w, n):
    return sum(Q(w[i]) * (w[i] + n - 2 * (i + 1)) for i in range(len(w)))


def random_pair(r, n, top):
    while True:
        lam = sorted([random.randint(0, top) for _ in range(r + 1)], reverse=True)
        mu = [random.randint(lam[i + 1], lam[i]) for i in range(r)]
        if interlaces(lam, mu):
            return lam, mu


tot = 0
fails = {k: 0 for k in 'S R W M1 M2 Z'.split()}
for r in range(0, 5):
    for n in list(range(2 * r + 4, 2 * r + 12)) + [41, 60]:
        for trial in range(120):
            lam, mu = random_pair(r, n, random.choice([2, 4, 9, 30]))
            tot += 1
            ssum = Q(0)
            m1 = Q(0)
            m2 = Q(0)
            for l in range(r + 1):
                for sg in (+1, -1):
                    tgt = list(lam)
                    tgt[l] += sg
                    val = p76(lam, mu, n, l, sg)
                    if not interlaces(tgt, mu):
                        if val != 0:
                            fails['Z'] += 1
                        continue
                    if val <= 0:
                        fails['Z'] += 1
                    ssum += val
                    dc = casimir(tgt, n) - casimir(lam, n) - (n - 1)
                    m1 += val * dc
                    m2 += val * (dc / 2) ** 2
                    # reciprocity with the standard Weyl formula
                    back = p76(tgt, mu, n, l, -sg)
                    if weyl_std(lam, n) * val != weyl_std(tgt, n) * back:
                        fails['R'] += 1
            if ssum != 1:
                fails['S'] += 1
            if m1 != 0:
                fails['M1'] += 1
            if m2 != casimir(lam, n) - sum(Q(mu[m]) * (mu[m] + n - 1 - 2 * (m + 1)) for m in range(r)):
                fails['M2'] += 1
            if weyl_113(lam, n) != weyl_std(lam, n):
                fails['W'] += 1
            if weyl_std(lam, n).denominator != 1:
                fails['W'] += 1
print('cases tested:', tot, ' failures:', fails)

# ---- (T) special cases -------------------------------------------------------------
bad = 0
cnt = 0
for n in range(6, 14):
    for i in range(0, 9):
        for k in range(0, i + 1):
            for j in range(0, k + 1):
                lam, mu = [i, j], [k]
                den = Q((i - j + 1) * (i + j + n - 3))
                f = {
                    (0, +1): Q((i - k + 1) * (i + k + n - 2) * (i + n - 3)) / (den * (2 * i + n - 2)),
                    (0, -1): Q((i - k) * (i + k + n - 3) * (i + 1)) / (den * (2 * i + n - 2)),
                    (1, +1): Q((k - j) * (j + k + n - 3) * (j + n - 4)) / (den * (2 * j + n - 4)),
                    (1, -1): Q(j * (k - j + 1) * (j + k + n - 4)) / (den * (2 * j + n - 4)),
                }
                for (l, sg), v in f.items():
                    cnt += 1
                    if p76(lam, mu, n, l, sg) != v:
                        bad += 1
                if j == 0:
                    # hand-derived one-row weights: p_{i,i+1} = alpha_i^{(k)2}/m_up, p_{i,i-1} = beta_i^{(k)2}/m_down(i-1)
                    up = Q((i - k + 1) * (i + k + n - 2), (2 * i + n - 2) * (2 * i + n)) / Q(i + 1, 2 * i + n)
                    cnt += 1
                    if p76(lam, mu, n, 0, +1) != up:
                        bad += 1
                    if i >= 1:
                        dn = Q((i - k) * (i + k + n - 3), (2 * i + n - 4) * (2 * i + n - 2)) / Q(i + n - 3, 2 * i + n - 4)
                        cnt += 1
                        if p76(lam, mu, n, 0, -1) != dn:
                            bad += 1
print('special cases (81) and hand-derived one-row weights:', cnt, 'comparisons,', bad, 'mismatches')

# r = 0: Gegenbauer three-term recurrence coefficients
bad = 0
for n in range(4, 30):
    for i in range(0, 20):
        if p76([i], [], n, 0, +1) != Q(i + n - 2, 2 * i + n - 2) or p76([i], [], n, 0, -1) != Q(i, 2 * i + n - 2):
            bad += 1
print('r=0 against Gegenbauer recurrence: mismatches', bad)
