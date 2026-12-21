"""Exact-arithmetic consistency checks of Ten Advances Ch.2 formula (76) (directed squared coordinate
coefficients), the sum rule (77) and the dimension-weighted reciprocity (78), using the Weyl dimension
formula for SO(n).  Also the limiting weights of Lemma 7.1 and the dimension exponents (87)."""
from fractions import Fraction as Q
from math import log2, sqrt
import random, itertools

def weyl_dim(lam, n):
    """dimension of the irreducible SO(n) representation with highest weight lam (padded with zeros)."""
    nu = n // 2
    lam = list(lam) + [0]*(nu - len(lam))
    assert len(lam) == nu
    if n % 2 == 1:
        l = [Q(2*lam[i] + 2*(nu - i - 1) + 1, 2) for i in range(nu)]
        m = [Q(2*(nu - i - 1) + 1, 2) for i in range(nu)]
        d = Q(1)
        for i in range(nu):
            d *= l[i]/m[i]
            for j in range(i+1, nu):
                d *= (l[i]**2 - l[j]**2)/(m[i]**2 - m[j]**2)
        return d
    else:
        l = [Q(lam[i] + nu - i - 1) for i in range(nu)]
        m = [Q(nu - i - 1) for i in range(nu)]
        d = Q(1)
        for i in range(nu):
            for j in range(i+1, nu):
                d *= (l[i]**2 - l[j]**2)/(m[i]**2 - m[j]**2)
        return d

def interlaces(lam, mu):
    # lam_1 >= mu_1 >= lam_2 >= ... >= mu_r >= lam_{r+1} >= 0
    r = len(mu)
    seq = []
    for i in range(r):
        seq += [lam[i], mu[i]]
    seq.append(lam[r])
    return all(seq[i] >= seq[i+1] for i in range(len(seq)-1)) and lam[r] >= 0

def p(lam, mu, ell, sign, n):
    """formula (76); ell is 0-based; returns 0 if target is not a valid vertex."""
    r = len(mu)
    tgt = list(lam); tgt[ell] += sign
    if not interlaces(tgt, mu):
        return Q(0)
    lh = [Q(2*lam[i] + n - 2*(i+1), 2) for i in range(r+1)]
    mh = [Q(2*mu[m] + (n-1) - 2*(m+1), 2) for m in range(r)]
    rho = Q(n - 2*r - 2, 2)
    num = lh[ell] + sign*rho
    for m in range(r):
        num *= (lh[ell] + Q(sign, 2))**2 - mh[m]**2
    den = 2*lh[ell]
    for qq in range(r+1):
        if qq != ell:
            den *= lh[ell]**2 - lh[qq]**2
    return num/den

random.seed(3)
bad77 = bad78 = tested = 0
for trial in range(3000):
    r = random.randint(0, 3)
    n = random.randint(2*r+4, 2*r+16)
    # random interlacing pair
    vals = sorted([random.randint(0, 12) for _ in range(2*r+1)], reverse=True)
    lam = vals[0::2]; mu = vals[1::2]
    assert interlaces(lam, mu)
    s = sum(p(lam, mu, ell, sg, n) for ell in range(r+1) for sg in (+1, -1))
    tested += 1
    if s != 1:
        bad77 += 1
        if bad77 <= 5: print("sum rule (77) fails:", n, lam, mu, s)
    for ell in range(r+1):
        tgt = list(lam); tgt[ell] += 1
        if interlaces(tgt, mu):
            lhs = weyl_dim(lam, n)*p(lam, mu, ell, +1, n)
            rhs = weyl_dim(tgt, n)*p(tgt, mu, ell, -1, n)
            if lhs != rhs:
                bad78 += 1
                if bad78 <= 5: print("reciprocity (78) fails:", n, lam, mu, ell, lhs, rhs)
print(f"tested {tested} random (n, lambda, mu): (77) failures = {bad77}, (78) failures = {bad78}")

# positivity of all coefficients
neg = 0
for trial in range(3000):
    r = random.randint(0, 3)
    n = random.randint(2*r+4, 2*r+16)
    vals = sorted([random.randint(0, 12) for _ in range(2*r+1)], reverse=True)
    lam = vals[0::2]; mu = vals[1::2]
    for ell in range(r+1):
        for sg in (1, -1):
            if p(lam, mu, ell, sg, n) < 0: neg += 1
print("negative coefficients found:", neg)

# sanity: weyl_dim reproduces harmonic dimensions and dim of two-row formula D_{i,j} in TA
from math import comb
for n in (5, 6, 7, 8, 11):
    for i in range(0, 6):
        Dh = Q(2*i+n-2, n-2)*comb(i+n-3, i)
        assert weyl_dim([i], n) == Dh, (n, i)
        for j in range(0, i+1):
            if n >= 6:
                Dij = Q((2*i+n-2)*(2*j+n-4)*(i-j+1)*(i+j+n-3), (n-2)*(n-4)*(i+1)*(i+n-3))*comb(i+n-3, i)*comb(j+n-5, j)
                assert weyl_dim([i, j], n) == Dij, (n, i, j, weyl_dim([i, j], n), Dij)
print("Weyl dimension formula matches (61) and the two-row D_{i,j} formula of TA")

# Lemma 7.1 limits and dimension exponents (87) at a large n
def Hs(u): return (1+u)*log2(1+u) - (u*log2(u) if u > 0 else 0)
def lgdim(lam, n):
    d = weyl_dim(lam, n)
    return log2(d.numerator) - log2(d.denominator)
a = [0.9, 0.35]; b = [0.6]
for n in (200, 1000, 4000):
    lam = [round(x*n) for x in a]; mu = [round(x*n) for x in b]
    x = [u*(1+u) for u in a]; y = [u*(1+u) for u in b]
    R = [(x[0]-y[0])/(x[0]-x[1]), (x[1]-y[0])/(x[1]-x[0])]
    out = []
    for ell in range(2):
        tgt = list(lam); tgt[ell] += 1
        J = sqrt(float(p(lam, mu, ell, +1, n)*p(tgt, mu, ell, -1, n)))
        out.append((J, R[ell]*sqrt(a[ell]*(1+a[ell]))/(1+2*a[ell])))
    ex = lgdim(lam, n)/n; exmu = lgdim(mu, n-1)/n
    print(f"n={n}: J edges vs R_l q(a_l): {out}; (1/n)log2 dim V = {ex:.5f} vs {Hs(a[0])+Hs(a[1]):.5f}; "
          f"(1/n) log2 dim E = {exmu:.5f} vs {Hs(b[0]):.5f}")
