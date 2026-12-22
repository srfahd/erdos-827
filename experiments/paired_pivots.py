"""Arithmetic of the proofs, and independent tests on signed hyperbolas."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def powers():
    d = F(901, 2904)
    k = d - F(1, 9)
    z = 4 - F(1, 3) + 2*k
    theta = (6-z)/5
    check((280+726*(4-4*d))/761 == 3, "harmonic scale")
    check(F(980, 503) < 4-4*d < 8, "dominance of eighth term")
    check(F(1, 6) < k < d < F(1, 3), "scale ranges")
    check(3+3*d+F(1, 3)-k == z == F(17707, 4356), "first moment endpoint")
    check(3+3*d-3*k == F(10, 3) == F(2, 3)+8*F(1, 3), "terminal cells")
    check(theta == F(8429, 21780) and 4*theta < F(7, 4), "sampling")
    for J in (1, 2, 7, 43, 1024):
        for i in range(1, J+1):
            t, u = F(i, 3*J), k*i/J
            first = 3+3*d+t-k*(i-1)/J
            check(first <= z+k/J, "accumulated first moments")
            check(4+2*u-t <= z, "equal bases")
            check(max(4-4*u, 4-t-2*u) <= 4-2*t, "exceptional factors")
            check(3+2*d-2*u <= 3+3*d-3*u, "refinement wall")
    print("Z =", z, "theta =", theta, float(theta))
    H, out = F(0), []
    for j in range(1, 5):
        H += F(1, j)
        out.append(F(7, 11)+1/H+(1-1/(j*H)))
    check(out == [F(18, 11), F(65, 33), F(2), F(549, 275)], "weighted terms")
    energy = max(out)+F(2, 11)
    check(energy == F(24, 11) and 4-energy == F(20, 11), "signature counts")
    print("Three-pivot exponents", *out)


def diameter2(a, b, x):
    u, v, w = [(i[0]-j[0], i[1]-j[1]) for i, j in [(a, x), (b, x), (a, b)]]
    norm = lambda z: z[0]**2+z[1]**2
    return norm(u)*norm(v)*norm(w)/(u[0]*v[1]-u[1]*v[0])**2


def test(m):
    labels = [sgn*i for i in range(2, m+2) for sgn in (1, -1)]
    pts = {i: (F(i), F(1, i)) for i in labels}
    pairs = list(combinations(labels, 2))
    values = {}
    for a, b in pairs:
        for x in labels:
            if x in (a, b):
                continue
            r = diameter2(pts[a], pts[b], pts[x])
            p, q = (a*b)**2, a*a+b*b
            check(r == (1+F(1, p))*(F(1, x*x)+q+p*x*x), "diameter")
            values[x, (a, b)] = r
    excess = peak = equal = 0
    for x, y in pairs:
        counts = Counter((values[x, e], values[y, e]) for e in pairs
                         if x not in e and y not in e)
        for (r, s), count in counts.items():
            if r == s:
                equal += 2*count
                continue
            peak = max(peak, count)
            excess += 2*max(count-3, 0)
    check(peak == 4, "cutoff at four bases")
    check(excess == 2*m*(m-1)*(m-2)*(m-3), "excess at U=3")
    check(equal == m*(2*m-2)*(2*m-3), "equal entries")
    print("n =", 2*m, "maximum for R != S =", peak,
          "B(U=3) =", excess, "B(U=4) = 0")


if __name__ == "__main__":
    powers()
    for size in (4, 6, 12, 16):
        test(size)
