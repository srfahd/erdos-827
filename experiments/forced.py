"""Finite checks for the fixed-cut obstruction. Python 3 standard library.

The test uses two artificial old phases with only four angular indices.
The final asymptotic capacity and chamber bounds rely on the proof.
"""
from collections import Counter
from fractions import Fraction as R
from itertools import combinations, product


def ranks(w):
    labels = list(product(range(w), repeat=2))
    ix = {p: i for i, p in enumerate(sorted(labels, key=lambda a: (a[0], -a[1])))}
    iy = {p: i for i, p in enumerate(sorted(labels, key=lambda a: (a[1], a[0])))}
    return sorted((ix[a], iy[a]) for a in labels)


def colours():
    pts = ranks(4)
    independent = [0, 0]
    for mask in range(1, 1 << len(pts)):
        ys = [y for x, y in pts if mask >> x & 1]
        red = sum(y < z for y, z in combinations(ys, 2))
        blue = len(ys)*(len(ys)-1)//2 - red
        for i, e in enumerate((red, blue)):
            if not e:
                independent[i] = max(independent[i], len(ys))
        if red and blue:
            continue
        assert len(ys) <= 8
    print("Independence numbers on the two colours", independent)


def clocks():
    M, U, L = 16, 2, 2
    pts = ranks(4)
    B = [M**(10*i) for i in range(L)]
    ratio = M**20 * B[-1]**3
    T = [2*ratio**(j+1) for j in range(U*L)]
    T[-1] *= 2
    A = [M**100 * T[-1], M**120 * T[-1]**3]
    assert A[0]*M**10*T[-1] < R(A[1], M**3)
    for left, right in zip(T, T[1:]):
        assert M**7 * left < R(right, M**6*B[-1]**3)
    old, late = Counter(), Counter()
    cube = 0
    for i, a in enumerate(A):
        for j, b in enumerate(B):
            for h, t in enumerate(T):
                for (x,y), (u,v) in combinations(pts,2):
                    s = R(a*b*(v-y), u-x)
                    C = R(M*a**3*t, u-x)
                    assert R(a*b, 2*M) < abs(s) < 2*M*a*b
                    assert R(a**3*t, 2) < C < 2*M*a**3*t
                    assert R(t, M**6*B[-1]**3) < C/abs(s)**3 < M**7*t
                    for law in ("uniform", "residue"):
                        if s > 0:
                            old[law, "red", i, h//L] += 1
                            late[law, "red", i, j, h//L, h%L] += 1
                            continue
                        for z in range(U):
                            if law == "residue" and h % U != z:
                                continue
                            weight = R(1,U) if law == "uniform" else R(1)
                            lo, hi = R(a,M**3), a*M**10*T[-1]
                            r = 1+R(2*z+1, 2*U)
                            alpha = -s
                            upper = ((hi-alpha)*lo**3 + (alpha-lo)*hi**3)/(hi-lo)
                            assert lo < alpha < hi and alpha**3 < C/r < upper
                            cube += 1
                            old[law, "blue", i, z] += weight
                            late[law, "blue", i, j, z, h//U] += weight
    for law, colour in product(("uniform", "residue"), ("red", "blue")):
        for counter, count in ((old,U**2), (late,U**2*L**2)):
            values = [v for k, v in counter.items() if k[:2] == (law, colour)]
            assert len(values) == count and len(set(values)) == 1
        print(law, colour, count, "velocity histories of mass", values[0])
    print("Exact clock moment brackets", cube)


if __name__ == "__main__":
    d = R(66,205) - R(1,10**6)
    assert (1-R(9,10)**7)*d/3 > R(55,1000)
    assert R(9,10)**7*d/30 > R(5,1000)
    colours()
    clocks()
