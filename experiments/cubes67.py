#!/usr/bin/env python3
"""Check a planar realization and the small tables for the two C++ searches."""
from itertools import combinations, combinations_with_replacement
from math import gcd


def require(value):
    if not value:
        raise AssertionError("certificate check failed")


# Columns of the planar projection, indexed from the least significant bit.
COLUMNS = ((3869, 6503), (-23087, 98479), (78139, 21983), (1931, -54973),
           (87067, -27611), (17419, 51071), (-12647, -86257))
WITNESS6 = (54,10,44,26,63,22,36,29,25,7,48,5,41,35,49)
WITNESS7 = (0,1,6,10,21,23,24,36,43,45,51,58,61,62,
            71,79,80,91,92,102,105,108,112,115)


def digits(x):
    return tuple((x >> i) & 1 for i in range(7))


def difference(x, y):
    return tuple(a-b for a, b in zip(digits(x), digits(y)))


def tables():
    lookup = {}
    for x in range(64):
        for y in range(64):
            key = x^y, x&(x^y)
            require(lookup.setdefault(key, difference(x,y)) == difference(x,y))
    require(len(lookup) == len(set(lookup.values())) == 3**6)
    fourths = 0
    for x,y,z in combinations(range(64),3):
        inferred = set()
        for a,b,c in [(x,y,z), (y,x,z), (z,x,y)]:
            v = tuple(i+j-k for i,j,k in zip(digits(b),digits(c),digits(a)))
            if set(v) <= {0,1}:
                inferred.add(sum(u<<i for i,u in enumerate(v)))
        disjoint = any(a&b == 0 for a,b in [(x^y,x^z), (x^y,y^z), (x^z,y^z)])
        require(inferred == ({x^y^z} if disjoint else set()))
        fourths += len(inferred)
    require(fourths == 19264)
    print("Q6 difference vectors", len(lookup), "triples with completions", fourths)


def project(x):
    return tuple(sum(u * a for u, a in zip(digits(x), row)) for row in zip(*COLUMNS))


def check_cube(d, witness):
    require(max(witness)<2**d and min(witness)>=0)
    sums = {tuple(i+j for i,j in zip(digits(a), digits(b)))
            for a,b in combinations_with_replacement(witness,2)}
    require(len(sums) == len(witness)*(len(witness)+1)//2)
    points = [project(x) for x in range(2**d)]
    require(len(set(points)) == len(points))
    # Integer positional encoding, injective also on signed differences.
    u = [sum(bit*3**i for i,bit in enumerate(digits(x))) for x in range(2**d)]
    require(all(a<b for a,b in zip(u,u[1:])))
    circles, forms = set(), {}
    rainbow = set()
    for i,j,k in combinations(range(2**d),3):
        x,y = points[i]
        a,b = points[j][0]-x, points[j][1]-y
        c,e = points[k][0]-x, points[k][1]-y
        q = 2*(a*e-b*c)
        require(q != 0)
        f,h = a*a+b*b, c*c+e*e
        s,t = e*f-b*h,a*h-c*f
        numerator, denominator = s*s+t*t, q*q
        g = gcd(numerator,denominator)
        r = (numerator//g,denominator//g)
        key = tuple(sorted((u[j]-u[i],u[k]-u[j])))
        require(forms.setdefault(r,key) == key)
        # Compare absolute center and squared radius by reduced integers.
        g = gcd(gcd(s,t),q) * (1 if q>0 else -1)
        circle = (q//g, (s+x*q)//g, (t+y*q)//g, r)
        require(circle not in circles)
        circles.add(circle)
        if i in witness and j in witness and k in witness:
            require(r not in rainbow)
            rainbow.add(r)
    print("Q", d, "points", len(points), "triangles", len(circles),
          "radii", len(forms), "witness pair sums", len(sums), "witness radii",len(rainbow))


if __name__ == "__main__":
    tables()
    check_cube(6, WITNESS6)
    check_cube(7, WITNESS7)
