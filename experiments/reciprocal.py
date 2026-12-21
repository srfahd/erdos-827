"""Small-prime checks for four.md, §§1–2. No asymptotic inference."""
from collections import Counter
from itertools import permutations
from fractions import Fraction


def examples(p):
    labels = [(j, pow(j, -1, p)) for j in range(1, (p+1)//2)]
    differences = [((a-c) % p, (b-d) % p)
                   for (a,b), (c,d) in permutations(labels, 2)]
    assert len(set(differences)) == len(differences)
    for n in (5, 6):
        # The first family has no parallel columns. The second has a pair.
        # Start with v-1 slopes and append the negative of the sum.
        for parallel in (False, True):
            slopes = list(range(n-1))
            if parallel:
                slopes[1] = 0
            columns = [(1,i) for i in slopes]
            columns.append((1-n, -sum(slopes)))
            if not parallel:
                # The last slope of the first family can coincide with
                # the central slope. Adjust the final two columns.
                for t in range(1, p):
                    columns[-2:] = [(t,n-2), (2-n-t,-sum(slopes))]
                    if all((a*d-b*c) % p for (a,b), (c,d) in permutations(columns,2)):
                        break
                else:
                    raise AssertionError("no nonparallel instance")
            assert all((a%p or b%p) for a,b in columns)
            assert all(sum(row)%p==0 for row in zip(*columns))
            assert any((a*d-b*c)%p for (a,b),(c,d) in permutations(columns,2))
            assert parallel == any(not (a*d-b*c)%p for (a,b),(c,d) in permutations(columns,2))
            def evaluate(z):
                return tuple(sum(a*b for a,b in zip(row,coord))%p
                             for row in zip(*columns) for coord in zip(*z))
            fibers = Counter(evaluate(z) for z in permutations(labels,n))
            maximum = max(fibers.values())
            assert maximum <= 12*p**(n-4)
            print(p,n, "parallel" if parallel else "ordinary",
                  sum(fibers.values()), "trials, largest fiber", maximum)


if __name__ == "__main__":
    for p in (13,17,19):
        examples(p)
    # Endpoints for M = n^b. After thinning by n^(-a), the expected
    # numbers of surviving six- and five-point conflicts must both fit.
    for b in (Fraction(5,2),Fraction(3)):
        a = (b-Fraction(5,2))/5
        target = Fraction(1,2)-a
        assert b-2-6*a == target
        assert b-Fraction(5,2)-5*a <= target
        assert target == 1-b/5
    print("Both endpoint balances passed.")
