#!/usr/bin/env python3
"""Second referee: independent exact recomputation for thresholds.md.
Nothing is imported from the repository."""
from fractions import Fraction as Fr
import itertools

def last_term(s):
    """exponents (alpha,beta) of r^alpha w^beta in the last term of neighbors Thm 1"""
    return Fr(6*s, 17*s-18), 1-Fr(6, 17*s-18)

# ---- neighbors Theorem 1, s=8 special case
a8, b8 = last_term(8)
assert (a8, b8) == (Fr(24, 59), Fr(56, 59))

def thm1_exponent(s, x):
    """max exponent of r for w=r^x among the five terms of (1)"""
    al, be = last_term(s)
    return max(Fr(1), x, Fr(2, 3)*(1+x), Fr(6, 11)+Fr(9, 11)*x, al+be*x)

# range in which the last term dominates for s=8: solve the linear inequalities exactly
al, be = a8, b8
# al+be*x >= 1  <=> x >= (1-al)/be
lo1 = (1-al)/be
# al+be*x >= x <=> x <= al/(1-be)
hi = al/(1-be)
# al+be x >= 2/3(1+x)
lo2 = (Fr(2, 3)-al)/(be-Fr(2, 3))
lo3 = (Fr(6, 11)-al)/(be-Fr(9, 11))
print("s=8: last term dominates for", max(lo1, lo2, lo3), "<= log_r w <=", hi, " (individual thresholds", lo1, lo2, lo3, ")")
assert max(lo1, lo2, lo3) == Fr(18, 17) and hi == 8

# ---- parameters of thresholds.md
d = Fr(71, 225)
W = 4-4*d
S = d/3
u0 = Fr(59, 225)
print("W exponent", W, float(W), " S exponent", S, " u0", u0)
assert W+u0 == 3
bal = al+be*W-Fr(3, 59)*S
print("n^{24/59}W^{56/59}S^{-3/59} exponent:", bal)
assert bal == 3
assert Fr(248, 59)-Fr(225, 59)*d == 3

# ---- derive the optimal d from scratch.
# Unknown d. Energy exponent = 4+3d + max(0, cost-3) where cost = max over the pieces of
# the comparison count exponent; group count n L D^3, T(L)^2 <~ n L D^3 * n^{cost}.
# pieces: (i) poor components: W u0 with u0 free (cutoff v), (ii) rich lower-degree: last term
# at cutoff v, (iii) abs. irreducible sextics: al+be*(4-4d) - loss*d/3, with loss from the motions.
def energy_exponent(dd, v, use_motion=True, incid=(a8, b8), lowdeg="thm1"):
    al_, be_ = incid
    Wd = 4-4*dd
    loss = (al_-7*(1-be_)) if use_motion else 0
    sextic = al_+be_*Wd-loss*dd/3
    poor = Wd+v
    rich = []
    for (s, j) in [(7, 0), (6, 1), (5, 2)]:
        if lowdeg == "thm1":
            z = Fr(17*s-18, 6)
        else:                       # Sharir-Zahl rich curve exponent (5s-4)/2
            z = Fr(5*s-4, 2)
        rich.append(s-(z-1-j)*v)
    cost = max([sextic, poor]+rich+[Fr(3)])
    # T(L)^2 <~ n^{1+cost} L D^3 ; i-th multiplicity^2 <~ n^{1+cost} D^3/i ; energy n^{1+cost+3d}
    return 1+cost+3*dd, sextic, poor, rich

best = None
N = 225*8
for i in range(1, N):
    dd = Fr(i, 3*N)            # d in (0,1/3)
    # choose v to minimise: poor increases in v, rich decreases in v; take v making poor = 3 if possible
    v = 3-(4-4*dd)
    if v <= 0:
        continue
    e, sextic, poor, rich = energy_exponent(dd, v)
    if best is None or e < best[0]:
        best = (e, dd, v, sextic, poor, rich)
print("grid optimum (energy exponent, d, v, sextic, poor, rich):", best)
# closed form: sextic cost = 3  <=> al + be(4-4d) - loss d/3 = 3
loss = al-7*(1-be)
dstar = (al+4*be-3)/(4*be+loss/3)
print("loss", loss, "d*", dstar, "energy", 4+3*dstar, "gamma", 2-3*dstar, "5/gamma", 5/(2-3*dstar))
assert dstar == d and 4+3*dstar == Fr(371, 75) and 2-3*dstar == Fr(79, 75) and 5/(2-3*dstar) == Fr(375, 79)
# is d* really optimal?  For d<d*, sextic cost >3 -> energy = 1+sextic+3d which is decreasing in d?
for dd in [dstar-Fr(1, 1000), dstar, dstar+Fr(1, 1000)]:
    v = max(Fr(0), 3-(4-4*dd))
    print("  d=", float(dd), "energy exp", float(energy_exponent(dd, v)[0]), [float(x) for x in energy_exponent(dd, v)[3]], float(energy_exponent(dd, v)[1]))

# ---- lower-degree components
print("lower-degree classes at cutoff u0 = n^{59/225}:")
for (s, j) in [(7, 0), (6, 1), (5, 2)]:
    z = Fr(17*s-18, 6)
    terms = {
        "n/u": (Fr(1), Fr(1)),
        "n^2/u^3": (Fr(2), Fr(3)),
        "n^3/u^{11/2}": (Fr(3), Fr(11, 2)),
        "n^s/u^z": (Fr(s), z),
    }
    row = {}
    for name, (p, zz) in terms.items():
        # exponent of n after multiplying by u^{1+j}, maximised over u in [n^{u0}, n]
        row[name] = max(p+(1+j-zz)*uu for uu in (u0, Fr(1)))
    sz = s-(Fr(5*s-4, 2)-1-j)*u0
    # smallest cutoff for which the last term is <= n^3
    need = (s-3)/(z-1-j)
    need_sz = (s-3)/(Fr(5*s-4, 2)-1-j)
    print("  (s,j)=", (s, j), {k: str(v) for k, v in row.items()}, "| SZ at same cutoff:", sz, float(sz),
          "| min cutoff Thm1:", need, float(need), " SZ:", need_sz, float(need_sz))
    assert max(row.values()) <= 3
# absorbing the term linear in w needs u >> n^eps: fine.

# ---- overlap term
ov = al+be*(W-d)
print("overlap: W/D exponent", W-d, " cost", ov, float(ov))
assert Fr(18, 17) <= W-d <= 8 and ov < 3

# ---- labels: exact check at the vertices of the triangle 0<=y<=x<=d/3 (everything is linear)
verts = [(Fr(0), Fr(0)), (d/3, Fr(0)), (d/3, d/3)]
for (x, y) in verts:
    h = x-y                 # log_n H
    e = -y/2+(x-d/3)/6      # log_n E
    r = 1-h
    padded = W+e-7*h
    cost = 7*h*Fr(3, 59)+al*r+be*(W+e)    # Hoelder: (#labels)^{3/59} r^{24/59} (sum w)^{56/59}
    print("  vertex x,y=", x, y, " r exp", r, " padded w exp", padded, " ratio", float(padded/r), " cost", cost, float(cost))
    assert Fr(18, 17)*r <= padded and W <= 8*r and cost <= 3
# Hoelder exponents
assert be/2-Fr(3, 59) == Fr(25, 59) and be/6-Fr(3, 59) == Fr(19, 177)
print("min slack lower range:", min((W+(-y/2+(x-d/3)/6)-7*(x-y))-Fr(18, 17)*(1-(x-y)) for x, y in verts))

# ---- energy and deletion
gamma = 2-3*d
assert 4+3*d == 6-gamma == Fr(371, 75)
for delta in [Fr(1, 10), Fr(1, 100), Fr(1, 10**4)]:
    p = gamma/5-1-delta
    np_ = 1+p
    c4, c5, c6 = 3+4*p, 4+5*p, 6-gamma+6*p
    assert c4 < np_ and c5 < np_ and c6 == np_-5*delta
print("gamma", gamma, "threshold", 5/gamma, float(5/gamma), " previous 1045/217 =", float(Fr(1045, 217)))

# ---- sensitivity table (what each ingredient buys)
def dopt(al_, be_, motion=True):
    loss_ = (al_-7*(1-be_)) if motion else 0
    return (al_+4*be_-3)/(4*be_+loss_/3)
for name, (al_, be_) in {"Thm1 s=8": (a8, b8), "curvature 24/55,52/55": (Fr(24, 55), Fr(52, 55)),
                         "Sharir-Zahl s=8": (Fr(4, 9), Fr(17, 18))}.items():
    for motion in (True, False):
        dd = dopt(al_, be_, motion)
        g = 2-3*dd
        print("  ", name, "motion" if motion else "no motion", "d", dd, "gamma", g, "5/gamma", 5/g, float(5/g))
