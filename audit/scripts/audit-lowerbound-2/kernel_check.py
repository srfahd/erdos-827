"""Second referee: explicit finite-dimensional test of the moving-projection kernel (TA Prop. 4.1 / Thm 4.2)
for the one-row path  V_k <-> V_{k+1} <-> ... <-> V_L  (V_i = harmonics of degree i on S^{n-1}, realised as
symmetric traceless i-tensors), stabiliser type E_x = H_k(x^perp) (symmetric traceless k-tensors on x^perp).

Everything is built from scratch in the tensor model:
   phi_{i,x}(S) = normalised traceless part of Sym(x^{(i-k)} (x) S),
   Psi_x = (+)_i sqrt(w_i/Z) phi_{i,x},  w_i = sqrt(D_i) v_i,  v = Perron vector of J (edge weights (73)),
   g*(t) = tr(P_x P_y) = |Psi_x^* Psi_y|_HS^2,   t = <x,y>.
Checks:  g* >= 0, g*(1) = rank,  Gegenbauer coefficients of (t - Lambda) g*(t) are >= 0  (and fail for
Lambda + 0.02),  mean of g* >= rank^2/D_0,  mean cosine >= Lambda.
Run with /usr/bin/python3 (numpy)."""
import itertools, math, sys
import numpy as np
from brute import casimir_apply, lanczos, pick

rng = np.random.default_rng(1)


def dimH(m, n):
    if m == 0:
        return 1
    return (2 * m + n - 2) * math.comb(m + n - 3, m) // (n - 2)


def sym(T):
    out = np.zeros_like(T)
    for p in itertools.permutations(range(T.ndim)):
        out += np.transpose(T, p)
    return out / math.factorial(T.ndim)


def traceless(T, nA):
    """component of T in the top Casimir eigenspace of so(nA) (acting on the first nA coordinates)."""
    i = T.ndim
    if i <= 1:
        return T
    th, w, vecs = lanczos(T, nA)
    v = pick(th, w, vecs, i * (i + nA - 2), 'traceless')
    return v * float(np.vdot(v, T))  # orthogonal projection of T


def rotate(T, Rm):
    for ax in range(T.ndim):
        T = np.moveaxis(np.tensordot(Rm, T, axes=([1], [ax])), 0, ax)
    return T


def gegenbauer_nodes(n, npts):
    """Gauss quadrature for the probability measure dtau ~ (1-t^2)^((n-3)/2) on [-1,1] (Golub-Welsch)."""
    eta = (n - 2) / 2
    j = np.arange(1, npts)
    b = np.sqrt(j * (j + 2 * eta - 1) / (4 * (j + eta) * (j + eta - 1)))
    Jm = np.diag(b, 1) + np.diag(b, -1)
    x, V = np.linalg.eigh(Jm)
    return x, V[0, :] ** 2


def P_norm(j, n, t):
    """Gegenbauer polynomial of degree j for S^{n-1}, normalised P_j(1)=1 (three-term recurrence)."""
    p0, p1 = np.ones_like(t), t.copy()
    if j == 0:
        return p0
    for i in range(1, j):
        a = (i + n - 2) / (2 * i + n - 2)
        p0, p1 = p1, (t * p1 - (1 - a) * p0) / a
    return p1


def run(n, k, L):
    # --- basis of E = Sym^k_0(x^perp), x = e_n -------------------------------------------------------------
    dk = dimH(k, n - 1)
    basis = []
    if k == 0:
        basis = [np.array(1.0)]
    else:
        while len(basis) < dk:
            S = np.zeros((n,) * k)
            S[(slice(0, n - 1),) * k] = rng.standard_normal((n - 1,) * k)
            S = sym(S)
            S = traceless(S, n - 1) if k >= 2 else S
            for Bq in basis:
                S = S - float(np.vdot(Bq, S)) * Bq
            nrm = np.linalg.norm(S)
            if nrm > 1e-8:
                basis.append(S / nrm)
    x = np.zeros(n)
    x[n - 1] = 1.0
    # --- embeddings phi_{i,x}(S_a) ---------------------------------------------------------------------------
    phis = {}
    iso_err = 0.0
    for i in range(k, L + 1):
        vecs = []
        for S in basis:
            T = S
            for _ in range(i - k):
                T = np.multiply.outer(x, T)
            T = traceless(sym(T), n) if i >= 2 else sym(T)
            vecs.append(T)
        G = np.array([[float(np.vdot(a, b)) for b in vecs] for a in vecs])
        scale = np.trace(G) / dk
        iso_err = max(iso_err, np.abs(G / scale - np.eye(dk)).max())
        phis[i] = [v / math.sqrt(scale) for v in vecs]
    # --- Perron data --------------------------------------------------------------------------------------------
    idx = list(range(k, L + 1))
    Jm = np.zeros((len(idx), len(idx)))
    for a, i in enumerate(idx[:-1]):
        c = (i - k + 1) * (i + k + n - 2) / math.sqrt((i + 1) * (i + n - 2) * (2 * i + n - 2) * (2 * i + n))
        Jm[a, a + 1] = Jm[a + 1, a] = c
    ev, EV = np.linalg.eigh(Jm)
    Lam = ev[-1]
    v = np.abs(EV[:, -1])
    D = np.array([dimH(i, n) for i in idx], dtype=float)
    w = np.sqrt(D) * v
    Z = w.sum()
    D0 = D.sum()
    # --- kernel on Gauss nodes -----------------------------------------------------------------------------------
    npts = 3 * L + 4
    ts, wq = gegenbauer_nodes(n, npts)
    gs = []
    for t in list(ts) + [1.0]:
        th = math.acos(max(-1.0, min(1.0, t)))
        Rm = np.eye(n)
        Rm[n - 1, n - 1] = math.cos(th)
        Rm[0, 0] = math.cos(th)
        Rm[0, n - 1] = math.sin(th)
        Rm[n - 1, 0] = -math.sin(th)
        M = np.zeros((dk, dk))
        for a_, i in enumerate(idx):
            rot = [rotate(p, Rm) for p in phis[i]]
            M += (w[a_] / Z) * np.array([[float(np.vdot(pa, rb)) for rb in rot] for pa in phis[i]])
        gs.append(float((M ** 2).sum()))
    g1 = gs[-1]
    gs = np.array(gs[:-1])
    mean = float(wq @ gs)
    meancos = float(wq @ (ts * gs)) / mean
    coef = lambda lam_: np.array([dimH(j, n) * float(wq @ ((ts - lam_) * gs * P_norm(j, n, ts))) for j in range(2 * L + 2)])
    c_ok = coef(Lam)
    c_bad = coef(Lam + 0.02)
    print(f'n={n} k={k} L={L}: rank={dk} D0={int(D0)} Lambda={Lam:.6f} isometry err={iso_err:.1e}  g*(1)={g1:.10f}  '
          f'min g*={gs.min():.3e}  mean={mean:.8f} (>= rank^2/D0={dk*dk/D0:.8f})  mean cosine={meancos:.8f}')
    print(f'      min Gegenbauer coeff of (t-Lambda)g*: {c_ok.min():.3e}  (max {c_ok.max():.3e});  '
          f'with Lambda+0.02: min {c_bad.min():.3e};  g_d(1)=g*(1)/mean={g1/mean:.6f} <= D0/rank={D0/dk:.6f}')
    return c_ok.min(), c_bad.min()


if __name__ == '__main__':
    cases = [(4, 0, 3), (5, 0, 4), (4, 1, 3), (5, 1, 3), (5, 1, 4), (6, 1, 4), (5, 2, 4), (6, 2, 4), (6, 2, 5), (7, 3, 5)]
    if len(sys.argv) > 1:
        cases = [tuple(int(v) for v in a.split(',')) for a in sys.argv[1:]]
    for c in cases:
        run(*c)
