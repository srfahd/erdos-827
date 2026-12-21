"""Exact finite tests for six.md. Only the Python standard library is needed."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product


def labels(p):
    """Build the circle x² - d y² = 1 over F_{p²}, using pairs for F_{p²}."""
    residues = {j*j%p for j in range(p)}
    c = next(j for j in range(p) if j not in residues)
    def mul(a,b):
        x,y = a
        u,v = b
        return (x*u+c*y*v)%p, (x*v+y*u)%p
    field = list(product(range(p),repeat=2))
    squares = {mul(x,x):[] for x in field}
    for x in field:
        squares[mul(x,x)].append(x)
    d = next(x for x in field if x not in squares)
    circle = set()
    for y in field:
        r,s = mul(d,mul(y,y))
        for x in squares.get(((1+r)%p,s),[]):
            circle.add(x+y)
    assert len(circle)==p*p+1
    half = sorted(z for z in circle if z < tuple(-v%p for v in z))
    assert len(half)*2==len(circle)
    differences = {tuple((x-y)%p for x,y in zip(u,v)) for u,v in permutations(half,2)}
    assert len(differences)==len(half)*(len(half)-1)
    return half


def affine_span(points,p):
    """Canonical reduced row space of homogeneous points."""
    rows = [[1,*point] for point in points]
    rank = 0
    for j in range(5):
        i = next((i for i in range(rank,len(rows)) if rows[i][j]),None)
        if i is None:
            continue
        rows[rank],rows[i] = rows[i],rows[rank]
        a = pow(rows[rank][j],-1,p)
        row = rows[rank] = [v*a%p for v in rows[rank]]
        for k,r in enumerate(rows):
            if k!=rank and r[j]:
                rows[k] = [(x-r[j]*y)%p for x,y in zip(r,row)]
        rank += 1
    return tuple(tuple(r) for r in rows[:rank])


def check(p):
    U = labels(p)
    planes = Counter(affine_span(t,p) for t in combinations(U,3))
    assert all(len(span)==3 for span in planes)
    # A plane with m labels occurs once per three-element subset.
    assert set(planes.values()) <= {1,4}
    count = sum(x==4 for x in planes.values())
    print(p,len(U),"labels,",count,"planes with four,", "none with five")
    if p in (5,7):
        ranks = Counter(len(affine_span(t,p))-1 for t in combinations(U,6))
        assert set(ranks) <= {3,4}
        print("  affine dimensions of six-element subsets",dict(sorted(ranks.items())))


if __name__ == "__main__":
    for p in (3,5,7,11):
        check(p)
    alpha = F(34,95)
    assert 4*alpha<F(3,2)
    assert 5*alpha==6-F(80,19)
    for v in range(1,7):
        for a in range(min(v-1,4)+1):
            s = v-1-a
            assert v-2*s-2*(a+1)==-v
    print("All orbit exponents and the four-cycle sampling balance passed.")
