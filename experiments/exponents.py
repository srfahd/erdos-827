#!/usr/bin/env python3
"""Check the exponent arithmetic for Erdős problem 827, given the stated bounds.

All inequalities below concern powers of n. Constants and logarithmic factors
are handled separately. This audit does not prove the geometric hypotheses.
Run with Python 3, with no external packages.
"""
from fractions import Fraction as Q


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


T = Q(33, 50)                    # t = n^T
X = Q(8, 25)                     # rich curves start at r = n^X
W = 4 - 2 * T                    # total weight and upper bound on N_r
CASES = [(8, 0, 2), (7, 0, 3), (5, 1, 1), (5, 0, 3)]  # s, n power, r power


def incidence_terms(s, a, b, x):
    """Exponents after multiplying the bound for N_r by n^a r^b, r=n^x."""
    q = Q(5 * s - 4, 2)
    # r N_r <= O(n^(s/q) N_r^(1-1/q+zeta) + n^(2/3) N_r^(2/3) + n + N_r).
    # Absorb O(N_r) as r grows. Use N_r^zeta <= O(n^(W*zeta)) before
    # taking the q-th power. The first entry below omits W*q*zeta.
    cost = a + b * x
    return (s - q * x + cost, 2 - 3 * x + cost, 1 - x + cost)


def check_curves():
    check(W == Q(67, 25) and W + X == 3, "small-curve bound")
    print("Small curves: W + X =", W + X)
    print("s  cost       maxima of the three terms     coefficient of SZ loss")
    max_loss = 0
    for s, a, b in CASES:
        # All three exponents are affine in x, so endpoints suffice.
        left = incidence_terms(s, a, b, X)
        right = incidence_terms(s, a, b, Q(1))
        maxima = tuple(map(max, left, right))
        check(max(maxima) <= 3, f"curve bound failed for {(s, a, b)}")
        check((maxima[0] == 3) == (s == 7), "unexpected leading equality")
        check((maxima[2] == 3) == (b == 3), "unexpected linear equality")
        loss = W * Q(5 * s - 4, 2)
        max_loss = max(max_loss, loss)
        print(f"{s}  n^{a} r^{b}    " + "  ".join(f"{str(v):>7}" for v in maxima)
              + f"                     {loss}")
    # For any eps>0 choose zeta=eps/(2*max_loss) and absorb the O(log n)
    # dyadic levels into n^(eps/2). The n*r^2 levels even sum to O(n^3).
    print(f"To allow n^eps, take SZ parameter zeta = eps / ({2*max_loss}).")


def check_radii():
    # L=n^ell. Compare the two terms in n^3 (n*t^2 + n*L*t^(3/2)).
    constant = 4 + 2 * T
    with_L = 4 + Q(3, 2) * T
    switch = constant - with_L
    check(switch == Q(33, 100), "wrong crossover for L")
    check(with_L == Q(499, 100), "wrong large-L bound")
    # For ell below the switch, T(L)<=L*n^2 gives T(L)^2/L<=n^(4+ell).
    check(4 + switch < with_L, "small-L bound too weak")
    # T(h) is of order n^3. For sorted counts m_i, i*m_i<=T(i).
    # Thus m_i^2 <= O(n^(with_L+eps)/i); h<=n^3 gives one harmonic log.
    h = 6 - with_L
    check(h == Q(101, 100), "wrong lower bound for h")
    print(f"L crossover: {switch}. T(L)^2/L exponent <= {with_L} + eps.")
    print(f"h exponent >= {h} - eps. Energy: O(n^({with_L}+eps) log n).")
    return with_L


def check_sampling(energy):
    beta = (6 - energy) / 5
    p = beta - 1
    check(beta == Q(101, 500) and p == -Q(399, 500), "sampling probability")
    # Sample with probability n^(p-eps). The energy incurs one eps and a log.
    # Each pair below represents a base exponent and a coefficient of eps.
    print(f"Expected sample size exponent: {beta} - eps.")
    for size, base in [(4, Q(3)), (5, Q(4)), (6, energy)]:
        power = base + size * p
        slope = int(size == 6) - size
        check(power <= beta and slope < -1, f"conflict of size {size}")
        check((power == beta) == (size == 6), "wrong limiting conflict")
        log = " (times log n)" if size == 6 else ""
        print(f"{size}-vertex conflicts: {power} - {-slope} eps{log}")
    # Only the six-vertex term ties at eps=0; n^(-4 eps) log n tends to 0.
    # Delete one point per conflict. To invert k=Omega(n^(beta-eps)) with
    # any desired eta>0, take 0<eps<eta*beta^2/(1+eta*beta). This is
    # exactly the condition (1/beta+eta)*(beta-eps)>1.
    check(1 / beta == Q(500, 101), "wrong inverse exponent")
    print(f"For every eta>0, n_k = O(k^({1/beta} + eta)).")
    return beta


def check_negative_controls(beta, energy):
    # A higher cutoff breaks the small-curve bound. A lower one breaks s=7.
    step = Q(1, 10000)
    check(W + X + step > 3, "high-cutoff control did not fail as expected")
    check(incidence_terms(7, 0, 3, X - step)[0] > 3, "low-cutoff control")
    check(energy + 6 * (beta + step - 1) > beta + step, "oversampling control")
    print("All checks passed, including three negative controls.")


if __name__ == "__main__":
    check_curves()
    energy_exponent = check_radii()
    sample_exponent = check_sampling(energy_exponent)
    check_negative_controls(sample_exponent, energy_exponent)
