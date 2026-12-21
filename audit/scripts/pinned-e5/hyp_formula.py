"""hyp_formula.py -- antipodal rectangular hyperbola sets via the exact formula
      4 R(t1,t2,t3)^2 = h(u1)+h(u2)+h(u3)+h(u1 u2 u3),   u_i = t_i^2,  h(u)=u+1/u.
For a set U of values u=t^2 (each giving the antipodal pair +-t), count, for every pivot w in U, the
coincidences  h(u)+h(v)+h(w u v) = h(u')+h(v')+h(w u' v')  among unordered pairs {u,v} of U
(u=v allowed: the pair {t,-t}; pairs containing w once allowed: {-x, b}).
'nontrivial' = number of unordered pairs of distinct unordered u-pairs with equal key (summed over pivots).
If nontrivial == 0 the radius classes at every pivot are exactly the sign classes and
E5u = n(n-2)(n-4)/4 with n = 2|U|.
Elements u may be Fractions or elements of Q(sqrt(D)) (class QS below)."""
import sys, itertools
from fractions import Fraction as Fr
from collections import Counter


class QS:
    """a + b*sqrt(D), a,b rational"""
    __slots__ = ("a", "b", "D")
    def __init__(self, a, b, D): self.a, self.b, self.D = Fr(a), Fr(b), D
    def __add__(s, o):
        if not isinstance(o, QS): o = QS(o, 0, s.D)
        return QS(s.a + o.a, s.b + o.b, s.D)
    __radd__ = __add__
    def __mul__(s, o):
        if not isinstance(o, QS): o = QS(o, 0, s.D)
        return QS(s.a * o.a + s.D * s.b * o.b, s.a * o.b + s.b * o.a, s.D)
    __rmul__ = __mul__
    def inv(s):
        n = s.a * s.a - s.D * s.b * s.b
        return QS(s.a / n, -s.b / n, s.D)
    def key(s): return (s.a, s.b)
    def __pow__(s, k):
        r = QS(1, 0, s.D); base = s if k >= 0 else s.inv()
        for _ in range(abs(k)): r = r * base
        return r


def h(u):
    if isinstance(u, QS):
        return u + u.inv()
    return u + 1 / u


def keyof(v):
    return v.key() if isinstance(v, QS) else v


def analyze_U(U):
    U = list(U)
    m = len(U)
    H = [h(u) for u in U]
    nontrivial = 0
    maxclass = 1
    hist = Counter()
    for iw, w in enumerate(U):
        cnt = Counter()
        for i in range(m):
            for j in range(i, m):
                if i == iw and j == iw:
                    continue  # would need three points with the same u
                k = keyof(H[i] + H[j] + h(w * U[i] * U[j]))
                cnt[k] += 1
        for c in cnt.values():
            hist[c] += 1
            nontrivial += c * (c - 1) // 2
            maxclass = max(maxclass, c)
    return dict(m=m, n=2 * m, nontrivial_u_coincidences=nontrivial, max_u_class=maxclass, hist=dict(hist))


def small_height(m, H=40):
    vals = sorted({Fr(a, b) for a in range(2, H + 1) for b in range(1, a)}, key=lambda q: (max(q.numerator, q.denominator), q))
    return vals[:m]


if __name__ == "__main__":
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    phi2 = QS(Fr(3, 2), Fr(1, 2), 5)        # phi^2
    silver2 = QS(3, 2, 2)                   # (1+sqrt2)^2
    rt2 = QS(0, 1, 2)                       # sqrt2
    tests = {
        "u = 2..m+1 (t=sqrt(u))": [Fr(k) for k in range(2, m + 2)],
        "u = k^2, k=2..m+1 (t=k)": [Fr(k * k) for k in range(2, m + 2)],
        "u = small-height rationals >1": small_height(m),
        "u = (k+1)/k, k=1..m": [Fr(k + 1, k) for k in range(1, m + 1)],
        "u = 1 + 1/k^2": [1 + Fr(1, k * k) for k in range(1, m + 1)],
        "u = 2^k": [Fr(2) ** k for k in range(1, m + 1)],
        "u = phi^(2k) (h(u)=Lucas L_2k)": [phi2 ** k for k in range(1, m + 1)],
        "u = (1+sqrt2)^(2k)": [silver2 ** k for k in range(1, m + 1)],
        "u = sqrt2^k": [rt2 ** k for k in range(1, m + 1)],
        "u = 2^i 3^j smallest": sorted({Fr(2) ** i * Fr(3) ** j for i in range(0, 30) for j in range(0, 30) if i + j > 0})[:m],
        "u = Fibonacci ratios F_{k+2}/F_k": None,
    }
    fib = [1, 1]
    while len(fib) < m + 5: fib.append(fib[-1] + fib[-2])
    tests["u = Fibonacci ratios F_{k+2}/F_k"] = sorted({Fr(fib[k + 2], fib[k]) for k in range(1, m + 1)})
    for name, U in tests.items():
        U = list(dict.fromkeys(U))
        d = analyze_U(U)
        print("%-36s m=%d n=%d nontrivial=%d max_u_class=%d hist=%s" % (name, d["m"], d["n"], d["nontrivial_u_coincidences"], d["max_u_class"], d["hist"]), flush=True)
