"""An exact configuration testing the cancellation behind star-rank.md."""
from fractions import Fraction as F
from itertools import combinations
from cube import check, radius2, certify_position
from cube_motion import log_gradient


def unit(t):
    return F(1-t*t, 1+t*t), F(2*t, 1+t*t)


def translate(c, j):
    return tuple(a+b for a, b in zip(c, unit(j)))


def minor(u, v, w):
    # Three columns with a top entry of 1 and two gradient coordinates.
    return (u[0]-w[0])*(v[1]-w[1])-(u[1]-w[1])*(v[0]-w[0])


def test():
    points, triangles = [(0, 0)], []
    for i in range(7):
        center = unit(3*i+2)
        triangles.append((0, len(points), len(points)+1))
        points.extend(translate(center, 20*i+51+j) for j in (0, 4))
    ref = tuple(range(len(points), len(points)+3))
    points.extend(translate((7, 11), j) for j in (1, 5, 37))
    certify_position(points)
    for t in triangles+[ref]:
        check(radius2(*(points[i] for i in t)) == 1, "unit radius")
    # At R^2=1 the gradient of log(R^2) equals that of R^2.
    reference = log_gradient(points, ref)
    count = 0
    for quad in combinations(triangles, 4):
        rows = [log_gradient(points, t) for t in quad]
        c = [(-1)**i * minor(*(r[:2] for r in rows[:i]+rows[i+1:])) for i in range(4)]
        check(all(c) and not sum(c), "radius coefficient")
        v = [sum(a*b for a, b in zip(c, col)) for col in zip(*rows)]
        check(v[:2] == [0, 0], "pivot coefficient")
        support = {i for i in range(len(points)) if any(v[2*i:2*i+2])}
        check(support == {j for t in quad for j in t[1:]}, "remaining support")
        for j, value in enumerate(v):
            check(value == sum(a*(r[j]-reference[j]) for a, r in zip(c, rows)), "row span")
        count += 1
    print(len(points), "points in general position,", count, "quadruples with pivot eliminated")


if __name__ == "__main__":
    test()
