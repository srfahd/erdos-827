"""Referee: larger independent exact checks of selected report numbers (n=300..400)."""
import sys, time, random, itertools
from fractions import Fraction as Fr
sys.path.insert(0, "scratch/referee-anclada")
from check_families import stats_int, hyp, shell, proj, GEN4, GEN3


def random_int(n, box=10**6, seed=0):
    rnd = random.Random(seed)
    s = set()
    while len(s) < n:
        s.add((rnd.randint(-box, box), rnd.randint(-box, box)))
    return sorted(s)


jobs = {
    "parabola300": ("parabola n=300 [report: PE=13365334 E4u=0 E5u=17 Q=4455378]", [(Fr(k), Fr(k*k)) for k in range(1, 301)]),
    "random300": ("random_int n=300 [report: PE=13365300 E4u=0 E5u=0 Q=4455100]", random_int(300)),
    "shell33": ("shell Z^4 N=33 proj n=384 [report: PE=29283456 E4u=596352 E5u=0 Q=25211136]", proj(shell(4, 33), GEN4)),
    "shell594": ("shell Z^3 N=594 proj n=384 [report: PE=28445952 E4u=177600 E5u=0 Q=19244288]", proj(shell(3, 594), GEN3)),
    "hyp400": ("hyp antipodal t=+-2^k k<=200 n=400 [report: PE=126484400 E4u=31601200 E5u=15760800 Q=84216800]", hyp([Fr(2)**k for k in range(1, 201)])),
    "hypint400": ("hyp antipodal t=+-(2..201) n=400 [report: same]", hyp(range(2, 202))),
}
for key in sys.argv[1:]:
    name, pts = jobs[key]
    pts = list(dict.fromkeys(pts))
    t0 = time.time()
    s = stats_int(pts)
    print(name); print("   ", s, "[%.1fs]" % (time.time()-t0), flush=True)
