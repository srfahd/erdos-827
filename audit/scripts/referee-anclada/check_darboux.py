"""Referee: numeric test of the Poncelet-Darboux statement used for N=5:
pentagon circumscribed about the unit circle K1, C = conic through its vertices, K' = conic tangent to the 5 diagonals.
Claim: K' lies in the (point-)pencil spanned by C and K1."""
import random
from mpmath import mp, mpf, cos, sin, matrix, svd_r, pi

mp.dps = 40
rnd = random.Random(7)


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def conic_through(pts):          # 5 homogeneous points -> symmetric 3x3 matrix (nullspace of the 5x6 system)
    M = matrix(5, 6)
    for i, (x, y, z) in enumerate(pts):
        row = [x*x, y*y, z*z, x*y, x*z, y*z]
        for j in range(6): M[i, j] = row[j]
    U, S, V = svd_r(M, full_matrices=True)
    c = [V[5, j] for j in range(6)]
    return matrix([[c[0], c[3]/2, c[4]/2], [c[3]/2, c[1], c[5]/2], [c[4]/2, c[5]/2, c[2]]])


def vec(A): return [A[0, 0], A[1, 1], A[2, 2], A[0, 1], A[0, 2], A[1, 2]]


for trial in range(6):
    phi = sorted(mpf(rnd.uniform(0, 6.283185307)) for _ in range(5))
    lines = [(cos(a), sin(a), mpf(-1)) for a in phi]
    P = [cross(lines[i], lines[(i+1) % 5]) for i in range(5)]
    C = conic_through(P)
    diags = [cross(P[i], P[(i+2) % 5]) for i in range(5)]
    Kdual = conic_through(diags)
    Kp = Kdual**-1                       # point conic of K' (up to scale)
    K1 = matrix([[1, 0, 0], [0, 1, 0], [0, 0, -1]])
    M = matrix([vec(C), vec(K1), vec(Kp)])
    S = svd_r(M, compute_uv=False)
    # also: is K' a circle centred at O?  (then entries [0,1],[0,2],[1,2] vanish and [0,0]=[1,1])
    print("trial %d singular values of [C;K1;K'] = %s  -> rank 2 iff last ~ 0" % (trial, [mp.nstr(s, 5) for s in S]))
