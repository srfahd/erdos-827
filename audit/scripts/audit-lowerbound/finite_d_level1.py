"""Finite-dimension evaluation of the level-1 (two ambient rows, mu=(k)) quantities of Ten Advances Ch.2:
Lambda_Omega = lambda_max(J_Omega) with weights from (81), C_n = sum_Omega D_{i,j} / d_k, and the resulting
m_n = (n^2 C_n)^{1/n} sqrt(2[n/(n+2) - (n/(n+1))^2 Lambda]).   Limit for the optimal level-1 tuple: 1.315676."""
import numpy as np
from scipy.special import gammaln
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh

def logbinom(a, b):
    return gammaln(a+1) - gammaln(b+1) - gammaln(a-b+1)

def run(n, a1, a2, b1):
    k = int(round(b1*n)); I = int(round(a1*n)); Jm = min(int(round(a2*n)), k)
    ii = np.arange(k, I+1); jj = np.arange(0, Jm+1)
    Ig, Jg = np.meshgrid(ii, jj, indexing='ij')
    idx = lambda i, j: (i-k)*(Jm+1) + j
    rows = []; cols = []; vals = []
    # i-direction edges (i,j) <-> (i+1,j): sqrt(p_{i,+}(i,j) p_{i,-}(i+1,j))
    i = Ig[:-1, :].astype(float); j = Jg[:-1, :].astype(float)
    pip = (i-k+1)*(i+k+n-2)*(i+n-3)/((i-j+1)*(i+j+n-3)*(2*i+n-2))
    i2 = i+1
    pim = (i2-k)*(i2+k+n-3)*(i2+1)/((i2-j+1)*(i2+j+n-3)*(2*i2+n-2))
    w = np.sqrt(pip*pim)
    r_ = idx(Ig[:-1, :], Jg[:-1, :]).ravel(); c_ = idx(Ig[:-1, :]+1, Jg[:-1, :]).ravel()
    rows += [r_, c_]; cols += [c_, r_]; vals += [w.ravel(), w.ravel()]
    if Jm >= 1:
        i = Ig[:, :-1].astype(float); j = Jg[:, :-1].astype(float)
        pjp = (k-j)*(j+k+n-3)*(j+n-4)/((i-j+1)*(i+j+n-3)*(2*j+n-4))
        j2 = j+1
        pjm = j2*(k-j2+1)*(j2+k+n-4)/((i-j2+1)*(i+j2+n-3)*(2*j2+n-4))
        w = np.sqrt(pjp*pjm)
        r_ = idx(Ig[:, :-1], Jg[:, :-1]).ravel(); c_ = idx(Ig[:, :-1], Jg[:, :-1]+1).ravel()
        rows += [r_, c_]; cols += [c_, r_]; vals += [w.ravel(), w.ravel()]
    Nv = Ig.size
    A = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(Nv, Nv)).tocsr()
    lam = eigsh(A, k=1, which='LA', tol=1e-10)[0][0]
    i = Ig.astype(float); j = Jg.astype(float)
    logDij = (np.log(2*i+n-2) + np.log(2*j+n-4) + np.log(i-j+1) + np.log(i+j+n-3)
              - np.log(n-2) - np.log(n-4) - np.log(i+1) - np.log(i+n-3) + logbinom(i+n-3, i) + logbinom(j+n-5, j))
    mx = logDij.max(); logD0 = mx + np.log(np.exp(logDij-mx).sum())
    logdk = np.log(2*k+n-3) - np.log(n-3) + logbinom(k+n-4, k) if k > 0 else 0.0
    logC = logD0 - logdk
    m = np.exp((2*np.log(n) + logC)/n)*np.sqrt(2*(n/(n+2.0) - (n/(n+1.0))**2*lam))
    return Nv, lam, logC/n/np.log(2), m

a1, a2, b1 = 0.1875, 0.00154, 0.02078
x1, x2, y1 = a1*(1+a1), a2*(1+a2), b1*(1+b1)
q = lambda u: np.sqrt(u*(1+u))/(1+2*u)
G = (x1-y1)/(x1-x2)*q(a1) + (x2-y1)/(x2-x1)*q(a2)
Hs = lambda u: (1+u)*np.log2(1+u) - u*np.log2(u)
Phi = Hs(a1) + Hs(a2) - Hs(b1)
print(f"limits: 2Gamma_1={2*G:.6f}, Phi_1={Phi:.6f}, m={2**Phi*np.sqrt(2-4*G):.6f}")
for n in [2000, 10000, 40000, 100000]:
    Nv, lam, rate, m = run(n, a1, a2, b1)
    print(f"n={n:7d}: |Omega|={Nv:8d}, Lambda={lam:.6f}, (1/n)log2 C_n={rate:.6f}, m_n={m:.6f}")
