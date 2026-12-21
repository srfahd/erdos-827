"""e5lib.py -- driver for the C engine + exact brute-force reference (Fractions).

Conventions (unordered counts):
  m_rho(x)  = #unordered pairs {a,b} in P\\{x} with R(x,a,b)=rho
  PE        = sum_x sum_rho m_rho(x)^2                (pinned energy, diagonal included)
  E4u       = #{(x; {a,b},{a,d}) : b!=d, R(xab)=R(xad)}   (unordered pair of pairs sharing one endpoint)
  E5u       = #{(x; {{a,b},{c,d}}) : a,b,c,d distinct, R(xab)=R(xcd)}
  ordered E5 of the task statement = 8*E5u
  Q         = sum_rho T_rho^2 over triangles (diagonal included); Qconf = sum C(T_rho,2)
"""
import subprocess, os, sys, itertools, random
from fractions import Fraction as Fr
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.join(HERE, "engine")
P1 = 1343940422425160839                  # random 61-bit prime (asserted below)
P2 = 1256718745988018771                  # random 61-bit prime (asserted below)
try:
    import flint
    assert flint.fmpz(P1).is_prime() and flint.fmpz(P2).is_prime()
except ImportError:
    pass


def residues_rational(pts, p):
    out = []
    for (x, y) in pts:
        x = Fr(x); y = Fr(y)
        out.append(((x.numerator % p) * pow(x.denominator % p, -1, p) % p,
                    (y.numerator % p) * pow(y.denominator % p, -1, p) % p))
    return out


def run_engine_res(res, p, dump=None, dumpmin=3, tag="tmp"):
    fn = os.path.join(HERE, "_in_%s_%d.txt" % (tag, os.getpid()))
    with open(fn, "w") as f:
        f.write("%d %d\n" % (len(res), p))
        for (x, y) in res:
            f.write("%d %d\n" % (x, y))
    cmd = [ENGINE, fn]
    if dump:
        cmd += [dump, str(dumpmin)]
    out = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
    os.remove(fn)
    d = {}
    for line in out.splitlines():
        parts = line.split()
        if parts[0] == "hist":
            d["hist"] = {int(a.split(":")[0]): int(a.split(":")[1]) for a in parts[1:]}
        elif parts[0] == "E5x":
            d["E5x"] = [int(a) for a in parts[1:]]
        elif parts[0] == "maxE":
            d["maxE"] = int(parts[1]); d["argmaxE"] = int(parts[3])
        else:
            d[parts[0]] = int(parts[1])
    return d


def analyze(pts, dump=None, dumpmin=3, tag="tmp", residue_fn=None):
    """pts: list of (x,y) rationals (or anything residue_fn understands).
    Runs the engine with two independent primes and checks agreement."""
    rf = residue_fn or residues_rational
    d1 = run_engine_res(rf(pts, P1), P1, dump=dump, dumpmin=dumpmin, tag=tag)
    d2 = run_engine_res(rf(pts, P2), P2, tag=tag)
    keys = ["PE", "E4u", "E5u", "Q", "distinct_radii", "max_class", "hist",
            "collinear_triples_x3", "concyclic_flags"]
    agree = all(d1[k] == d2[k] for k in keys)
    d1["two_prime_agree"] = agree
    d1["general_position"] = (d1["collinear_triples_x3"] == 0 and d1["concyclic_flags"] == 0)
    return d1


# ---------- exact reference (slow) ----------
def R2_exact(p, q, r):
    ax, ay = Fr(q[0]) - Fr(p[0]), Fr(q[1]) - Fr(p[1])
    bx, by = Fr(r[0]) - Fr(p[0]), Fr(r[1]) - Fr(p[1])
    cr = ax * by - ay * bx
    if cr == 0:
        return None
    A = ax * ax + ay * ay; B = bx * bx + by * by
    C = (ax - bx) ** 2 + (ay - by) ** 2
    return A * B * C / (4 * cr * cr)


def brute(pts):
    n = len(pts)
    PE = 0; E4u = 0; E5u = 0
    glob = Counter()
    for x in range(n):
        cl = defaultdict(list)
        for a in range(n):
            if a == x: continue
            for b in range(a + 1, n):
                if b == x: continue
                r2 = R2_exact(pts[x], pts[a], pts[b])
                cl[r2].append((a, b))
                if x < a:
                    glob[r2] += 1
        for r2, lst in cl.items():
            m = len(lst); PE += m * m
            for (u, v) in itertools.combinations(lst, 2):
                if set(u) & set(v): E4u += 1
                else: E5u += 1
    Q = sum(v * v for v in glob.values())
    return dict(PE=PE, E4u=E4u, E5u=E5u, Q=Q, distinct_radii=len(glob))


def general_position_exact(pts):
    """O(n^4) exact check, for small n only."""
    n = len(pts)
    P = [(Fr(x), Fr(y)) for x, y in pts]
    for i, j, k in itertools.combinations(range(n), 3):
        if (P[j][0]-P[i][0])*(P[k][1]-P[i][1]) == (P[j][1]-P[i][1])*(P[k][0]-P[i][0]):
            return False, ("collinear", i, j, k)
    def det4(a, b, c, d):
        rows = [(p[0]-d[0], p[1]-d[1], (p[0]-d[0])**2 + (p[1]-d[1])**2) for p in (a, b, c)]
        (a1, a2, a3), (b1, b2, b3), (c1, c2, c3) = rows
        return a1*(b2*c3-b3*c2) - a2*(b1*c3-b3*c1) + a3*(b1*c2-b2*c1)
    for q in itertools.combinations(range(n), 4):
        if det4(*[P[i] for i in q]) == 0:
            return False, ("concyclic",) + q
    return True, None


def fmt(d, n=None):
    n = n or d["n"]
    return ("n=%d GP=%s agree=%s | PE=%d (PE/n^3=%.4f) E4u=%d (/n^3=%.4f) E5u=%d (/n^3=%.4f, /n^4=%.5f) | "
            "Q=%d Qconf=%d distinct=%d maxT=%d | max_class=%d maxE/n^2=%.3f | hist=%s" % (
                n, d["general_position"], d["two_prime_agree"], d["PE"], d["PE"]/n**3, d["E4u"], d["E4u"]/n**3,
                d["E5u"], d["E5u"]/n**3, d["E5u"]/n**4, d["Q"], d["Qconf"], d["distinct_radii"], d["maxT"],
                d["max_class"], d["maxE"]/n**2, d["hist"]))
