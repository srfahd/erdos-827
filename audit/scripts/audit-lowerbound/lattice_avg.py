"""Toy exact check of the lattice-averaging identity used in projection.md section 3 (after Moreno Ruiz):
for c uniform in F_p^d \ {0} and L_c = p^{-1/d}{z in Z^d : c.z = 0 mod p},
    E sum_{0 != w in L_c} W(w) = (p^{d-1}-1)/(p^d-1) * sum_{0 != z in Z^d} W(z/p^{1/d}),
provided every z in the support is nonzero mod p; and the Riemann-sum limit -> integral of W."""
from fractions import Fraction as Q
from itertools import product
import math

def check(d, p, rho2_num, rho2_den):
    # W(x) = max(0, 1 - |x|^2/rho^2) evaluated at x = z/p^{1/d}: |x|^2 = |z|^2 / p^{2/d}; use d=2 so p^{2/d} = p
    assert d == 2
    rho2 = Q(rho2_num, rho2_den)
    zmax = int(math.isqrt(int(rho2*p))) + 1
    assert zmax < p
    pts = [z for z in product(range(-zmax, zmax+1), repeat=d) if any(z)]
    W = {z: max(Q(0), 1 - Q(sum(t*t for t in z), p)/rho2) for z in pts}
    total = sum(W.values())
    acc = Q(0); cnt = 0
    for c in product(range(p), repeat=d):
        if not any(c): continue
        cnt += 1
        acc += sum(w for z, w in W.items() if sum(a*b for a, b in zip(c, z)) % p == 0)
    lhs = acc/cnt
    rhs = Q(p**(d-1)-1, p**d-1)*total
    integral = math.pi*float(rho2)/2          # int (1-|x|^2/rho^2)_+ dx in R^2 = pi rho^2/2
    return lhs, rhs, float(total)/p, integral

for p in (11, 31, 101, 307):
    lhs, rhs, riemann, integral = check(2, p, 9, 4)
    print(f"p={p}: E = {float(lhs):.6f}, formula = {float(rhs):.6f}, equal: {lhs == rhs}; Riemann sum/p = {riemann:.5f} -> integral {integral:.5f}")
