#!/usr/bin/env python3
"""Check the 37-point obstruction to one proposed counting lemma.

Source https://github.com/lefttosolve2/open-math-agents/issues/279043
This is an external example, not a counterexample to n_5 <= 37.
"""
from itertools import combinations
from math import comb, lcm

if __package__:
    from . import cube
else:
    import cube


def main():
    params = [*range(-19, -1), *range(2, 21)]
    scale = lcm(*map(abs, params))
    # Integer homothety of the rational hyperbola configuration.
    points = [(a*scale, scale//a) for a in params]
    cube.certify_position(points)
    radii = cube.radius_table(points)
    for ids, radius in radii.items():
        a, b, c = (params[i] for i in ids)
        numerator = scale**2 * ((a*b)**2 + 1) * ((b*c)**2 + 1) * ((a*c)**2 + 1)
        cube.check(4*(a*b*c)**2*radius == numerator, "Squared radius formula")

    def triangles(ids):
        return [radii[t] for t in combinations(ids, 3)]

    pairs = [{params.index(t), params.index(-t)} for t in range(2, 6)]
    count = 0
    for ids in combinations(range(len(points)), 5):
        if any(pair.issubset(ids) for pair in pairs):
            count += 1
            cube.check(len(set(triangles(ids))) < 10, "No repeated radius")
    cube.check(count == 4*comb(35, 3) - 6*33 == 25982 > 21978, "Bad support count")
    ids = tuple(params.index(t) for t in range(2, 7))
    cube.check(len(set(triangles(ids))) == 10, "Expected rainbow subset")
    print(f"Prior example: {count} five-sets covered. Parameters 2 through 6 are rainbow.")


if __name__ == "__main__":
    main()

