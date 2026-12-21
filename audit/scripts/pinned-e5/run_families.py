import sys, time
from fractions import Fraction as Fr
from e5lib import analyze, fmt
import families as F

scale = sys.argv[1] if len(sys.argv) > 1 else "small"
jobs = []
if scale == "small":
    jobs = [
        ("random_int n=120", F.random_int(120)),
        ("hyp antipodal q=2 m=60", F.hyp_geo(60)),
        ("hyp antipodal q=3/2 m=60", F.hyp_geo(60, Fr(3, 2))),
        ("hyp one branch q=2 m=120", F.hyp_geo(120, antipodal=False)),
        ("hyp antipodal t=+-(2..61)", F.hyp_int(60)),
        ("hyp antipodal t=+-2^i3^j m=60", F.hyp_rank2(60)),
        ("hyp x^2-y^2=1 antipodal s=2^k m=60", F.hyp_x2y2([Fr(2) ** k for k in range(1, 61)])),
        ("parabola n=120", F.parabola(120)),
        ("cubic n=120", F.cubic(120)),
        ("ellipse n=120", F.ellipse(120)),
        ("ellipse antipodal m=60", F.ellipse(60, antipodal=True)),
        ("shell Z^3 N=101 proj", F.shell_proj(3, 101)),
        ("shell Z^4 N=9 proj", F.shell_proj(4, 9)),
        ("shell Z^4 N=9 half proj", F.shell_proj(4, 9, half=True)),
        ("spiral rank1 n=120 (+origin)", F.spiral(120)),
        ("spiral rank2 10x12 (+origin)", F.spiral2(10, 12)),
        ("mirror n=120", F.mirror(120)),
    ]
elif scale == "large":
    jobs = [
        ("random_int n=300", F.random_int(300)),
        ("hyp antipodal q=2 m=100", F.hyp_geo(100)),
        ("hyp antipodal q=2 m=150", F.hyp_geo(150)),
        ("hyp antipodal q=2 m=200", F.hyp_geo(200)),
        ("hyp antipodal t=+-(2..151)", F.hyp_int(150)),
        ("hyp antipodal t=+-(2..201)", F.hyp_int(200)),
        ("hyp antipodal t=+-2^i3^j m=150", F.hyp_rank2(150)),
        ("parabola n=300", F.parabola(300)),
        ("cubic n=300", F.cubic(300)),
        ("ellipse antipodal m=150", F.ellipse(150, antipodal=True)),
        ("shell Z^4 N=15 proj", F.shell_proj(4, 15)),
        ("shell Z^4 N=21 proj", F.shell_proj(4, 21)),
        ("shell Z^4 N=33 proj", F.shell_proj(4, 33)),
        ("shell Z^3 N=594 proj", F.shell_proj(3, 594)),
        ("spiral rank1 n=300 (+origin)", F.spiral(300)),
        ("spiral rank2 17x17 (+origin)", F.spiral2(17, 17)),
        ("mirror n=300", F.mirror(300)),
    ]
for name, pts in jobs:
    pts = list(dict.fromkeys(pts))
    t0 = time.time()
    d = analyze(pts, tag=scale)
    print("%-40s %s  [%.1fs]" % (name, fmt(d), time.time() - t0), flush=True)
