#!/usr/bin/env python3
"""Independent exact recomputation of every exponent in thresholds.md.

All quantities are exponents of n (log_n).  Nothing here is copied from the
repository's own check script; the derivations are redone from the stated
inputs:
  (I)  neighbors.md Theorem 1:
       I <~ r + w + (rw)^{2/3} + r^{6/11} w^{9/11}
            + r^{6s/(17s-18)} w^{1-6/(17s-18)}
  (N)  nested.md sections 2-5 with a free position exponent d (D = n^d):
       W = n^{4-4d}, S = D^{1/3}; per schedule (P', u):
       #labels <= H^7, pivots/label <= n/H, total weight <= W E,
       H = P' 2^{-u}, E = 2^{-u/2} (P'/S)^{1/6}.
"""
from fractions import Fraction as Q
from itertools import product


def thm1_terms(s):
    """(alpha, beta) pairs of the five terms r^alpha w^beta of Theorem 1."""
    return [(Q(1), Q(0)), (Q(0), Q(1)), (Q(2, 3), Q(2, 3)),
            (Q(6, 11), Q(9, 11)),
            (Q(6 * s, 17 * s - 18), 1 - Q(6, 17 * s - 18))]


def thm1_exponent(s, r, w):
    return max(a * r + b * w for a, b in thm1_terms(s))


# ---------------------------------------------------------------- Theorem 1
# Balancing step of neighbors.md section 4, redone: I <~ r + wT + B Q^{1/3}
# with A = w/K^s <= T^3, B = r^2 K^{s-2}/T^2, Q = max(1, A/T^2).
def check_balance(s, r, w):
    """Return exponent of r + wT + B Q^{1/3} at the note's choice of T, K."""
    T = max(Q(0), (2 * r - w) / 3, (6 * r - 2 * w) / 11,
            Q(6, 17 * s - 18) * (s * r - w))
    K = max(Q(0), (w - 3 * T) / s)
    A = w - s * K
    assert A <= 3 * T and T <= w and K <= w / s
    B = 2 * r + (s - 2) * K - 2 * T
    Qq = max(Q(0), A - 2 * T)
    return max(r, w + T, B + Qq / 3)


for s in (3, 4, 5, 6, 7, 8, 12, 27):
    for i, j in product(range(0, 41), range(0, 81)):
        r, w = Q(i, 20), Q(j, 20)
        if r > 2 * w or w == 0:
            continue  # r > w^2 handled by the trivial O(r) bound
        lhs = check_balance(s, r, w)
        rhs = thm1_exponent(s, r, w)
        assert lhs <= rhs, (s, r, w, lhs, rhs)
print("neighbors (4) -> (1): balancing verified on a rational grid, s in {3..8,12,27}")

# special case s = 8
a8, b8 = thm1_terms(8)[-1]
assert (a8, b8) == (Q(24, 59), Q(56, 59))
# the last term dominates iff w >= r^{5/8}, w <= r^8, w >= r^{23/25}, w >= r^{18/17}
lo = max((1 - a8) / b8, (Q(2, 3) - a8) / (b8 - Q(2, 3)),
         (Q(6, 11) - a8) / (b8 - Q(9, 11)))
hi = a8 / (1 - b8)
print("s=8: last term dominates exactly for", lo, "<= log_r w <=", hi)
assert (lo, hi) == (Q(18, 17), Q(8))

# ------------------------------------------------------- optimum for d
alpha, beta = a8, b8
loss = alpha - 7 * (1 - beta)          # exponent gained per unit of log H
print("label gain alpha-7(1-beta) =", loss)
assert loss == Q(3, 59) and loss > 0


def sextic_cost(d, x, y):
    """x = log_n P', y = log_n 2^u, 0 <= y <= x <= d/3."""
    W = 4 - 4 * d
    h = x - y
    e = -y / 2 + (x - d / 3) / 6
    return 7 * h * (1 - beta) + alpha * (1 - h) + beta * (W + e)


# the worst schedule is x = d/3, y = 0 (cost is increasing in x, decreasing in y)
dx = 7 * (1 - beta) - alpha + beta / 6
dy = -(7 * (1 - beta) - alpha) - beta / 2
print("d cost/dx =", dx, " d cost/dy =", dy)
assert dx > 0 and dy < 0
# cost at worst schedule = alpha + beta(4-4d) - loss*d/3 ; solve = 3
d_star = (alpha + 4 * beta - 3) / (4 * beta + loss / 3)
print("d* =", d_star, "=", float(d_star))
assert d_star == Q(71, 225)
u0 = 4 * d_star - 1
print("richness cutoff exponent 4d-1 =", u0)
assert u0 == Q(59, 225)

# is d* really the optimum of the method?  Energy exponent as a function of d
# when the sum of squared group sizes is n^{3+c(d)}, c(d) = max(0, cost-3).
def energy_exponent(d):
    c = max(Q(0), alpha + beta * (4 - 4 * d) - loss * d / 3 - 3, 4 * d - 1 - 2 + 0 * d)
    return 4 + 3 * d + c


best = min((energy_exponent(Q(k, 22500)), Q(k, 22500)) for k in range(0, 7501))
print("min energy exponent over d in [0,1/3] (grid 1/22500):", best)
assert best == (6 - Q(79, 75), Q(71, 225))

d = d_star
W = 4 - 4 * d
# (2) of thresholds.md
assert W + u0 == 3
assert alpha + beta * W - loss * d / 3 == 3
assert Q(24, 59) + Q(56, 59) * W - Q(3, 59) * d / 3 == Q(248, 59) - Q(225, 59) * d == 3
# horizontal overlaps
assert W - d == Q(109, 45) and Q(18, 17) < W - d < 8
print("overlap cost exponent:", alpha + beta * (W - d), "< 3")
assert alpha + beta * (W - d) < 3
# padded weights / pivot ranges
assert W - 7 * d / 3 == Q(1351, 675) and 1 - d / 3 == Q(604, 675)
# ranges on the whole (x, y) triangle, exact on a fine grid plus vertices
worst_low = None
for i, j in product(range(0, 201), range(0, 201)):
    if j > i:
        continue
    x, y = Q(i, 200) * d / 3, Q(j, 200) * d / 3
    h = x - y
    e = -y / 2 + (x - d / 3) / 6
    r = 1 - h
    padded = W + e - 7 * h
    assert Q(18, 17) * r <= padded, (x, y)
    assert W <= 8 * r
    m = padded - Q(18, 17) * r
    worst_low = m if worst_low is None else min(worst_low, m)
    c = sextic_cost(d, x, y)
    assert c == 3 - Q(25, 59) * y + Q(19, 177) * (x - d / 3)
    assert c <= 3
print("min slack in  r^{18/17} <= padded weight :", worst_low, "=", float(worst_low))
print("Hoelder exponents: 2^{-u} power", Q(1, 2) * beta - loss, " (P'/S) power", beta / 6 - loss)
assert Q(1, 2) * beta - loss == Q(25, 59) and beta / 6 - loss == Q(19, 177)

# ------------------------------------------------- lower-degree components
for (s, j), expected in zip([(7, 0), (6, 1), (5, 2)],
                            [Q(769, 270), Q(214, 75), Q(3859, 1350)]):
    terms = thm1_terms(s)
    # u*w <= n^a w^b  ->  w <= n^{a/(1-b)} u^{-1/(1-b)}   (b<1); w-term absorbed
    sol = []
    for a, b in terms:
        if b == 1:
            continue
        sol.append((a / (1 - b), 1 / (1 - b)))
    assert sol == [(1, 1), (2, 3), (3, Q(11, 2)), (s, Q(17 * s - 18, 6))]
    worst = []
    for p, z in sol:
        # cost exponent p + (1+j-z)*t, t = log_n u in [u0, 1]; linear => endpoints
        worst.append(max(p + (1 + j - z) * t for t in (u0, Q(1))))
    print("s=%d j=%d cost exponents of the four terms:" % (s, j), worst)
    assert max(worst) <= 3 and worst[-1] == expected < 3
    # the Sharir-Zahl rich-curve bound would NOT suffice at this cutoff
    old = s - (Q(5 * s - 4, 2) - 1 - j) * u0
    assert old > 3
    # smallest cutoff exponent at which the new last term still gives <= 3
    need = (s - 3) / (Q(17 * s - 18, 6) - 1 - j)
    print("   last term needs log_n u0 >=", need, "=", float(need), " (have", float(u0), ")")
    assert need < u0

# ----------------------------------------------------- energy and deletion
gamma = 2 - 3 * d
assert gamma == Q(79, 75) and 4 + 3 * d == 6 - gamma
print("gamma =", gamma, " 5/gamma =", 5 / gamma, "=", float(5 / gamma))
assert 5 / gamma == Q(375, 79)
for delta in (Q(1, 10), Q(1, 100), Q(1, 10 ** 6)):
    rate = gamma / 5 - 1 - delta          # log_n p
    size = 1 + rate
    assert 0 < size < 1
    assert 3 + 4 * rate < size and 4 + 5 * rate < size
    assert 6 - gamma + 6 * rate == size - 5 * delta
print("random deletion exponents verified; n_k <= k^{1/(gamma/5-delta)} -> 375/79")
# comparison with the other rungs of the tower
for name, val in [("k^5", Q(5)), ("34/7", Q(34, 7)), ("1025/212", Q(1025, 212)),
                  ("1045/217", Q(1045, 217)), ("375/79", Q(375, 79))]:
    print("  %-9s = %.6f" % (name, float(val)))
