"""Finite exact checks for two-pins.md. Run python3 -B -O experiments/two_pins.py.

Test the pin formulas, square classes, reflection factors, fixed-radius
identities in pin-multiplicity.md and the modular example.
These examples do not test the general sampling lemma or asymptotic bounds.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt


def check(ok, where):
    if not ok:
        raise ArithmeticError(where)


# Coordinates in the basis 1, sqrt(2), sqrt(3), sqrt(6).
D = (1, 2, 3, 6)
ZERO = (0,) * 4


def mul(a, b):
    out = [0] * 4
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i ^ j] += x * y * D[i & j]
    return tuple(out)


def conjugate(a, mask):
    return tuple(-x if (i & mask) in (1, 2) else x for i, x in enumerate(a))


# A point (x,h,i) has ordinate h sqrt(D[i]).
def norm(p):
    x, h, i = p
    return x*x + h*h*D[i]


def side(p, q):
    x, h, i = p
    y, k, j = q
    v = [norm(p) + norm(q) - 2*x*y, 0, 0, 0]
    v[i ^ j] -= 2*h*k*D[i & j]
    return tuple(v)


def diameter_squared(t):
    area, num = [0] * 4, (1, 0, 0, 0)
    for (x, h, i), p, q in (t[j:] + t[:j] for j in range(3)):
        area[i] += h*(p[0] - q[0])
        num = mul(num, side(p, q))
    return num, mul(area, area)


def on_axis(t):
    return sum(norm(p)*(q[0] - r[0]) for p, q, r in (t[j:] + t[:j] for j in range(3))) == 0


def level(z, p):
    # Real and imaginary parts of (p-z)(p-conjugate(z)).
    u, v, j = z
    x, h, i = p
    im = [0] * 4
    im[i] = 2*(x-u)*h
    return (x-u)**2 + v*v*D[j] - h*h*D[i], im


def check_factors(z, p, q, num, den):
    origin, height, index = z
    x, s = p[0] - origin, q[0] - origin
    v2 = height**2 * D[index]
    y, i = p[1:]
    t, j = q[1:]
    B = y*y*D[i] - x*x - v2
    check(x*s != 0, ("nonvertical", z, p, q))
    if B == 0:
        check(x != s and t*t*D[j] == s*s + v2, ("B=0", z, p, q))
        yt = [0] * 4
        yt[i ^ j] = y*t*D[i & j]
        plus = [yt[0] + x*s, *yt[1:]]
        lhs = mul(mul(yt, plus), den)
        check(all(4*a == v2*b for a, b in zip(lhs, num)), ("B=0 product", z, p, q))
        return "B=0"

    check(i == j, ("same square class", z, p, q))
    # A, y_p and y_q each have the same radical. Cancel its square.
    A = 2*x*y
    D2 = A*A*D[i] + B*B
    check((A*s + B*t)**2 - D2*t*t == -A*A*v2, ("factorization", z, p, q))

    d = side(p, q)[0]
    u = F(x*s + y*t*D[i] + v2, v2*(s-x)) if x != s else F(-y-t, x*t-s*y)
    m, r = F(x+s, 2), F(s-x, 2)
    R2 = d*(1+u*u*v2)/4
    check(all(a == 4*R2*b for a, b in zip(num, den)), ("radius", z, p, q))
    # Clear the midpoint denominators using this triangle as the witness.
    Q = tuple(4*d*v2*b for b in den)
    diff = tuple(a-d*b for a, b in zip(num, den))
    check(all(c*u*u*d/4 == d*a for c, a in zip(Q, diff)), ("scaled chord", z, p, q))
    check(tuple(c*u*u for c in mul(Q, Q)) == tuple(16*d*v2*c for c in mul(den, diff)),
          ("scaled cotangent", z, p, q))
    J, E = u*u*d/4 - 1, 1 + u*u*d/4 - 2*u*r
    check(4*E*m*m == (R2-v2*E)*(J-E)**2, ("midpoint", z, p, q))
    if J:
        check(E != 0, ("nonzero divisor", z, p, q))
        return "J!=0"
    if E:
        check((2*v2*E-R2)**2 + 16*v2*m*m == R2**2, ("norm", z, p, q))
        return "J=0,E!=0"
    check(t == y and m*m + y*y*D[i] == R2, ("horizontal chord", z, p, q))
    return "J=E=0"


def reflections(t, a, b, cases):
    successes = 0
    for j in range(3):
        z, p, q = t[j:] + t[:j]
        x, h, i = z
        c, d = diameter_squared(((x, -h, i), p, q))
        if d == ZERO or mul(a, d) != mul(b, c):
            continue
        successes += 1
        if not on_axis(t):
            r, u = level(z, p)
            s, v = level(z, q)
            check(all(s*m == r*n for m, n in zip(u, v)), ("level (6)", t, z))
            cases[check_factors(z, p, q, a, b)] += 1
    return successes


def triples():
    pts = list(product(range(-2, 3), (1, 2), range(4)))
    for p in pts + [(0, 0, 0), (1, 0, 0), (-1, 0, 0)]:
        x, h, i = p
        a, b = norm(p), norm((x-1, h, i))
        check((1+a-b, a-x*x) == (2*x, h*h*D[i]), ("pins (3)", p))
    counts, centers, cases = Counter(), Counter(), Counter()
    for t in combinations(pts, 3):
        a, b = diameter_squared(t)
        if b == ZERO:
            continue
        # Recover W_U as the annihilator of the automorphisms fixing a/b.
        fixed = [m for m in range(4) if mul(conjugate(a, m), b) == mul(a, conjugate(b, m))]
        wu = {i for i in range(4) if all((i & m) in (0, 3) for m in fixed)}
        sums = {p[2] ^ q[2] for p, q in combinations(t, 2)}
        wt = sums | {0}
        check(wu <= wt, ("support (5)", t))
        flips = reflections(t, a, b, cases)
        centers[on_axis(t), flips] += 1
        if flips == 3:
            check(on_axis(t), ("all signs", t))
        if wu < wt:
            check(flips > 0, ("exceptional", t))
            if len(wt) == 4 and len(wu) == 1:
                check(flips == 3, ("independent relative signs", t))
            else:
                check(max(wu) in sums, ("pair sum", t))
        counts[len(wt), len(wu)] += 1
    check(set(counts) == {(i, j) for i in (1, 2, 4) for j in (1, 2, 4) if j <= i}, counts)
    check(centers == {(False, 0): 9278, (False, 1): 128, (True, 3): 114}, centers)
    print("Genuine triples by (size of W_T, size of W_U)", sorted(counts.items()))
    # The positive-ordinate grid misses this vertical chord with J=0 and E!=0.
    t = ((0, 1, 0), (2, 5, 0), (2, -1, 0))
    check(reflections(t, *diameter_squared(t), cases) == 1, "vertical chord")
    check(cases == {"B=0": 30, "J!=0": 28, "J=E=0": 70, "J=0,E!=0": 1}, cases)
    print("Off-axis reflections checked", dict(cases))


def example():
    primes = [p for p in range(7, 102) if all(p % d for d in range(2, isqrt(p)+1))]
    for p in primes:
        n = (p-1)//2
        rows = [(j, j*j % p) for j in range(1, n+1)]
        check(len({v for _, v in rows}) == len({j-v for j, v in rows}) == n, p)
        for (i, a), (j, b), (k, c) in combinations(rows, 3):
            det = (j-i)*(c-a) - (k-i)*(b-a)
            check(det % p == (j-i)*(k-i)*(k-j) % p != 0, ("Vandermonde", p))
    print("Modular example verified for primes from 7 to 101")


if __name__ == "__main__":
    triples()
    example()
