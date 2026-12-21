#!/usr/bin/env python3
"""Which branch of neighbors.md Theorem 1 (K=1: no coefficient partition, or K>1: uses (2)) is used
by each application in thresholds.md?  Exact exponents (base n)."""
from fractions import Fraction as Fr

def TK(s, r, w):
    """exponents of T and K for r = n^r, w = n^w following neighbors.md section 4"""
    T = max(Fr(0), (2*r-w)/3, (6*r-2*w)/11, (s*r-w)*Fr(6, 17*s-18))
    K = max(Fr(0), (w-3*T)/s)
    which = [Fr(0), (2*r-w)/3, (6*r-2*w)/11, (s*r-w)*Fr(6, 17*s-18)].index(T)
    return T, K, which

d = Fr(71, 225); W = 4-4*d; u0 = Fr(59, 225)
print("application | s | log r | log w | log T | log K | dominant entry of T (3 = last)")
# overlap
print("overlap sextics", 8, 1, W-d, *TK(8, Fr(1), W-d))
# labels at the three vertices of the schedule triangle
for (x, y) in [(Fr(0), Fr(0)), (d/3, Fr(0)), (d/3, d/3)]:
    h = x-y; e = -y/2+(x-d/3)/6
    r = 1-h; w = W+e-7*h
    print("label x,y=(%s,%s)" % (x, y), 8, r, w, *TK(8, r, w))
# lower-degree classes at the cutoff and at a larger richness
for (s, j) in [(7, 0), (6, 1), (5, 2)]:
    for u in (u0, Fr(1, 2)):
        w = s-Fr(17*s-18, 6)*u            # number of u-rich curves allowed by the last term
        if w <= 0:
            continue
        T, K, which = TK(s, Fr(1), w)
        print("lower degree (s,j)=(%d,%d), u=n^%s" % (s, j, u), s, 1, w, T, K, which, "(T equals the richness: %s)" % (T == u))
