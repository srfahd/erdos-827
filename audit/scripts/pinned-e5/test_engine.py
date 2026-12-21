import random, sys
from fractions import Fraction as Fr
from e5lib import *

random.seed(1)
def hyp(m, q=Fr(2)):
    pts=[]
    for k in range(1,m+1):
        t=q**k
        pts.append((t,1/t)); pts.append((-t,-1/t))
    return pts

tests = {
 "random20": [(random.randint(-50,50), random.randint(-50,50)) for _ in range(20)],
 "grid-ish": [(i, (i*i*7+3*i) % 31) for i in range(22)],
 "hyp q=2 m=10": hyp(10),
 "hyp q=3/2 m=9": hyp(9, Fr(3,2)),
 "parabola 16": [(k,k*k) for k in range(1,17)],
}
for name, pts in tests.items():
    pts=list(dict.fromkeys(pts))
    d=analyze(pts)
    b=brute(pts)
    gp=general_position_exact(pts)
    ok = all(d[k]==b[k] for k in b)
    print(name, "n=%d"%len(pts), "engine==brute:", ok, "GP exact:", gp[0], "GP engine:", d["general_position"], "agree2p:", d["two_prime_agree"])
    print("   ", {k:d[k] for k in ["PE","E4u","E5u","Q","distinct_radii","max_class","collinear_triples_x3","concyclic_flags"]}, b)
