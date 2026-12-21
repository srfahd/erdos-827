"""Falsification test of the finite-n bound of Ten Advances Ch.2, Theorem 6.2:
       A(n,s) <= (1-s)/(d_mu (Lambda_Omega - s)) * sum_{lambda in Omega} D_lambda     if Lambda_Omega > max(s,0)
for boxes Omega of ambient weights, hierarchy levels r = 0,1,2.  Any valid Delsarte certificate must give
a value >= the Delsarte LP optimum; in particular >= 240 for (n,s)=(8,1/2) and >= 196560 for (24,1/2),
and >= known kissing configurations in other dimensions.  We search for violations."""
import sys, itertools
from fractions import Fraction as Q
import numpy as np
sys.path.insert(0, 'scratch/audit-lowerbound')
from ta_transitions_lib import weyl_dim, interlaces, p

def bound(n, mu, Ns, s):
    r = len(mu)
    ranges = []
    for ell in range(r+1):
        lo = mu[ell] if ell < r else 0
        hi = Ns[ell] if ell == 0 else min(Ns[ell], mu[ell-1])
        if hi < lo: return None
        ranges.append(range(lo, hi+1))
    verts = [lam for lam in itertools.product(*ranges) if interlaces(list(lam), mu)]
    idx = {v: i for i, v in enumerate(verts)}
    J = np.zeros((len(verts), len(verts)))
    for v in verts:
        for ell in range(r+1):
            t = list(v); t[ell] += 1; t = tuple(t)
            if t in idx:
                w = p(list(v), mu, ell, +1, n)*p(list(t), mu, ell, -1, n)
                J[idx[v], idx[t]] = J[idx[t], idx[v]] = float(w)**0.5
    Lam = np.linalg.eigvalsh(J)[-1]
    if Lam <= max(s, 0) + 1e-12: return None
    Dsum = sum(weyl_dim(list(v), n) for v in verts)
    dmu = weyl_dim(mu, n-1) if r > 0 else 1
    return float((1-s)*Dsum/dmu)/(Lam-s), Lam, len(verts)

def search(n, s, rmax, maxN, target):
    best = (1e300, None)
    cnt = 0
    for r in range(0, rmax+1):
        if n < 2*r+4 and r > 0: continue
        for mu in itertools.product(range(0, maxN+1), repeat=r):
            if any(mu[i] < mu[i+1] for i in range(r-1)): continue
            for Ns in itertools.product(range(0, maxN+1), repeat=r+1):
                b = bound(n, list(mu), list(Ns), s)
                if b is None: continue
                cnt += 1
                if b[0] < best[0]: best = (b[0], (r, mu, Ns, b[1], b[2]))
    print(f"n={n} s={s}: searched {cnt} feasible (r,mu,N) with entries <= {maxN}; min bound = {best[0]:.4f} at {best[1]}; "
          f"must be >= {target}  -> {'OK' if best[0] >= target - 1e-6 else 'VIOLATION'}")
    return best

if __name__ == "__main__":
    # exact LP-sharp cases
    search(8, 0.5, 2, 6, 240)
    search(24, 0.5, 1, 7, 196560)
    # other sharp LP cases: s=-1/n simplex n+1 ; s=0 cross-polytope 2n
    search(6, 0.0, 1, 5, 12)
    search(7, 0.0, 1, 5, 14)
    search(6, -1/6, 1, 5, 7)
    # kissing lower bounds in other dimensions (not sharp, weaker test)
    for n, kn in [(6, 72), (7, 126), (9, 306), (10, 510), (12, 840), (16, 4320)]:
        search(n, 0.5, 2 if n >= 8 else 1, 5, kn)
    # known sharp LP configurations: (n, s, size): 240 in n=8; E8 minimal vectors; 2-design configs
    # n=7, s=1/3: 56 (sharp for Levenshtein), n=6, s=1/4: 27, n=23, s=1/3: 552, n=22, s=1/4: 275, n=22,s=1/6:100, n=21,s=1/5? skip
    search(7, 1/3, 1, 6, 56)
    search(6, 0.25, 1, 6, 27)
    search(23, 1/3, 1, 6, 552)
    search(22, 0.25, 1, 6, 275)
