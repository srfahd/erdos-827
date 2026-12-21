"""Brute-force representation-theoretic verification of Ten Advances Ch.2 formula (76)
(squared coordinate-multiplication coefficients p_{l,+-}(lambda; mu) for SO(n) > SO(n-1)), levels r = 0,1,2.

For a highest weight lambda we build the real irreducible SO(n)-module V_lambda inside (R^n)^{(x) m} as the span of
the orbit of a highest weight tensor, find the SO(n-1)-isotypic piece E_mu (Casimir of the stabiliser of e_n),
take a unit vector phi in it, and decompose e_n (x) phi in R^n (x) V_lambda under the SO(n) Casimir.
The squared norms of the components are the true p_{lambda -> nu}; they are compared with (76)."""
import sys, itertools
import numpy as np
from fractions import Fraction as Q
sys.path.insert(0, 'scratch/audit-lowerbound')
from ta_transitions_lib import weyl_dim, interlaces, p as p76

rng = np.random.default_rng(12345)

def casimir(lam, n):
    return sum(l*(l + n - 2*(i+1)) for i, l in enumerate(lam))

def alt(vs):
    c = len(vs)
    out = 0
    for perm in itertools.permutations(range(c)):
        sgn = np.linalg.det(np.eye(c)[list(perm)])
        t = vs[perm[0]]
        for j in perm[1:]:
            t = np.multiply.outer(t, vs[j])
        out = out + sgn*t
    return out

def hw_orbit_vector(lam, n, g):
    lam = [l for l in lam if l > 0]
    cols = [sum(1 for l in lam if l >= j) for j in range(1, lam[0]+1)]
    z = []
    for j in range(len(lam)):
        v = np.zeros(n, complex); v[2*j] = 1; v[2*j+1] = 1j
        z.append(g @ v)
    t = None
    for c in cols:
        a = alt(z[:c])
        t = a if t is None else np.multiply.outer(t, a)
    return t.reshape(-1)

def random_rotation(n):
    A = rng.normal(size=(n, n))
    Qm, R = np.linalg.qr(A)
    Qm = Qm @ np.diag(np.sign(np.diag(R)))
    if np.linalg.det(Qm) < 0:
        Qm[:, 0] = -Qm[:, 0]
    return Qm

def irreducible_basis(lam, n):
    D = int(weyl_dim(lam, n))
    m = sum(lam)
    K = D + 12
    vecs = np.stack([hw_orbit_vector(lam, n, random_rotation(n)) for _ in range(K)], axis=1)
    M = np.hstack([vecs.real, vecs.imag])
    U, S, _ = np.linalg.svd(M, full_matrices=False)
    rank = int((S > 1e-8*S[0]).sum())
    assert rank == D, (lam, n, rank, D)
    return U[:, :D], m, D

def generators(Qb, n, m, D):
    T = Qb.reshape((n,)*m + (D,))
    gens = {}
    for a in range(n):
        for b in range(a+1, n):
            XT = np.zeros_like(T)
            for s in range(m):
                # (X_ab u)_a = u_b ; (X_ab u)_b = -u_a
                ia = [slice(None)]*(m+1); ib = [slice(None)]*(m+1)
                ia[s] = a; ib[s] = b
                XT[tuple(ia)] += T[tuple(ib)]
                XT[tuple(ib)] -= T[tuple(ia)]
            rho = Qb.T @ XT.reshape(-1, D)
            assert np.allclose(rho, -rho.T, atol=1e-8)
            # check invariance of the subspace
            assert np.allclose(Qb @ rho, XT.reshape(-1, D), atol=1e-7)
            gens[(a, b)] = rho
    return gens

def true_transitions(lam, mu, n):
    """returns dict nu -> squared norm of the component of e_n (x) phi in V_nu."""
    Qb, m, D = irreducible_basis(lam, n)
    gens = generators(Qb, n, m, D)
    CG = -sum(g @ g for g in gens.values())
    assert np.allclose(CG, casimir(lam, n)*np.eye(D), atol=1e-6), "not the expected irreducible module"
    CH = -sum(g @ g for (a, b), g in gens.items() if b < n-1)
    ev, evec = np.linalg.eigh(CH)
    target = casimir(mu, n-1)
    sel = np.abs(ev - target) < 1e-6
    dmu = int(weyl_dim(mu, n-1)) if any(mu) else 1
    # make sure no other interlacing mu' has the same stabiliser Casimir
    assert sel.sum() == dmu, (lam, mu, n, sel.sum(), dmu, sorted(set(np.round(ev, 4))))
    phi = evec[:, sel][:, 0]
    # Casimir on W = R^n (x) V_lambda : index (r, j)
    CW = (n-1 + casimir(lam, n))*np.eye(n*D)
    for (a, b), g in gens.items():
        X = np.zeros((n, n)); X[a, b] = 1; X[b, a] = -1
        CW -= 2*np.kron(X, g)
    xi = np.zeros(n*D); xi[(n-1)*D:] = phi
    ew, eW = np.linalg.eigh(CW)
    comps = eW.T @ xi
    out = {}
    for val in sorted(set(np.round(ew, 5))):
        w = float((comps[np.abs(ew - val) < 1e-4]**2).sum())
        if w > 1e-10: out[val] = w
    return out

def compare(lam, mu, n):
    r = len(mu)
    lam = list(lam) + [0]*(r+1-len(lam))
    assert interlaces(lam, mu)
    truth = true_transitions(lam, mu, n)
    pred = {}
    for ell in range(r+1):
        for sg in (1, -1):
            pv = p76(lam, list(mu), ell, sg, n)
            if pv != 0:
                tgt = list(lam); tgt[ell] += sg
                pred[round(float(casimir(tgt, n)), 5)] = (float(pv), tuple(tgt))
    ok = set(pred) == set(truth) and all(abs(pred[c][0] - truth[c]) < 1e-7 for c in pred)
    print(f"n={n} lambda={tuple(lam)} mu={tuple(mu)}: " + ("MATCH" if ok else "MISMATCH"))
    for c in sorted(set(pred) | set(truth)):
        print(f"     Casimir {c:8.2f}: target {pred.get(c, (None, None))[1]}  formula(76)={pred.get(c, (0, None))[0]:.10f}  brute force={truth.get(c, 0):.10f}")
    return ok

if __name__ == "__main__":
    tests = [
        (6, (1,), (1,)), (6, (1, 1), (1,)), (6, (2,), (1,)), (6, (2, 1), (1,)), (6, (2, 1), (2,)), (6, (2, 2), (2,)),
        (6, (3, 1), (1,)), (6, (3, 1), (2,)), (6, (3, 1), (3,)), (7, (2, 1), (1,)), (7, (2, 2), (2,)), (7, (3, 1), (2,)),
        (8, (1, 1, 1), (1, 1)), (8, (2, 1, 1), (1, 1)), (8, (2, 1, 1), (2, 1)), (8, (2, 1), (1, 1)), (8, (2, 1), (2, 1)),
        (8, (2, 2), (2, 1)), (8, (2, 2), (2, 2)), (9, (2, 1, 1), (1, 1)), (9, (2, 1, 1), (2, 1)),
    ]
    allok = True
    for n, lam, mu in tests:
        allok &= compare(lam, mu, n)
    print("ALL MATCH" if allok else "SOME MISMATCH")
