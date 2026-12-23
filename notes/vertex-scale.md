# Arbitrary parameters at one marked vertex

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $P$ have $n$ points in the real Euclidean plane, no three
collinear and no four concyclic. Write $u=4R^2$ for the label of
a triangle. We use the genus-five input U5 and the transfer and
counting results of [the label-degree theorem](../label-degree.md),
abbreviated LD.

Fix $D\ge1$ and a purely transcendental base
$K=\mathbb Q(\mathcal T)$ with $\mathcal T\subset\mathbb R$
algebraically independent. Give **each vertex** $x$ its own
tuple $t_x$ of at most $D$ arbitrary real parameters.
A real value $u$ is admissible at $x$ if
$$
           f(t_x,u)=0,\qquad f(t_x,Y)\not\equiv0
$$
for a polynomial of total degree at most $D$ with coefficients
individually of degree at most $D$ over $K$. This polynomial
may vary from one triangle to the next.

**Theorem under U5.** Suppose every triangle of a family
$\mathcal H$ can be marked at one of its vertices $x$ so
that its label $u$ is admissible at $x$. Then
$$
                 \sum_u m_u(\mathcal H)^2\ll_D n^{14/3},      \tag{1}
$$
where $m_u(\mathcal H)$ counts occurrences in the family.
In particular one may multiply all labels marked at $x$ by
an arbitrary nonzero real scale $c_x$ before testing the
admissibility condition. Just adjoin $c_x$ to the tuple and
substitute $c_xY$ in the polynomial, increasing the bound by
a controlled amount. More generally the same applies to
any fixed nonconstant rational change of variable of
bounded degree at each vertex, wherever defined. Adjoin its
coefficients and clear denominators. Composition with a
nonconstant rational function preserves nonvanishing as a
polynomial identity. The energy in (1) always concerns the
original labels.

The point coordinates and the tuples at different vertices
need have no arithmetic relation. We use the parameters at
**one** vertex to recover an initial set of points. Further
vertices are recovered from repeated labels alone, by the
[three-base lemma](one-side.md#1-recovering-a-pivot-from-disjoint-bases).

## 1. One marked link

Delete triangles on rich curves as in LD §2. These are the
triangles with at least two vertices on one irreducible curve
of degree at most six containing at least
$\lceil n^{3/5}\rceil$ original points. Their energy is
$O(n^{14/3})$ by that argument, independently of U5.

For a list of $1\le L\le n^{4/3}$ labels let $T$ count the
remaining triangles in the family on that list. We prove
$$
       T\ll_D n^2\left(n^{2/3}+n^{1/25}L^{18/25}\right).      \tag{2}
$$
Put $k=\lfloor T/(4n^2)\rfloor$. We may assume
$$
                k\ge C\left(n^{2/3}+(nL)^{1/3}\right)         \tag{3}
$$
for a sufficiently large absolute constant $C$. Indeed
$(nL)^{1/3}\le n^{2/3}$ up to $L=n$. For $L\ge n$ we
have $(nL)^{1/3}\le n^{1/25}L^{18/25}$ by comparing at
$n$ and then the exponents of $L$.

Fix one mark for each triangle. Ignoring the marks, repeatedly
delete triangles on any used pair with fewer than $k$ current
completions. This costs at most $\binom n2 k\le T/8$.
Call the surviving family $\mathcal G$. Every pair in
$\mathcal G$ has at least $k$ completions in $\mathcal G$.

By averaging there is a vertex $x$ marking at least
$7T/(8n)\ge 7nk/2$ triangles of $\mathcal G$. Use the graph
whose edges are the opposite pairs of precisely these marked
triangles. Prune this graph to minimum degree at least $k$
by deleting vertices of smaller degree. This costs at most
$nk$ edges and leaves a nonempty graph. The pruning is
local to the graph and does not change $\mathcal G$.

Some two vertices $y,z$ in the pruned graph have at least
$k(k-1)/n$ common neighbors, by averaging paths of length
two over endpoint pairs. Let $V$ be their common neighborhood.
Take the coordinates of $x,y,z$ and the tuple $t_x$ as
the only common parameters. Every $b\in V$ has a bounded
list of positions over those parameters. Indeed each of the
two labels on $xyb,xzb$ has a bounded list by the admissibility
condition. Each pair and nonzero label gives at most two
possible circumcircles. The two actual circumcircles are
distinct by no four concyclic. In the complex witness formulas
require distinct circles, nonzero squared distances, triangle
determinants and labels, as in LD §3. Every circle used is an
irreducible conic for the bilinear squared distance
$Q(X)=X_1^2+X_2^2$, so there are only finitely many possible
intersections, uniformly bounded. This argument works
unchanged for any two distinct parents in the pruned graph
when both parents have such lists.

Start with active pairs $xb$ for $b\in V$. In the first two
rounds use only active pairs containing $x$ and only completions
from the pruned graph. Drop a completion seen for just one
such pair, losing at most $n$ records per round. Each remaining
completion has two distinct parents in the graph and hence a
bounded list. Add all pairs of the surviving triangles to the
active pairs. Retain all old pairs. Initially there are at
least $k|V|-n$ surviving records, at most $|V|$ per completion.
Since $k|V|\ge k^2(k-1)/n\ge2n$ by (3), we have at least
$k/2$ active star pairs after one round. The second round
gives at least $k^2/2-n$ surviving records. An opposite pair
is used at most twice, so the number $p_2$ of active pairs
after this round is $\gg k^2$. Every active pair is used
by $\mathcal G$.

## 2. Further rounds without the marks

In round $i\ge2$ let $S_i$ be the set of active unordered
pairs and $p_i=|S_i|$. Use every record $(e,w)$ where
$e\in S_i$ and $w$ completes $e$ in $\mathcal G$, regardless
of the triangle's mark. There are at least $kp_i$ records.
Discard all records for every $w$ with at most $6L$ records.
This costs at most $6nL$, at most $kp_i/2$ since
$kp_i\ge kp_2\gg k^3$ and (3) holds with $C$ large.

At any surviving $w$ one label occurs on at least seven
distinct bases. The graph of these bases has maximum degree
two by the two-circle rule at a fixed side and label.
Greedily choosing an edge removes at most three edges, so we
can choose three disjoint bases. Their endpoints have lists
from the preceding rounds. By the three-base lemma the
equalities of the three squared circumdiameters give only
boundedly many possible $w$, without knowing their value.
In expanding the witnesses use the complex version of the
lemma from [one side §3](one-side.md#3-recovering-the-opposite-vertices-and-counting).
Require nonzero endpoint side squares and the relevant
general-position determinants, and nonzero denominators
in the rational comparisons. Thus each choice of candidate
endpoints permits only boundedly many pivots. The actual
position is retained. No $t_w$ is needed.

Add all pairs from all surviving triangles to obtain
$S_{i+1}\supseteq S_i$. They all occur in $\mathcal G$.
Multiplying the twelve growth ratios for $i=2,\ldots,13$
gives a round with
$$
           M=p_i\gg k^2,\qquad M'=p_{i+1},\qquad
                   M'/M\ll(n/k)^{1/6}.                       \tag{4}
$$
Keep its at least $kM/2$ surviving records and orient each
active pair once, writing each record as $(A,B,C')$ with
active pair $AB$ and completion $C'$.

All coordinates now used have bounded-size descriptions by
finite lists at the actual parameters. Indeed expand the
witnesses independently to the bounded depth above. The
only polynomial coefficients besides rational constants
that are needed come from the admissibility tests at $x$,
with individually bounded degrees over $K$. The choices of
witnesses use the input equality pattern before specialization.
Apply [LD §4](../label-degree.md#4-simultaneous-specialization-of-finite-lists)
to the coordinates. Preserve all label equalities and
inequalities by clearing denominators in pairwise comparisons
of the rational labels, without retaining numerical label
values. Preserve the general-position, nonisotropic and
rich-curve exclusion tests of that section on the used
vertices and pairs. We now have a complex realization with
individually bounded coordinate degrees over $K$ and at most
$L$ labels on the records.

## 3. Counting

For each $A$ take its pools of second and third vertices
in the retained records. Summed over $A$, their sizes are
at most $M$ and $2M'$ respectively, since $AB$ is oriented
once and $AC'$ belongs to $S_{i+1}$. There are at most
$2M'$ ordered pairs $B,C'$. These are exactly the inputs
of [LD §5](../label-degree.md#5-counting-with-different-pools).
Under U5 its determined and undetermined estimates give
$$
 kM\ll_D M^{3/4}(M')^{1/4}L^{3/4}+nL+M'n^{3/5}+n^2.
$$
After division by $M$, (4) gives
$$
 k\ll_D (n/k)^{1/24}L^{3/4}
            +(n/k)^{1/6}n^{3/5}+(nL+n^2)/k^2 .
$$
For $k\ge n^{2/3}$ the middle term is at most $n^{59/90}$.
Dominance of the first gives $k\ll_D n^{1/25}L^{18/25}$,
and dominance of the last gives
$k\ll_D n^{2/3}+(nL)^{1/3}$. The comparison following (3)
now proves (2).

To finish, order the remaining label counts decreasingly.
Use $O(n^2)$ per label up to index $n^{2/3}$, (2) divided
by the index $j$ through $n^{4/3}$ and $n^3/j$ beyond that.
The sum of squares in the middle range is at most
$$
 O_D\left(n^{16/3}\sum_{j>n^{2/3}}j^{-2}
        + n^{4+2/25}\sum_{j\le n^{4/3}}j^{-14/25}\right)
                       =O_D(n^{14/3}).
$$
Both outer ranges have the same upper bound. Add back the
deleted family by the triangle inequality in $\ell^2$. This
proves (1).

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
