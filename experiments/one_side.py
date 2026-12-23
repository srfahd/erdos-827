"""Exact checks for the three-base pivot lemma and the graph exponents."""
from fractions import Fraction as F
from itertools import combinations
from sympy import I, Matrix, Poly, expand, prod, symbols

z, w = symbols("z w")
X, Y = (z+w)/2, (z-w)/(2*I)


def check(test, note):
    if not test:
        raise ArithmeticError(note)


def q(p):
    a,b = p
    return (z-a-I*b)*(w-a+I*b)


def nd(p,r):
    a,b = p
    c,d = r
    det = (X-a)*(Y-d) - (X-c)*(Y-b)
    return q(p)*q(r), det**2/((a-c)**2+(b-d)**2)


def cmp(e,f):
    n,d = nd(*e)
    N,D = nd(*f)
    return Poly(expand(n*D-N*d), z,w,domain="QQ_I")


def matchings(t):
    if not t:
        yield []
    else:
        for i in range(1,len(t)):
            for u in matchings(t[1:i]+t[i+1:]):
                yield [(t[0],t[i])] + u


def general(t):
    return all(Matrix([[1,a,b,a*a+b*b] for a,b in u]).det()
               for u in combinations(t,4)) and all(
        Matrix([[1,a,b] for a,b in u]).det() for u in combinations(t,3))


def test(t):
    check(general(t), "general position")
    count = 0
    for m in matchings(t):
        curves = [cmp(e,f) for e,f in combinations(m,2)]
        check(curves[0].gcd(curves[1]).gcd(curves[2]).total_degree() == 0,
              "no common component")
        for (e,f),g in zip(combinations(m,2), curves):
            check(g.degree(z)==g.degree(w)==4, "full bidegree")
            for a,b in e:
                val = Poly(g.as_expr().subs(z,a+I*b),w,domain="QQ_I")
                expect = (w-a+I*b)**2 * prod(w-c+I*d for c,d in f)
                check(val.degree()==4 and val.monic()==Poly(expect,w,domain="QQ_I"),
                      "endpoint restriction")
        count += 1
    return count


count = test([(j,j*j) for j in range(1,7)])
# Three circles of radius 65 through the origin, two further points each.
t = [(2,-16),(2,16),(-26,52),(-24,36),(-117,39),(-115,55)]
check(general(t+[(0,0)]), "general position including true pivot")
for e in zip(t[::2],t[1::2]):
    n,d = nd(*e)
    check(expand((n-16900*d).subs({z:0,w:0}))==0, "common label at the origin")
count += test(t)
check(F(15,4)/5 > F(2,3) and F(15,4)*F(4,15) == 1, "graph bound")
check(F(3,4)/(1+F(1,24)) == F(18,25), "side bound")
print(f"OK: {count} matchings, degree and gcd tests, a genuine common pivot, graph bound.")
