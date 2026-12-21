"""families.py -- structured point sets (exact rational coordinates) for E5 experiments."""
import random, itertools
from fractions import Fraction as Fr


def random_int(n, box=10**6, seed=0):
    rnd = random.Random(seed)
    s = set()
    while len(s) < n:
        s.add((rnd.randint(-box, box), rnd.randint(-box, box)))
    return sorted(s)


def hyp_geo(m, q=Fr(2), antipodal=True):
    """rectangular hyperbola xy=1, parameters t = +-q^k, k=1..m"""
    pts = []
    for k in range(1, m + 1):
        t = Fr(q) ** k
        pts.append((t, 1 / t))
        if antipodal:
            pts.append((-t, -1 / t))
    return pts


def hyp_params(params, antipodal=True):
    pts = []
    for t in params:
        t = Fr(t)
        pts.append((t, 1 / t))
        if antipodal:
            pts.append((-t, -1 / t))
    return pts


def hyp_int(m, start=2):
    return hyp_params(range(start, start + m))


def hyp_rank2(m):
    """parameters 2^i 3^j, smallest m values > 1"""
    vals = sorted({Fr(2) ** i * Fr(3) ** j for i in range(0, 40) for j in range(0, 40) if i + j > 0})[:m]
    return hyp_params(vals)


def hyp_x2y2(params, antipodal=True):
    """rectangular hyperbola x^2-y^2=1: ((s+1/s)/2,(s-1/s)/2)"""
    pts = []
    for s in params:
        s = Fr(s)
        p = ((s + 1 / s) / 2, (s - 1 / s) / 2)
        pts.append(p)
        if antipodal:
            pts.append((-p[0], -p[1]))
    return pts


def parabola(n):
    return [(Fr(k), Fr(k * k)) for k in range(1, n + 1)]


def cubic(n):
    return [(Fr(k), Fr(k ** 3)) for k in range(1, n + 1)]


def ellipse(m, antipodal=False, a=2, b=1, den=None):
    """rational points on x^2/a^2+y^2/b^2=1 with small positive eccentric angles (s=tan(theta/2)=k/den)"""
    den = den or 10 * m
    pts = []
    for k in range(1, m + 1):
        s = Fr(k, den)
        p = (a * (1 - s * s) / (1 + s * s), b * 2 * s / (1 + s * s))
        pts.append(p)
        if antipodal:
            pts.append((-p[0], -p[1]))
    return pts


def shell(d, N):
    rng = range(-int(N ** 0.5) - 1, int(N ** 0.5) + 2)
    return [v for v in itertools.product(rng, repeat=d) if sum(c * c for c in v) == N]


def project(vs, M):
    return [(sum(Fr(M[0][i]) * v[i] for i in range(len(v))), sum(Fr(M[1][i]) * v[i] for i in range(len(v)))) for v in vs]


GEN3 = [[Fr(1), Fr(3, 7), Fr(5, 11)], [Fr(2, 13), Fr(1), Fr(-7, 17)]]
GEN4 = [[Fr(1), Fr(3, 7), Fr(5, 11), Fr(-13, 19)], [Fr(2, 13), Fr(1), Fr(-7, 17), Fr(23, 29)]]


def shell_proj(d, N, half=False):
    vs = shell(d, N)
    if half:  # one of each antipodal pair
        vs = [v for v in vs if v > tuple(-c for c in v)]
    return project(vs, GEN3 if d == 3 else GEN4)


def spiral(n, alpha=(Fr(11, 10) * Fr(4, 5), Fr(11, 10) * Fr(3, 5)), with_origin=True):
    """{alpha^j} for a Gaussian rational alpha, optionally with the origin (centre of the spiral similarity)"""
    pts = [(Fr(0), Fr(0))] if with_origin else []
    z = (Fr(1), Fr(0))
    for j in range(n - len(pts)):
        pts.append(z)
        z = (z[0] * alpha[0] - z[1] * alpha[1], z[0] * alpha[1] + z[1] * alpha[0])
    return pts


def spiral2(n1, n2, alpha=(Fr(11, 10) * Fr(4, 5), Fr(11, 10) * Fr(3, 5)),
            beta=(Fr(7, 6) * Fr(12, 13), Fr(7, 6) * Fr(5, 13)), with_origin=True):
    """log-polar lattice {alpha^j beta^k} plus origin"""
    def mul(u, v): return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])
    pts = [(Fr(0), Fr(0))] if with_origin else []
    a = (Fr(1), Fr(0))
    for j in range(n1):
        z = a
        for k in range(n2):
            pts.append(z); z = mul(z, beta)
        a = mul(a, alpha)
    return pts


def mirror(n, seed=0, box=10**4):
    """reflection-symmetric set about the x-axis, two points on the axis"""
    rnd = random.Random(seed)
    pts = [(Fr(rnd.randint(-box, box)), Fr(0)), (Fr(rnd.randint(-box, box)), Fr(0))]
    while len(pts) < n:
        x, y = rnd.randint(-box, box), rnd.randint(1, box)
        pts.append((Fr(x), Fr(y))); pts.append((Fr(x), Fr(-y)))
    return pts[:n]
