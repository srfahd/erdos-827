"""Comprobación independiente por fuerza bruta (aritmética exacta) del Teorema B:
P = {eps*(2^k, 2^-k): eps=+-1, 1<=k<=n/2}. Cuenta conflictos de 5 puntos no ordenados
{x; {a,b}, {c,d}} con R(xab)=R(xcd), a,b,c,d,x distintos, y la energía anclada PE."""
from fractions import Fraction as Fr
from itertools import combinations
from collections import defaultdict
import sys

def pts(n):
    P = []
    for k in range(1, n // 2 + 1):
        for e in (1, -1):
            P.append((Fr(e * 2 ** k), Fr(e, 2 ** k)))
    return P

def R2(a, b, c):
    # circunradio al cuadrado exacto: |ab|^2 |bc|^2 |ca|^2 / (4 * (2*area)^2)
    d = lambda p, q: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
    det = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return d(a, b) * d(b, c) * d(c, a) / (4 * det * det)

def general_position(P):
    n = len(P)
    for a, b, c in combinations(range(n), 3):
        det = (P[b][0] - P[a][0]) * (P[c][1] - P[a][1]) - (P[b][1] - P[a][1]) * (P[c][0] - P[a][0])
        if det == 0:
            return False, ("colineales", a, b, c)
    for q in combinations(range(n), 4):
        M = [[P[i][0], P[i][1], P[i][0] ** 2 + P[i][1] ** 2, Fr(1)] for i in q]
        # determinante 4x4 exacto
        def det3(m):
            return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
                    - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                    + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
        dt = Fr(0)
        for j in range(4):
            minor = [[M[i][c2] for c2 in range(4) if c2 != j] for i in range(1, 4)]
            dt += (-1) ** j * M[0][j] * det3(minor)
        if dt == 0:
            return False, ("concíclicos",) + q
    return True, None

def run(n):
    P = pts(n)
    ok, why = general_position(P)
    N = len(P)
    E5u = 0
    PE = 0
    maxclass = 0
    for x in range(N):
        cls = defaultdict(list)
        others = [i for i in range(N) if i != x]
        for a, b in combinations(others, 2):
            cls[R2(P[x], P[a], P[b])].append((a, b))
        for r, L in cls.items():
            PE += len(L) ** 2
            maxclass = max(maxclass, len(L))
            for (a, b), (c, d) in combinations(L, 2):
                if len({a, b, c, d}) == 4:
                    E5u += 1
    return ok, why, E5u, PE, maxclass

for n in [int(a) for a in sys.argv[1:]] or [6, 8, 10, 12, 14]:
    ok, why, E5u, PE, mc = run(n)
    print(f"n={n} posicion_general={ok} {why or ''} E5u={E5u} formula={n*(n-2)*(n-4)//4} "
          f"PE={PE} formulaPE={n*(n//2-1)*(4*n-11)} clase_max={mc}")
