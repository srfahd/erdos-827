"""Exact checks for notes/{rotated,relative-phase,vector-lists}.md.

Run with Python 3.13, SymPy 1.14.0, and python -B -O. These checks cover
identities and examples. They do not prove the geometric partition bounds.
"""
from itertools import combinations, permutations

from sympy import I, Matrix, Poly, Rational as F, cancel, conjugate, symbols


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def check(actual, target, label):
    error = cancel(actual - target)
    if error != 0:
        raise ArithmeticError(f"{label} has residual {error}")


def norm(z):
    return cancel(z * conjugate(z))


def cross(z, w):
    return cancel((conjugate(z) * w - z * conjugate(w)) / (2 * I))


def center(a, b, x):
    # Solve the two linear equations for o and its conjugate.
    rows = [[conjugate(p - x), p - x] for p in (a, b)]
    rhs = Matrix([norm(p) - norm(x) for p in (a, b)])
    return cancel((Matrix(rows).inv() * rhs)[0])


def general_position(points):
    for k in (3, 4):
        for group in combinations(points, k):
            rows = [[1, z, conjugate(z), norm(z)][:k] for z in group]
            require(cancel(Matrix(rows).det()) != 0, f"Degenerate points {group}")


def omega(a, b, x):
    gamma = (conjugate(a) - conjugate(b)) / (a - b)
    numerator = conjugate(x) - conjugate(a) - gamma * (x - a)
    value = cancel(numerator / ((x - a) * (x - b)))
    check(value, gamma / (center(a, b, x) - x), "divided difference sign")
    return value


def fixed_pair():
    # Two distinct triangles of radius 5 sharing x, with perpendicular
    # displacements. The rational fixed-point equation uses a nonreal phase.
    a, b, c, d, x = 9 + 3*I, 8 - 4*I, 4 + 8*I, -3 + 9*I, F(0)
    general_position((a, b, c, d, x))
    for triangle in ((a, b, x), (c, d, x)):
        for order in permutations(triangle):
            check(omega(*order), omega(*triangle), "permutation symmetry")
    u, v = F(1), I
    check((center(a, b, x) - x)/u, (center(c, d, x) - x)/v, "equal vectors")

    def data(p, q):
        slope = (conjugate(p) - conjugate(q)) / (p - q)
        return slope, conjugate(p) + slope*(x-p), (x-p)*(x-q)

    g, L, D = data(a, b)
    h, K, E = data(c, d)
    phase = cancel(g*v/(h*u))
    check(omega(a, b, x), phase*omega(c, d, x), "phase orientation")
    require(cancel(E-phase*D) != 0, "fixed-point denominator")
    check((L*E - phase*K*D)/(E-phase*D), conjugate(x), "fixed point")
    print("Divided differences, rotations and fixed-pair signs passed")


def planes():
    t, l, q, U, V, px, py, hp, d, c, r = symbols("t l q U V px py hp d c r")
    # r = tan(s/2). At zero the derivative in s is half the derivative in r.
    C, S = (1-r**2)/(1+r**2), 2*r/(1+r**2)
    step = Matrix([[1-C, S], [-S, 1-C]])
    Y, o = Matrix([U, V]), Matrix([0, t])
    p = Matrix([q + 2*r*px, 2*r*d])
    shifted = o + step*Y - p
    lhs = shifted.dot(shifted) + l**2 - q**2 + 2*r*hp - (l**2+t**2)
    check(lhs.subs(r, 0), 0, "base plane")
    check(lhs.diff(r).subs(r, 0)/4, hp/2 + q*px - d*t - t*U - q*V,
          "angle derivative in (10)")
    check((step*Y).dot(step*Y), 2*(1-C)*(U**2+V**2), "rotation increment")
    row = 2*(o-Matrix([px, py])).T*step
    determinant = cancel(Matrix([[t, q], list(row)]).det())
    check(Poly(determinant, t).nth(2), 2*(1-C), "determinant in (11)")
    check((t*U+q*V)**2 + (q*U-t*V)**2, (t**2+q**2)*(U**2+V**2),
          "orthogonal rows")
    quartic = (t**2+l**2)*(t**2+q**2) - (c-d*t)**2
    check(Poly(quartic, t).nth(1), 2*c*d, "quartic linear term")
    check((t**2+(l**2+q**2)/2)**2-quartic.subs(d, 0),
          (l**2-q**2)**2/4+c**2, "quartic square obstruction")
    check(quartic.subs({q: l, c: 0, d: 0}), (t**2+l**2)**2, "excluded square")
    # Unnormalized parallel vertical rows with normal (1,tan(s/2)).
    A = Matrix([1, r])
    B = step.T*A
    check(B[0], 0, "parallel first coordinate")
    check(B[1], 2*r, "parallel second coordinate")
    check(A.dot(o+step*Y), r*(t+2*V), "concurrent bisectors")
    print("Plane equations, exceptional square and vertical case passed")


def endpoint_examples():
    # A=B, B/A real and unequal, B/A nonreal, then a reducible sextic.
    cases = [
        (0, 6*I, 1+3*I, 9+3*I, F(1)),
        (-5+3*I, (-17+15*I)/2, -4, 4, F(17, 10)),
        (0, 1+2*I, -4-4*I, -4+5*I, None),
        (1, -1, (-2+I)/5, (2-I)/5, F(-1)),
    ]
    for x, y, a, b, expected in cases:
        general_position((x, y, a, b))
        vx, vy = center(a, b, x)-x, center(a, b, y)-y
        ratio = cancel(vy/vx)
        if expected is None:
            require(cancel(ratio-conjugate(ratio)) != 0, "nonreal ratio")
        else:
            check(ratio, expected, "relative displacement")
        for p in (a, b):
            alpha, beta = cancel((p-x)/vx), cancel((p-y)/vy)
            check(norm(alpha-1), 1, "first normalized circle")
            check(norm(beta-1), 1, "second normalized circle")
            check(norm(alpha)*norm(beta)*norm(alpha-beta), 4*cross(alpha, beta)**2,
                  "unit circumradius")
            if ratio == 1:
                check(norm(p-x)*norm(p-y), 4*norm(vx)*cross(p-x, p-y)**2/norm(x-y),
                      "equal displacement quartic")
            else:
                t = cancel((ratio*x-y)/(ratio-1))
                check((t-y)/(t-x), ratio, "recover ratio")
                L = cross(p-x, (p-y)/ratio)
                scale = 4*norm(vx)*norm(ratio)**2/norm(ratio-1)
                check(norm(p-x)*norm(p-y)*norm(p-t), scale*L**2, "sextic")
    z, w, x, y, t, X, Y, T, c = symbols("z w x y t X Y T c")
    L = (w-X)*(z-y)*(t-x) - (z-x)*(w-Y)*(T-X)*(t-y)/(T-Y)
    sextic = (z-x)*(z-y)*(z-t)*(w-X)*(w-Y)*(w-T) - c*L**2
    check(Poly(sextic, w).LC(), (z-x)*(z-y)*(z-t), "three anchors at infinity")
    # Last configuration has x=1, y=-1, t=0, L=2 Im(p), and c=1.
    sextic = (z-1)*(z+1)*(w-1)*(w+1)*z*w+(z-w)**2
    quartic = z*w*(z*w-1)-(z-w)**2
    check(sextic, (z*w-1)*quartic, "circle cofactor")
    check(Poly(quartic, w).LC(), (z-1)*(z+1), "visible anchors")
    for expr in (quartic, quartic.diff(z), quartic.diff(w)):
        check(expr.subs({z: 0, w: 0}), 0, "missing anchor singular on quartic")
    check(sextic.subs(z, 0), w**2, "the zero-radius cofactor is impossible")
    for p in cases[-1][2:4]:
        check(quartic.subs({z: p, w: conjugate(p)}), 0, "endpoint on quartic")
        require(norm(p) != 1, "endpoint on circle cofactor")
    print("Relative-angle endpoint polynomials and reducible sextic passed")


def vector_lists():
    x, y, X, Y, z, w, r, s, t = symbols("x y X Y z w r s t")
    P, Q = x*X+t*x*r+X*z/t, y*Y+t*y*s+Y*w/t
    H = Q-P
    N = Q*(x*t+z)-P*(y*t+w)
    M = Q*(X/t+r)-P*(Y/t+s)
    # Multiplication by t or t^2 clears negative powers.
    D, A, B = [Poly(cancel(expr), t) for expr in (t*H, t*N, t**2*M)]
    check(A.degree(), 3, "third vector degree")
    check(D.nth(2), y*s-x*r, "H1")
    check(D.nth(1), y*Y-x*X, "H0")
    check(A.nth(3), x*y*(s-r), "N2")
    check(A.nth(2), x*y*(Y-X)+y*s*z-x*r*w, "N1")
    check(B.nth(3), r*s*(y-x), "M1")
    check(B.nth(2), (y-x)*(X*s+Y*r), "M0")
    check((A.nth(2)-z*D.nth(2)).subs({w: z, s: r}),
          x*y*(Y-X), "equal-vector obstruction")
    slope = A.nth(3)*(B.nth(2)*D.nth(2)-B.nth(3)*D.nth(1))/D.nth(2)**3
    check(slope, x*y*(y-x)*(s-r)*(X*y*s**2-Y*x*r**2)/(y*s-x*r)**3, "slope at infinity")
    # Compare against a separately computed circumcenter.
    a, b, p, q, rotation = 2+3*I, 3-4*I, F(1), 5*I, (3+4*I)/5
    general_position((a, b, p, q, F(0)))
    c, u, v = [cancel(rotation*(center(a, b, j)-j)) for j in (0, p, q)]
    data = {x: p, y: q, X: conjugate(p), Y: conjugate(q), z: u, w: v,
            r: conjugate(u), s: conjugate(v), t: rotation}
    check((N/H).subs(data), c, "third center vector")
    check((M/H).subs(data), conjugate(c), "conjugate third vector")
    print("Three-vector rational curve, equal inputs and slope passed")


def exponents():
    dimensions = {5: 3, 4: 2, 3: 1, 2: 1, 1: 0}
    for D, energy, distinct, threshold in ((5, F(18, 5), F(7, 5), F(3, 20)),
                                          (4, F(7, 2), F(3, 2), F(1, 4))):
        alpha = max(F(r, d) for d, r in dimensions.items() if d <= D)
        check(3+alpha, energy, "rotated energy")
        check(5-energy, distinct, "pinned distinct vectors")
        check(2-alpha-5*F(1, 4), threshold, "phase threshold")
        for loss in (0, threshold, 2-alpha):
            beta = (2-alpha-loss)/5
            require(3+4*(beta-1) < beta, "four vertices")
            check(3+alpha+loss+5*(beta-1), 0, "five vertices")
            check(4+alpha+loss+6*(beta-1), beta, "six vertices")

    H = [sum(F(1, i) for i in range(1, j+1)) for j in range(10)]
    check(max(1/H[j]+2*(1-1/(j*H[j])) for j in range(1, 5)),
          F(56, 25), "three vector lists")
    D7, D9 = 7*H[7]-1, 9*H[9]-1
    check(D7, F(343, 20), "seven harmonic coefficient")
    check(D9, F(6849, 280), "nine harmonic coefficient")
    check(4/D7, F(80, 343), "first-moment threshold")
    powers = [j*(1-F(18, 53)*H[j]) for j in range(1, 8)]
    check(max(powers), F(62, 53), "selection tail")
    check(max(powers)-2*F(9, 53), F(44, 53), "selection balance")
    energy = F(19, 4)+2/D7
    check(energy, F(6677, 1372), "conditional energy")
    check((6-energy)/5, F(311, 1372), "conditional selection")
    require((H[6]+1)*(4+F(1, 4))/D7 < 1, "dominant moment at j=7")
    b = F(8, 100)
    for density in (0, b):
        sigma, tau = (4+density)/D7, (6+density-b)/D9
        require(tau+b-sigma > F(87, 1000), "forbidden phase allowance")
        require(tau+b+F(3, 200) < F(34, 100)+F(3, 2)*density, "packing slack")
    print("Partition, harmonic tail, sampling and cycle exponents passed")


if __name__ == "__main__":
    fixed_pair()
    planes()
    endpoint_examples()
    vector_lists()
    exponents()
