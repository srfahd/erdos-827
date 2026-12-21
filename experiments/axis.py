"""Exact finite illustrations for notes/axis.md. Python 3 standard library.

These check chosen coordinates, not the uniform frame or projection bounds.
"""
from fractions import Fraction as Q
from itertools import combinations, product


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def cross(x, y):
    return tuple(x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3))


def prefix_test():
    # A flat template whose direction alternates between the two axes.
    words = list(product(range(3), repeat=4))
    r = Q(1, 1000000)
    L = {}
    for word in words:
        x = 1+sum(word[i]*r**(i+1) for i in (0, 2))
        y = Q(1, 4)+sum(word[i]*r**(i+1) for i in (1, 3))
        L[word] = (x, y, x*x+y*y)
    b1, b2 = [tuple(Q(t, 3) for t in row) for row in ((2, 2, 1), (2, -1, -2))]
    b3 = cross(b1, b2)
    assert dot(b1, b2) == 0 and all(dot(b, b) == 1 for b in (b1, b2, b3))
    # F has columns (1,0,1), (0,1,3), (0,0,1).
    assert dot(b3, (-1, -3, 1)) != 0
    assert min(dot(b1, v) for v in L.values()) > 1
    U = {w: dot(b2, v)/dot(b1, v) for w, v in L.items()}
    ratios = []
    for w, z in combinations(words, 2):
        j = next(i for i in range(len(w)) if w[i] != z[i])
        ratio = abs(U[w]-U[z])/r**(j+1)
        assert Q(1, 100) < ratio < 10
        assert (U[z]-U[w])*dot(b1, L[w])*dot(b1, L[z]) == dot(b3, cross(L[w], L[z]))
        ratios.append(ratio)
    print("Exact shell comparisons:", len(ratios))


def vertical_test():
    # Repeated horizontal words, vertical gaps one, unit rows (3,4)/5
    # and (4,-3)/5. Each fiber can contain at most one copy per word.
    points = [(10000*i+24*j, v) for i, j in product(range(3), repeat=2)
              for v in range(-60, 61)]
    for a, b in ((3, 4), (4, -3)):
        fibers = {}
        for u, v in points:
            key = a*u+b*v
            assert u not in fibers.setdefault(key, set())
            fibers[key].add(u)
        assert max(map(len, fibers.values())) >= 2
    print("Repeated-word points:", len(points))


if __name__ == "__main__":
    prefix_test()
    vertical_test()
