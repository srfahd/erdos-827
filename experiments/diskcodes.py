"""Exact finite checks for notes/diskcodes.md. Standard library only."""
from fractions import Fraction
from itertools import product


def rank_cuts():
    # Fixed endpoints (-1,0),(1,0). The witness (0,y) gives
    # X^2 + Y^2 - 1 - 4*lambda*Y < 0 for membership.
    ys = [-5, -4, -3, -2, 2, 3, 4, 5]
    lam = [Fraction(y*y-1, 4*y) for y in ys]
    assert all(a < b for a, b in zip(lam, lam[1:]))
    disks = [sum((int(y*y-1-4*w*y < 0) << i)
                 for i, w in enumerate(lam)) for y in ys]
    checks = 0
    for blocks in product((0, 1), repeat=7):
        code = [sum(blocks[:i]) for i in range(8)]
        cuts = [0] + [i+1 for i, b in enumerate(blocks) if b]
        for mask in range(1, 256):
            row = [i for i in range(8) if mask >> i & 1]
            for a in row:
                least = min(1 + min(sum((i-cut) % 8 < (a-cut) % 8 for i in row),
                                    sum((i-cut) % 8 > (a-cut) % 8 for i in row))
                            for cut in cuts)
                for c in range(8):
                    if code[c] == code[a]:
                        continue
                    s = bin((disks[a] ^ disks[c]) & mask).count("1")
                    assert least <= s+2
                    checks += 1
    return checks


def mul(a, b):
    return tuple(sum(a[i] * b[j-i] for i in range(j+1))
                 for j in range(len(a)))


def div(a, b):
    out = []
    for j in range(len(a)):
        out.append(Fraction(a[j]-sum(b[i]*out[j-i] for i in range(1, j+1)), b[0]))
    assert mul(b, out) == tuple(a)
    return tuple(out)


def quotient_codes():
    polys = list(product((-1, 0, 1), repeat=4))
    representatives = {}
    for u, v in product(polys, repeat=2):
        if v[0]:
            representatives.setdefault(div(u, v), (u, v))
    images = set()
    for u, v in representatives.values():
        for tail in product((0, 1), repeat=3):
            w = (1,) + tail
            pair = (mul(u, w), mul(v, w))
            assert pair not in images
            images.add(pair)
    return len(representatives), len(images)


def two_rows():
    # Rows (1,0),(0,1) and (1,0),(0,-1). Denominators
    # and Jacobian are units at the origin.
    axis = [(0,) + t for t in product((-1, 0, 1), repeat=3)]
    def code(x, y, sign):
        norm = [a+b for a, b in zip(mul(x, x), mul(y, y))]
        num = [a-b-sign*c for a, b, c in zip(norm, x, y)]
        den = [-2*(b+sign*a) for a, b in zip(x, y)]
        den[0] += 2*sign
        return div(num, den)
    seen = set()
    for x, y in product(axis, repeat=2):
        seen.add((code(x, y, 1), code(x, y, -1)))
    assert len(seen) == len(axis)**2
    return len(seen)


if __name__ == "__main__":
    print("Distinct quotient codes and disjoint images", quotient_codes())
    print("Recovered by two rows", two_rows())
    print("Sampled rank comparisons", rank_cuts())
