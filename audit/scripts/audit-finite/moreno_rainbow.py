#!/usr/bin/env python3
"""Referee check: rainbow 15-subsets of the 56-point configuration (exact Fractions), and a pure-Python
re-check of general position by the 4x4 'circle' determinant with rows (1, x, y, x^2+y^2)."""
from fractions import Fraction
from itertools import combinations

COL = [(-270, 692), (-427, 0), (250, -906), (77, 6), (761, 753), (-23, 643), (842, -827), (-186, -191)]
edges = list(combinations(range(8), 2))
name = {}
P = []
for sgn in (1, -1):
    for e in edges:
        w = [sgn * (4 * (k in e) - 1) for k in range(8)]
        P.append((sum(w[k] * COL[k][0] for k in range(8)), sum(w[k] * COL[k][1] for k in range(8))))
        name[("+" if sgn == 1 else "-") + "%d%d" % e] = len(P) - 1
assert len(set(P)) == 56


def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


# general position via the lifted determinant (independent formula from the C++ check)
for i, j, k in combinations(range(56), 3):
    assert det3([[1, P[i][0], P[i][1]], [1, P[j][0], P[j][1]], [1, P[k][0], P[k][1]]]) != 0
cnt = 0
for q in combinations(range(56), 4):
    rows = [[1, P[i][0], P[i][1], P[i][0] ** 2 + P[i][1] ** 2] for i in q]
    # expand along first column after subtracting the first row
    r = [[rows[a][c] - rows[0][c] for c in (1, 2, 3)] for a in (1, 2, 3)]
    assert det3(r) != 0
    cnt += 1
print("general position re-checked with the lifted determinant:", cnt, "quadruples")


def r2(i, j, k):
    ax, ay = P[j][0] - P[i][0], P[j][1] - P[i][1]
    bx, by = P[k][0] - P[i][0], P[k][1] - P[i][1]
    cx, cy = P[k][0] - P[j][0], P[k][1] - P[j][1]
    cr = ax * by - ay * bx
    return Fraction((ax * ax + ay * ay) * (bx * bx + by * by) * (cx * cx + cy * cy), 4 * cr * cr)


def rainbow(names):
    idx = [name[s] for s in names]
    rad = {}
    for t in combinations(idx, 3):
        v = r2(*t)
        if v in rad:
            return False, (t, rad[v])
        rad[v] = t
    return True, len(rad)


note = "+01 +02 +03 +12 +14 +25 +36 +37 +46 +57 -67 -27 -13 -04 -01".split()
mine1 = "+01,+02,+03,+04,+12,+15,+16,+34,+37,+56,+57,-03,-06,-14,-25".split(",")
mine2 = "+01,+02,+03,+07,+12,+14,+15,+36,+37,+45,+46,-03,-05,-16,-24".split(",")
for lab, s in [("note's witness", note), ("referee search witness 1", mine1), ("referee search witness 2", mine2)]:
    print(lab, len(s), "points ->", rainbow(s))
# how many distinct radii overall, and are all coincidences explained by parallelograms/translations?
allr = {}
for t in combinations(range(56), 3):
    allr.setdefault(r2(*t), []).append(t)
print("distinct squared radii among all 27720 triangles:", len(allr))
