"""Finite checks for the height and radial layer bounds. Standard library only.

The phase and sphere tests use exact arithmetic. The numerical maximization,
overlap scales and bin sums illustrate the formulas, not the limiting proof.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import e, exp, fsum, isclose, lgamma, pi, sqrt


def phases(n=12):
    # U=a/n and W=b/n. The two floors are constant on each half-open
    # phase cell [j/n, (j+1)/n), so this evaluates the whole phase integral.
    cases = 0
    for a, b in product(range(n), range(-3*n, 3*n+1)):
        hits = Counter((a+b+j)//n - (a+j)//n for j in range(n))
        for h in range(-4, 5):
            assert Q(hits[h], n) == max(0, 1-abs(Q(b, n)-h))
        cases += 1
    print("Exact phase integrals:", cases)


def spheres():
    # Measure radii in units of B, so N_u = u**d. Even d makes w^2
    # rational at W = sqrt(uv). Choose D/B = 2 and V = k^2 / 3.
    cases = 0
    for d in (4, 8, 24):
        V = Q(4**d, 3)

        def weight2(r2):
            return min(1, V/r2**(d//2), Q(d, 2*r2))

        for u, v in product(range(1, 10), repeat=2):
            W2 = u*v
            assert weight2(u*u)*weight2(v*v) <= weight2(W2)**2
            q2, v2 = Q(4*d, W2), Q(d, 4)
            assert weight2(W2) <= min(1, (q2/v2)**(d//2), q2*v2/(2*d))
            for t in range(abs(u-v)+1, u+v):
                cosine = Q(u*u+v*v-t*t, 2*W2)
                p = 1-Q((u-v)**2, t*t)
                x = Q(t*t, 4*W2)
                bracket = p*(1-x*p)
                assert bracket == Q(W2, t*t)*(1-cosine**2)
                assert 0 < bracket <= 1-min(x, Q(1, 2))
                cases += 1
    print("Exact sphere identities and bounds:", cases)


def optimum(m):
    def coefficient(z):
        s = m*z
        return z**4 * exp(-s*s/8) / (4*sqrt(2*pi)*s)

    lo, hi = 0.1, 10.0
    for _ in range(60):
        left, right = (2*lo+hi)/3, (lo+2*hi)/3
        if coefficient(left) < coefficient(right):
            lo = left
        else:
            hi = right
    z = (lo+hi)/2
    target = (6*pi/e)**1.5 / (8*e**2)
    assert isclose(z, sqrt(12)/m, rel_tol=1e-7)
    assert isclose(coefficient(z), target, rel_tol=1e-13)
    print(f"Numerical maximum at z={z:.6f}, C*={coefficient(z):.12f}")
    return sqrt(12)/m, target


def bin_sum(d, T, width, shift):
    # Squared radii in units of lambda^2. The bin ends are j+shift.
    # Include any boundary contact for an upper estimate.
    ends = (j+shift for j in range(int(T)+width+1))
    total = fsum(min(1, end/T)**(d/2) for end in ends if 0 < end <= T+width)
    integral = T/(1+d/2)
    assert integral <= total <= integral+width+1
    return d*total/(2*T)


def examples(m, z, C):
    # Choose continuous scales N/k^2 = 2 C*/d and v=z, in units of B.
    print("   d    d Q_R(m0 D)/2    delta sum(N_j/N) over sampled bins")
    for d in (64, 256, 1024):
        D = sqrt(d)/z
        R = D**2 * (2*C/d)**(1/d)
        t = m*D
        ratio = exp(lgamma(d/2+1)-lgamma((d+1)/2))/sqrt(pi)
        overlap = ratio/(2*t*R) * (1-(t/(2*R))**2)**((d-1)/2)
        u, v = sqrt(d)*D/R, sqrt(d)/D
        scaled = ratio/sqrt(d) * u*v**2/(2*m*d)
        scaled *= (1-m*m*u*u/(4*d))**((d-1)/2)
        assert isclose(overlap, scaled, rel_tol=1e-12)
        # Width 1 for the graph, 2 for the band. Sample both lattice scales.
        values = [bin_sum(d, (R/lam)**2, width, j/8)
                  for lam, width, j in product((1, d**(-1/d)), (1, 2), range(8))]
        print(f"{d:4d}    {d*overlap/2:12.9f}    [{min(values):.6f}, {max(values):.6f}]")


if __name__ == "__main__":
    phases()
    spheres()
    m0 = sqrt(2*e/pi)
    examples(m0, *optimum(m0))
