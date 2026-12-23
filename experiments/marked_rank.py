"""Exact cancellation examples for marked-rank.md and dense-bases-rank.md.

These finite examples test the rows. They do not model extremal energy.
"""
from fractions import Fraction as Q
from itertools import combinations
from cube import check, radius2, certify_position
from cube_motion import log_gradient


def add(p, v):
    return p[0] + v[0], p[1] + v[1]


def rotate(v, t):
    a, b = Q(1-t*t, 1+t*t), Q(2*t, 1+t*t)
    return a*v[0]-b*v[1], b*v[0]+a*v[1]


def difference(left, right):
    return [x-y for x, y in zip(left, right)]


def combine(rows, k):
    # A nonzero combination of k+1 rows killing the first k columns.
    # Check that every coefficient is used on these particular examples.
    check(len(rows) == k+1, "row count")
    matrix = [r+[Q(i == j) for j in range(k+1)] for i, r in enumerate(rows)]
    for j in range(k):
        good = next((i for i in range(j, k+1) if matrix[i][j]), None)
        check(good is not None, "full rank on example")
        matrix[good], matrix[j] = matrix[j], matrix[good]
        pivot = [Q(z, matrix[j][j]) for z in matrix[j]]
        for i in range(j+1, k+1):
            matrix[i] = difference(matrix[i], [matrix[i][j]*z for z in pivot])
    row, coeffs = matrix[k][:len(rows[0])], matrix[k][len(rows[0]):]
    check(all(coeffs) and not any(row[:k]), "cancellation")
    check(all(any(row[i:i+2]) for i in range(k, len(row), 2)), "free vertices")
    check(row == [sum(a*b for a, b in zip(coeffs, c)) for c in zip(*rows)],
          "linear combination")


def test(h):
    if h == 1:
        points = [(2, -3), (11, 17)]
    else:
        points = [(-1, 0), (1, 0), (19, 21), (19, 25)]
    pairs = []
    radii = set()
    for j in range(4*h+1):
        a = len(points)
        if h == 1:
            for i in range(2):
                v = rotate((j+3, 0), 4*j+7*i+2)
                center = add(points[i], v)
                for k in (3, 13):
                    points.append(add(center, rotate(v, 21*j+31*i+k)))
            pairs.append(((0, a, a+1), (1, a+2, a+3)))
        else:
            q = Q(5+j)
            t, u = (q+3/q)/2, (q-3/q)/2
            check(1+t*t == 4+u*u, "matched radii")
            points.append(add((0, t), rotate((1, -t), 11+7*j)))
            points.append(add((19+u, 23), rotate((-u, 2), 8+17*j)))
            pairs.append(((0, 1, a), (2, 3, a+1)))
    certify_position(points)
    rows, left_rows = [], []
    for left, right in pairs:
        radii2 = [radius2(*(points[i] for i in tri)) for tri in (left, right)]
        check(radii2[0] == radii2[1] and radii2[0] not in radii, "radii")
        radii.add(radii2[0])
        # log gradients times the squared radius give gradients of R^2.
        u, v = [[radii2[0]*x for x in log_gradient(points, tri)]
                for tri in (left, right)]
        rows.append(difference(u, v))
        left_rows.append(u)
    combine(rows, 4*h)
    print(f"h={h}: {len(points)} points, {len(pairs)} comparisons, {4*h} columns eliminated.")
    if h == 2:
        for indices in combinations(range(9), 5):
            keep = [0, 1, *(pairs[i][0][2] for i in indices)]
            combine([[left_rows[i][2*x+j] for x in keep for j in (0, 1)]
                     for i in indices], 4)
        print("Verified 126 five-pivot cancellations on one fixed base.")


def explicit_saving(gamma, lam, rho, c, eta, beta, pinned):
    delta = eta
    check(gamma > rho and gamma < Q(1, 16), "savings")
    check(136*delta+35*eta < 1 and (Q(5, 4)+5*delta)/(1-eta) < Q(5, 4)+lam,
          "local energy")
    check((1-eta)*(Q(7, 8)+rho) > Q(7, 8)+c, "projection")
    check(Q(15, 4)+2*gamma <= pinned+gamma, "squared base count")
    check(pinned-Q(19, 4)+5*gamma+3*lam < -Q(7, 8)-rho, "dense projection")
    check(Q(5, 2)*lam+beta*gamma < Q(7, 8)*(5-beta), "h=3 contradiction")
    nu = Q(15, 16)+gamma/2
    # The worst s is the largest possible. Other inequalities are
    # affine on the triangle 0 <= q <= u+lam, u <= 2*gamma.
    for q, u in ((0, -lam), (0, 2*gamma), (2*gamma+lam, 2*gamma)):
        t, mu, s = 3-q, Q(7, 4)+u, Q(7, 8)+gamma
        w = Q(7, 8)+gamma
        check(t+Q(5, 2)*mu > 3+w*beta, "three marked positions")
        check(t-1 > 2*nu, "one triangle")
        for h in range(3):
            minimal_p = t+mu+[0, mu-s, mu][h]
            slots = [2+mu, 1+s, 0][h]
            saving = minimal_p-h-2*h*w-slots
            check(saving == [1-q, 1-q+2*u-4*gamma, 1-q+2*u-4*gamma][h],
                  "comparison groups")
            check(saving >= 1-2*lam-4*gamma > nu, "different comparisons")
    print(f"Verified the explicit {Q(1, 8)-c} estimate at every exponent vertex.")


def exponents():
    p = lambda h: Q(19, 4)+Q(7*h, 8)
    d = lambda h: p(h)-Q(11*h, 4)
    for h in range(3):
        records = 3+Q(7*h, 8)
        check(2*records-(Q(5, 4)+Q(7*h, 8)) == p(h), "comparison supply")
        check(p(h)-records == Q(7, 4), "witness promotion")
        check(d(h)-1 == 2-h+[Q(7, 4), Q(7, 8), 0][h], "group cost")
        check(Q(23, 8)+Q(7*h, 8)-p(h) == -Q(15, 8), "cross overlap")
    check(3+Q(7, 8)*Q(43097, 8747) < p(3), "energy saving")
    for t in (Q(0), Q(1, 128)):
        w = Q(21, 8)+t
        check(Q(280, 761)+Q(726, 761)*w <= Q(23, 8)+t, "incidence estimate")
        energy = Q(23, 8)+t+3*Q(5, 16)
        check(max(Q(15, 4)+2*t, 3+Q(10, 16)) <= energy, "walls and bases")
        nullity = 2*(1+t)-2*(Q(23, 8)-t)+energy
        check(nullity == Q(1, 16)+5*t and nullity-(1-2*t) < -Q(7, 8),
              "dense bases")
    check(Q(4, 9)+Q(17, 18)*Q(175, 68) == Q(23, 8), "Sharir-Zahl")
    print("All rational exponent checks passed.")


if __name__ == "__main__":
    exponents()
    explicit_saving(Q(1, 98), Q(1, 3000), Q(1, 99), Q(1, 100),
                    Q(1, 20000), Q(4773, 968), Q(61, 16))
    explicit_saving(Q(1, 300), Q(1, 1200), Q(1, 310), Q(1, 320),
                    Q(1, 10000), Q(169, 34), Q(2095, 544))
    test(1)
    test(2)
