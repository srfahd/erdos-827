"""Direct test of the moving-subspace certificate of Ten Advances Ch.2 (Thm 4.2 / 6.2) on a genuinely
two-dimensional representation graph (hierarchy level 1, graph with cycles), by explicit linear algebra.

n = 6 (or 7), stabiliser representation E = R^{n-1} (mu = (1)), ambient set Omega of SO(n)-irreps V_(i,j).
We build P_o = Psi Psi^T, Psi = (+)_lambda sqrt(w_lambda/Z) phi_lambda, with phi_lambda the SO(n-1)-equivariant
isometry E -> V_lambda, w from the Perron vector of the weighted adjacency matrix J built from formula (76);
then g*(t) = tr(P_o pi(g) P_o pi(g)^{-1}) for a rotation g by angle arccos t, and we test that
(t - Lambda) g*(t) has nonnegative Gegenbauer coefficients, mean cosine = Lambda, etc."""
import sys, itertools
import numpy as np
from scipy.special import roots_gegenbauer, eval_gegenbauer, comb
sys.path.insert(0, 'scratch/audit-lowerbound')
from ta_transitions_lib import weyl_dim, interlaces, p as p76
import kravchuk_direct as kd

def harm_dim(n, i):
    return int(round((2*i+n-2)/(n-2)*comb(i+n-3, i)))

def setup(n, mu, Omega, signs=None):
    data = {}
    for lam in Omega:
        Qb, m, D = kd.irreducible_basis(lam, n)
        gens = kd.generators(Qb, n, m, D)
        # equivariant isometry phi: R^{n-1} -> V_lambda  (mu = (1): standard rep of SO(n-1) on first n-1 coords)
        rows = []
        for (a, b), g in gens.items():
            if b < n-1:
                X = np.zeros((n-1, n-1)); X[a, b] = 1; X[b, a] = -1
                # rho(X) phi - phi X = 0  ->  (I (x) rho - X^T (x) I) vec(phi) = 0 with column-major vec
                rows.append(np.kron(np.eye(n-1), g) - np.kron(X.T, np.eye(D)))
        Mat = np.vstack(rows)
        U, S, Vt = np.linalg.svd(Mat)
        null = (S < 1e-8*S[0]).sum() + (Mat.shape[1] - len(S))
        assert null == 1, (lam, null, S[-3:])
        phi = Vt[-1].reshape((n-1, D)).T
        G = phi.T @ phi
        assert np.allclose(G, G[0, 0]*np.eye(n-1), atol=1e-8)
        phi = phi/np.sqrt(G[0, 0])
        data[lam] = dict(Q=Qb, m=m, D=D, phi=phi)
    # weighted adjacency matrix from (76)
    Om = list(Omega); idx = {l: i for i, l in enumerate(Om)}
    J = np.zeros((len(Om), len(Om)))
    r = len(mu)
    for lam in Om:
        for ell in range(r+1):
            t = list(lam); t[ell] += 1; t = tuple(t)
            if t in idx:
                w = p76(list(lam), list(mu), ell, +1, n)*p76(list(t), list(mu), ell, -1, n)
                J[idx[lam], idx[t]] = J[idx[t], idx[lam]] = float(w)**0.5
    ev, evec = np.linalg.eigh(J)
    Lam = ev[-1]; v = np.abs(evec[:, -1])
    Dl = np.array([data[l]['D'] for l in Om], float)
    w = np.sqrt(Dl)*v; Z = w.sum()
    if signs is None: signs = [1]*len(Om)
    for l, sg, wl in zip(Om, signs, w):
        data[l]['psi'] = sg*np.sqrt(wl/Z)*data[l]['phi']
    return data, Lam, Dl.sum()

def gstar(data, n, t):
    th = np.arccos(t)
    g = np.eye(n); g[0, 0] = np.cos(th); g[0, n-1] = np.sin(th); g[n-1, 0] = -np.sin(th); g[n-1, n-1] = np.cos(th)
    tot = 0
    for lam, dct in data.items():
        m, D, Qb = dct['m'], dct['D'], dct['Q']
        T = Qb.reshape((n,)*m + (D,))
        for s in range(m):
            T = np.moveaxis(np.tensordot(g, T, axes=([1], [s])), 0, s)
        rho = Qb.T @ T.reshape(-1, D)
        tot = tot + dct['psi'].T @ rho @ dct['psi']
    return (tot*tot).sum()

def run(n, mu, Omega, signs=None, label=""):
    data, Lam, Dsum = setup(n, mu, Omega, signs)
    dmu = n-1
    alpha = (n-2)/2.0
    maxdeg = 2*max(sum(l) for l in Omega)
    tn, tw = roots_gegenbauer(maxdeg+4, alpha); tw = tw/tw.sum()
    vals = np.array([gstar(data, n, t) for t in tn])
    def coeffs(f, md):
        return np.array([harm_dim(n, j)*(tw*f*eval_gegenbauer(j, alpha, tn)/eval_gegenbauer(j, alpha, 1.0)).sum() for j in range(md+1)])
    cg = coeffs(vals, maxdeg); cres = coeffs((tn-Lam)*vals, maxdeg+1); cbad = coeffs((tn-Lam-0.02)*vals, maxdeg+1)
    mean = (tw*vals).sum(); mc = (tw*tn*vals).sum()/mean
    g1 = gstar(data, n, 1.0)
    # zonal check: rotation in a different plane must give the same value
    print(f"{label} n={n} mu={mu} Omega={Omega} signs={signs}:\n   Lambda={Lam:.6f}, g*(1)={g1:.6f} (rank {dmu}), mean g*={mean:.6f} >= d^2/D={dmu*dmu/Dsum:.6f}, "
          f"mean cosine={mc:.6f}\n   min g*={vals.min():.3e}, min coeff g*={cg.min():.3e}, min coeff (t-Lambda)g*={cres.min():.3e} (scale {np.abs(cres).max():.2e}), "
          f"min coeff (t-Lambda-0.02)g*={cbad.min():.3e}")
    return cres.min() > -1e-9*np.abs(cres).max() and abs(mc-Lam) < 1e-8

if __name__ == "__main__":
    ok = True
    ok &= run(6, (1,), [(1, 0), (2, 0)], label="path (one-row)")
    ok &= run(6, (1,), [(1, 0), (2, 0), (1, 1), (2, 1)], label="4-cycle")
    ok &= run(6, (1,), [(1, 0), (2, 0), (1, 1), (2, 1)], signs=[1, -1, 1, 1], label="4-cycle, flipped sign")
    ok &= run(6, (1,), [(1, 0), (2, 0), (3, 0), (1, 1), (2, 1)], label="5 vertices")
    ok &= run(7, (1,), [(1, 0), (2, 0), (1, 1), (2, 1)], label="4-cycle odd n")
    print("ALL OK" if ok else "SOME FAILED")
