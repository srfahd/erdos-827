# Independent exact recomputation of every exponent in incidences.md (Sections 3-6).
from fractions import Fraction as Fr

tau = Fr(11, 17)          # t = n^tau
X0 = Fr(5, 17)            # richness cutoff u >= n^X0
W = 4 - 2*tau             # number of candidate quadruples n^W
print("W =", W, " W+X0 =", W + X0)
assert W == Fr(46, 17) and W + X0 == 3

def sz_exponents(s):
    return Fr(2*s, 5*s-4), Fr(5*s-6, 5*s-4)   # exponents of (#points, #curves)

for s in (2, 3, 4, 5, 6, 8):
    print("s =", s, "SZ exponents (points, curves):", sz_exponents(s))

print("\nGlobal sanity: n points, n^W sextics from an 8-dim family:",
      sz_exponents(8)[0] + W*sz_exponents(8)[1])

rows = {}
for s, cost in ((8, 1), (6, 2), (5, 3)):
    q = Fr(5*s-4, 2)
    assert Fr(s)/q == sz_exponents(s)[0] and 1 - 1/q == sz_exponents(s)[1]
    # u*M <= n^{s/q} M^{1-1/q}  =>  M <= n^s u^{-q}
    # u*M <= n^{2/3} M^{2/3}    =>  M <= n^2 u^{-3}
    # u*M <= n                 =>  M <= n/u
    def terms(x):
        return (s - q*x + cost*x, 2 - 3*x + cost*x, 1 - x + cost*x)
    lo, hi = terms(X0), terms(Fr(1))
    mx = tuple(max(a, b) for a, b in zip(lo, hi))
    rows[s] = mx
    print(f"s={s} q={q} cost=u^{cost}: at u=n^(5/17): {lo}; at u=n: {hi}; max: {mx}")
assert rows[8] == (3, Fr(24, 17), 1)
assert rows[6] == (Fr(47, 17), Fr(29, 17), 2)
assert rows[5] == (Fr(95, 34), 2, 3)
print("3x3 table of the note reproduced exactly.")

# what if the class dimensions were one larger (no 'extra parameter')?
for s, cost in ((7, 2), (6, 3)):
    q = Fr(5*s-4, 2)
    print(f"counterfactual s={s}, cost u^{cost}: first term at cutoff = {s - q*X0 + cost*X0} (> 3 would break the estimate)")

# Section 5
grp = 1 + Fr(3, 2)*tau          # n * L * t^{3/2}  (per unit L)
energy = 3
print("U^2 exponent (large L):", grp + energy, " expected 169/34:", Fr(169, 34))
assert grp + energy == Fr(169, 34)
print("crossover L = sqrt(t) = n^", tau/2, "; wall loss (t n^2)^2 = n^", 2*(tau+2), "<= n^(169/34) L iff L >= n^", 2*(tau+2) - Fr(169, 34))
assert 2*(tau+2) - Fr(169, 34) == tau/2
print("small L: T^2 <= L * n^", 4 + tau/2, " (note says 147/34)")
assert 4 + tau/2 == Fr(147, 34)

# Section 6
E = Fr(169, 34)
print("h exponent:", 6 - E)
beta = Fr(7, 34)
p = beta - 1
for size, base in ((4, Fr(3)), (5, Fr(4)), (6, E)):
    print(f"{size}-vertex conflicts: n^({base + size*p}) * n^(-{size - (1 if size == 6 else 0)} eps)")
print("1/beta =", 1/beta)
# optimal sampling exponent from energy exponent: n^E p^6 = n p  => p = n^{-(E-1)/5}, k = n^{(6-E)/5}
print("k exponent from energy:", (6 - E)/5, " -> n_k exponent:", 5/(6 - E))

# is tau optimal given the method? exponent(tau) = 1 + 1.5 tau + max(3, energy(tau))
def energy_exp(tau):
    W = 4 - 2*tau
    # best cutoff x for s=8 class: W + x = 8 - 17 x
    x = (8 - W)/18
    return max(Fr(3), W + x)
best = min(((1 + Fr(3, 2)*Fr(k, 1700) + energy_exp(Fr(k, 1700))), Fr(k, 1700)) for k in range(0, 1701))
print("grid-optimal (exponent, tau):", best, " note's tau:", tau)
