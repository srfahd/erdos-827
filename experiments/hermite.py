"""Reference implementation of the sign-list step in reconstruction.md.

The exact test cases are tiny. Do not expect a whole Erdős table to fit.
Run with: uv run --with python-flint==0.9.0 --with sympy==1.14.0 python experiments/hermite.py
"""
from functools import cache
from itertools import product
from math import prod
import sys

from flint import fmpq_mpoly_ctx
from sympy import Matrix

# T = 1/sigma. The parameters are chosen delta, then epsilon, then sigma.
PARAM = fmpq_mpoly_ctx.get(("T", "eps", "delta"))
ONE = PARAM.constant(1)
ZERO = PARAM.constant(0)


def sign(p):
    if p.is_zero():
        return 0
    (_, leading) = max(p.terms(), key=lambda t: (t[0][0], -t[0][1], -t[0][2]))
    return 1 if leading > 0 else -1


def signature(a):
    """Fraction-free symmetric elimination; congruence preserves inertia."""
    a = [row[:] for row in a]
    n = len(a)
    previous = ONE
    result = 0
    for i in range(n):
        j = next((j for j in range(i, n) if not a[j][j].is_zero()), None)
        if j is None:
            # All remaining diagonal entries vanish. Add a row and the
            # matching column to make a diagonal pivot, or stop at rank.
            pair = next(((j, k) for j in range(i, n) for k in range(j+1, n)
                         if not a[j][k].is_zero()), None)
            if pair is None:
                break
            j, k = pair
            for b in range(i, n):
                a[j][b] = a[j][b] + a[k][b]
            for b in range(i, n):
                a[b][j] = a[b][j] + a[b][k]
        a[i], a[j] = a[j], a[i]
        for row in a:
            row[i], row[j] = row[j], row[i]
        pivot = a[i][i]
        result += sign(pivot)*sign(previous)
        for j in range(i+1, n):
            for k in range(j, n):
                a[j][k] = a[k][j] = (pivot*a[j][k]-a[i][j]*a[i][k])/previous
        previous = pivot
    return result


def add(a, b):
    return tuple(i+j for i, j in zip(a, b))


def terms(poly):
    # Split the unknowns from the three parameters.
    return [(tuple(map(int, a[:-3])), PARAM.from_dict({a[-3:]: c})) for a, c in poly.terms()]


def hermite_query(q, rules):
    """rules[j] is the normal-form substitution for X_j**q."""
    basis = tuple(product(range(q), repeat=len(rules)))

    @cache
    def normal(a):
        if max(a) < q:
            return {a: ONE}
        j = next(j for j, r in enumerate(a) if r >= q)
        b = list(a)
        b[j] -= q
        return combine((add(b, e), c) for e, c in rules[j])

    def combine(monomials):
        out = {}
        for a, c in monomials:
            for e, t in normal(a).items():
                out[e] = out.get(e, ZERO) + c*t
        return {e: t for e, t in out.items() if not t.is_zero()}

    @cache
    def trace(a):
        return sum((normal(add(a, b)).get(b, ZERO) for b in basis), ZERO)

    def query(test):
        coefficients = combine(terms(test))

        @cache
        def entry(a):
            return sum((c*trace(add(a, b)) for b, c in coefficients.items()), ZERO)

        return signature([[entry(add(i, j)) for i in basis] for j in basis])

    return query


def joint_signs(query, tests, one):
    """Recover realized sign vectors with their distinct real root counts."""
    rows, counts = [((), one)], {(): query(one)}
    if not counts[()]:
        return {}
    for test in tests:
        cols = [c+(v,) for c in counts for v in (-1, 0, 1)]
        rows = [(a+(i,), poly*test**i) for a, poly in rows for i in range(3)]
        mat = Matrix([[prod(x**j for x, j in zip(c, a)) for c in cols] for a, _ in rows])
        values = mat.inv()*Matrix([query(poly) for _, poly in rows])
        assert all(w.is_Integer and w >= 0 for w in values)
        assert sum(values) == sum(counts.values())
        alive = [j for j, w in enumerate(values) if w]
        counts = {cols[j]: int(values[j]) for j in alive}
        rows = [rows[j] for j in mat[:, alive].T.rref()[1]]
    return counts


def ring(m):
    return fmpq_mpoly_ctx.get(tuple(f"x{i}" for i in range(m))+("T", "eps", "delta"))


def sign_list(ctx, tests, margins=None):
    """Use symbolic parameters by default. Fixed margins only test known cases."""
    *xs, T, eps, delta = ctx.gens()
    if margins is not None:
        eps, delta = margins
    inside = 1 - sum(x*x for x in xs) - delta
    shifted = [inside]
    for p in tests:
        shifted.extend((p-eps, p+eps, p-delta, p+delta))
    w = prod(shifted)
    d = 1 + max(sum(a) for a, _ in terms(w))
    rules = [terms(T*(w*w).derivative(j)/(2*d)) for j in range(len(xs))]
    query = hermite_query(2*d-1, rules)
    ans = set()
    for c in joint_signs(query, shifted, ctx.constant(1)):
        if c[0] != 1:
            continue
        vector = []
        for j in range(1, len(c), 4):
            me, pe, md, pd = c[j:j+4]
            if me < 0 < pe:
                vector.append(0)
            elif md > 0:
                vector.append(1)
            elif pd < 0:
                vector.append(-1)
            else:
                break
        if len(vector) == len(tests):
            ans.add(tuple(vector))
    return ans


def line_sign_list(ctx, tests):
    """Independent specialization to one variable via Rolle's theorem.

    Every sign condition in (-1,1) is attained at a root of F or F'.
    Identically zero input polynomials remain in the final sign tests.
    """
    x, _, _, _ = ctx.gens()
    inside = 1-x*x
    f = inside*prod(p for p in tests if not p.is_zero())
    polynomial = f*f.derivative(0)
    degree = int(polynomial.degrees()[0])
    leading = polynomial.leading_coefficient()
    rule = x**degree-polynomial/leading
    query = hermite_query(degree, [terms(rule)])
    counts = joint_signs(query, [inside, *tests], ctx.constant(1))
    return {row[1:] for row in counts if row[0] == 1}


def check_interval_certificate():
    """Independent, three-parameter certificate for p=x in the open unit ball.

    Write y=x^2. The potential is [(c-y)(y-a)(y-b)]^2 - y^7/T.
    The derivative in y, multiplied by T, is a sextic. Six changes of
    sign in disjoint positive intervals account for all its roots.
    """
    T, e, d = PARAM.gens()
    a, b, c = e*e, d*d, 1-d

    def scaled_derivative(y):
        f = (c-y)*(y-a)*(y-b)
        fp = (c-y)*(2*y-a-b)-(y-a)*(y-b)
        return 2*T*f*fp-7*y**6

    cuts = [a, (3*a+b)/4, b, (3*b+c)/4, c, 2*c]
    assert sign(a) > 0 and all(sign(y-x) == 1 for x, y in zip(cuts, cuts[1:]))
    signs = [sign(scaled_derivative(y)) for y in cuts] + [-1]  # leading term -7y^6
    assert signs == [-1, 1, -1, 1, -1, 1, -1]
    # Two roots each in (a,b), (b,c), (c,infinity). Only (b,c)
    # supplies accepted nonzero signs. x=0 supplies the zero sign.
    print("Three formal parameters: 13 critical points, 2 negative, 1 zero,"
          " 2 positive accepted.")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so all checks are performed.")
    check_interval_certificate()
    T, e, d = PARAM.gens()
    assert sign(T*d**5-e**2*T-1) == 1
    assert sign(T*e*d-T*e-1) == -1
    assert signature([[ZERO, T], [T, ZERO]]) == 0
    assert signature([[-ONE, ONE], [ONE, -ONE]]) == -1
    ctx = ring(1)
    x, T, e, d = ctx.gens()
    # x^5=x^3 has a triple zero and simple roots -1,+1.
    counts = joint_signs(hermite_query(5, [terms(x**3)]), [x, x*x-1], ctx.constant(1))
    assert counts == {(-1, 0): 1, (0, -1): 1, (1, 0): 1}
    print("Nonreduced system", counts, flush=True)
    # x^3=-x, y^3=y: the nonreal conjugate pairs contribute no signature.
    ctx = ring(2)
    x, y, T, e, d = ctx.gens()
    counts = joint_signs(hermite_query(3, [terms(-x), terms(y)]), [x, y], ctx.constant(1))
    assert counts == {(0, -1): 1, (0, 0): 1, (0, 1): 1}
    print("Two-variable system", counts, flush=True)
    ctx = ring(1)
    x = ctx.gens()[0]
    assert sign_list(ctx, [ctx.constant(0), ctx.constant(1)]) == {(0, 1)}
    print("Constant controls passed.", flush=True)
    # For p=x the witnesses -1/2, 0, 1/2 lie strictly in the three
    # regions at these rational margins. The third parameter stays formal.
    # This specialization is for this example only.
    margins = None if "--full" in sys.argv else (ctx.constant(1)/8, ctx.constant(1)/4)
    assert sign_list(ctx, [x], margins) == line_sign_list(ctx, [x]) == {(-1,), (0,), (1,)}
    # Two distinct roots closer than ordinary floating-point resolution
    # near 1/2. Neither a fixed rational gap nor a numeric grid is used.
    close = [2*x-1, 2**200*(2*x-1)-1, ctx.constant(0)]
    assert line_sign_list(ctx, close) == {
        (-1, -1, 0), (0, -1, 0), (1, -1, 0), (1, 0, 0), (1, 1, 0)}
    assert line_sign_list(ctx, [x+1]) == {(1,)}
    # The only zero is outside the open ball. Using a positive
    # ball margin rules out the artificial zero pattern near x=-1.
    assert sign_list(ctx, [x+1], (ctx.constant(1)/32, ctx.constant(1)/4)) == {(1,)}
    print("All three signs for x, only positive for x+1 on (-1,1).")


if __name__ == "__main__":
    main()
