"""Second referee: finite-n value of m_n = (D_0/p)^{1/n} sqrt(2-2 Lambda_n) for the classical (k=0)
and the one-row (k>0) moving-projection kernels, with Lambda_n = lambda_max of the exact tridiagonal
matrix (73) (hand-verified weights), D_0 = sum_{i=k}^L dim H_i(R^n), p = dim H_k(R^{n-1}).
Pure python + math (no numpy needed)."""
import math, sys


def log2_dimH(m, n):
    # dim H_m(R^n) = (2m+n-2)/(n-2) * C(m+n-3, m)
    if m == 0:
        return 0.0
    return (math.log(2 * m + n - 2) - math.log(n - 2)
            + math.lgamma(m + n - 2) - math.lgamma(m + 1) - math.lgamma(n - 2)) / math.log(2)


def log2_sum(vals):
    mx = max(vals)
    return mx + math.log2(sum(2.0 ** (v - mx) for v in vals))


def offdiag(i, k, n):
    return (i - k + 1) * (i + k + n - 2) / math.sqrt((i + 1) * (i + n - 2) * (2 * i + n - 2) * (2 * i + n))


def lam_max(c):
    """largest eigenvalue of the symmetric tridiagonal matrix with zero diagonal and off-diagonal c (bisection on
    the Sturm count)."""
    if not c:
        return 0.0
    hi = 2 * max(c)
    lo = max(c)

    def all_below(x):  # True iff x > lambda_max  (all pivots of xI - J positive)
        d = x
        for cc in c:
            if d <= 0:
                return False
            d = x - cc * cc / d
        return d > 0

    for _ in range(70):
        mid = (lo + hi) / 2
        if all_below(mid):
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def m_value(n, k, L):
    c = [offdiag(i, k, n) for i in range(k, L)]
    Lam = lam_max(c)
    D0 = log2_sum([log2_dimH(i, n) for i in range(k, L + 1)])
    p = log2_dimH(k, n - 1)
    return 2 ** ((D0 - p) / n) * math.sqrt(2 - 2 * Lam), Lam, (D0 - p) / n


def best_L(n, k, L0):
    """local search in L for fixed k (objective is unimodal in L in practice)."""
    L = max(L0, k + 1)
    cur = m_value(n, k, L)[0]
    step = max(1, L // 20)
    while step >= 1:
        moved = True
        while moved:
            moved = False
            for cand in (L + step, L - step):
                if cand > k:
                    v = m_value(n, k, cand)[0]
                    if v < cur - 1e-15:
                        cur, L, moved = v, cand, True
                        break
        step //= 2
    return cur, L


mKL, mrow = 1.32037180153, 1.31688299742
print(f'limits: m_KL = {mKL}, m_row = {mrow}, m0 = {math.sqrt(2*math.e/math.pi):.11f}')
ns = [100, 1000, 10000, 100000] if len(sys.argv) < 2 else [int(x) for x in sys.argv[1:]]
for n in ns:
    v0, L0 = best_L(n, 0, int(0.0612 * n) + 2)
    # one-row: scan k around b* n
    best = (v0, 0, L0)
    kc = max(1, int(0.005 * n))
    for k in sorted(set([1, 2, 3] + [max(1, int(kc * f)) for f in (0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 3.0)])):
        v, L = best_L(n, k, int(0.106 * n) + k + 2)
        if v < best[0]:
            best = (v, k, L)
    m1, Lam1, e1 = m_value(n, best[1], best[2])
    m0_, Lam0, e0 = m_value(n, 0, L0)
    print(f'n={n:7d}: classical k=0: L={L0:6d} Lambda={Lam0:.6f} exponent={e0:.6f} m_n={v0:.6f} | '
          f'one-row: k={best[1]:4d} L={best[2]:6d} Lambda={Lam1:.6f} exponent={e1:.6f} m_n={best[0]:.6f}'
          f'  {"< m_KL limit" if best[0] < mKL else ""}')
