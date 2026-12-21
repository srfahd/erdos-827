"""Finite checks for packing.md. Python 3.9+, standard library.

The first three checks use rational arithmetic. The last illustrates the
relative asymptotic scale numerically. These tests do not establish the
asymptotic estimates or construct high-dimensional dense lattices.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb, exp, expm1, log, log1p, prod


def signed_smoothing():
    """Test (5) on an autocorrelation with both signs."""
    # Use lattice coordinates on a rectangular fundamental domain of
    # volume one. Its difference density is the product of unit tents.
    def psi(z):
        return prod(max(0, 1 - abs(t)) for t in z)

    shifts = list(product((-1, 0, 1), repeat=3))
    for z in product([Q(i, 7) for i in range(-7, 8, 2)], repeat=3):
        assert sum(psi([x-y for x, y in zip(z, w)]) for w in shifts) == 1

    # Start with small cubes of side a on lattice sites, with signed
    # amplitudes. Autocorrelation gives disjoint translates of a product
    # of tents of width 2a. Normalize each tent to unit integral.
    a = Q(1, 4)
    sites = {(0, 0, 0): 2, (1, 0, 0): -1, (0, 1, 0): 3, (1, 0, 1): 1}
    coeff = defaultdict(int)
    for x, y in product(sites, repeat=2):
        coeff[tuple(i-j for i, j in zip(x, y))] += sites[x]*sites[y]
    assert min(coeff.values()) < 0
    budget = sum(max(c, 0) for c in coeff.values())

    # Each small one-dimensional normalized tent convolved with the
    # unit tent has lattice samples 1-a/3 at 0 and a/6 at each of +/-1.
    signed, positive = defaultdict(Q), defaultdict(Q)
    for x, c in coeff.items():
        for w in shifts:
            mass = prod(a/6 if j else 1-a/3 for j in w) / budget
            y = tuple(i+j for i, j in zip(x, w))
            signed[y] += c*mass
            positive[y] += max(c, 0)*mass
    assert signed[0, 0, 0] <= coeff[0, 0, 0] / (budget*a**3)
    assert sum(positive.values()) == 1
    used = sum(max(0, c) for c in signed.values())
    assert 0 < used < 1
    print(f"Signed kernel after smoothing: positive lattice mass {used} of 1")


def density():
    """Recover (7) from the distribution of the cosine of the angle."""
    count = 0
    for d in (3, 5, 7, 9, 17, 33, 65):
        m = (d-3)//2
        c = Q((2*m+1)*comb(2*m, m), 2**(2*m+1))
        # Integrate the cosine density on [-1,1] exactly.
        assert c*sum(Q(2*(-1)**j*comb(m, j), 2*j+1) for j in range(m+1)) == 1
        R = Q(d)
        for u, v in product((R-1, R-Q(1, 3), R, R+1), repeat=2):
            for j in range(1, 40):
                t = R*j/20
                if not abs(u-v) < t < u+v:
                    continue
                cosine = (u*u+v*v-t*t)/(2*u*v)
                # Change cosine to chord, then divide by the polar
                # area factor and multiply by the volume of the R-ball.
                chord = c*(1-cosine**2)**m*t/(u*v)
                actual = chord*R**d/(d*t**(d-1))
                base = 1 - t*t/(4*R*R)
                F = c*R/(d*t)*base**m
                M = (R*R/(u*v))**(m+1)
                mid = 1 - (u-v)**2/t**2
                last = ((u+v)**2-t*t)/(4*u*v*base)
                assert actual == F*M*(mid*last)**m
                count += 1
    print(f"Density identities from angle Jacobians: {count}")


def covariance():
    """Test the moment argument of (10) with a discrete noise law."""
    # Lengths in B units, D^2=d and R=d. This centered model tests
    # the covariance compensation alone, without the tiling step.
    # Noise is +/- e_1 with total mass 3/4 and +/- e_2 otherwise.
    H = 8
    for d in (17, 33, 65, 129, 257):
        R = Q(d)
        moments = []
        for x1 in (0, d//16, d//8):
            # x2=0 and x3 is chosen so q(x)=R^2.
            variance = Q(3*x1*x1, 4)
            s = variance/R**2
            x_sq = R**2 - H*variance/d
            assert x_sq >= x1*x1 and s <= Q(1, H**2)
            law = [(x_sq+1+2*sign*x1, Q(3, 8)) for sign in (-1, 1)]
            law.append((x_sq+1, Q(1, 4)))
            eu2 = sum(u2*p for u2, p in law)
            assert eu2 == x_sq + 1
            assert sum((u2-eu2)**2*p for u2, p in law) == 4*variance
            moment = sum((R**2/u2)**((d-1)//4)*p for u2, p in law)
            moments.append((s, eu2, moment))
        for (s, u2, a), (t, v2, b) in product(moments, repeat=2):
            lower = 1 + (d-1)*(2*R**2-u2-v2)/(4*R**2)
            assert a*b >= lower >= 1 + H*(s+t)/8 - Q(1, 2*d)
    print("Covariance compensation: 45 ordered pairs of shell points")


def scales():
    # Nominal p_d=d^2 illustrates the scale, omitting unknown constants.
    # Choose k=d^(d/2) and R=d in B units. Compare shell volumes
    # before and after the increase in thickness.
    for d in (100, 1000, 10000, 1000000):
        log_k = d*log(d)/2
        L = log_k/log(log_k)
        def volume(width_sq):
            return -expm1((d/2)*log1p(-width_sq/d**2))
        factor = exp(4*log(d)/d)
        gain = volume(factor)/volume(1) - 1
        assert 0 < gain < factor - 1
        print(f"d={d}: relative gain divided by log(L)/L = {gain*L/log(L):.6f}")


if __name__ == "__main__":
    signed_smoothing()
    density()
    covariance()
    scales()
