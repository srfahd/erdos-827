import sys
sys.path.insert(0, "scratch/referee-anclada")
from ref_lib import *
from math import comb


def hyp(m, q=Fr(2)):
    pts = []
    for k in range(1, m+1):
        t = Fr(q)**k
        pts.append((t, 1/t)); pts.append((-t, -1/t))
    return pts


for n in range(6, 34, 2):
    m = n//2
    pts = hyp(m)
    gp = general_position(pts) if n <= 26 else ("skipped",)
    s = stats(pts)
    f_e5 = n*(n-2)*(n-4)//4
    f_pe = n*(m-1)*(4*n-11)
    f_Q = 64*comb(m, 3) + 4*m*(m-1)
    ok2 = (9*s["Q"] <= n*s["PE"]) and (s["PE"] <= 2*s["Q"] + comb(n, 3))
    print(n, "GP", gp[0], "E5u", s["E5u"], f_e5, s["E5u"] == f_e5, "PE", s["PE"], f_pe, s["PE"] == f_pe,
          "Q", s["Q"], f_Q, s["Q"] == f_Q, "hist", s["hist"], "ineq", ok2, flush=True)
