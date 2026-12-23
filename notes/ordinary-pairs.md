# Ordinary pairs in a configuration without a large rainbow set

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Take $P$ of size $n$ in general position as in
[the label theorem](../label-degree.md), called LD. Use the same
parameters $D,K,t$ as in LD. Write $\alpha=\alpha(P)$ for the
largest subset with distinct circumradii on all triples. Fix
Cartesian coordinates. Put an edge between two vertices if
either their squared distance or their slope is a root of a
polynomial in that scalar and $t$ of degree at most $D$, nonzero
in the scalar at $t$, with coefficients individually of degree
at most $D$ over $K$. Allow all vertical edges too. No restrictions
are placed on the other pairs.

**Proposition under U5.** Every nonempty induced subgraph has
a vertex of degree at most
$$
      O_D\big(\alpha^{15/4}/(\log(2\alpha))^{3/4}\big).          \tag{1}
$$
In particular this expression times $n$ bounds the edge count.
This concerns **all pairs**, without weighting by triangles or
requiring any repetitions.

To prove the edge count on a subset of $N$ vertices split the
edges by type. Vertical edges form a matching. For either
remaining type with $e>0$ edges, peel vertices of current
degree less than $k=e/(2N)$. A nonempty subgraph of minimum
degree at least $k$ remains. For $k<C N^{2/3}$ the result
already follows from
$\alpha\gg N^{1/5}$, since $(15/4)/5>2/3$. For that elementary
bound use the two-circle rule to count $O(N^3),O(N^4),O(N^5)$
equal-radius conflicts on four, five and six vertices. Sample
with probability $c N^{-4/5}$ and delete one point per surviving
conflict, taking $c$ small.

Otherwise two vertices $x,y$ have a set $V$ of at least
$k(k-1)/N$ common neighbors by averaging paths of length two.
Every such neighbor has a finite list of possible positions
of bounded description size given $t,x,y$. For distances
intersect the two circles, with distinct centers and nonzero
squared radii. For slopes intersect the two lines, requiring
nonparallel directions. The true lines cannot be parallel by
general position.

The vertices of $V$ send at least $k|V|$ directed edges.
Discard the at most $N$ edges arriving as singletons. Since
$k|V|\ge2N$ for large $C$, at least $k/2$ distinct vertices
receive at least two edges each. These vertices have bounded
finite descriptions by the same construction from two of their
neighbors in $V$. Impose distinct centers or nonparallel lines
also for hypothetical parent positions. Each of their triangle
labels therefore has a finite description, with boundedly many
coefficients of individually bounded degree, using the rational
formula with nonzero determinant. By the elimination in LD §4
each label satisfies a bounded-degree polynomial over the common
parameters $t,x,y$, nonzero in the label at those parameters.
This uses a bounded number of field operations on a bounded
number of coefficients per label. Apply LD §6 on the original
real subset to get
$$
          \alpha\gg_D k^{4/15}(\log(2k))^{1/5}.
$$
For $k\ge\alpha$ this gives the desired bound for $k$ directly,
and smaller $k$ are harmless. Thus the average degree on the
arbitrary subset of $N$ vertices satisfies (1).

## A consequence for all conjugate vertices

Under U5, suppose along a sequence
$$
      \alpha=o\left(n^{4/15}(\log(2n))^{1/5}\right).
$$
Use the algebraic realizations and $m$ simultaneous embeddings
of [the orbit theorem](galois-labels.md), called G. Take $m$
fixed. Give vertices uniform weight and unordered pairs uniform
weight. Push these measures forward with multiplicities.
By (1) the fraction of edges for any fixed bound $D$
is $o(1)$, uniformly in the parameters. Indeed if
$\alpha\le n^{1/5}$ this is immediate and otherwise
$\log(2\alpha)\gg\log n$. Thus G §3 applies to the distributions
of squared distances and of nonvertical slopes on pairs. A
matching of vertical pairs has negligible weight. For each
of these scalars the maximum fraction on a hypersurface of
fixed bounded degree in the $m$ copies tends to zero in
probability. We evaluate them in the algebraic realization.

There is also a **vertex** conclusion. For every fixed $d$,
with probability tending to one up to any fixed positive
mass tolerance, no variety of dimension less than $m$ and
sum of component degrees at most $d$ in $(\mathbb C^2)^m$
can contain a positive fraction of the vertices. More precisely
the supremum of that fraction tends to zero in probability.
The variety may depend on the chosen embeddings.

To see this, write $x,y$ for the scalar coordinates on vertices.
No subset of positive limiting fraction can have **both**
coordinates described with bounded complexity as in G §2,
even allowing separate bounded lists of anchors. Otherwise
combine the two descriptions at each pair of vertices in the
subset to describe their squared distance. The finite root
lists yield the required equation by elimination as in LD §4.
All these distances use the same two anchor lists. The resulting
clique contradicts (1).

For clarity, fix a mass tolerance $\epsilon>0$ and suppose
that along a subsequence the vertex conclusion fails at this
tolerance with probability at least $\eta>0$. Each of the two
coordinate projections of such a variety into $\mathbb C^m$
is contained in a hypersurface of degree at most $d$ by the
projection argument in G §4. In particular we have simultaneous
concentration of the two projections on the **same vertices**.

The scalar result G §3 has a uniform finite contrapositive.
For fixed $m,d,\epsilon,\eta$ there are $c>0$ and $D$ such
that if a coordinate concentrates on a degree-$d$ hypersurface
to mass at least $\epsilon$ with probability at least $\eta/2$,
there is a subset of mass at least $c$ with that coordinate
described with bound $D$. Otherwise use counterexamples with
$D=j,c=1/j$ to contradict G §3.

Begin with all vertices. While the remainder has at least
$\epsilon n/2$ vertices and its $x$ coordinate, with normalized
counting measure, has the concentration event at mass $\epsilon/2$
with probability at least $\eta/2$, remove a set supplied by
this contrapositive at the reduced tolerance. Use all vertices
in the remainder with the specified $x$ values. Each removal
takes at least $c\epsilon n/2$ vertices, so there are at most
a constant $J$ removals. All parts are fixed before the
embeddings are sampled. Each removed part has the G §3
nonconcentration conclusion for $y$, since a subset with
a bounded description for $y$ and positive relative mass
would contradict the two-coordinate observation above. This
holds uniformly over the bounded list of parts by passing to
a subsequence if necessary.

With probability $1-o(1)$ all removed parts together thus
contribute less than $\epsilon n/2$ vertices to any of the
varieties under consideration. A remaining contribution of
at least $\epsilon n/2$ would imply the concentration event for
$x$ has occurred, with probability less than $\eta/2$, or
would exceed the size of the remainder. This contradicts
the assumed probability $\eta$.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
