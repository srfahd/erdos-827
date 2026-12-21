from fractions import Fraction as Q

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
    r = len(mu)
    seq = []
    for i in range(r):
        seq += [lam[i], mu[i]]
    seq.append(lam[r])
    return all(seq[i] >= seq[i+1] for i in range(len(seq)-1)) and lam[r] >= 0

def p(lam, mu, ell, sign, n):
    """Ten Advances Ch.2 formula (76); ell is 0-based; returns 0 if target is not a valid vertex."""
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
