"""An exact transverse configuration for notes/many-outputs.md."""
from fractions import Fraction as F

from cube import certify_position, check, distance2, radius2, twice_area
from three_tests import on_circle, sub

O = (0, 0)
DATA = (((3, 4), 2, 3), ((-4, 3), 5, 7), ((-3, -4), 11, 13))


def gradient(a, b):
    # Gradient of log(4 R(Xab)^2) at the origin.
    h = twice_area(O, a, b)
    dh = (a[1] - b[1], b[0] - a[0])
    return tuple(-2 * (F(a[j], distance2(O, a)) + F(b[j], distance2(O, b))
                       + F(dh[j], h)) for j in (0, 1))


def main():
    gradients = []
    points = [O]
    for center, k, l in DATA:
        a, b = on_circle(center, k), on_circle(center, l)
        check(radius2(O, a, b) == 25, "radius")
        points.extend((a, b))
        gradients.append(gradient(a, b))
    certify_position(points)
    g, h, k = gradients
    jac = twice_area(O, sub(g, h), sub(g, k))
    check(jac != 0, "nontransverse")
    print("7 points in general position, three radii equal to 5")
    print("Jacobian of log ratios =", jac)


if __name__ == "__main__":
    main()
