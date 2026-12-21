"""Exact zonal identities and numerical angular concentration and constants."""

from fractions import Fraction
from math import ceil, comb, exp, lgamma, log, pi, sqrt


def exact():
    for d in range(3, 42):
        # q_j = p_j/sqrt(h_j), represented in ascending powers.
        h = [comb(d+j-1, j) - (comb(d+j-3, j-2) if j>=2 else 0)
             for j in range(13)]
        q = [[Fraction(1)]]
        for j in range(12):
            qnext = [Fraction(0)] + [c*(2*j+d-2)/(j+d-2) for c in q[j]]
            if j:
                for i, c in enumerate(q[j-1]):
                    qnext[i] -= c*j/(j+d-2)
            q.append(qnext)
            assert sum(qnext) == 1
            b2 = Fraction((j+1)*(j+d-2), (2*j+d-2)*(2*j+d))
            assert b2*h[j+1] == h[j]*Fraction(j+d-2, 2*j+d-2)**2
            assert b2*h[j] == h[j+1]*Fraction(j+1, 2*j+d)**2
        moments = [Fraction(1), Fraction(0)]
        for j in range(1, 13):
            moments.extend([moments[-2]*(2*j-1)/(d+2*j-2), Fraction(0)])
        for i in range(13):
            for j in range(i+1):
                gram = sum(a*b*moments[u+v] for u, a in enumerate(q[i]) if a
                           for v, b in enumerate(q[j]) if b)
                assert gram*h[i] == (i == j)
    print("Exact Gegenbauer recurrences and 3549 cosine integrals passed")


def numerical():
    alpha = 61176/10**6
    entropy = (1+alpha)*log(1+alpha)-alpha*log(alpha)
    s = 2*sqrt(alpha*(1+alpha))/(1+2*alpha)
    m = exp(entropy)*sqrt(2-2*s)
    r = sqrt(12)/m
    coefficient = r**4*exp(-(m*r)**2/8)/(4*sqrt(2*pi)*m*r)
    assert abs(coefficient-0.3043653838658963) < 1e-14
    assert abs(m-1.3203718015292644) < 1e-14
    print(f"Numerical m = {m:.14f}, coefficient = {coefficient:.14f}")
    print("dimension, angular squared error, root mean square radius divided by D")
    results = []
    for d in (100, 1600, 25600, 409600, 6553600, 104857600):
        start, w = d*61176//10**6, ceil(sqrt(d))
        stop = start+w
        def b(j):
            return sqrt((j+1)*(j+d-2)/((2*j+d-2)*(2*j+d)))
        def logh(j):
            return log(2*j+d-2)+lgamma(j+d-2)-lgamma(j+1)-lgamma(d-1)
        mean = 2*sum(b(j) for j in range(start, stop-1))/w
        residual = sum(((b(j-1) if start <= j-1 < stop else 0)
                        +(b(j) if start <= j+1 < stop else 0)
                        -(s if start <= j < stop else 0))**2
                       for j in range(start-1, stop+1))/w
        mx = logh(stop-1)
        logg = mx+2*log(sum(exp((logh(j)-mx)/2) for j in range(start, stop)))-log(w)
        ratio = exp((logg+2*log(d))/d)
        rms = ratio*sqrt(2*d/(d+2)-2*(d/(d+1))**2*mean)
        results.append((residual, abs(rms-m)))
        print(f"{d:10d}   {residual:.8g}   {rms:.9f}")
    assert all(x < y for x, y in zip(results[-1], results[0]))
    assert results[-1][0] < 3e-5 and results[-1][1] < .001


if __name__ == "__main__":
    exact()
    numerical()
