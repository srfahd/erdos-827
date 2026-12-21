"""Finite exact checks for Three projections on a binary hierarchy.

Run with Python 3, without -O. These examples do not test the asymptotic
regularization, the existence of the generic chart or the selection theorem.
"""
from collections import Counter
from fractions import Fraction as R
from itertools import product


def scales():
    # Test the losses with rational arithmetic, including the first grid.
    T1 = R(1, 1000)
    s1 = T1 / 2**20
    T2 = s1 / 10**30
    s2 = T2 / 2**20
    e1, e2 = s1 / 10**24, s2 / 10**20
    b = e2 / 10**8
    h = b / 10**6
    xi = h / 10**6
    beta, gamma = R(43, 205), R(212, 205)
    assert 12*T2 + 3*b < e1 / 1000
    assert 10*h + 3*b < e2 / 1000
    assert 20*T2 < e1 / 2
    assert beta*h / 20 - gamma*xi > beta*xi / 2
    gain = R(508, 1000) - R(104, 205)
    assert gain == R(7, 10250)
    for T, s, e, zeta in ((T1, s1, e1, h/10), (T2, s2, e2, b/10)):
        delta = s / 10**10
        assert 4*zeta < delta
        assert 400*e < 2*delta
        assert 4*delta < R('0.01')*R('0.001')*s
        assert (R('1.05') / R('0.95'))**2 * 2 < R('1.6')**2
        if T == T1:
            count = -(-2 // delta)
            for level in range(1, 41):
                assert (1000*e*(count+1))**2 < (s/10)**2 * 2**level
            assert 28*R(83, 205) > 10
        else:
            assert 2*h < zeta / 2
        lower = R('0.95')*T - xi
        assert (R('0.51')*32 + 40*R('0.001'))*s < R('0.001')*lower
        assert 2*h < R('0.001')*lower
        assert R('33.6')*T < (1-xi)*R(11, 17)
        assert lower*gain > beta*h / 20
        gap = (12 - 18*R('0.51')) - (3 - R('0.4')*R('0.48'))
        assert gap == R('0.012') and gap * R('0.001')*s > 66*delta
    print('Scale and exponent comparisons passed. Product gain =', gain)


def smoothed(values, width):
    # Return width times the smoothed energy. Repeated sums keep multiplicity.
    sums = sorted(a+b for a in values for b in values)
    left = total = previous = 0
    for i, t in enumerate(sums):
        while t - sums[left] >= width:
            previous -= sums[left]
            left += 1
        total += width + 2*((i-left)*(width-t) + previous)
        previous += t
    return total


def tree(depth):
    # Points (x,x^2) at binary base-B fractions, with pivot (0,0).
    # In the opposite branch x is in [1,2). Choose X and the lift height
    # for the first two measurements. U = (x^2 + x^4)/x = x+x^3.
    # Work in units of 1/D^3 and leave the last bit unresolved.
    n = 2**depth
    B = n**100
    D = B**(depth-1)
    width = 100*D**2
    values = {}
    for bits in product((0, 1), repeat=depth-1):
        m = D + sum(bit*B**i for i, bit in enumerate(reversed(bits)))
        values[bits] = m*D**2 + m**3
    labels = list(values)

    def visit(selected, pos):
        vals = [values[t] for t in selected]
        energy = smoothed(vals, width)
        if pos == depth-2:
            assert len(vals) <= 2 and max(vals)-min(vals) < width
        else:
            parts = [[t for t in selected if t[pos] == b] for b in (0, 1)]
            if all(parts):
                x, y = [[values[t] for t in side] for side in parts]
                assert min(y)-max(x) > 10*max(width, max(x)-min(x), max(y)-min(y))
            a, b = [visit(side, pos+1) if side else 0 for side in parts]
            assert 0 <= energy-a-b and (energy-a-b)**2 <= 16*a*b
        # The exponent 2.6 is 13/5. Clear the fifth root.
        assert energy**5 <= (width*2**4)**5 * len(vals)**13
        return energy

    if depth == 4:
        masks = range(1, 1 << len(labels))
    else:
        masks = [(1 << len(labels))-1, 0xffff0001, 0x321f0a8c, 0xaaaa5555]
    for mask in masks:
        rows = [t for i, t in enumerate(labels) if mask >> i & 1]
        visit(rows, 0)
    print('Smoothed recursion passed at depth', depth, 'on', len(masks), 'subsets')


def graph(edges):
    # Check the ordered rectangle count, pruning and energy lower bound.
    rows, cols = {}, {}
    for a, b in edges:
        rows.setdefault(a, set()).add(b)
        cols.setdefault(b, set()).add(a)
    F = len(edges)
    K = max(len(rows), len(cols), len({a+b for a, b in edges}))
    threshold = R(F**2, 10*K**3)
    bad_x, bad_y = [
        {(a, c) for a in adj for c in adj if len(adj[a] & adj[c]) < threshold}
        for adj in (rows, cols)]
    diffs = Counter()
    good = Counter()
    rectangles = 0
    for a, b in edges:
        for c, d in edges:
            diffs[a-c, b-d] += 1
            if (a, d) in edges and (c, b) in edges:
                rectangles += 1
                if (a, c) not in bad_x and (b, d) not in bad_y:
                    good[a-c, b-d] += 1
    kept = sum(good.values())
    assert rectangles*K**4 >= F**4
    assert rectangles-kept <= 2*K**2*threshold**2
    assert 10*kept*K**4 >= 9*F**4
    for i in (0, 1):
        assert len({v[i] for v in good})*threshold <= K**2
    energy = sum(x*x for x in diffs.values())
    assert energy*len(good) >= kept**2
    assert 10000*energy*K**18 >= 81*F**12
    return rectangles-kept


def graphs():
    grid = list(product(range(3), range(4)))
    for mask in range(1, 1 << len(grid)):
        graph({v for i, v in enumerate(grid) if mask >> i & 1})
    # This band has a sparse boundary row so pruning is nonvacuous.
    band = {(a, b) for a in range(1, 32) for b in range(32) if 16 <= a+b < 48}
    pruned = graph(band | {(0, 17)})
    assert pruned > 0
    print('Graph checks passed on 4095 small graphs and a band with',
          pruned, 'pruned ordered rectangles')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    scales()
    tree(4)
    tree(6)
    graphs()
