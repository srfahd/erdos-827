#!/usr/bin/env python3
"""Referee's from-scratch exact check of the planar projections of Q6 and Q7 (cubes67.md, section 4).

Everything is integer / Fraction arithmetic.  Checks:
  1. the 2^d projected points are distinct, no three collinear, no four concyclic
     (direct 3x3 in-circle determinant for every 4-subset; no circle hashing);
  2. the displayed witnesses are Sidon in Z^d (pair sums with doubles) and
     their projected triangles have pairwise distinct squared circumradii;
  3. every parallelogram of the cube (x+w=y+z, four distinct vertices) gives
     two pairs of triangles with exactly equal squared circumradius in the plane,
     and its four image points are a genuine (non-degenerate) parallelogram;
  4. statistics: number of distinct squared radii.
"""
from fractions import Fraction
from itertools import combinations
import sys, time

M = ((3869, -23087, 78139, 1931, 87067, 17419, -12647),
     (6503, 98479, 21983, -54973, -27611, 51071, -86257))
W6 = (54, 10, 44, 26, 63, 22, 36, 29, 25, 7, 48, 5, 41, 35, 49)
W7 = (0, 1, 6, 10, 21, 23, 24, 36, 43, 45, 51, 58, 61, 62,
      71, 79, 80, 91, 92, 102, 105, 108, 112, 115)


def bits(x, d):
    return tuple((x >> i) & 1 for i in range(d))


def proj(x, d):
    b = bits(x, d)
    return (sum(M[0][i] * b[i] for i in range(d)), sum(M[1][i] * b[i] for i in range(d)))


def r2(p, q, r):
    """squared circumradius as a Fraction: |pq|^2 |pr|^2 |qr|^2 / (4 * (2*area)^2)."""
    ax, ay = q[0] - p[0], q[1] - p[1]
    bx, by = r[0] - p[0], r[1] - p[1]
    cx, cy = r[0] - q[0], r[1] - q[1]
    cr = ax * by - ay * bx
    assert cr != 0
    return Fraction((ax * ax + ay * ay) * (bx * bx + by * by) * (cx * cx + cy * cy), 4 * cr * cr)


def general_position(pts):
    n = len(pts)
    assert len(set(pts)) == n
    ntri = nquad = 0
    for i in range(n):
        xi, yi = pts[i]
        rel = [(x - xi, y - yi, (x - xi) ** 2 + (y - yi) ** 2) for (x, y) in pts]
        for j in range(i + 1, n):
            a, b, f1 = rel[j]
            for k in range(j + 1, n):
                c, e, f2 = rel[k]
                m3 = a * e - b * c
                if m3 == 0:
                    return False, ("collinear", i, j, k)
                ntri += 1
                m1 = b * f2 - e * f1
                m2 = a * f2 - c * f1
                for l in range(k + 1, n):
                    g, h, f3 = rel[l]
                    if g * m1 - h * m2 + f3 * m3 == 0:
                        return False, ("concyclic", i, j, k, l)
                nquad += n - 1 - k
    return True, (ntri, nquad)


def check(d, witness):
    t0 = time.time()
    n = 2 ** d
    pts = [proj(x, d) for x in range(n)]
    ok, info = general_position(pts)
    assert ok, info
    print(f"Q{d}: {n} points distinct; {info[0]} triples non-collinear; {info[1]} quadruples non-concyclic "
          f"[{time.time()-t0:.1f}s]")
    # witness Sidon upstairs
    sums = {}
    for a in witness:
        for b in witness:
            if a <= b:
                s = tuple(u + v for u, v in zip(bits(a, d), bits(b, d)))
                assert s not in sums, ("witness not Sidon", a, b, sums[s])
                sums[s] = (a, b)
    assert len(sums) == len(witness) * (len(witness) + 1) // 2
    # witness rainbow in the plane
    rad = {}
    for t in combinations(sorted(witness), 3):
        v = r2(*(pts[x] for x in t))
        assert v not in rad, ("witness not rainbow", t, rad[v])
        rad[v] = t
    print(f"Q{d}: witness of size {len(witness)} is Sidon ({len(sums)} sums) and rainbow ({len(rad)} distinct R^2)")
    # all parallelograms: x + w = y + z
    bysum = {}
    for x in range(n):
        bx = bits(x, d)
        for w in range(x + 1, n):
            s = tuple(u + v for u, v in zip(bx, bits(w, d)))
            bysum.setdefault(s, []).append((x, w))
    npar = 0
    for s, prs in bysum.items():
        for (x, w), (y, z) in combinations(prs, 2):
            assert len({x, w, y, z}) == 4
            npar += 1
            px, pw, py, pz = pts[x], pts[w], pts[y], pts[z]
            # same midpoint in the plane, 4 distinct points, non-degenerate
            assert px[0] + pw[0] == py[0] + pz[0] and px[1] + pw[1] == py[1] + pz[1]
            # triangles sharing the diagonal xw
            assert r2(px, py, pw) == r2(px, pz, pw)
            # triangles sharing the diagonal yz
            assert r2(py, px, pz) == r2(py, pw, pz)
    # doubles never coincide with a sum of two distinct vertices (no three collinear upstairs)
    for x in range(n):
        s = tuple(2 * u for u in bits(x, d))
        assert s not in bysum
    print(f"Q{d}: {len(bysum)} distinct pair sums of distinct vertices, {npar} parallelograms, "
          f"each gives two pairs of equal-radius triangles")
    # number of distinct radii overall
    allr = {}
    for t in combinations(range(n), 3):
        allr.setdefault(r2(pts[t[0]], pts[t[1]], pts[t[2]]), []).append(t)
    print(f"Q{d}: {len(allr)} distinct squared radii among {n*(n-1)*(n-2)//6} triangles")
    # are all radius coincidences explained by translations / half-turns upstairs?
    unexplained = 0
    for v, ts in allr.items():
        if len(ts) < 2:
            continue
        # shape key: multiset of difference vectors up to sign (translation/half-turn class)
        keys = set()
        for t in ts:
            b = [bits(x, d) for x in t]
            difs = []
            for i in range(3):
                for j in range(3):
                    if i != j:
                        difs.append(tuple(p - q for p, q in zip(b[i], b[j])))
            keys.add(tuple(sorted(difs)))
        if len(keys) > 1:
            unexplained += 1
    print(f"Q{d}: radius classes not explained by a translation or half-turn upstairs: {unexplained}")
    return pts


if __name__ == "__main__":
    check(6, W6)
    check(7, W7)
