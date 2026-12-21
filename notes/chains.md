# Stitched first-jet paths and the two-level incidence bound

**Working calculation outside the submission.** This draft has not passed independent review.

## A geometric refinement of a first-jet tree

Use the iterative fixed-degree first-jet tree of [the tangent note](../contact.md), with
wall graphs handled separately. At a node take the squarefree wall
polynomial H and its projection discriminant and leading coefficient
polynomial J as in that proof. Cut at both zero loci. On each remaining
open arc the slope lies in one ordered sector above a single base
component of J nonzero.

Fix a final open path. It has depth O(log T). Refine the final color
by components of the complement in three-space of the product of
all H and all J along this path. This adds only a polylogarithmic
factor **per final color**, since the degree of the product is
 $O_b(\log T)$. No extra cuts are needed. All ancestor cuts have already
been made. Within each refined color the base component and sector
at every ancestor are fixed.

Given two distinct refined colors, every intersection of a graph of
one with a graph of the other is transverse with the same relative
order of slopes. For distinct open paths use their first separation.
For a common open path the same conclusion holds if there is any
intersection. Indeed, the two positions at an intersection are the
same and the slopes must differ in some ancestor sector. Otherwise
the vertical segment between the two slopes remains in every ancestor
sector, contradicting distinct components of the product complement.

Inside one color, concatenate arbitrary graph subarcs at contact
points in increasing abscissa, allowing a corner at each join. Two
such finite paths from distinct colors meet at most once, including
endpoints. At any meeting the order of the one-sided derivatives is
strict on each available side, with the same order at all meetings.
The difference cannot have two such zeros on a common interval.

On the pivots of each color this defines a partial order by directed
reachability. One chain per color can be drawn as a continuous
x-monotone path. The usual crossing-lemma proof of Szemerédi–Trotter
bounds the total number of designated chain vertices by

$$
 O(R^{2/3}C^{2/3}+R+C)
$$

for R distinct pivots and C colors. Indeed any two paths have at most
one common point. Add all accidentally met pivots to the paths, join
consecutive vertices and count at most one crossing per pair of paths.
The graph is simple because a pair of vertices lies on at most one
path. This observation applies separately inside each planar chamber
if reachability is restricted there.

### A quantitative target for further progress

In a full coefficient leaf of [the incidence proof](../neighbors.md), use
$w=T^3$, $r=T^{17/6}$. Consider a coarser scale $h=T/L$ for first jets
and planar cells, with $L=T^\delta$ for a small fixed positive exponent.
The heuristic saturation profile has $h^2$ planar chambers, at most
$T^{5/6}L^2$ points per chamber, about $T/L$ refined colors per chamber,
$TL^2$ curves in a color and $TL^3$ marks. The per-color incidence bound
for unique triples below would need
$\tau=T^{1/3}L^{7/3}$ active points in such a color, up to subpower
losses. These figures are targets for testing a near-extremal argument.
They do not follow for every chamber.

If uniform thinning of the pivots at rate $L/\tau$ retained a chain
of length comparable to L in a positive fraction of the colors in
such a chamber, the expected chain count would be at least of order
T. The crossing bound and Jensen instead give

$$
 O(T L^{-2/9}+T^{1/2}L^{2/3}+T/L).
$$

For example, it would suffice to find, in each such color, a long
chain with a positive fraction of its consecutive open order intervals
each containing at least a constant times $\tau/L$ pivots. A sampled
point in each nonempty interval gives a chain by transitivity.

**Barrier to this thinning step.** An abstract color with $L^2$ blocks
of B points indexed by $[L]^2$, ordered by strict increase in both
indices, has $\tau=L^2B$ points, a positive proportion of comparable
pairs and chains of length L. Uniform thinning at rate $L/\tau$
has expected number of k-chains at most
$\binom Lk^2(BL/\tau)^k\le(e^2L/k^2)^k$. The expected longest chain
is thus $O(\sqrt L)$. A strict product order can even be realized
inside a single positive-slope sector by small disjoint perturbations
of the blocks, reversing the ordering within tied coordinate levels.
This is a one-color example and does not model all the incidence
requirements or all colors simultaneously. A successful argument
would need to use those extra conditions.

## Relation to the present incidence proof

Use [Pairs of points inside triples](../neighbors.md) and its notation.
Here $K$ is its coefficient scale and $T$ its planar scale. The
calculation below takes $s=8$ and $w=K^8T^3$. For the two-level
argument take $B$ of order $r^2 K^6/T^2$.

### Why simple iteration stops here

With $r=KT^c$, the light threshold balancing the pair budget is
$M=T^{6-2c}$. The sum of heavy point counts is at most
$K^8T^{4c-8}$. Applying a per-color bound containing $p^a q^b$,
where $0<a<1$ and $a+b\ge1$, costs at most

$$
 (K^8T^{4c-8})^a(K^8T^4)^{1-a}T^{a+b-1}.
$$

This fits $wT$ only at $c\le11/4+(1-b)/(4a)$ under this calculation.
The chosen mixed term of effective rank three gives $17/6$.
Reusing the new dimension-eight incidence term instead gives only
$89/32$. Merely increasing the number of marks while retaining the
same cost of the cut to two meetings also does not strengthen this
balance.

## Conditional extension if a fourth-point cutting theorem becomes available

Assume the analogue of cutting.md with cost $N^{5/4+o(1)}$ to leave
at most three meetings. This input is not proved here. Then the
successive use of pair and triple colors gives the improved target

$$
 w=K^8T^4,\qquad r=KT^{37/12},\qquad T=(r^8/w)^{3/62}.
$$

Use seven consecutive marks per initial block and the same coefficient
recursion with leaf capacity $T^4$. The pair budget is now
$B\lesssim K^8T^{25/6}$. Cut to three meetings in each coefficient leaf.
Every quadruple of marks has multiplicity at most one in the leaf.

Build first-jet colors at scale T and independently build second-jet
colors at scale T in the same leaf. The latter uses triples.md with
the wall treatment of cutting.md. Discard arcs touched by any cuts
at total cost $\lesssim wT$. First-jet wall terminals may be charged
as before. A second-jet wall terminal can be taken as a collection
of pieces meeting at most twice, with no coarse capacity restriction.
Each triple occurring on such a terminal is exclusive by the
three-point comparison and pays for at most one selected block.
The open first colors have at most $T^2$ curves and the open second
colors have at most T. Total curve counts are at most $wT$ for each
tree separately, up to subpower losses. There is no need to sum
over intersections of the two kinds of colors.

For any collection of selected quadruples on the blocks, at most
one quadruple chosen per block, let U count the distinct triples
among them separately by coefficient leaf. Then their count is
$\lesssim T^{1/4}U+wT$. For the proof, in each second color count
the degree of a point in the triple hypergraph. A quadruple at a
point gives a triangle in its link graph. A graph of e edges has
$O(e^{3/2})$ triangles, for instance by orienting edges along a
degeneracy ordering. Thus degrees below $T^{1/2}$ cost at most
$O(T^{1/4}U)$. All remaining points summed over colors number at
most $3U/T^{1/2}$. In a second color with p such points and $q\le T$
curves use a planar partition at degree $\max(1,(p^4/q)^{1/7})$,
or the pairwise intersection bound if $p>q^2$. The resulting
$O(p+q+p^{4/7}q^{6/7})$ is $O(p T^{3/4}+q)$, using $p^4$ when
$p<q^{1/4}$. This proves the claimed estimate, including second
wall pieces charged directly to U.

In the first colors set $M=T^{7/12}$. If at least four of a block's
seven marks have pair degree below M, choose four of them. Their
triple budget is $O(MB)$ by counting possible pairs of neighbors at
a point. Their contribution is $\lesssim T^{1/4}MB+wT\lesssim wT$.
All other blocks supply four heavy marks. In a first color with p
heavy points and $q\le T^2$ curves, make a planar partition at degree

$$
 D=\max(1,(p^3T^{1/4}/T^2)^{1/5}).
$$

If $p>T^{4-1/4}$, one may instead charge $O(p+q^2)\ll pT^{17/12}$
by pairwise intersections. Otherwise $D\le T^2$ after restricting
to $p\le T^{(10+7/4)/3}$, which includes this range. The cost
of new cuts and divisor curves is $O(qD+p+D^2)$, bounded by
$O(q+pT^{17/12})$ when $D>1$ and by $O(q+p)$ otherwise. All
remaining quadruples use $O(p^3/D^4)$ different triples in this first
color. Summing these triple counts and applying the preceding
second-color estimate once globally costs
$\lesssim wT+T^{1/4}\sum p^3/D^4\lesssim wT+T^{17/12}\sum p$.
Since $\sum p\lesssim B/M$, the cost fits $wT$.

The missing fourth-point input is substantive. A possible route is to
observe that four shared points imply at least three meetings after
both graphs are transformed to $H(x,f,f')$ for a regular test with
nonvanishing slope partial, by endpoint signs and Rolle. The available
comparison controls the second jets of each transformed pair. It is
not established here that these projected tests distinguish all
third-jet types required for partitioning in five dimensions.
