#!/usr/bin/env python3
"""Second referee: independent exact recomputation of the balance in neighbors.md section 4.

Exponents are taken in base r (log_r), so r <-> 1, w <-> a (a = log_r w), T <-> t, K <-> k.
The proof's loss terms (all must be <= max(1, a + t), i.e. r + wT):
  planar wall / leftovers:            a + t, 2t (T^2 <= wT since T<=w)
  coefficient leaves discards:        a, B = 2 + (s-2)k - 2t
  cutting inside lists:               a + (alpha-1)*A   with A = a - s k   (alpha = 4/3)
  tangent tree discards:              a + t, B
  low degree:                         B + Q/3     (Q = max(0, A - 2t))
  high degree:                        a + t,  B + Q/3
We verify (i) all constraints, (ii) the final exponent equals the max of the five terms of (1),
(iii) no (t,k) on a fine rational grid gives a smaller value of the proof's own bound,
(iv) the general-alpha closed form.
"""
from fractions import Fraction as Fr


def claimed(s, a):
    """exponent of the right side of (1) in base r"""
    return max(Fr(1), a, Fr(2, 3) * (1 + a), Fr(6, 11) + Fr(9, 11) * a,
               Fr(6 * s, 17 * s - 18) + (1 - Fr(6, 17 * s - 18)) * a)


def proof_bound(s, a, t, k, alpha=Fr(4, 3)):
    """value of the proof's bound for given t,k, or None if constraints fail"""
    if not (0 <= t <= a and 0 <= k <= a / s):
        return None
    A = a - s * k
    cut = a + (alpha - 1) * A          # sum m^alpha <= w A^(alpha-1)
    B = 2 + (s - 2) * k - 2 * t
    Q = max(Fr(0), A - 2 * t)
    terms = [Fr(1), a + t, 2 * t, a, B, cut, B + Q / 3]
    return max(terms)


def choice(s, a):
    t = max(Fr(0), (2 - a) / 3, (6 - 2 * a) / 11, 6 * (s - a) / (17 * s - 18))
    k = max(Fr(0), (a - 3 * t) / s)
    return t, k


def main():
    n = 0
    bad = 0
    for s in range(3, 31):
        # a = log_r w ranges over [1/2, s+1] (r <= w^2 is assumed in the note)
        grid = sorted({Fr(j, 60) for j in range(30, 60 * (s + 1) + 1)} | {Fr(18, 17), Fr(5, 4), Fr(23, 25)})
        for a in grid:
            t, k = choice(s, a)
            val = proof_bound(s, a, t, k)
            assert val is not None, (s, a, t, k)
            A = a - s * k
            assert A == min(a, 3 * t), (s, a)   # A = min(w, T^3) as the note says
            cl = claimed(s, a)
            if val != cl:
                bad += 1
                print("MISMATCH", s, a, val, cl)
            n += 1
    print("balance points checked", n, "mismatches", bad)

    # optimality of the paper's choice within the proof's own inequalities (coarse grid search)
    worse = 0
    tested = 0
    for s in (3, 4, 5, 8, 12):
        for a in [Fr(j, 12) for j in range(6, 12 * s + 1)]:
            best = None
            for ti in range(0, 49):
                t = a * Fr(ti, 48)
                for ki in range(0, 49):
                    k = (a / s) * Fr(ki, 48)
                    v = proof_bound(s, a, t, k)
                    if v is not None and (best is None or v < best):
                        best = v
            tested += 1
            if best < claimed(s, a):
                worse += 1
                print("grid beats claimed?", s, a, best, claimed(s, a))
    print("grid optimality tests", tested, "cases where a grid point beats (1):", worse)

    # s = 8 special case and balanced case
    for a in (Fr(18, 17), Fr(3, 2), Fr(2), Fr(5), Fr(8)):
        assert claimed(8, a) == Fr(24, 59) + Fr(56, 59) * a, a
    for s in range(3, 200):
        assert claimed(s, Fr(1)) == Fr(15, 11)
    print("s=8: exponent = 24/59 + 56/59 a on [18/17, 8]; balanced exponent 15/11 for all s in 3..199")
    a = Fr(18, 17) - Fr(1, 1000)
    print("s=8, a=18/17-1/1000: claimed", claimed(8, a), "vs 24/59+56/59a", Fr(24, 59) + Fr(56, 59) * a,
          "(equal?)", claimed(8, a) == Fr(24, 59) + Fr(56, 59) * a)

    # general cutting exponent alpha
    def general(s, a, alpha):
        c = 1 / (alpha - 1)
        t = max(Fr(0), (2 - a) / 3, (6 - 2 * a) / 11, 6 * (s - a) / (c * (2 * s - 6) + 11 * s))
        k = max(Fr(0), (a - c * t) / s)
        return proof_bound(s, a, t, k, alpha), t, k

    mism = 0
    cnt = 0
    for s in (3, 4, 5, 8, 12, 20):
        for a in [Fr(j, 20) for j in range(10, 20 * s + 1)]:
            v, t, k = general(s, a, Fr(3, 2))
            sz = max(Fr(1), a, Fr(2, 3) * (1 + a), Fr(2 * s, 5 * s - 4) + Fr(5 * s - 6, 5 * s - 4) * a)
            cnt += 1
            if v != sz:
                mism += 1
                if mism < 10:
                    print("alpha=3/2 mismatch", s, a, v, sz, t, k)
    print("alpha=3/2 (pseudo-segment cutting) reproduces Sharir-Zahl Thm 1.3 exponents:", cnt, "points,", mism,
          "mismatches")
    for alpha in (Fr(4, 3), Fr(15, 11), Fr(7, 5), Fr(3, 2)):
        v, t, k = general(8, Fr(1), alpha)
        print("balanced exponent, s=8, alpha =", alpha, "->", v, "(t,k)=", t, k)


if __name__ == "__main__":
    main()
