"""Reference composition of the finite formula in reconstruction.md.

The full table count is prohibitive. The command-line entry only exercises
small fixtures. threshold(k) specifies the general composition and grows too
fast to run on the full geometric problem for k >= 4.
"""
from itertools import combinations, permutations
from math import prod

if __package__:
    from . import cube, filtering, hermite, radical, sharp, table
else:
    import cube
    import filtering
    import hermite
    import radical
    import sharp
    import table


class Signs:
    """Compile or evaluate exactly the same predicates, even for inactive slots.

    All radicands are guarded at introduction. The placeholder value of
    a test in a disabled branch is never used to activate a slot.
    """
    def __init__(self, vector=None):
        self.vector = vector
        self.tests = []
        self.indices = {}

    def __call__(self, t):
        if isinstance(t, radical.Term):
            sa, sb, sd = self(t.a), self(t.b), self(t.d)
            diff = self(t.a*t.a - t.b*t.b*t.d)
            if not sb or sd <= 0:
                return sa
            if not sa or sa == sb:
                return sb
            return sa*diff
        if isinstance(t, int):
            return (t > 0) - (t < 0)
        if t.is_constant():
            return hermite.sign(t)  # Only the constant coefficient can occur.
        key = tuple((tuple(a), str(c)) for a, c in t.terms())
        if key not in self.indices:
            self.indices[key] = len(self.tests)
            self.tests.append(t)
        return 0 if self.vector is None else self.vector[self.indices[key]]


def squared(v):
    return v[0]*v[0] + v[1]*v[1]


def delta(a, b):
    """Numerator of b-a; the positive denominator is a[2]*b[2]."""
    return b[0]*a[2]-a[0]*b[2], b[1]*a[2]-a[1]*b[2]


def det(rows):
    n = len(rows)
    result = 0
    for p in permutations(range(n)):
        inversions = sum(i > j for i, j in combinations(p, 2))
        result += (-1)**inversions * prod(row[i] for row, i in zip(rows, p))
    return result


def rho(a, b, c):
    """Numerator and denominator of the squared radius in homogeneous coordinates."""
    z = a[2]*b[2]*c[2]*det((a, b, c))
    return prod(squared(delta(u, v)) for u, v in ((a, b), (a, c), (b, c))), 4*z*z


def centres(a, b, radius, sign):
    """Anchor arguments have third coordinate 1."""
    p, q = radius
    dx, dy = delta(a, b)
    h = q*(dx*dx+dy*dy)
    disc = h*(4*p-h)
    hs, ds = sign(h), sign(disc)
    t = radical.Term(next(radical.indices), disc, 0, 1)
    for branch in (1, -1):
        centre = ((a[0]+b[0])*h-branch*dy*t, (a[1]+b[1])*h+branch*dx*t, 2*h)
        yield centre, radius, hs > 0 and ds >= 0


def intersections(c1, c2, sign):
    u, (p, q), on1 = c1
    w, (r, s), on2 = c2
    z = u[2]*w[2]
    dx, dy = delta(u, w)
    d = dx*dx + dy*dy
    h = d*q*s + (p*s-r*q)*z*z
    den = 2*d*q*s
    disc = 4*p*q*s*s*d*z*z - h*h
    ds, rs = sign(d), sign(disc)
    t = radical.Term(next(radical.indices), disc, 0, 1)
    for branch in (1, -1):
        x = den*w[2]*u[0]+h*dx-branch*dy*t
        y = den*w[2]*u[1]+h*dy+branch*dx*t
        yield (x, y, z*den), on1 and on2 and ds > 0 and rs >= 0


def block_slots(block, sign):
    for p in block:
        yield p, True
    radii = [rho(*triple) for triple in combinations(block, 3)]
    circles = [c for a, b in combinations(block, 2) for r in radii
               for c in centres(a, b, r, sign)]
    for c1, c2 in combinations(circles, 2):
        yield from intersections(c1, c2, sign)


def decode(blocks, sign):
    points, enabled, indices = [], [], []
    for i, block in enumerate(blocks, start=1):
        for slot, valid in block_slots(block, sign):
            if valid:
                enabled.append(len(points))
                indices.append(i)
            points.append(slot)
    # During compilation formulas are formed even for disabled records.
    # Only predicates on enabled slots enter the final hypergraph.
    ids = range(len(points))
    active = set(enabled)
    forbidden, conflicts, triangles = [], [], []
    for a, b in combinations(ids, 2):
        dx, dy = delta(points[a], points[b])
        if (sign(dx), sign(dy)) == (0, 0) and {a, b} <= active:
            forbidden.append((a, b))
    for t in combinations(ids, 3):
        p = tuple(points[i] for i in t)
        valid = sign(det(p)) != 0
        if not valid and set(t) <= active:
            forbidden.append(t)
        triangles.append((t, rho(*p), valid))
    for t in combinations(ids, 4):
        rows = [(x*z, y*z, x*x+y*y, z*z) for x, y, z in (points[i] for i in t)]
        if sign(det(rows)) == 0 and set(t) <= active:
            forbidden.append(t)
    for (a, (p, q), va), (b, (r, s), vb) in combinations(triangles, 2):
        if sign(p*s-r*q) == 0 and va and vb and set(a+b) <= active:
            conflicts.append(set(a+b))
    return table.Table(enabled, forbidden, conflicts, blocks=indices)


def generate(ctx, blocks):
    compiler = Signs()
    decode(blocks, compiler)
    for vector in hermite.sign_list(ctx, compiler.tests):
        evaluator = Signs(vector)
        result = decode(blocks, evaluator)
        if evaluator.indices != compiler.indices:
            raise ArithmeticError("Predicate order changed")
        yield result


def threshold(k):
    """Exact symbolic prescription, not a practical numeric solver. See module note."""
    if k < 0:
        raise ValueError("k must be nonnegative")
    if k <= 3:
        return k
    U, b = 2*k**5+6, 3*k
    L = 1+(U-1).bit_length()
    ctx = hermite.ring(2*b*L)
    values = iter(ctx.gens())
    blocks = [[(next(values), next(values), 1) for _ in range(b)] for _ in range(L)]
    counts = filtering.sum_until_zero(generate(ctx, blocks), k, U)
    if counts[-1]:
        raise ArithmeticError("No stopping size within proven cutoff")
    return len(counts)-1


def main():
    check = cube.check
    check([threshold(k) for k in range(4)] == [0, 1, 2, 3], "Initial values")
    # Two-point blocks generate no intersections. This restricted input checks
    # table construction, contact supports and coefficient extraction together.
    ctx = hermite.ring(1)
    fixed = [tuple(ctx.constant(i) for i in point)+(1,) for point in sharp.POINTS]
    blocks = [fixed[i:i+2] for i in range(0, 6, 2)]
    rows = list(generate(ctx, blocks))
    check(len(rows) == 1 and len(rows[0].conflicts) == 3, "Wrong conflict supports")
    check(filtering.sum_until_zero(rows, 5, 7) == table.coefficients(rows[0], 5)+(0,),
          "Filtered coefficient mismatch")
    check(table.first_missing(rows, 5, 7) == 7, "Wrong restricted threshold")
    check(table.inclusion_exclusion(rows[0], 5) == table.coefficients(rows[0], 5),
          "Coefficient mismatch")
    # Replay an ordinary variable sign at two coincident slots and apart.
    x = ctx.gens()[0]
    line = [[(0, 0, 1), (x, 0, 1)]]
    compiler = Signs()
    decode(line, compiler)
    check(len(compiler.tests) == 1, "One sign expected")
    for v in (-1, 0, 1):
        check(bool(decode(line, Signs((v,))).forbidden) == (v == 0), "Coincidence")
    # Homogeneous intersection formulas agree with the independent exact
    # point fixture of radical.py, including the inactive conjugate branch.
    sign = Signs()
    a, b = (-1, 0, 1), (1, 0, 1)
    c, d = (0, 1, 1), (2, 1, 1)
    u, v = centres(a, b, (5, 2), sign)
    w, _ = centres(c, d, (17, 4), sign)
    for (p, on), (sx, sy), (m, n) in zip(intersections(u, w, sign),
                                         [(-1, 1), (1, -1)], [(-1, 2), (1, 1)]):
        check(on and (sign(p[0]-m*p[2]), sign(p[1]-n*p[2])) == (sx, sy),
              "Intersection mismatch")
    check(not any(on for _, on in intersections(v, w, sign)), "Conjugate")
    print("Formula fixtures passed: initial values, restricted six points, "
          "sign replay, homogeneous intersections. No new n_k evaluated.")


if __name__ == "__main__":
    main()
