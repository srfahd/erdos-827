"""Independent check of Fernando Moreno Ruiz's 56 projected vectors.

https://github.com/f3rnandomoreno/erdos-827-distinct-circumradii/blob/1cb87c4ea5cb0612ab1cfc87f582593e088e9c3c/finite.tex
Run python3 -B experiments/moreno.py without -O.
"""

from fractions import Fraction
from itertools import combinations
from collections import Counter

if not __debug__:
    raise RuntimeError("Run without -O")
columns = [
    (-270, 692),
    (-427, 0),
    (250, -906),
    (77, 6),
    (761, 753),
    (-23, 643),
    (842, -827),
    (-186, -191),
]
edges = list(combinations(range(8), 2))
W = [
    tuple(sign * (4 * (k in e) - 1) for k in range(8))
    for sign in (1, -1)
    for e in edges
]
P = [tuple(sum(a * b for a, b in zip(w, col)) for col in zip(*columns)) for w in W]
assert len(set(P)) == 56


def vector(i, j):
    return tuple(b - a for a, b in zip(P[i], P[j]))


def norm(v):
    return sum(x * x for x in v)


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


# For a fixed chord i,j and a third vertex k, the circumcentre relative
# to i is (v+t*rot90(v))/2. Two equal t's mean four concyclic points.
triangles = quadruples = 0
for i, j in combinations(range(56), 2):
    v = vector(i, j)
    parameters = set()
    for k in range(j + 1, 56):
        w = vector(i, k)
        d = cross(v, w)
        assert d != 0
        t = Fraction(norm(w) - v[0] * w[0] - v[1] * w[1], d)
        assert t not in parameters
        quadruples += len(parameters)
        triangles += 1
        parameters.add(t)
assert triangles == 27720 and quadruples == 367290
print(
    "Distinct points, noncollinear triples, nonconcyclic quadruples:",
    len(P),
    triangles,
    quadruples,
)

# Give each projected pair sum a bit, and check that all pair-sum
# equalities lift back to R^8, so the two Sidon problems agree exactly.
pair = [[0] * 56 for _ in P]
bits, lift = {}, {}
count = Counter()
for i, j in combinations(range(56), 2):
    s = tuple(a + b for a, b in zip(P[i], P[j]))
    exact = tuple(a + b for a, b in zip(W[i], W[j]))
    assert lift.setdefault(s, exact) == exact
    pair[i][j] = pair[j][i] = bits.setdefault(s, 1 << len(bits))
    count[s] += 1
assert len(bits) == 883 and sum(n * (n - 1) // 2 for n in count.values()) == 2268
print(
    "Pair sums, parallelograms:",
    len(bits),
    sum(n * (n - 1) // 2 for n in count.values()),
)


def extend(chosen, used, x):
    # The new sums with x are automatically distinct by cancellation.
    row = pair[x]
    for y in chosen:
        b = row[y]
        if b & used:
            return None
        used |= b
    return used


def positive(chosen, used, start, degrees, d):
    # Vertex 0 has maximum degree d, with neighbours 1..d.
    # Sort indices by decreasing degree within its two vertex blocks.
    if len(chosen) == 16:
        raise AssertionError("16 positive Sidon points")
    if len(chosen) >= 8 and all(
        degrees[k] >= degrees[k + 1] for k in range(1, 7) if k != d
    ):
        yield chosen, used
    for x in range(start, 28):
        i, j = edges[x]
        if degrees[i] == d or degrees[j] == d:
            continue
        more = extend(chosen, used, x)
        if more is None:
            continue
        degrees[i] += 1
        degrees[j] += 1
        yield from positive(chosen + [x], more, x + 1, degrees, d)
        degrees[i] -= 1
        degrees[j] -= 1


def positive_seeds():
    # Global negation ensures >=8 positives, hence maximum degree >=2.
    for d in range(2, 8):
        star = list(range(d))
        used = sum(pair[i][j] for i, j in combinations(star, 2))
        yield from positive(star, used, 7, [d] + [1] * d + [0] * (7 - d), d)


calls = Counter()


def finish(chosen, used, negative, goal):
    calls[len(chosen)] += 1
    if len(chosen) == goal:
        return chosen
    # A vertex already creating a repeated sum cannot occur in any extension.
    good = []
    for x in negative:
        more = extend(chosen, used, x)
        if more is not None:
            good.append((x, more))
    while len(chosen) + len(good) >= goal:
        x, more = good.pop()
        result = finish(chosen + [x], more, [y for y, _ in good], goal)
        if result is not None:
            return result
    return None


seeds = list(positive_seeds())
assert Counter(len(s) for s, _ in seeds) == {8: 749, 9: 738, 10: 415, 11: 56}
print("Positive seeds by size:", sorted(Counter(len(s) for s, _ in seeds).items()))
for s, u in seeds:
    assert finish(s, u, range(28, 56), 16) is None
print("No Sidon 16-set; search calls by depth:", sorted(calls.items()))
# As a positive control seek a 15-set and check all actual squared radii.
for s, u in seeds:
    witness = finish(s, u, range(28, 56), 15)
    if witness:
        break
assert witness and len(witness) == 15
radii = set()
for i, j, k in combinations(witness, 3):
    v, w = vector(i, j), vector(i, k)
    radii.add(Fraction(norm(v) * norm(w) * norm(vector(j, k)), 4 * cross(v, w) ** 2))
print(
    "Witness (+/- ij), distinct radii:",
    " ".join(("+" if x < 28 else "-") + "%d%d" % edges[x % 28] for x in witness),
    len(radii),
)
assert len(radii) == 455
