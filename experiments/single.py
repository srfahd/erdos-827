"""Finite checks for single.md, with no numerical tolerances."""
from fractions import Fraction


def sample_counts():
    # Three first labels and four possible fixed endpoint pairs.
    for table in range(1 << 12):
        rows = [table >> (4*i) & 15 for i in range(3)]
        sizes = [bin(r).count("1") for r in rows]
        vs = [sum(k for r, k in zip(rows, sizes) if r >> j & 1)
              for j in range(4)]
        assert sum(vs) == sum(k*k for k in sizes)
        assert Fraction(sum(vs), 48) >= Fraction(sum(sizes), 12)**2
        pairs = sum(k*k for k in vs)
        assert Fraction(pairs, 4*12*12) >= Fraction(sum(sizes), 12)**4
    return 1 << 12


def tangent():
    # z=0 and x=1 meet the sphere in one point. Move x inward
    # by order delta^(2K+2), using a rational circle parameter.
    total = 0
    for k in range(1, 21):
        for j in (2, 4, 8, 16, 32, 64):
            delta = Fraction(1, 2**j)
            w = delta**(k+1)
            x, y = (1-w*w)/(1+w*w), 2*w/(1+w*w)
            assert x*x+y*y == 1
            assert w*w <= 1-x <= 2*w*w
            assert w*w <= (x-1)**2+y*y <= 4*w*w < delta**(2*k)
            # Width of order delta^2 need not suffice at tangency.
            if k >= 2:
                assert 4*delta**2/(1+delta**2) > delta**(2*k)
            total += 1
    return total


def tree():
    # The largest descendant sum uses the last child throughout.
    total = 0
    for depth in range(2, 10):
        b = depth**2
        n = b**depth
        tail = 0
        for level in reversed(range(depth-1)):
            for child in range(1, b+1):
                jump = n**((depth-level-1)*b+child)
                assert (jump+tail)*(n-1) <= jump*n
                assert jump+tail <= 2*jump
                total += 1
            tail += jump
    return total


if __name__ == "__main__":
    print("Sample tables", sample_counts())
    print("Tangent tests", tangent())
    print("Scale comparisons", tree())
