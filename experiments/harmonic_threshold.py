"""Exact finite checks for marked-jets and harmonic incidence/threshold.

The functions below audit the separator encoding, variation count and
exponent algebra. They do not prove compactness or the incidence theorem.
"""
from fractions import Fraction as F
from itertools import product


def check(ok, where):
    if not ok:
        raise ArithmeticError(where)


def separator_table(n):
    # Even atoms represent open gaps, odd atoms individual marks.
    table = {}
    def split(lo, hi, depth):
        if hi-lo == 1:
            return
        mid = (lo+hi)//2
        boundary = mid if mid % 2 else mid-1
        for atom in range(lo, hi):
            table[atom, depth] = (boundary, atom < mid)
        split(lo, mid, depth+1)
        split(mid, hi, depth+1)
    split(0, 2*n+1, 0)
    return table


def separators():
    total = 0
    for n in range(1, 101):
        tree = separator_table(n)
        for center in range(2*n+1):
            last = {}
            for mark in range(1, 2*n, 2):
                if mark == center:
                    continue
                d = 0
                while tree[mark, d] == tree[center, d]:
                    d += 1
                boundary, left = tree[mark, d]
                check(tree[center, d] == (boundary, not left), "common split")
                check(min(mark, center) <= boundary <= max(mark, center), "boundary")
                if d in last:
                    a, b = last[d]
                    check(b == boundary and a+2 == mark, "consecutive group")
                last[d] = mark, boundary
                total += 1
    print("Center and mark pairs through 100 ordered marks", total)


def changes(signs):
    return sum(a != b for a, b in zip(signs, signs[1:]))


def variations():
    # r active root exponents between two active non-roots. The parity
    # relation uses total polynomial multiplicity, including inactive roots.
    total = 0
    for r in range(13):
        for signs in product((-1, 1), repeat=r+1):
            for roots in range(r, 13):
                for flip in range(2):
                    if signs[-1] == (-1)**(roots+flip):
                        check(changes((1,)+signs) <= roots+flip, "Descartes charge")
                        total += 1
    print("Sign and multiplicity cases through order twelve", total)


def H(j):
    return sum(F(1, i) for i in range(1, j+1))


def recurrence():
    total = 0
    harmonics = [H(j) for j in range(18)]
    for s in range(2, 17):
        for q in range(16*(s+1)+1):
            # Powers of r. In this routine zero corresponds to the value 1.
            w = F(q, 16)
            terms = [F(0)] + [(j-w)/(j*harmonics[j]) for j in range(1, s+1)]
            t = max(terms)
            for j in range(1, s):
                check((terms[j+1] >= terms[j]) == (w >= j/(1+harmonics[j])), "transition")
            if w < F(1, 2):
                check(w+t >= 1, "Bezout")
                continue
            check(t <= F(1, 2), "partition scale")
            p = next((j for j in range(2, s) if w <= j*t), s)
            A = F(0)
            for j in reversed(range(2, p)):
                B = w-j*t
                M = (B-A)/(j+1)
                A += M
                check(0 <= M <= A <= B and A == B-j*M, "inductive balance")
                check(A == (1-F(j, p))*w-j*(harmonics[p]-harmonics[j])*t, "closed form")
            check(A+2-2*t <= w+t, "final block count")
            total += 1
    print("Induction parameter choices through dimension sixteen", total)


def threshold():
    a = 1/H(8)
    b = 1-a/8
    lam = a-7*(1-b)
    check((a, b, lam) == (F(280, 761), F(726, 761), F(35, 761)), "incidence")
    lower = 7/(1+H(7))
    check(lower == F(980, 503), "threshold")
    d = (a+4*b-3)/(4*b+lam/3)
    W = 4-4*d
    S = d/3
    check(d == F(2703, 8747) and a+b*W-lam*S == 3, "balance")
    check(W == F(24176, 8747) and W-7*S == F(17869, 8747), "curve range")
    check(1-S == F(7846, 8747) and lower < W-7*S and W < 8*(1-S), "joint range")
    check(W-d == F(21473, 8747) and lower < W-d < 8 and a+b*(W-d) < 3, "overlap")
    check(b/2-lam == F(328, 761) and b/6-lam == F(86, 761), "both losses")
    check(3+3*d == F(34350, 8747) and 4+3*d == F(43097, 8747), "energies")
    direct = (a+4*b-3)/(4*b)
    check(direct == F(901, 2904) and lower < 4-4*direct < 8, "one level")
    for scale, result in [(direct, F(968, 207)), (d, F(8747, 1877))]:
        M = 1-2*scale
        check(max(F(5, 2)+M, 2+2*M) < 3, "proper factors")
        gamma = 2-3*scale
        check(4*gamma < 5 and 5/gamma == result < F(2785, 593), "selection")
        print("Degree, distinct-radii exponent, selection exponent", scale, gamma, result)
    check(F(2785, 593)-F(8747, 1877) == F(40474, 1113061), "difference")


if __name__ == "__main__":
    separators()
    variations()
    recurrence()
    threshold()
