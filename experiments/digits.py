#!/usr/bin/env python3
"""Exhaustive finite test of the odd-digit pivot in notes/digits.md."""
from collections import Counter
from itertools import combinations, product
from random import Random

if __package__:
    from . import cube
else:
    import cube


def main():
    # Variant with horizontal weights r^((3d+1)i) and vertical r^j.
    # All coordinates are multiplied by scale and s = r^d/4.
    d, q = 3, 128
    inv, scale = 4*q**d, q**48
    check = cube.check
    words = list(product((0, 1), repeat=d))
    weights = [scale//q**((3*d+1)*i) for i in range(1, d+1)]
    check(weights[0]*inv**3 <= scale, "Small first horizontal step")
    rng = Random(827)
    pts, digits = [], []
    for u, v in product(words, repeat=2):
        digits.append(u)
        x = sum(b*w for b, w in zip(u, weights))
        y = sum(b*(scale//q**i) for i, b in enumerate(v, 1))
        pts.append((x+rng.randrange(q**4), y+rng.randrange(q**4)))
    cube.certify_position(pts)
    ys = sorted(p[1] for p in pts)
    check(all((y-x)*inv > scale for x, y in zip(ys, ys[8:])), "Window")
    for i, j in combinations(range(len(pts)), 2):
        for k, w in enumerate(weights):
            diff = digits[i][k]-digits[j][k]
            check(abs(pts[i][0]-pts[j][0]-diff*w)*inv**3 <= w, "Digit error")
            if diff:
                break
    counts = Counter()
    for tri in combinations(range(len(pts)), 3):
        if len({digits[i] for i in tri}) < 3:
            continue
        if any(abs(pts[i][1]-pts[j][1])*inv <= scale
               for i, j in combinations(tri, 2)):
            continue
        k = next(k for k in range(d) if len({digits[i][k] for i in tri}) > 1)
        bits = [digits[i][k] for i in tri]
        i, j, l = sorted(tri, key=lambda a: bits.count(digits[a][k]))
        a, b, c = pts[i], pts[j], pts[l]
        value = (a[1]-b[1])*(a[1]-c[1])
        target = 4*cube.radius2(a, b, c)*weights[k]**2
        check(abs(value**2-target)*inv**2 <= 16*target, "Squared product")
        counts[k+1] += 1
    # Distinct words rule out first separating only at the very last bit.
    check(set(counts) == {1, 2}, "Missing digit cases")
    print("Odd-digit witnesses by first differing position", dict(counts))


if __name__ == "__main__":
    main()
