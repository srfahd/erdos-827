"""Exact checks for notes/grid-colors.md. No sampling or asymptotic simulation."""
from fractions import Fraction as F
from itertools import combinations

import sympy as sp


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def bin_formula():
    """Check all three roles of the polynomial inside the real part."""
    u, v, w, v2, w2 = sp.symbols("u v w v2 w2")
    roles = (u, v, w)
    linear = ((100, 0), (200, 100), (300, 300))
    constants = [a + sp.I*b for a, b in linear]
    phi = (sum(c*x for c, x in zip(constants, roles))
           + u**2*v + v**2*w + w**2*u + u*v + v*w + w*u)
    for i, x in enumerate(roles):
        y, z = roles[(i+1) % 3], roles[(i+2) % 3]
        coefficients = sp.Poly(phi, x)
        check(coefficients.degree() == 2, "degree in pivot")
        a, b = coefficients.nth(2), coefficients.nth(1)
        check(a == y and sp.expand(b-constants[i]-z**2-y-z) == 0,
              "cyclic coefficients")
        check(sp.expand(sp.diff(phi, x)-constants[i]-2*x*y-z**2-y-z) == 0,
              "derivative in each role")
        da = a-a.subs({y: v2, z: w2})
        db = b-b.subs({y: v2, z: w2})
        check(sp.expand(db-da-(z-w2)*(1+z+w2)) == 0,
              "recover second endpoint")

    # Rational overestimates on the normalized unit square.
    root_bound = F(29, 20)
    check(root_bound**2 > 2 and 4+2+2*root_bound < 9, "gradient bound")
    check(9+root_bound < 11 and 100-11 > 1, "perturbed monotonicity")
    gradients = [(x, -y) for x, y in linear]
    for (x, y), (a, b) in combinations(gradients, 2):
        check(abs(x*b-y*a) >= 10000, "linear determinant")
        check(x*x+y*y <= 224**2 and a*a+b*b <= 425**2, "norm bounds")
        check((x-a)**2+(y-b)**2 > (100+2*(2+2*root_bound))**2,
              "different pivot roles have separated linear coefficients")
    check(11*(224+425)+121 < 10000, "determinant perturbation")
    print("Bin coefficients and transverse gradients verified for all roles.")


def powers():
    half = F(1, 2)
    a, b = F(280, 761), F(726, 761)
    lam = a-7*(1-b)
    check(lam == F(35, 761), "motion saving")
    d = (a+4*b-3)/(4*b+lam/3)
    g = 2-3*d
    r = half-d
    kappa = g/5
    tau = 4*d-1
    omega = 4-4*d
    width = 3*r  # log_n W
    check((d, g, r, kappa, tau, omega) == (
        F(2703, 8747), F(9385, 8747), F(3341, 17494),
        F(1877, 8747), F(2065, 8747), F(24176, 8747)), "parameter values")
    check(half < width == g-half and 2*r < half, "degree and concentration")
    check(F(3, 2)-2*width == F(5, 2)-2*g > 0, "two-column cap")
    check(3+3*g+40*(F(3, 2)-3*width) < 0, "three-column union")
    check(F(5, 2)-width == 3-g and F(3, 2)-width == 2-g,
          "unpinned and pinned multiplicity exponents")
    check(6-g == F(43097, 8747) and 5-g == F(34350, 8747), "energies")
    check(1-width-r == tau > 0 and 2*r-width == -r, "agreement cutoffs")
    check(5-2*width == 6-2*g, "second factorial moment")
    check(3-width > 1, "simultaneous partition concentration")
    print("d =", d, "g =", g, "r =", r, "rainbow =", kappa)

    # Every relevant exponent is affine between its stated breakpoints.
    # x = log_n w, y = log_n M.
    check(F(3, 4) < b+lam/12 < 1 and a+4*b > 4, "envelope slopes")
    check(omega == 2+4*r and omega+tau == 2-g+3*omega/4 == 3,
          "two terms at critical count")
    for x in (F(0), omega, 4*(2-g), F(4)):
        envelope = a+b*x-lam*(4-x)/12
        model = min(x+tau, max(x, 2-g+3*x/4))
        check(model <= envelope, "comparison with the motion envelope")
        if x == omega:
            check(model == envelope == 3, "critical envelope equality")
    for y in (F(0), 2*r, half, F(1)):
        first = 2+2*y+tau
        second = 3+3*y/2-width
        check(first == 3+2*(y-2*r), "small parts")
        check(second == 3+3*(y-2*r)/2, "large parts")
        check(second == 2-g+3*(2+2*y)/4, "partition expectation")
        check(2+2*y == 3-tau-4*(r-y/2), "fine square counts")
    exponent = 5-g-F(3, 4)
    check(exponent == 3+F(3, 4)-width < a+3*b == F(2458, 761),
          "geometric test for square-root parts")
    check(1+g+F(5, 2)-2*g-3 == -width, "row mass")
    check(1-g+width == half == 3+width-(2+g), "rank and row cost")
    print("Critical family exponent", omega, "agreement exponent", tau)
    print("Square-root parts", exponent, "below geometric test by", a+3*b-exponent)

    sigma = F(7, 50)
    gaps = (3*sigma/2-r, 4*sigma+half-r-4*kappa,
            2*kappa-3*sigma, 2*kappa+r-half,
            (3*kappa-half)/3-F(1, 100))
    check(min(gaps) > 0, "strict inequalities (7)")
    check(r/20 < F(1, 100), "twenty dyadic levels suffice")
    check(2*kappa > r and 2*sigma > r, "shared edges in large boxes")
    check(2**2 < 5, "tail for failed classes")
    check(1-2*(F(1, 16)+F(1, 4)) > F(1, 3), "palette overlap")
    check(6*kappa-half-width == kappa, "rainbow union exponent")
    check(25 > 20 and 6*(100-25) > 100+1, "logarithmic slack")
    check(5-g+5*(kappa-1) == 0 < kappa, "five-vertex deletions")
    check(6-g+6*(kappa-1) == kappa, "six-vertex deletions")
    print("Strict margins in (7)", *gaps)


if __name__ == "__main__":
    bin_formula()
    powers()
