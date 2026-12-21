"""Direct finite-dimensional test of the 'one-row' moving-subspace construction of Ten Advances Ch.2
(Prop 4.1, Thm 4.2, Lemma 5.1) on S^{n-1}, for small n, k, L.

We build, by explicit quadrature on the sphere, the rank-d_k projections
    P_x = sum_a psi_{x,a} psi_{x,a}^T,   psi_{x,a} = sum_{i=k}^L sqrt(w_i/Z) phi_{i,x} Y_a,
    (phi_{i,x} Y)(u) = c_i C^{(k+(n-2)/2)}_{i-k}(<x,u>) Y(u - <x,u> x),
with w from the Perron vector of the tridiagonal matrix J_{k,L}, and test
  (a) g*(t) = tr(P_x P_y) is >= 0 and positive definite (nonnegative Gegenbauer coefficients);
  (b) (t - Lambda) g*(t) is positive definite, Lambda = lambda_max(J_{k,L})   [residual Gram identity (53)];
  (c) g*(1) = d_k, mean of g* >= d_k^2/sum D_i;
  (d) mean cosine  int t g* / int g*  >= Lambda          [used in projection.md, eq. (2)];
  (e) (t - Lambda') g* is NOT positive definite for Lambda' > Lambda (sharpness check of the test).
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import roots_gegenbauer, eval_gegenbauer, gammaln, comb
import itertools, sys

def sphere_quadrature(n, q):
    """nodes/weights on S^{n-1} (probability measure), exact for polynomials of degree <= 2q-1."""
    if n == 2:
        m = 2*q
        th = 2*np.pi*np.arange(m)/m
        return np.stack([np.cos(th), np.sin(th)], axis=1), np.full(m, 1.0/m)
    pts, wts = sphere_quadrature(n-1, q)
    alpha = (n-2)/2.0          # weight (1-c^2)^{alpha-1/2} = (1-c^2)^{(n-3)/2}
    c, wc = roots_gegenbauer(q, alpha) if alpha > 0 else None
    wc = wc/wc.sum()
    out = []; wout = []
    for cj, wj in zip(c, wc):
        s = np.sqrt(1-cj*cj)
        out.append(np.hstack([s*pts, np.full((len(pts), 1), cj)]))
        wout.append(wj*wts)
    return np.vstack(out), np.concatenate(wout)

def monomials(nv, deg):
    return [e for e in itertools.product(range(deg+1), repeat=nv) if sum(e) == deg]

def harmonic_basis(nv, k, q=8):
    """orthonormal basis (w.r.t. probability measure on S^{nv-1}) of homogeneous harmonic polys of degree k in nv vars.
       returns list of coefficient dicts as (monomial exponent list, coefficient matrix)."""
    mons = monomials(nv, k)
    idx = {m: i for i, m in enumerate(mons)}
    if k >= 2:
        low = monomials(nv, k-2); lidx = {m: i for i, m in enumerate(low)}
        Lap = np.zeros((len(low), len(mons)))
        for m, i in idx.items():
            for v in range(nv):
                if m[v] >= 2:
                    mm = list(m); mm[v] -= 2
                    Lap[lidx[tuple(mm)], i] += m[v]*(m[v]-1)
        u, s, vt = np.linalg.svd(Lap)
        rank = (s > 1e-10).sum()
        null = vt[rank:].T          # columns: harmonic polys in monomial coefficients
    else:
        null = np.eye(len(mons))
    pts, wts = sphere_quadrature(nv, max(k+1, 2))
    E = np.stack([np.prod(pts**np.array(m), axis=1) for m in mons], axis=1)   # values of monomials
    V = E @ null
    G = V.T @ (wts[:, None]*V)
    Lc = np.linalg.cholesky(G)
    coef = null @ np.linalg.inv(Lc).T      # orthonormal harmonic polys
    return mons, coef

def harm_dim(n, i):
    return int(round((2*i+n-2)/(n-2)*comb(i+n-3, i))) if n > 2 else (1 if i == 0 else 2)

def run(n, k, L, verbose=True):
    q = L + 2
    pts, wts = sphere_quadrature(n, q)        # exact to degree 2L+3
    eta = k + (n-2)/2.0
    mons, coef = harmonic_basis(n-1, k)
    dk = coef.shape[1]
    D = [harm_dim(n, i) for i in range(k, L+1)]
    # tridiagonal J_{k,L}
    m = L-k+1
    J = np.zeros((m, m))
    for j, i in enumerate(range(k, L)):
        c = (i-k+1)*(i+k+n-2)/np.sqrt((i+1)*(i+n-2)*(2*i+n-2)*(2*i+n))
        J[j, j+1] = J[j+1, j] = c
    ev, evec = np.linalg.eigh(J)
    Lam = ev[-1]; v = np.abs(evec[:, -1])
    w = np.sqrt(np.array(D, float))*v; Z = w.sum()

    def psi(x_rot):
        """values at the nodes of psi_{x,a}, where x = x_rot @ e_n ; returns (npts, dk) array."""
        U = pts @ x_rot            # coordinates of nodes in the frame where x = e_n  (u -> g^{-1}u)
        t = U[:, -1]; up = U[:, :-1]
        Y = np.stack([np.prod(up**np.array(mm), axis=1) for mm in mons], axis=1) @ coef   # Y_a(u_perp), homogeneous deg k
        out = np.zeros((len(pts), dk))
        for j, i in enumerate(range(k, L+1)):
            rad = eval_gegenbauer(i-k, eta, t)
            F = rad[:, None]*Y
            nrm = np.sqrt((wts[:, None]*F*F).sum(axis=0))   # same for all a (check)
            assert np.allclose(nrm, nrm[0], rtol=1e-8), nrm
            out += np.sqrt(w[j]/Z)*F/nrm[0]
        return out

    I = np.eye(n)
    Px = psi(I)
    # check orthonormality of psi_{x,a}
    G0 = Px.T @ (wts[:, None]*Px)
    assert np.allclose(G0, np.eye(dk), atol=1e-8), np.abs(G0-np.eye(dk)).max()

    # Gauss-Gegenbauer nodes in t for the zonal expansion (degree of g* <= 2L)
    alpha = (n-2)/2.0
    tn, tw = roots_gegenbauer(2*L+4, alpha); tw = tw/tw.sum()
    gstar = np.zeros(len(tn))
    for a_, t in enumerate(tn):
        th = np.arccos(t)
        rot = np.eye(n)
        # rotation in the (e_1, e_n) plane taking e_n to y = sin(th) e_1 + cos(th) e_n
        rot[0, 0] = np.cos(th); rot[0, n-1] = np.sin(th); rot[n-1, 0] = -np.sin(th); rot[n-1, n-1] = np.cos(th)
        Py = psi(rot)
        M = Px.T @ (wts[:, None]*Py)
        gstar[a_] = (M*M).sum()
    # Gegenbauer coefficients (P_j normalised P_j(1)=1):  f_j = D_j * int f P_j dtau
    def coeffs(vals, maxdeg):
        out = []
        for j in range(maxdeg+1):
            Pj = eval_gegenbauer(j, alpha, tn)/eval_gegenbauer(j, alpha, 1.0)
            out.append(harm_dim(n, j)*(tw*vals*Pj).sum())
        return np.array(out)
    cg = coeffs(gstar, 2*L)
    cres = coeffs((tn-Lam)*gstar, 2*L+1)
    cres_bad = coeffs((tn-Lam-0.02)*gstar, 2*L+1)
    mean = (tw*gstar).sum(); meancos = (tw*tn*gstar).sum()/mean
    # g*(1): evaluate with y = x
    M = Px.T @ (wts[:, None]*Px); g1 = (M*M).sum()
    res = dict(n=n, k=k, L=L, dk=dk, Lam=Lam, g1=g1, mean=mean, lower=dk*dk/sum(D), meancos=meancos,
               min_g=gstar.min(), min_cg=cg.min(), min_cres=cres.min(), min_cres_bad=cres_bad.min(),
               scale=np.abs(cres).max())
    if verbose:
        print(f"n={n} k={k} L={L}: d_k={dk}, sumD={sum(D)}, Lambda={Lam:.6f}, g*(1)={g1:.6f}, "
              f"mean g*={mean:.6f} >= d^2/D={dk*dk/sum(D):.6f}, mean cosine={meancos:.6f} (>= Lambda? {meancos >= Lam-1e-9}),\n"
              f"     min g* on nodes={gstar.min():.3e}, min Gegenbauer coeff of g*={cg.min():.3e}, "
              f"min coeff of (t-Lambda)g*={cres.min():.3e} (scale {np.abs(cres).max():.3e}), "
              f"min coeff of (t-Lambda-0.02)g*={cres_bad.min():.3e}")
    return res

if __name__ == "__main__":
    for (n, k, L) in [(4, 0, 2), (4, 0, 4), (4, 1, 2), (4, 1, 3), (4, 1, 5), (4, 2, 4), (4, 2, 6), (4, 3, 6),
                      (5, 1, 2), (5, 1, 4), (5, 2, 4), (5, 2, 5), (6, 1, 3), (6, 2, 4), (7, 1, 3), (7, 2, 4)]:
        run(n, k, L)
