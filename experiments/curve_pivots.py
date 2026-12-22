"""Exact checks for the curve and two-pivot refinements. Use SymPy 1.14."""
from fractions import Fraction as F
from itertools import combinations

from sympy import cancel, diff, symbols

from paired_pivots import check, diameter2


def exponents():
    m = F(75, 56)
    t = 2-m
    u = 2*m/9
    H = F(0)
    main, exc, rich = [], [], []
    for j in range(1, 5):
        H += F(1, j)
        main.append(2*m+(1-F(2, j))*m/H)
        if j <= 3:
            exc.append(1+m+(1-F(1, j))*m/H)
            rich.append(j*m+max((2-j*H)*u, 2-j*H))
    check(max(main) == 3 and main[-1] == 3, "dimension four")
    check(max(exc) == F(1741, 616) < 3, "exceptional weights")
    check(max(rich) == 2*m+u == F(125, 42) < 3, "dyadic tail")
    alpha = (6-(3+2*t))/5
    check(3+2*t == F(121, 28) and alpha == F(47, 140), "curve energy")
    check(4*alpha < F(3, 2) and 1/alpha < 3, "overlap")
    print("Curve threshold", 1/alpha, "energy", 3+2*t, "radial count", 5*alpha)

    d = F(2703, 8747)
    d0 = F(901, 2904)
    s = d/3
    kappa = d-F(1, 9)
    Z = F(11, 3)+2*kappa
    theta = (6-Z)/5
    A, B = F(280, 761), F(726, 761)
    check(A+(4-4*d)*B-s*(A-7*(1-B)) == 3, "motion balance")
    check(A+F(11, 4)*B < 3, "on walls")
    check(s < F(3, 20) < kappa < d < F(5, 16), "mesh")
    check(F(1, 6) < kappa < F(1, 3), "pivot growth")
    early = Z-3-3*d0-(1/(3*kappa)-1)*F(3, 20)
    late = 3*(d-kappa)-F(8, 3)*(F(5, 16)-kappa)
    check(early > 0 and late > 0, "strict margins")
    check(3+3*d+F(1, 3)-kappa == Z == F(319811, 78723), "terminal")
    check(theta == F(152527, 393615) > F(8429, 21780), "selection")
    check(4*theta < F(7, 4), "five-point condition")
    print("Two pivots", theta, "Z", Z, "margins", early, late)
    for J in [48, 101, 501]:
        M = 20*J*J
        check(10*s/M < min((kappa-s)/J, d-kappa), "degree of obstruction")
        for a in (0, s, F(3, 20), kappa):
            b = a/(3*kappa)
            check(4+2*a-b <= Z and b <= 2*a, "diagonal")
            check(3+3*d+b-a <= Z, "first moment")
            if a >= F(3, 20):
                L = F(5, 16)-a
                check(8*L/3+F(1, J) < 3*(d-a), "asymmetric sweep")
                check(0 < 1-2*a-8*L/3 <= 1-2*a-4*L/3 <= F(29, 60), "sizes")


def branches():
    # Pencil through x for the bidegree (2,2) cases.
    t, t0, c, e = symbols("t t0 c e")
    for d, lead, target in [(3, t*(c+e*t), t/(c+e*t)**2),
                            (4, t**2, t/(t-t0)**2)]:
        Q = t**(d-1)*(t-t0)**2/lead**2
        product = (t/(t-t0)**2)**((d-1)*(d-2)//2) * Q**(d-2)
        check(cancel(product-target) == 0, "pencil")

    # The branch with W_b tending to infinity. Terms from a beyond
    # its constant value have order >= 2 ord(v).
    p, w, r, s, z, v, ell = symbols("p w r s z v ell")
    A, B, U, V = p-r, w-s, t+z-r, 1/v-s
    g = cancel(-4*A*B*U*V*(A-U)*(B-V)/(A*V-B*U)**2)
    sig = 4*(w-s)*(t-r)*(p-t)/(p-r)
    origin = {z: 0, v: 0}
    linear = (p+r-2*t)*(z/((t-r)*(p-t))-(w-s)*v/(p-r))
    check(cancel(g.subs(origin)-sig) == 0, "constant term")
    for a in (z, v):
        check(cancel((diff(g, a).subs(origin)/sig)-diff(linear, a)) == 0,
              "first-order coefficient")
    check(cancel(linear.subs(z, sig*v/4)) == 0, "branch value")
    c0 = w-ell/(p-t)
    check(cancel(((r-t)*(s-c0)-ell).subs(ell, sig/4)) == 0, "circle")
    print("Pencil, both first derivatives and the exceptional circle passed")


def arcs():
    # y=x^2 and y=-x^2, x in (0,1/2), with both orientations of a chord.
    counts = [0, 0, 0]
    for sign in (-1, 1):
        nodes = [F(i, 50) for i in range(1, 21)]
        pts = [(u, sign*u*u) for u in nodes]
        for a, b in combinations(pts, 2):
            radii = set()
            for x in pts:
                if x in (a, b):
                    continue
                slopes = [(z[1]-x[1])/(z[0]-x[0]) for z in (a, b)]
                check(0 < sign*slopes[0] < sign*slopes[1] < 1, "chord order")
                r = diameter2(a, b, x)
                check(r not in radii, "tie with a common side")
                radii.add(r)
                counts[(x[0] > a[0]) + (x[0] > b[0])] += 1
    print("Chord tests before, inside, after the base interval", counts)



def conic_seed():
    from sympy import Matrix

    u, v, p, q, t = symbols("u v p q t")
    g = ((u-p)**2+(v-q)**2)*((u-t)**2+v**2)*((p-t)**2+q**2)/((u-t)*q-(p-t)*v)**2
    jet = Matrix([g.subs(t, 0), g.diff(t).subs(t, 0)])
    base = {u: 1, v: 1, p: 1, q: 2}
    A = jet.jacobian([u, v]).subs(base)
    B = jet.jacobian([p, q]).subs(base)
    J = -B.inv()*A
    check(jet.subs(base) == Matrix([10, 6]), "base levels")
    check(A.det() == 100 and B.det() == -64, "projections")
    check(Matrix.hstack(A*Matrix([-1, 1]), B*Matrix([1, 1])).det() == -768,
          "transverse conics")
    h = J*Matrix([1, 0])
    rows = Matrix([[1, 1, 1, 2], [1, 1, 2, 5], [0, 1, 0, 2],
                   [0, h[0], h[1], 2*h[0]+4*h[1]]])
    check(rows.det() == F(27, 4), "two complete bases")
    check({F((1+y*y)**2, y*y) for y in (1, 2)} == {4, F(25, 4)}, "pivots")
    print("Conic fiber seed", A.det(), B.det(), "circle coefficient", rows.det())



def private_pairs():
    g, h, U = F("1.08"), F(".024"), F(".28")
    cut, r = F(".0238"), F(".0237")
    d = F(".3176")
    w = 4-4*d
    A, B = F(280, 761), F(726, 761)
    main = 1+3*d+A+B*w-35*d/2283
    check(6-g-main == F(103, 1426875), "restricted energy")
    check(4-19*d/3 > F(980, 503) and w < 8*(1-d/3), "motion range")
    check(max(4+2*d, 1+3*d+max(F(7, 2)-2*d, w), 4+3*d-F(".033")) < 6-g,
          "remaining energy terms")
    flags = F(2, 11) + 2*h-U + 3*F(".033")/2
    light = F(5, 4)-g-U/2-h/4
    check(flags == -F(3, 4400), "third-pivot flags")
    check(light == F(".024"), "light pairs")
    check(r < cut < min(h, light) and h+F(".033") < U and 2*r < U, "greedy choice")
    print("Light-pair and flag exponents", -light, flags)


if __name__ == "__main__":
    exponents()
    branches()
    arcs()
    conic_seed()
    private_pairs()
