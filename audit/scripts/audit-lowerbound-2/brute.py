"""Second referee: brute-force check of the SO(n) > SO(n-1) vector transition weights
(Ten Advances Ch.2 formula (76) = squared Kravchuk isoscalar factors (B.12)-(B.13)).

Independent implementation (numpy, /usr/bin/python3):
  * work in T_N = (R^n)^{(x)N};  Casimir of so(A) (A = first nA coordinates) is
        C_A = sum_s (nA-1) P_s  +  2 sum_{s<t} (swap_{st} - contraction_{st})   on the nA-block
  * Y : random tensor -> Young symmetrizer of shape lambda -> Lagrange projector onto the
        C_n-eigenvalue c(lambda) (irreducible type V_lambda) -> Lagrange projector onto the
        C_{n-1}-eigenvalue c'(mu)  (stabiliser type E_mu)
  * u = e_n (x) Y in T_{N+1};  spectral weights of C_n at u on the eigenvalues c(lambda +- e_l)
    are the true squared coefficients p_{l,+-}(lambda; mu).
Nothing here uses formula (76) except the final comparison.
"""
import itertools, sys
from fractions import Fraction as Q
import numpy as np

rng = np.random.default_rng(827)


def cas_val(w, m):
    return sum(w[i] * (w[i] + m - 2 * (i + 1)) for i in range(len(w)))


def casimir_apply(T, nA):
    """Casimir of so(nA) acting on the first nA coordinates of every slot of T."""
    N = T.ndim
    out = np.zeros_like(T)
    # single-slot terms
    for s in range(N):
        X = np.moveaxis(T, s, 0)
        Y = np.zeros_like(X)
        Y[:nA] = (nA - 1) * X[:nA]
        out += np.moveaxis(Y, 0, s)
    eye = np.eye(nA)
    for s in range(N):
        for t in range(s + 1, N):
            X = np.moveaxis(T, (s, t), (0, 1))
            blk = X[:nA, :nA]
            sw = np.swapaxes(blk, 0, 1)
            tr = np.einsum('aa...->...', blk)
            kb = eye.reshape((nA, nA) + (1,) * (N - 2)) * tr
            Y = np.zeros_like(X)
            Y[:nA, :nA] = 2 * (sw - kb)
            out += np.moveaxis(Y, (0, 1), (s, t))
    return out


def lanczos(v0, nA, kmax=40, tol=1e-9):
    """Lanczos with full reorthogonalisation for the so(nA) Casimir started at v0.
    Returns (ritz values, weights |<v0,y_j>|^2, ritz vectors as tensors)."""
    shape = v0.shape
    q = v0 / np.linalg.norm(v0)
    Qs = [q.ravel().copy()]
    alphas, betas = [], []
    for it in range(kmax):
        w = casimir_apply(Qs[-1].reshape(shape), nA).ravel()
        a = float(Qs[-1] @ w)
        alphas.append(a)
        for _ in range(2):
            for qq in Qs:
                w = w - (qq @ w) * qq
        b = float(np.linalg.norm(w))
        if b < 1e-7 * max(1.0, max(abs(x) for x in alphas)):
            break
        betas.append(b)
        Qs.append(w / b)
    k = len(alphas)
    Tm = np.diag(alphas) + np.diag(betas[:k - 1], 1) + np.diag(betas[:k - 1], -1)
    th, S = np.linalg.eigh(Tm)
    Qm = np.array(Qs[:k])
    vecs = [(S[:, j] @ Qm).reshape(shape) for j in range(k)]
    return th, S[0, :] ** 2, vecs


def pick(th, wts, vecs, target, what):
    """Ritz vector for the Ritz value at `target` carrying the spectral weight (ghost Ritz values have weight ~0)."""
    near = [j for j in range(len(th)) if abs(th[j] - target) < 1e-5]
    if not near:
        raise ValueError(f'{what}: Casimir value {target} not found among Ritz values {th}')
    j = max(near, key=lambda jj: wts[jj])
    if wts[j] < 1e-10:
        raise ValueError(f'{what}: no spectral weight at {target}')
    v = vecs[j]
    return v / np.linalg.norm(v)


def lagrange_project(T, nA, keep, others):
    v = T
    for c in others:
        if abs(c - keep) < 1e-9:
            raise ValueError('Casimir coincidence')
        v = (casimir_apply(v, nA) - c * v) / (keep - c)
    return v


def young_symmetrize(T, shape):
    N = sum(shape)
    rows, pos = [], 0
    for r in shape:
        rows.append(list(range(pos, pos + r)))
        pos += r
    cols = [[rows[i][j] for i in range(len(shape)) if shape[i] > j] for j in range(shape[0])]

    def group(blocks):
        perms = [list(range(N))]
        for b in blocks:
            new = []
            for base in perms:
                for pm in itertools.permutations(b):
                    q = list(base)
                    for src, dst in zip(b, pm):
                        q[src] = base[dst]
                    new.append(q)
            perms = new
        return perms

    def sign(perm):
        seen, sg = [False] * len(perm), 1
        for i in range(len(perm)):
            if not seen[i]:
                j, L = i, 0
                while not seen[j]:
                    seen[j] = True
                    j = perm[j]
                    L += 1
                if L % 2 == 0:
                    sg = -sg
        return sg

    A = np.zeros_like(T)
    for q in group(cols):
        A += sign(q) * np.transpose(T, q)
    S = np.zeros_like(T)
    for p in group(rows):
        S += np.transpose(A, p)
    return S


def subdiagrams(lam):
    """all partitions nu contained in lam with |lam|-|nu| even and positive."""
    out = set()
    ranges = [range(0, l + 1) for l in lam]
    for nu in itertools.product(*ranges):
        if all(nu[i] >= nu[i + 1] for i in range(len(nu) - 1)):
            d = sum(lam) - sum(nu)
            if d > 0 and d % 2 == 0:
                out.add(tuple(nu))
    return out


def interlacing_mus(lam):
    """all mu' (len(lam) rows) with lam_1 >= mu_1 >= lam_2 >= ... >= lam_R >= mu_R >= 0."""
    R = len(lam)
    rngs = [range(lam[i + 1] if i + 1 < R else 0, lam[i] + 1) for i in range(R)]
    return [tuple(m) for m in itertools.product(*rngs)]


def p76(lam, mu, n, l, sign):
    r = len(mu)
    lam = list(lam) + [0] * (r + 1 - len(lam))
    lh = [Q(lam[i]) + Q(n, 2) - (i + 1) for i in range(r + 1)]
    mh = [Q(mu[m]) + Q(n - 1, 2) - (m + 1) for m in range(r)]
    rho = Q(n, 2) - r - 1
    num = lh[l] + sign * rho
    for m in mh:
        num *= (lh[l] + Q(sign, 2)) ** 2 - m ** 2
    den = 2 * lh[l]
    for q in range(len(lh)):
        if q != l:
            den *= lh[l] ** 2 - lh[q] ** 2
    return num / den


def run_case(lam, mu, n, verbose=True):
    """lam: tuple of nonzero rows (may end with zeros), mu: tuple (rows of the stabiliser weight)."""
    lam_nz = tuple(x for x in lam if x > 0)
    N = sum(lam_nz)
    R = len(lam_nz)
    T = rng.standard_normal((n,) * N)
    T = young_symmetrize(T, lam_nz)
    if np.linalg.norm(T) < 1e-9:
        raise ValueError('Young symmetrizer killed the tensor')
    T /= np.linalg.norm(T)
    c_lam = cas_val(lam_nz, n)
    others = sorted({cas_val(nu, n) for nu in subdiagrams(lam_nz)})
    th, w_, vecs = lanczos(T, n)
    T = pick(th, w_, vecs, c_lam, 'V_lambda')
    res = np.linalg.norm(casimir_apply(T, n) - c_lam * T)
    # stabiliser type
    mu_pad = tuple(mu) + (0,) * (R - len(mu))
    c_mu = cas_val(mu_pad, n - 1)
    cand = sorted({cas_val(m, n - 1) for m in interlacing_mus(lam_nz) if m != mu_pad})
    if any(abs(c - c_mu) < 1e-9 for c in cand):
        return None
    th, w_, vecs = lanczos(T, n - 1)
    Y = pick(th, w_, vecs, c_mu, 'E_mu')
    res2 = np.linalg.norm(casimir_apply(Y, n - 1) - c_mu * Y) + np.linalg.norm(casimir_apply(Y, n) - c_lam * Y)
    # u = e_n (x) Y
    u = np.zeros((n,) * (N + 1))
    u[n - 1] = Y
    # candidate targets: lam +- e_l for l = 1..R+1, and lam itself
    targets = {}
    base = list(lam_nz) + [0]
    for l in range(R + 1):
        for sg in (+1, -1):
            w = list(base)
            w[l] += sg
            if w[l] < 0 or any(w[i] < w[i + 1] for i in range(R)):
                continue
            targets[(l, sg)] = cas_val(w, n)
    targets[('same', 0)] = c_lam
    vals = sorted(set(targets.values()))
    th, wts, _ = lanczos(u, n)
    weights = {c: 0.0 for c in vals}
    stray = 0.0
    for t_, w_ in zip(th, wts):
        j = int(np.argmin([abs(t_ - c) for c in vals]))
        if abs(t_ - vals[j]) < 1e-6:
            weights[vals[j]] += float(w_)
        else:
            stray += float(w_)
    resid = stray
    # compare with (76)
    r = max(len([x for x in mu if x > 0]), R - 1)
    mu_r = tuple(mu) + (0,) * (r - len(mu))
    mu_r = mu_r[:r]
    worst = 0.0
    rows = []
    for key, c in targets.items():
        if key[0] == 'same':
            pred = 0.0
        else:
            l, sg = key
            if l <= r:
                w = list(lam_nz) + [0] * (r + 1 - R)
                w[l] += sg
                ok = all(w[i] >= w[i + 1] for i in range(r)) and w[-1] >= 0 and \
                     all(w[i] >= mu_r[i] >= w[i + 1] for i in range(r))
                pred = float(p76(lam_nz, mu_r, n, l, sg)) if ok else 0.0
            else:
                pred = 0.0
        # several targets could share one Casimir value; group them
        rows.append((key, c, pred))
    by_c = {}
    for key, c, pred in rows:
        by_c.setdefault(c, 0.0)
        by_c[c] += pred
    for c in vals:
        worst = max(worst, abs(by_c[c] - weights[c]))
    if verbose:
        print(f'lam={lam_nz} mu={tuple(mu)} n={n}: residuals {res:.1e},{res2:.1e},{resid:.1e}; '
              f'sum of weights={sum(weights.values()):.12f}; max |brute - (76)| = {worst:.2e}')
        for key, c, pred in rows:
            if pred > 0 or weights[c] > 1e-9:
                print(f'     target {key}: brute={weights[c]:.12f}  formula={pred:.12f}')
    return worst, resid


if __name__ == '__main__':
    cases = [
        # r = 0 sanity
        ((2,), (), 5), ((3,), (), 6),
        # r = 1, one-row boundary j = 0 and interior j > 0
        ((2,), (1,), 6), ((3,), (2,), 6), ((2, 1), (1,), 6), ((2, 1), (2,), 6), ((2, 1), (1,), 7),
        ((3, 1), (1,), 6), ((3, 1), (2,), 6), ((3, 1), (3,), 7), ((2, 2), (2,), 6), ((2, 2), (2,), 7),
        ((3, 2), (2,), 6), ((3, 2), (3,), 7), ((4, 1), (2,), 6), ((4, 2), (3,), 6),
        # r = 2
        ((2, 1), (1, 1), 8), ((2, 1), (2, 1), 8), ((3, 1), (2, 1), 8), ((3, 2), (2, 1), 8), ((3, 2), (2, 2), 8),
        ((2, 1, 1), (1, 1), 8), ((2, 1, 1), (2, 1), 8), ((2, 1, 1), (2, 1), 9), ((2, 2, 1), (2, 1), 8),
        ((2, 2, 1), (2, 2), 9), ((3, 1, 1), (2, 1), 8), ((3, 2, 1), (2, 1), 8), ((3, 2, 1), (3, 2), 8),
        ((3, 2, 1), (2, 2), 8),
    ]
    if len(sys.argv) > 1 and sys.argv[1] == 'big':
        cases = [((3, 2, 1), (3, 1), 9), ((4, 2, 1), (3, 1), 8), ((3, 3, 1), (3, 2), 8), ((3, 2, 2), (3, 2), 8),
                 ((4, 2), (3,), 7), ((5, 2), (3,), 6), ((4, 3), (3,), 6), ((4, 2), (2, 1), 8), ((4, 1, 1), (3, 1), 9)]
    worst_all = 0.0
    done = 0
    for lam, mu, n in cases:
        out = run_case(lam, mu, n)
        if out is None:
            print(f'lam={lam} mu={mu} n={n}: skipped (stabiliser Casimir coincidence)')
            continue
        worst_all = max(worst_all, out[0])
        done += 1
    print(f'\ncases done: {done}; worst discrepancy brute vs formula (76): {worst_all:.3e}')
