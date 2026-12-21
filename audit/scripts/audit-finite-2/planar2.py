#!/usr/bin/env python3
"""Second referee: witnesses and radii of the projected cubes (cubes67.md section 4).
Independent of experiments/cubes67.py: radii via R^2 = |a|^2|b|^2|c|^2 / (4 cross^2)."""
from fractions import Fraction
from itertools import combinations
import re, sys

MD = sys.argv[1]
text = open(MD).read()
# parse witnesses and matrix from the note itself
m = re.search(r"```text\nQ6\s+([\d ]+)\nQ7\s+([\d ]+)\n\s+([\d ]+)\n```", text)
W6 = list(map(int, m.group(1).split()))
W7 = list(map(int, (m.group(2) + " " + m.group(3)).split()))
rows = re.search(r"\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}", text, re.S).group(1)
r1, r2 = [list(map(int, r.replace("&", " ").split())) for r in rows.strip().split("\\\\")]
COL = list(zip(r1, r2))
print("columns", COL)
assert len(W6) == 15 and len(W7) == 24 and len(COL) == 7
assert len(set(W6)) == 15 and len(set(W7)) == 24 and max(W6) < 64 and max(W7) < 128


def vec(x, d):
    return tuple((x >> i) & 1 for i in range(d))


def sidon(S, d):
    sums = {}
    for a in S:
        for b in S:
            if a <= b:
                s = tuple(i + j for i, j in zip(vec(a, d), vec(b, d)))
                if s in sums:
                    return False
                sums[s] = (a, b)
    return len(sums)


print("witness pair sums incl. doubles:", sidon(W6, 6), sidon(W7, 7))
assert sidon(W6, 6) == 120 and sidon(W7, 7) == 300


def proj(x):
    return (sum(COL[i][0] for i in range(7) if x >> i & 1), sum(COL[i][1] for i in range(7) if x >> i & 1))


def r2(p, q, r):
    ax, ay = q[0] - p[0], q[1] - p[1]
    bx, by = r[0] - p[0], r[1] - p[1]
    cx, cy = r[0] - q[0], r[1] - q[1]
    cr = ax * by - ay * bx
    assert cr != 0
    return Fraction((ax * ax + ay * ay) * (bx * bx + by * by) * (cx * cx + cy * cy), 4 * cr * cr)


for d, W in ((6, W6), (7, W7)):
    P = [proj(x) for x in range(1 << d)]
    assert len(set(P)) == len(P)
    radii = {}
    for i, j, k in combinations(range(1 << d), 3):
        radii.setdefault(r2(P[i], P[j], P[k]), []).append((i, j, k))
    wr = {r2(P[i], P[j], P[k]) for i, j, k in combinations(W, 3)}
    n = len(W)
    print(f"Q{d}: triangles {sum(map(len, radii.values()))} distinct radii {len(radii)} | witness size {n} "
          f"triangles {n*(n-1)*(n-2)//6} distinct witness radii {len(wr)}")
    assert len(wr) == n * (n - 1) * (n - 2) // 6
    # every non-Sidon 4-subset really gives two equal radii in the plane (spot check on all parallelograms)
    par = 0
    T = [sum(((x >> i) & 1) * 3 ** i for i in range(d)) for x in range(1 << d)]
    bysum = {}
    for a, b in combinations(range(1 << d), 2):
        bysum.setdefault(T[a] + T[b], []).append((a, b))
    for s, lst in bysum.items():
        for (a, b), (c, e) in combinations(lst, 2):
            par += 1
            assert len({a, b, c, e}) == 4
            assert r2(P[a], P[b], P[c]) == r2(P[a], P[b], P[e])
            assert r2(P[c], P[e], P[a]) == r2(P[c], P[e], P[b])
    print(f"   parallelograms upstairs {par}: both diagonal pairs of triangles have equal radii in the plane")
