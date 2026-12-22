"""Exact certificate for rigid-product.md. Python 3 standard library only.

Run python3 -B -O experiments/rigid_product.py from the repository root.
No floating point calculations are used, including in the inverse test.
"""

from fractions import Fraction as Q
from itertools import combinations
from math import comb, isqrt

S = 10**42
RHO = Q(1, 10**38)
# Integer numerators of the 20 seed points. The denominator is S.
SEED = (
    (0, 0),
    (1000000000000000000000000000000000000000000, 0),
    (584969718142090909587407756665996584424792, 194210053244756194830944771547183004147577),
    (1115848559885479763945007727285359384850750, 65938209001196065587971087477224345621431),
    (643412058084651486576814934444946709999566, 229705924884219064563282788375254934517351),
    (16059377253747070609363827475677892540394, 40143739754912169300105241558478315148319),
    (772526926303607638504722260795224813994030, 457462763409472080641024448222982425910911),
    (-167999946301722367704790240062693981416277, -227707133278492994684497039832841685307784),
    (-41057974058745484920192837275897458170682, 585299638613193270125774044663237771985322),
    (882134738520666807995588963933509991411267, -544381961648381984514780574572642222577521),
    (1255903773385295535060334383868545616359243, 659254410568317430506750991348489377188785),
    (980224582179432155108876340329801367407365, 149370610762258494038528650368467391216864),
    (-98346690895189035028859797177194233447077, -556681462827716848023476085986279563747259),
    (687643961231191352610068459352164014959023, -557466745003669226392929829793259867189989),
    (-42926230351148183843877413555085015005923, -256339110507794925474772845555741632672665),
    (-261793354203725342025790943996901412093168, 51885652970894501354315068377833093790042),
    (581089007000641921340590007368422608615866, 477066358922727266808640693240339754502976),
    (663614489421170051560736098951060435210760, 288770610041005808413255355929374844337406),
    (627973320803704537424362709894989819827277, 334424390067476045555491551087456055753049),
    (544878926535184047996301228647283065972199, -195885639204575848562906045408672042603788),
)
TRIPLES = (
    (3, 6, 15), (1, 2, 7), (0, 9, 10), (3, 8, 12), (12, 16, 19),
    (8, 9, 15), (5, 9, 13), (2, 10, 19), (5, 15, 16), (4, 9, 17),
    (7, 13, 15), (0, 3, 17), (6, 10, 16), (5, 6, 17), (1, 16, 17),
    (4, 6, 15), (3, 7, 18), (1, 15, 18), (1, 6, 8), (13, 17, 19),
    (8, 17, 18), (8, 13, 14), (3, 14, 15), (4, 12, 18), (1, 3, 13),
    (1, 5, 10), (0, 14, 16), (6, 7, 12), (2, 12, 14), (7, 11, 17),
    (10, 13, 18), (4, 11, 14), (3, 5, 19), (2, 15, 17), (4, 8, 10),
    (7, 9, 19), (0, 1, 19),
)


def check(test, name):
    if not test:
        raise ArithmeticError(name)


def sub(a, b):
    return a[0] - b[0], a[1] - b[1]


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def norm2(a):
    return dot(a, a)


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def check_seed():
    check(len(SEED) == 20 and SEED[:2] == ((0, 0), (S, 0)), "seed frame")
    check(all(norm2(a) < 4*S*S for a in SEED), "seed coordinates")
    lengths = sorted(norm2(sub(a, b)) for a, b in combinations(SEED, 2))
    check(lengths[0]*10000 > 18*S*S and lengths[-1]*10 < 34*S*S, "length range")
    check(all((y-x)*20000 > S*S for x, y in zip(lengths, lengths[1:])),
          "distance separation")
    marks = set(TRIPLES)
    check(len(marks) == len(TRIPLES) == 37, "distinct marks")
    diameters = {}
    for t in combinations(range(20), 3):
        a, b, c = (SEED[i] for i in t)
        u, v = sub(a, b), sub(a, c)
        area = det(u, v)
        check(abs(area)*100000 > 39*S*S, "seed determinant")
        if t in marks:
            check(abs(area)*1000 > 21*S*S, "marked determinant")
        for p, q, r in ((a, b, c), (b, c, a), (c, a, b)):
            check(abs(dot(sub(p, q), sub(p, r)))*100000 > 6*S*S, "right angle")
        diameters[t] = Q(norm2(u)*norm2(v)*norm2(sub(u, v)), area**2*S*S)

    check(marks <= diameters.keys(), "triangle indices")
    ref = diameters[TRIPLES[0]]
    check(2 < ref < 3, "reference squared diameter")
    check(all(abs(diameters[t]/ref - 1) < Q(3, 10**41) for t in marks),
          "relative residual")
    ordered = sorted(diameters, key=diameters.get)
    for a, b in zip(ordered, ordered[1:]):
        if not (a in marks and b in marks):
            check(diameters[b]/diameters[a] > 1+Q(7, 10**7), "other radius gap")
    degrees = [sum(set(t).isdisjoint(u) for u in marks) for t in marks]
    check(min(degrees) == 19 and sum(degrees) == 2*397, "seed disjointness graph")
    print("Seed: 190 distinct side lengths, 37 marked triangles, 397 disjoint pairs.")
    return ref


def gradient(t):
    # Derivative of log R in the 36 free real coordinates. The factor S
    # compensates for using unscaled integer position differences.
    g = [Q(0)]*40
    for _ in range(3):
        i, j, k = t
        u, v = sub(SEED[i], SEED[j]), sub(SEED[i], SEED[k])
        da = v[1]-u[1], u[0]-v[0]
        for r in range(2):
            g[2*i+r] = S*(Q(u[r], norm2(u)) + Q(v[r], norm2(v)) - Q(da[r], det(u, v)))
        t = j, k, i
    return g[4:]


def inverse(matrix):
    n = len(matrix)
    aug = [row + [Q(i == j) for j in range(n)] for i, row in enumerate(matrix)]
    for col in range(n):
        pos = next((i for i in range(col, n) if aug[i][col]), None)
        check(pos is not None, "singular rounded Jacobian")
        aug[col], aug[pos] = aug[pos], aug[col]
        pivot = aug[col][col]
        base = aug[col] = [v/pivot for v in aug[col]]
        for i in range(n):
            if i != col and aug[i][col]:
                factor = aug[i][col]
                aug[i] = [a-factor*b for a, b in zip(aug[i], base)]
    return [row[n:] for row in aug]


def check_contraction():
    ref = gradient(TRIPLES[0])
    jac = [[a-b for a, b in zip(gradient(t), ref)] for t in TRIPLES[1:]]
    check(len(jac) == 36 and all(len(row) == 36 for row in jac), "Jacobian size")
    # Round entries before exact inversion to shorten integer arithmetic.
    scale = 10**10
    rounded = [[Q(round(a*scale), scale) for a in row] for row in jac]
    check(all(2*scale*abs(x-y) <= 1 for a, b in zip(jac, rounded)
              for x, y in zip(a, b)), "Jacobian rounding")
    b = inverse(rounded)
    for i, row in enumerate(b):
        for j, col in enumerate(zip(*rounded)):
            check(sum(x*y for x, y in zip(row, col)) == int(i == j), "inverse identity")
    check(max(sum(map(abs, row)) for row in b) < 29, "inverse row sum")
    check(Q(29*36, 2*scale) < Q(1, 10**7), "inverse residual bound")
    rho = RHO
    check((Q(4, 100)+3*rho)**2 < Q(18, 10000) and
          (2-3*rho)**2 > Q(34, 10), "side length bounds throughout ball")
    check(Q(21, 1000)-12*rho > Q(2, 100), "marked determinants throughout ball")
    check(Q(39, 100000)-12*rho > Q(38, 100000), "all determinants throughout ball")
    check(24*rho < Q(5, 100000) and 12*rho < Q(6, 100000), "side and dot gaps")
    hessian = 2*(27/Q(4, 100)**2 + 18/Q(2, 100) + 12**2/Q(2, 100)**2)
    check(hessian < 10**6, "second derivative bound")
    check(2*(9/Q(4, 100) + 12/Q(38, 100000)) < 10**5, "log diameter bound")
    check(2*10**5*rho < Q(7, 2*10**7), "logarithmic gap outside seed class")
    check(Q(1, 10**7) + 29*10**6*rho < Q(1, 2), "contraction")
    check(29*Q(3, 10**41) < rho/2, "center correction")
    print("Seed: rounded 36 by 36 Jacobian invertible, inverse row sums below 29.")


def product_marks():
    # Flatten (i,j) to 20*i + j. Record the seed side labels separately.
    marks = {}

    def add(t, seen):
        check(t not in marks, "coincident marked triples")
        marks[t] = {frozenset(pair) for pair in combinations(seen, 2)}

    for t in TRIPLES:
        for j in range(20):
            add(tuple(20*i+j for i in t), t)
            add(tuple(20*j+i for i in t), t)
        add(tuple(21*i for i in t), t)
    check(len(marks) == 1517, "product marks")
    vertices = [(set(t), side_labels) for t, side_labels in marks.items()]
    degrees = [0]*len(vertices)
    for i, (a, sides) in enumerate(vertices):
        for j in range(i):
            b, others = vertices[j]
            if a.isdisjoint(b) and sides.isdisjoint(others):
                degrees[i] += 1
                degrees[j] += 1
    check(2*min(degrees) >= len(vertices), "product graph connectivity")
    check(sum(degrees) == 2*1092217, "disjoint pairs with no shared side length")
    print("Product: 1517 marked triangles, 1092217 eligible pairs, connected graph.")
    return marks.keys()


def check_product(ref, marks):
    # Approximate omega=(-1+i*sqrt(3))/2 by a rational complex number.
    v = isqrt(3*S*S)
    den = 2*S*S
    pts = [((2*x-u)*S-v*w, (2*y-w)*S+v*u)
           for x, y in SEED for u, w in SEED]
    check(len(set(pts)) == 400, "product coordinates")
    dist = [[norm2(sub(a, b)) for b in pts] for a in pts]
    check(max(map(max, dist)) < 16*den**2, "product diameter")
    area_cut = den**2 // (2*10**7)
    diameter = (ref*den**2) // 1
    tol = diameter // 10**18
    check(v*v <= 3*S*S < (v+1)**2 and 3*RHO + Q(1, S) < 4*RHO, "position error")
    check(Q(5, 10**8)-70*RHO > Q(4, 10**8), "area margin")
    check(4*16*70*RHO < 5000*RHO < Q(5, 10**8)**2/10**14, "circle margin")
    change = 2*(3*8*RHO*10**8 + 70*RHO/Q(4, 10**8))
    check(change < Q(1, 10**27) and
          2*(change + 10**5*RHO) < Q(1, 10**26), "relative error in squared diameter")
    check(diameter > 10**160 and 1 + ref*den**2/10**26 < tol, "window rounding")
    close = set()
    count = 0

    # For each chord, compare the cotangents at all higher-index vertices.
    # This tests every quadruple by taking its two lowest indices as chord.
    for i, (x, y) in enumerate(pts):
        di = dist[i]
        for j in range(i+1, 400):
            u, w = pts[j]
            dj = dist[j]
            ij = di[j]
            bins = set()
            for k in range(j+1, 400):
                a, b = pts[k]
                ax, ay, bx, by = x-a, y-b, u-a, w-b
                area = ax*by-ay*bx
                check(abs(area) > area_cut, "product determinant")
                cell = (10**14*(ax*bx+ay*by)) // area
                check(cell not in bins and cell-1 not in bins and cell+1 not in bins,
                      "cotangent gap")
                bins.add(cell)
                square = area*area
                if abs(ij*di[k]*dj[k] - diameter*square) <= tol*square:
                    close.add((i, j, k))
                count += 1
    check(count == comb(400, 3) == 10586800, "product triple count")
    check(close == marks, "full radius class")
    print("Product: all 10586800 triples pass, exactly the 1517 marks in the radius window.")


def main():
    ref = check_seed()
    check_contraction()
    marks = product_marks()
    check_product(ref, marks)


if __name__ == "__main__":
    main()
