# The exact Sidon number of the binary seven-cube

**Fahd Afwallah · 22 December 2026 · Verification supplement to
[sxx72z](https://erdosproblemaday.com/submission/sxx72z)**

**Theorem.** A subset of $\{0,1\}^7$ whose unordered pair sums, including
doubles, are all distinct in $\mathbb Z^7$ has at most 24 elements.
The bound is attained.

[Proof of both original symmetry reductions](symmetry.md) ·
[New standalone search](quartets.cpp) ·
[Direct census](rooted.cpp) · [Coverage checker](cover.cpp)

The [earlier paper](../cubes67.md) uses this finite result for a
128-point planar example with maximum rainbow size 24, giving $n_{25}\ge129$.
The general threshold problem [Erdős 827](https://erdosproblemaday.com/problem/827)
remains open. The lower bound $f(7)\ge24$ was already known, see
[OEIS A309370](https://oeis.org/A309370). We make no priority claim.

## Reproduction

Run in `orbit/` using C++17 with GCC or Clang, 64-bit `unsigned long long`
and ordinary 32-bit `int`. The short verification uses no data files.

```sh
c++ -O3 -std=c++17 quartets.cpp -o /tmp/quartets
/tmp/quartets
```

For a second proof by counting, run the following with Python 3.9+
and a C++ compiler. Only the standard libraries are used. The optional
second command changes the source of the candidate list to the first
original program with the cost cap lifted. Each command runs a fresh
census. The thread count is adjustable. See the [run logs](runs/).

```sh
python3 verify.py --jobs 6
python3 verify.py --jobs 6 --original
```

| Size $t$ | Orbits | All labelled sets | Sets containing zero | Orbits with a partner of size $25-t$ |
|---:|---:|---:|---:|---:|
| 13 | 194,832 | 8,898,411,648 | 1,807,489,866 | 0 |
| 14 | 20,943 | 939,507,840 | 205,517,340 | 0 |
| 15 | 479 | 20,184,960 | 4,730,850 | 0 |
| 16 | 0 | 0 | 0 | 0 |

## Common reduction

Index $Q_d=\{0,1\}^d$ by the integers from $0$ to $2^d-1$ using their
binary digits. Here is a witness of size 24.

```text
0 1 6 10 21 23 24 36 43 45 51 58 61 62 71 79 80 91 92 102 105 108 112 115
```

Direct addition gives 300 distinct sums. The Python check uses tuples
of seven integers and the C++ check reads the digits in base three.

Any nontrivial equality of pair sums involves
four distinct vertices. A common summand cancels, and $2x=y+z$ with
binary coordinates forces $x=y=z$.

The property is hereditary, so it suffices to exclude a 25-set.
Split it by the seventh bit into two sections $S,B\subset Q_6$,
interchanging them if needed to have $|S|=t\ge13$. The seventh coordinate
of a pair sum separates the three types $S+S,S+B,B+B$. Thus the exact
conditions are that both sections are Sidon and all mixed sums are
distinct. The mixed sums are distinct exactly when the sections share
no nonzero ordered difference. The sections may overlap in $Q_6$.

Use the group $G$ of coordinate permutations and independent bit
complements on $Q_6$. There are $6!\,2^6=46080$ such maps
$x\mapsto \pi(x)\oplus a$. Here $\oplus$ denotes XOR. The maps are
affine over the integers with signed permutation linear parts. Applying
the same map to both sections preserves all sum equalities in both
directions. Existence of a partner is therefore constant on an orbit
of $S$. No symmetry restriction on $B$ is needed.

## Proof A. Canonical four-point prefixes

Order sets of a fixed size lexicographically by their increasing lists
of vertex indices. The smaller of two different sets contains the least
point of their symmetric difference. A nonempty orbit minimum contains
zero, since any vertex can be sent there by complementing bits.

**Prefix lemma.** Let $S$ be least in its orbit and $P$ its first four
vertices. Then
$$
 P=\min_{Q\subseteq S,\ |Q|=4,\ g\in G} gQ .
$$
Indeed, the first four vertices of $gS$ are at most $gQ$. If $gQ<P$,
the first four entries alone would give $gS<S$. Equality is attained
by taking $Q=P$ and the identity. In particular $P$ is least in its
own orbit.

The outer loop in [quartets.cpp](quartets.cpp) considers all increasing
quartets starting with zero, in lexicographic order. Start `ban` with
the non-Sidon quartets. A visited quartet $P$ is skipped exactly when
it is already banned. After finishing the search for an unbanned $P$,
ban every $g^{-1}P$ for the remaining searches. Thus exactly the least
quartet in each Sidon orbit is processed, 94 in total. Every four-set
has an image containing zero, so the loop covers all such orbits.

For a processed $P$, complete the prefix in increasing order with no
banned four-subset. A quartet $a<b<c<d$ is banned by storing bit $d$
at `ban[a][b][c]`. When $c$ is added, `remove_fourths` examines each
earlier pair and deletes those fourth vertices. The same update is
applied through the four seed rows. At a recursive call the pool is
precisely the later vertices individually admissible with the prefix.
Taking the least remaining vertex and removing it for subsequent
siblings enumerates each possible increasing extension once. The only
size pruning requires enough remaining vertices to reach 13.

By the lemma, the minimum of any orbit of Sidon sets of size at least 13
can contain no previously banned quartet in the search for its prefix.
No subset of that minimum violates the Sidon condition either. Its entire
path therefore survives. A visit at size 16 aborts **before** any test
of the stabilizer. Successful termination excludes size 16 and, by
heredity, every larger size.

**Testing orbit minimality.** For any reached $S$ beginning with $P$,
no image $gS$ can start with a smaller quartet. Otherwise its preimage
in $S$ belongs to an orbit processed before $P$. Thus if $gS<S$, or
if $gS=S$, then $g^{-1}P\subset S$. For each of the 46,080 maps, put
its index in the list `head` of the sorted quartet $g^{-1}P$. The loop
`stabilizer` traverses these lists for the four-subsets of $S$. It
rejects immediately on finding a smaller image, detected by the least
differing vertex belonging to $gS$. If it completes, it has tested
each relevant map exactly once and counted all maps giving equality.
Hence the surviving sets are exactly the orbit minima, with the correct
stabilizer orders. The counts in the table follow by orbit-stabilizer
and the rooted count identity below. The test only decides whether to
check the current size. A nonminimal set can still have children in the
recursion.

**Detecting collisions.** Put $T(x)=\sum_{j=0}^5 x_j 3^j$.
The 729 possible sum vectors encode without carries. For a triple
$x,y,z$ try each pivot, for example $w$ with
$T(w)=T(y)+T(z)-T(x)$. This tests exactly the desired sum equality.
The offset of 364 in `vertex` covers every argument from $-364$ to
728. On triples of distinct vertices the symmetric table `bad` contains
exactly the Sidon obstructions. Only such triples are queried. The table
is kept separate from `ban`.

**Searching for a partner.** The function `partner` joins $x\ne y$
when $|T(x)-T(y)|$ does not occur inside $S$. Indeed equality of signed
differences is equivalent to equality of two sums, and both orientations
are available. The map $T$ increases strictly with vertex index because
each digit outweighs all lower digits. Thus each unordered pair of $S$
is counted once with a positive difference.

The desired $B$ is a clique of size $25-t$ that is itself Sidon.
At a node the pool contains candidates adjacent to all chosen vertices
and individually consistent with their internal Sidon condition.
The code partitions this pool into independent sets. Within each color
it removes neighbors of every chosen color member from the candidates
for that color. Append vertices in color order, then branch in reverse.
At each step the remaining prefix is colored with at most the last
color number. If that number is below the outstanding need, no clique
can suffice. Otherwise branch on the last vertex and remove it for
subsequent branches. Intersect with its neighbors and delete completions
of triples containing it and two previous vertices, using `bad` in
arbitrary order. This preserves the pool invariant. Every possible
extension has a last vertex in this order, so the search is exhaustive.
When only one vertex is needed, any remaining vertex suffices.

The search succeeds for ten additions to the first 14 witness points
and fails for eleven. For each of the 216,254 orbit representatives
it fails for $25-t$ additions. This proves the theorem.

## Proof B. A coverage identity against a direct enumeration

There is a way to dispense with the prefix lemma, the nearest-pair
argument and all cost and column filters when verifying the upper bound.
Treat the output of **any** producer as an untrusted list of proposed
representatives. The first step counts the full population without
using that list.

### Direct count

Call a set rooted if it contains zero. Every nonempty orbit has such
a set. [rooted.cpp](rooted.cpp) counts **all** rooted Sidon sets of
sizes 13 through 16. It fills its exclusion table directly by looping
over ordered quadruples of distinct vertices and testing all three
sum partitions by base-three addition. The table contains 115,584
ordered quadruples.

The first three elements $0<x<y$ in an increasing list are handled by
one task for each pair $(x,y)$. Any such triple is Sidon. The initial
pool consists of all indices above $y$ except its forbidden completions.
At depth $k$ the pool consists of the larger vertices that can each
be adjoined to the current Sidon prefix. For $12\le k\le15$ add the
pool size to the count at $k+1$. Every set of that size has a unique
prefix and last vertex. Stop at $k=15$. Otherwise a recursive step
adjoins the least remaining vertex and removes all completions involving
it and two earlier members, preserving the invariant. Later branches
omit the vertex. At least $\max(2,13-k)$ remaining vertices are needed
for any still uncounted descendant, since single additions have
already been counted whenever relevant. This explains the only size
cutoff. Tasks have disjoint counters, merged after all workers join.
Counts fit since there are just $2^{63}$ subsets containing zero.

### Distinct orbits and their exact sizes

In [cover.cpp](cover.cpp) a candidate mask must have size 13, 14 or 15,
contain zero, and pass a fresh check of all pair sums. For each of the
720 coordinate permutations $\pi$ and each $a\in S$, compute
$$
 M(\pi,a)=\sum_{x\in S}2^{\pi(x)\oplus\pi(a)} .
$$
These are precisely the $720t$ maps with rooted image, counted with
multiplicity. For a fixed permutation the vertex sent to zero uniquely
determines the complement. All maps to a given image form a coset of
the stabilizer. If the **smallest numerical mask** occurs $h$ times,
every rooted image occurs $h$ times. The number of distinct rooted
sets contributed is $720t/h$, and the full orbit has size $46080/h$.
This numerical ordering can differ from the list ordering in proof A.

Two candidates have the same least mask exactly when they are in the
same orbit. The checker rejects duplicate keys in the quartet run, or
retains a single occurrence when explicitly asked to deduplicate.
For each size it adds $720t/h$ once per distinct key. The counted
families are disjoint subsets of the population counted directly.
Equality of the two totals at each size therefore proves coverage.
The direct size-16 count is zero. This argument would detect a missing
orbit even if the remaining orbits had many duplicate representatives.

### Independent extension test

Encode an ordinary pair sum by the masks `x | y` and `x & y`. These
record exactly where the coordinate sum is positive and where it is
two. For each candidate $b$ in the second section, form the translate
$S+b$. The table `owners` records all $b$ producing each sum.
Two candidates can coexist exactly as far as mixed sums are concerned
when their translates are disjoint. The mask `allowed[b]` implements
this test by deleting the owners of every sum in $S+b$.

Try the second section in increasing order, intersecting with each
new allowed mask. Keep all existing internal pair sums in `seen`.
When appending $b$, check every new sum, including $2b$, against this
table. They are distinct among themselves by cancellation. Insert them
for the recursive call and clear them on backtracking. The only other
pruning is insufficient cardinality. This gives another exhaustive
extension test without graph coloring or a forbidden-quartet table.
It finds no partner of the target size on any contributing orbit.

[verify.py](verify.py) compares the computed totals, checks the lower
bound, and tests rejection of a repeated orbit, a non-Sidon mask and a
truncated line. The default list comes from `quartets --emit`. Each
line is a 16-digit hexadecimal mask, bit $x$ denoting membership of
vertex $x$. The optional [generate.py](generate.py) instruments a
temporary copy of the first program from sxx72z. With the cost cap
removed it emits 342,147 masks that reduce to the same 216,254 orbits.
Neither producer is trusted for completeness in proof B.

All searches use integer arithmetic. The previous
[finite audit](../audit/unidades/finite.md) provides further checks.
The direct population count and the translate test above are independent
of its reduction. The computation and internal reviews used OpenAI Codex
and its subagents. External verification is requested.

## Removing one orbit as a negative control

From this directory, the following deliberately drops the first mask
before using the checker. The checker counts its input. Comparing that
count with the direct census is essential.

```sh
c++ -O3 -std=c++17 cover.cpp -o /tmp/cover
/tmp/quartets --emit | tail -n +2 | /tmp/cover
```

With this ordering the missing mask is `0008240142010197`. The first
row becomes `13 1807488306 194831`. This loses exactly 1,560 rooted
sets, and the comparison in `verify.py` rejects the deficient totals.
