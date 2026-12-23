"""Exact second-jet certificate for notes/two-pivot-jets.md.

Run python3 -B -O experiments/two_pivot_jets.py. Standard library only.
Arithmetic is modulo 1009 with i mapped to 469. No random choices.
"""

from math import isqrt


PRIME = 1009
I = 469
X, Y = (0, 0), (1, 0)
A, C = (2, 3), (5, 7)
H0, K0, K = 3, 5, 8


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def inv(z):
    return pow(z % PRIME, -1, PRIME)


def add(v, w):
    return tuple((a + b) % PRIME for a, b in zip(v, w, strict=True))


def mul(t, v):
    return tuple((t * a) % PRIME for a in v)


def sub(v, w):
    return add(v, mul(-1, w))


def dot(v, w):
    return sum(a * b for a, b in zip(v, w, strict=True)) % PRIME


def norm(v):
    return dot(v, v)


def rot(v):
    return (-v[1] % PRIME, v[0])


def area(v, w):
    return dot(rot(v), w)


def cofactor(m, i, j):
    submatrix = [row[:j] + row[j + 1:] for row in m[:i] + m[i + 1:]]
    return ((-1) ** (i + j) * determinant(submatrix)) % PRIME


def determinant(m):
    if len(m) == 1:
        return m[0][0]
    return sum(x * cofactor(m, 0, j) for j, x in enumerate(m[0])) % PRIME


def parameter(h, pivot):
    d = norm(sub(A, pivot))
    e = norm(sub(C, pivot))
    return ((d - e * h**2) % PRIME,
            I * (-d + 2 * e * h - e * h**2) % PRIME,
            I * (d - 2 * d * h + e * h**2) % PRIME)


def side(a, t, u, v, verify=False):
    """The actual center offsets are u/t and v. No division by t or ell."""
    p, q = sub(a, X), sub(a, Y)
    w = rot(add(mul(t, sub(X, Y)), sub(mul(u, rot(p)), mul(t * v, rot(q)))))
    ell = -dot(w, sub(q, mul(v, rot(q)))) % PRIME

    def gradient(r, den, num):
        return add(mul(den * ell * inv(norm(r)), r), mul(num, rot(w)))

    def hessian(r, den, num, z):
        value = norm(z) * inv(norm(r)) - 2 * (dot(r, z) * inv(norm(r)))**2
        return (value * (den * ell)**2
                + (den**2 + num**2) * area(z, w)**2
                - 2 * den * num * area(z, w) * dot(z, w)) % PRIME

    if verify:
        # Reconstruct the unprimed partner and check the two jets directly
        # by differentiating log(F)/2 with the partner held fixed.
        m = mul(ell * inv(norm(w)), w)
        b = add(a, m)
        for pivot, r, den, num, radius in ((X, p, t, u, 856), (Y, q, 1, v, 154)):
            s = sub(b, pivot)
            f = norm(r) * norm(s) * norm(m) * inv(area(r, s)**2) % PRIME
            check(f == radius, "base signature")
            check((norm(r) * (den**2 + num**2) - f * den**2) % PRIME == 0,
                  "center parameter")
            for z in [(1, 0), (0, 1), (1, 1)]:
                d1 = dot(r, z) * inv(norm(r))
                d2 = dot(m, z) * inv(norm(m))
                d3 = area(z, s) * inv(area(r, s))
                g = d1 - d2 - d3
                h = norm(z) * (inv(norm(r)) + inv(norm(m)))
                h += -2 * d1**2 - 2 * d2**2 + d3**2
                check(dot(gradient(r, den, num), z) == (den * ell * g) % PRIME,
                      "gradient")
                check(hessian(r, den, num, z) == ((den * ell)**2 * h) % PRIME,
                      "Hessian")

    return (ell, gradient(p, t, u), gradient(q, 1, v),
            lambda z: hessian(p, t, u, z), lambda z: hessian(q, 1, v, z))


def rows(h, k, verify=False):
    t, u, v = parameter(h, X)
    s, u2, v2 = parameter(k, Y)
    left, ga, ja, ha, ka = side(A, t, u, u2 * inv(s), verify)
    right, gc, jc, hc, kc = side(C, t, v, v2 * inv(s), verify)
    first = mul(right, ga) + mul(-left, gc)
    second = mul(right, ja) + mul(-left, jc)

    def evaluated(z):
        return ((right**2 * ha(z[:2]) - left**2 * hc(z[2:])) % PRIME,
                (right**2 * ka(z[:2]) - left**2 * kc(z[2:])) % PRIME)

    return [first, second], (t, left, right), evaluated


def sample(h, fixed):
    first, (t0, l0, r0), h0 = fixed
    second, (t, left, right), h1 = rows(h, K)
    m = first + second
    v = tuple(cofactor(m, 3, j) for j in range(4))
    w = tuple(cofactor(m, j, 0) for j in range(4))
    q1, q2 = h0(v)
    q3, q4 = h1(v)
    b = (t * left * right * (w[0] * q1 * inv(t0) + w[1] * q2) * inv(l0 * r0)
         + w[2] * q3 + t * w[3] * q4) % PRIME
    return determinant(m), b, left, right


# Polynomials are tuples of coefficients in increasing order.
def trim(f):
    while f and f[-1] == 0:
        f = f[:-1]
    return f


def evaluate(f, x):
    return sum(a * x**j for j, a in enumerate(f)) % PRIME


def interpolate(values, degree):
    # Newton interpolation at 0,1,...,degree, then check extra samples.
    f = ()
    basis = (1,)
    for j in range(degree + 1):
        slope = (values[j] - evaluate(f, j)) * inv(evaluate(basis, j))
        f = add(f + (0,), mul(slope, basis))
        basis = sub((0,) + basis, mul(j, basis + (0,)))
    check(all(evaluate(f, j) == y for j, y in enumerate(values)), "interpolation")
    check(f[-1] != 0, "full degree")
    return f


def divide(f, g):
    q = [0] * max(0, len(f) - len(g) + 1)
    while f and len(f) >= len(g):
        d = len(f) - len(g)
        q[d] = f[-1] * inv(g[-1]) % PRIME
        f = trim(sub(f, (0,) * d + mul(q[d], g)))
    return tuple(q), f


def exact_quotient(f, g):
    q, remainder = divide(f, g)
    check(not remainder, "pole factor")
    return q


def monic(f):
    return mul(inv(f[-1]), f)


def main():
    check(all(PRIME % r for r in range(2, isqrt(PRIME) + 1)), "prime")
    check((1 + I**2) % PRIME == 0, "imaginary unit")
    fixed = rows(H0, K0, verify=True)
    data = [sample(h, fixed) for h in range(36)]
    a, b, left, right = [
        interpolate(values, degree)
        for values, degree in zip(zip(*data), (10, 28, 2, 2), strict=True)
    ]
    sextic = exact_quotient(exact_quotient(a, left), right)
    check(monic(sextic) == (662, 333, 901, 951, 591, 232, 1), "sextic")
    print("mod", PRIME, "with i =", I)
    print("monic A/(LR)", monic(sextic))
    print("monic B", monic(b))
    f, g = b, sextic
    degrees = []
    while g:
        degrees.append(len(g) - 1)
        f, g = g, divide(f, g)[1]
    check(len(f) == 1, "coprimality")
    print("Euclidean divisor degrees", degrees)
    print("monic gcd", monic(f))


if __name__ == "__main__":
    main()
