# An abstract obstruction and a geometric test it fails

**Fahd Afwallah · 22 December 2026 · Research proof for review**

We work with colorings of unordered triples of an $n$-element
set. The entry at a pivot $x$ for a base $e=\{a,b\}$ is the color
of $xab$ when defined. A rainbow subset has all its triples
colored differently. As in the circumradius problem, $m_R$ and
$m_{x,R}$ denote total and pinned color multiplicities. Write
$k_X$ for the number of bases with prescribed entries at the
distinct pivots in $X$, and $d(e,f)$ for the number of pivots
at which two distinct bases agree.

**Theorem.** Set $g=9385/8747$. There are colorings for arbitrarily
large $n$ with the following simultaneous properties.

* The coloring is proper on each edge. Among triples containing
  any given pair of vertices no color repeats.
* There are $\Theta(n^g)$ colors. We have
  $\sum_R m_R^2\asymp n^{6-g}$ and
  $\sum_{x,R}m_{x,R}^2\asymp n^{5-g}$.
* At any three pivots $k_X=O(1)$ for every signature.
  At two pivots $k_X=O(n^{5/2-2g})$, and
  $\sum_{e\cap f=\varnothing}d(e,f)(d(e,f)-1)\lesssim n^{6-2g}$.
  Here $\lesssim$ permits an arbitrarily small fixed power of $n$.
* A common ordering of colors satisfies the
  [separator property](paired-pivots.md#1-nearby-pivots-and-ranks)
  for every list and scale. The
  [row condition](row-masses.md) fails for subpower $V$.
* The maximum rainbow size is $n^{g/5+o(1)}$. Thus these
  properties alone allow the exponent in the
  [current general bound](harmonic-threshold.md).

The construction is abstract. In fact no restriction of size
above $O((n^g\log n)^{1/5})$ can have even its pattern of color
equalities realized by planar circumradii in general position.
We also give a specific incidence estimate violated by the full
coloring. This is a limitation of a collection of tests in
[Erdős 827](https://erdosproblemaday.com/problem/827).

## 1. The probability space

Take $n=N^2$, with $N$ blocks of $N$ vertices each. Index the
blocks by the integers $N,\ldots,2N-1$. A triple of vertices
from blocks $i,j,k$, allowing repeated indices, has color
$$
     \left(\left\lfloor(ij+jk+ki)/N\right\rfloor,\ \lambda\right),
       \qquad 1\le\lambda\le W=\lceil n^{g-1/2}\rceil .
$$
Order colors lexicographically. Call the first coordinate the
bin. It takes $O(N)$ values and increases strictly in each
index. Make a graph whose vertices are the triples. Join two
different triples exactly when they share a vertex pair and have
the same bin. Its maximum degree is at most $3N$. Choose the
second coordinates uniformly among all proper $W$-colorings of
this graph. There is at least one by greedy coloring since $W/N$
tends to infinity. Thus no full color repeats on a vertex pair.
The second coordinate by itself may repeat across bins.

Conditioned on all other triples, any one triple is uniform on
at least $W-3N$ colors. The upper probability bound $2/W$ for a
specific color also holds given any observations on the other
triples, by averaging. Thus prescribed colors on $q$ different
triples have joint probability at most $(2/W)^q$. Likewise,
given a pattern of equality classes, the probability of realizing
all equalities is at most $(2/W)^a$ where $a$ counts the
nonrepresentatives. Expose one representative per class first,
then the other triples in any order. No independence is needed.

## 2. Multiplicities

For one color there are at most $N^5$ possible triples up to a
constant, since the first two indices and the bin determine at
most one third index. At a fixed pivot there are $O(N^3)$ possible
bases for one prescribed color. Requiring further pivot entries
cannot enlarge this pool. For fixed pivots and distinct eligible
bases all triangles involved are distinct, since each contains
just one of the specified pivots. A union bound over $q$ choices
of bases for $j$ prescribed entries bounds the probability of
multiplicity at least $q$ by
$$
        \binom{C N^3}{q}(2/W)^{jq}.
$$
For an unpinned color use $CN^5$ and $j=1$ instead.

Using $\binom{M}{q}\le(\exp(1)M/q)^q$ and sufficiently large
constant multiples of the corresponding bounds below gives, with
probability tending to one,
$$
      m_R\ll N^5/W,\qquad m_{x,R}\ll N^3/W,\qquad
      k_{xy}\ll N^3/W^2.
$$
All three bounds grow as fixed positive powers of $n$, while
there are polynomially many tests. For three entries $N^3/W^3
\le n^{3-3g}$, so $q=40$ suffices by union over $O(n^{3+3g})$
tests, since $3+3g+40(3-3g)<0$. This also implies upper
bounds $O(B^3)$ on bases satisfying any four or five lists of
size $B$, and $O(B)$ when two of five entries are fixed.

The two energy estimates and the color count follow from the
maxima, the $O(NW)$ palette and Cauchy–Schwarz. Also some
dyadic class contains $\gg n^3$ records and $\asymp n^g$ colors.
Indeed discard all colors of multiplicity below a sufficiently
small constant times $n^{3-g}$. Only a bounded number of dyadic
classes remain.

## 3. Second moment and ranks

To count agreements at two different pivots with block indices
$i,l$, write $s=j+k$, $z=j-k$ for the indices of a base, and
$s',z'$ for a second base. If the bins agree at both pivots,
then
$$
      |s-s'|\ll\frac{N}{1+|i-l|},\qquad
      |z^2-z'^2-(s-s')(4i+s+s')|\ll N.
$$
Indeed, the two expressions inside the floor differ by less
than one at each pivot. Subtract the two inequalities and use
$4jk=s^2-z^2$, using the trivial bound for $i=l$.

There are $O(N^2/(1+|i-l|))$ choices of $s,s'$. For each, the
difference of squares is confined to an interval of length $O(N)$.
For $a=z-z'\ne0$ this gives $O(1+N/|a|)$ possible sums $z+z'$.
Including the $O(N)$ choices for $a=0$ gives $O(N\log N)$.
Summing over $i,l$ yields $O(N^4\log^2 N)$ index sextuples.
Each gives at most $N^6$ vertex sextuples. For disjoint bases
the four triples at the two pivots are distinct, and the two
equalities cost a factor at most $(2/W)^2$ by §1. The expected
second moment in the theorem is therefore $O(n^{6-2g}\log^2 n)$.
Markov's inequality gives the claim with another logarithm with
probability tending to one.

For $1\le h\le N$ split every block into groups of size about
$h$. On any given base, a color separator cuts at most one
block by strict increase of bins, hence $O(N/h)$ groups.
For $N\le h\le n$ merge consecutive blocks into groups of size
$O(h)$ with $O(n/h)$ groups. At most one group is split.
In both cases the number split is $O(\sqrt{n/h})$ even when
tested only on a sublist. These are precisely the separators
needed for the [large pair agreement argument](robust-pairs.md).
Its joint tail at a positive power threshold is empty here by §2.
Thus the conclusion of that argument holds as well, using
properness wherever a two-circle bound was used.

Use the dyadic class from §2 with density $u\asymp1$ and
$L\asymp n^g$. In the notation of [row masses](row-masses.md),
$$
      S(B)\ll n L B n^{5/2-2g},\qquad
      \Psi\ll n^{1/2-g}\asymp 1/W.
$$
Indeed there are $O(1)$ neighbors per pivot in the test. Conversely
take $B=W$ and choose $\lfloor64/u\rfloor$ neighbors in the same
block as each pivot. Given a first color, the bin at any such
neighbor is fixed. Each record is counted at every one of these
neighbors except possibly the two endpoints. Hence $\Psi\gg1/W$.
The row test needs $V\gg\sqrt n$. The minimum rank width parameter
also has order $\sqrt n$. Its lower bound follows from
[row masses, §4](row-masses.md#4-comparison-with-rank-widths),
where only $O(1)$ dyadic ranges occur here. For the upper
bound split each block into parts of sizes between $20/u$ and
$60/u$ with rounding inside those bounds. In numerical order
every width is at most $W$, so the sum is $O(n^3W)$.

## 4. Bounding the rainbow size

Put $k=\lceil C(NW\log n)^{1/5}\rceil$ with $C$ sufficiently
large. Fix $k$ vertices. If a bin contains more than $W$ of
their triples, the set cannot be rainbow. Otherwise we can
find $\gg k^6/N$ unordered pairs of distinct triples in the
same bin sharing at most one vertex.

Indeed, if at least half the vertices are singletons in their
blocks, use the triples on these singletons. No pair in one bin
shares an edge, and Cauchy–Schwarz gives the count since
$k^3/N\to\infty$. Otherwise split the vertices of each repeated
block equally in two, dropping a leftover vertex if necessary.
This gives disjoint sets of size at least $k/6$ with identical
block counts. Their histograms of triples by bin are identical.
All cross pairs in the same bin qualify, again giving the count
by Cauchy–Schwarz.

Form the graph of these tests on triples. Its maximum degree is
at most $W$. Greedy edge coloring splits the tests into at most
$2W$ matchings. Take the largest $\lfloor W/4\rfloor$ matchings
or all if fewer. They retain a constant fraction of the tests
and have joint maximum degree at most $W/4$.

Apply the retained inequality tests successively to the random
coloring. After any previous successes the law is the uniform
proper coloring on the original constraint graph with the
previous test edges added. For the next pair of triples there
is no current edge between them. Given all other colors, they
are independent uniform draws on two palettes of size at least
$W-3N-W/4$. The overlap has at least $W/3$ members for large
$n$. Their conditional probability of equality is therefore
at least $1/(3W)$. The probability that the fixed set is rainbow
is at most $\exp(-\Omega(k^6/(NW)))$. Summing over at most $n^k$
choices gives a probability tending to zero.

For the other direction, the counts in §2 imply at most
$O(n^{5-g})$ conflicts on five vertices and $O(n^{6-g})$ on six.
There are none on four. Sample at probability $c n^{g/5-1}$
for a sufficiently small fixed $c>0$. The expected number
of conflicts is less than half the expected size, so deletion
gives a rainbow set of size $\gg n^{g/5}$.

## 5. Even the equality pattern is locally nongeometric

Assume no rainbow subset of size $k$ exists. Fix $s=100k$
vertices and mark every triangle except one representative
per color. There must be at least $100s$ marked triangles.
Otherwise a uniform $2k$-subset of these vertices contains in
expectation fewer than $100s(2k/s)^3<k$ marked triangles.
Deleting one point per mark would leave a rainbow $k$-set.

In general position, an equality of two circumradii on the
$s$ vertices is a polynomial zero test of bounded degree in
$2s$ real variables, by clearing the area denominators.
There are $O(s^6)$ tests. The number of possible sets of zero
tests is at most $(C_0 s^6)^{2s}$ for an absolute $C_0$.
Indeed, for each realized zero set of indices $I$ take the
product of the polynomials outside $I$. Evaluated on one
representative for $J$ it is nonzero exactly for $J\subseteq I$.
Ordering by cardinality gives a triangular matrix with nonzero
diagonal. The products are linearly independent and have total
degree $O(s^6)$, proving the bound by counting monomials.

Each such pattern with at least $100s$ nonrepresentatives has
probability at most $(2/W)^{100s}$ by §1. Even after multiplying
by $n^s(C_0s^6)^{2s}$ this tends to zero since $W\ge n^{1/2}$.
Together with §4 this proves the claimed local obstruction, and
any larger realization would restrict to one of this size.

## 6. A quantitative difference from the plane

For a fixed partition into $N$ blocks of size $N$, count ordered
triples $(x,e,f)$ where $e,f$ are disjoint bases agreeing at $x$
and their endpoints can be paired within blocks. For the blocks
of our construction this count is
$$
                          \gg n^{9/2-g}.                       \tag{1}
$$
In fact, for each pivot and two different blocks avoiding its block
there are $N^2$ bases and at most $W$ colors on them. Their sum
of squared multiplicities is at least $N^4/W$, with diagonal cost
$N^2=o(N^4/W)$. Any remaining equalities use disjoint bases by
properness. Multiply by $\asymp nN^2$ choices.

For planar circumradii in general position and **any** partition
of these sizes the corresponding count is at most
$$
            n^{2458/761+o(1)},\qquad 2458/761<9/2-g.            \tag{2}
$$
Indeed, the matched quadruples number $O(n^3)$. For comparisons
other than absolutely irreducible sextics the
[proper-factor bound](proper-factors.md) with $M=\sqrt n$ gives
$O(n^3)$. An absolutely irreducible sextic determines its four
anchors up to bounded multiplicity, since all are singular.
Use the [harmonic incidence theorem](harmonic-incidence.md) as
in [the threshold proof, §§1–2](harmonic-threshold.md) at
$r=n,w=n^3$. This gives the exponent
$(280+3\cdot726)/761$. Here $2458/761=3.2299\ldots$ while
$9/2-g=3.4270\ldots$.

Thus information about which **pairs of bases** are responsible
for coincidences can distinguish this model from real points.
The test (2) alone gives no proof that every planar configuration
with small rainbow sets must violate a geometric bound.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
