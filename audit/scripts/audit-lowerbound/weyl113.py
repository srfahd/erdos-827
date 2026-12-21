"""Exact check of Ten Advances Ch.2 formula (113) (zero-tail Weyl dimension) against the general Weyl dimension
formula for SO(n), and numerical check of the exponential rates of Lemma A.1 for r = 2."""
import sys, random
from fractions import Fraction as Q
from math import factorial, log2, lgamma, log
sys.path.insert(0, 'scratch/audit-lowerbound')
from ta_transitions_lib import weyl_dim

def D113(lam, n):
    r1 = len(lam)           # r+1
    r = r1 - 1
    d = Q(1)
    for i in range(1, r1+1):
        li = lam[i-1]
        d *= Q(2*li + n - 2*i, n - 2*i)
        d *= Q(factorial(li + n - i - r - 2), factorial(n - i - r - 2))
        d *= Q(factorial(r + 1 - i), factorial(li + r + 1 - i))
    for i in range(1, r1+1):
        for j in range(i+1, r1+1):
            d *= Q((lam[i-1] - lam[j-1] + j - i)*(lam[i-1] + lam[j-1] + n - i - j), (j - i)*(n - i - j))
    return d

random.seed(5)
bad = 0; tot = 0
for _ in range(2000):
    r = random.randint(0, 3)
    n = random.randint(2*r+4, 2*r+14)
    lam = sorted([random.randint(0, 9) for _ in range(r+1)], reverse=True)
    tot += 1
    if D113(lam, n) != weyl_dim(lam, n):
        bad += 1
        if bad < 5: print("mismatch", n, lam, D113(lam, n), weyl_dim(lam, n))
print(f"(113) vs Weyl dimension formula: {tot} random cases, mismatches = {bad}")

def Hs(u): return (1+u)*log2(1+u) - (u*log2(u) if u > 0 else 0)
def logD113(lam, n):
    r1 = len(lam); r = r1-1
    s = 0.0
    for i in range(1, r1+1):
        li = lam[i-1]
        s += log(2*li + n - 2*i) - log(n - 2*i)
        s += lgamma(li + n - i - r - 1) - lgamma(n - i - r - 1)
        s += lgamma(r + 2 - i) - lgamma(li + r + 2 - i)
    for i in range(1, r1+1):
        for j in range(i+1, r1+1):
            s += log(lam[i-1] - lam[j-1] + j - i) + log(lam[i-1] + lam[j-1] + n - i - j) - log(j - i) - log(n - i - j)
    return s/log(2)
a = [1.3, 0.4, 0.07]
for n in (10**3, 10**4, 10**5, 10**6):
    lam = [round(x*n) for x in a]
    print(f"n={n}: (1/n)log2 dim V = {logD113(lam, n)/n:.6f}  vs sum H_sph(a_l) = {sum(Hs(x) for x in a):.6f}")
