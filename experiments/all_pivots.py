"""An integer interval test for trace-candidates.md section 5."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt

from cube import check, distance2, twice_area


D = 1 << 180


def midpoint_floor(a, b, t):
    # Return floor(D*(a+b*sqrt(t))/2) when b>0,
    # including no approximation of a or b.
    check(b > 0 and t > 0, "positive radical")
    x, y = D*a/2, (D*b/2)**2*t
    den = x.denominator
    return (x.numerator+isqrt(y.numerator*den**2//y.denominator))//den


def example():
    # Horizontal chord of half-length 3, vertical chord of half-length 4.
    pts = [(D*x, D*y) for x, y in [(-3, 0), (3, 0), (6, 5), (6, 13)]]
    radii = {}
    for j in range(10, 30):
        s = F(1, j)
        a, b = (7/s+s)/2, (7/s-s)/2
        # Centers (0,a), (6+b,9). Both are rational.
        R2 = a*a+9
        check(R2 == b*b+16, "common squared radius")
        t = 4*R2/((6+b)**2+(9-a)**2)-1
        # The far intersection for two circles with the same radius.
        x = midpoint_floor(6+b, a-9, t)
        y = midpoint_floor(9+a, 6+b, t)
        check(x > 6*D and y > 0, "same side as centers")
        radii[len(pts)] = R2
        pts.append((x, y))
    check(len(set(radii.values())) == len(radii), "distinct chosen radii")

    # Scaled coordinates differ from the displayed integers by <1.
    # A product of two differences is off by <=8M+4, hence the
    # following error applies to both squared distance and twice area.
    M = max(abs(v) for p in pts for v in p)
    e = 16*M+8
    intervals = [(v, v) for v in radii.values()]
    ties = 0
    for i, j, k in combinations(range(len(pts)), 3):
        p, q, r = pts[i], pts[j], pts[k]
        area = abs(twice_area(p, q, r))
        a, b, c = distance2(p, q), distance2(p, r), distance2(q, r)
        check(min(a, b, c, area) > e, "collinearity or collision")
        lower = F((a-e)*(b-e)*(c-e), 4*D*D*(area+e)**2)
        upper = F((a+e)*(b+e)*(c+e), 4*D*D*(area-e)**2)
        if k in radii and (i, j) in [(0, 1), (2, 3)]:
            check(lower <= radii[k] <= upper, "prescribed crossing")
            ties += 1
        else:
            intervals.append((lower, upper))
    intervals.sort()
    check(all(hi < lo for (_, hi), (lo, _) in zip(intervals, intervals[1:])), "extra tie")
    # Four concyclic points would give four triples of one radius.
    check(ties == 2*len(radii), "two triangles at each chosen radius")
    print(len(pts), "points,", len(radii), "pivots,", len(intervals), "radius classes")


if __name__ == "__main__":
    example()
