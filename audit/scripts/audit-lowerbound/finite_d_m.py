"""Finite-dimension evaluation of the quantities entering projection.md eq. (2) for the level-0 (classical KL)
and one-row kernels:  C_d = D_0/p,  Lambda_d = lambda_max(J_{k,L}),  and the resulting
   m_d = (d^2 C_d)^{1/d} * sqrt( 2 [ d/(d+2) - (d/(d+1))^2 Lambda_d ] )   (the exact bound on sqrt(E|Z|^2)/D).
Expected limits: 1.32037 (level 0) and 1.31688 (one-row)."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import gammaln

def logD(n, i):   # log dim of harmonics of degree i on S^{n-1}
    if i == 0: return 0.0
    return np.log(2*i+n-2) - np.log(n-2) + gammaln(i+n-2) - gammaln(i+1) - gammaln(n-2)

def logdk(n, k):  # log dim H_k(R^{n-1})
    return logD(n-1, k)

def quantities(n, k, L):
    i = np.arange(k, L)
    c = (i-k+1)*(i+k+n-2)/np.sqrt((i+1.0)*(i+n-2)*(2*i+n-2)*(2*i+n))
    lam = eigh_tridiagonal(np.zeros(L-k+1), c, select='i', select_range=(L-k, L-k))[0][0]
    ld = np.array([logD(n, j) for j in range(k, L+1)])
    logD0 = ld.max() + np.log(np.exp(ld-ld.max()).sum())
    logC = logD0 - logdk(n, k)
    m = np.exp((2*np.log(n) + logC)/n)*np.sqrt(2*(n/(n+2.0) - (n/(n+1.0))**2*lam))
    return lam, logC/n/np.log(2), m

for name, a, b in [("level 0 (classical KL)", 0.06118, 0.0), ("one-row", 0.10565, 0.005)]:
    print(name, f"a={a}, b={b}")
    for n in [200, 1000, 5000, 20000, 100000, 400000]:
        k = int(round(b*n)); L = int(round(a*n))
        lam, rate, m = quantities(n, k, L)
        print(f"   d={n:7d}: Lambda_d={lam:.6f}, (1/d)log2 C_d={rate:.6f}, m_d={m:.6f}")
