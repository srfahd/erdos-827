# Short increasing paths in nearly extremal tangent labels

**Unreviewed working note outside the submission.** This is an inverse statement for the
incidence result in [the incidence note](../neighbors.md). It does not improve the unrestricted
exponent. The argument combines a second planar partition of the
coefficient lists with a crossing estimate for paths assembled from
different algebraic curves.

## Statement

Take $T\to\infty$ and $T^c\le K\le T^C$ for fixed $0<c<C$.
In the notation of neighbors.md take $s=8$ and
$$
 r=K T^{17/6},\qquad w=K^8T^3,\qquad
 I\ge wT\, T^{-o(1)} .
$$
Here $r,w$ are upper bounds for the point and curve counts. In particular
$T=(r^8/w)^{3/59}$. All assertions concern the same fixed bounds on
curve degree and family complexity as there. Rotate so all distinct
input points have different first coordinates.

It is possible to select $K^8 T^{4+o(1)}$ blocks of three marks as
in neighbors.md and group them into $K^8 T^{3+o(1)}$ labels with the
following properties, uniformly over the retained labels.

* Each label uses $T^{1/3+o(1)}$ points and $T^{1+o(1)}$ original
  curves and has $T^{1+o(1)}$ distinct triples.
* Form the simple graph of all pairs used in its triples, orienting
  each edge toward increasing first coordinate. Every directed path
  has at most $T^{2/9+o(1)}$ vertices.
* The labels refine the coefficient lists and first-jet labels of
  neighbors.md, with a planar cell local to each coefficient list
  added to the label. Each used pair has at most one label within
  any given coefficient list.

In particular the edge graphs are dense up to subpower factors,
yet their longest increasing paths are shorter than the number of
vertices by a fixed power. The use of actual tangent sectors makes
this conclusion stronger than counting distinct triples in a single
label.

## 1. Choice of scales and point counts

Fix $0<\delta<\min(c/10,1/100)$, put $\eta=\delta/100$, and run
the proof in neighbors.md at the smaller scale
$$
 t=T^{1-\eta},\qquad k=(w/t^3)^{1/8}=K T^{3\eta/8}.
$$
The reduction of scale makes the $wt$ losses negligible even if the
incident count is a subpower factor smaller than $wT$. Write
$\lesssim$ for arbitrary positive power losses in $T$, with all
other parameters fixed. All quantities are polynomially bounded in
$T$ by assumption.

Apply the initial planar partition at degree $O(t)$ and the coefficient
recursion at scale $k$. The costs of the discarded marks or blocks
are $\lesssim r+wt+B$, where
$$
 B=r^2 k^6/t^2=K^8T^{11/3+17\eta/4}.
$$
Each remaining coefficient list $\ell$ has at most $t^3$ curves.
Over the lists the sum of distinct used-pair counts is $\lesssim B$.

Let $r_\ell$ count the distinct points in the remaining blocks of
list $\ell$. We have simultaneously
$$
 \sum_\ell r_\ell\lesssim r k^7
                  =K^8 T^{17/6+21\eta/8}.                         \qquad (1)
$$
Indeed, the same discarded blocks used in the coefficient recursion
give rank one for any individual mark as well as rank two for any
pair. At an ordinary step of dimension $d\ge2$ the local dimension
of the point hyperplane section is $d-1$. Thus for a fixed mark the
number of open children of a step at local parameter $b$ is at
most $O(b^{8(d-1)/d})=O(b^7)$ by the same component count. Dimension
drops and stopping are treated as for pairs. The nonterminal
dimension-one nodes discard all their blocks. The power losses in
both counts can be made arbitrarily small at the same time.

Remove lists with $r_\ell>T^\delta r/K$. By (1) these have at
most $\lesssim K^8 T^{21\eta/8-\delta}$ lists and hence together
at most $\lesssim w T^{-\delta-3\eta/8}$ original curves. Apply
the incidence theorem of neighbors.md to this subfamily,
using $w T^{-\delta/2}$ as curve bound. It lies between $r^{18/17}$
and $r^8$ for large $T$ since $w/r^{18/17}=K^{8-18/17}$.
Their incidences cost $\lesssim wT^{1-28\delta/59}$.
This use of the theorem is only for the inverse statement.

Repartition the $r_\ell$ points of each remaining list within the
plane at degree $O(t)$. A list with $m_\ell$ curves spends only
$O(r_\ell+m_\ell t)$ on this operation. Indeed at most
$\min(m_\ell,O(t))$ curves divide the wall, so their incidences
cost $O(r_\ell+m_\ell t)$ by pair counting. On the others each
wall intersection spoils at most one selected block. This new loss
has a fixed power saving against $wT$ by (1). Discard entire
blocks at these cuts.

Let $j$ index the pairs of a remaining coefficient list and a cell
of its new partition. Write $p_j$ for the number of distinct input
points from the list in that cell. Then
$$
 \max_j p_j\ll T^{5/6+\delta+2\eta},\qquad
 \sum_j p_j\lesssim K^8 T^{17/6+21\eta/8}.                         \qquad (2)
$$

## 2. Tangent labels and graph sizes

Perform the two-intersection cutting and the first-jet recursion at
scale $t$ on each coefficient list, using all its remaining blocks
together. Discard costs are $\lesssim wt+B$. For the labels $i$,
add the local planar cell to the tangent label. Also record for
each block the component of the planar projection complement and
the index of its open slope sector at **every ancestor**. Do
this after constructing the original tree. No further partition
is run separately inside these refinements. A used pair in two
blocks forces the same component and sector at every step by
the local separation argument of neighbors.md, so uniqueness
within the list persists even with these additional records. The
maximum curve count $q_i$ is still $\lesssim t$ and
$$
 \sum_i q_i\lesssim wt,\qquad
 \sum_i e_i\lesssim B,                                             \qquad (3)
$$
where $e_i$ counts distinct pairs in the graph of label $i$.
The second inequality follows from uniqueness within the list. For
the first one, count actual cuts on each original curve. Start with
the initial smooth graphs and cut at both planar walls. Add the
two-intersection cuts and all the first-jet cuts at the nodes to
which blocks are sent. Their sum is $\lesssim wt$ by the same
branching and capacity sum as in neighbors.md. An interval left
after these cuts containing a surviving block can have only one
label. Indeed two surviving blocks on it could not have separated
at a first tangent node without encountering a projection or a
partition wall between them. This also applies to a change in
component or sector, even when the global chamber is the same.
At each node one must make the recorded cuts along the entire
regular locus of each curve present there. If a surviving block
is on that curve then the relevant tests are not identically zero
on it. In this way the extra records require no extra cuts. The argument uses the original
branching estimates only, before adding the sector records.

For any subcollection of blocks in a label using $p$ distinct
points, triple uniqueness and the local planar estimate in
neighbors.md give
$$
 \#\text{blocks}\ll\min(p^3,\ p+p^{3/5}q_i^{4/5})
                   \ll p q_i^{2/3}.                             \qquad (4)
$$
For $p\le q_i^{1/3}$ both upper bounds follow from $p^3$.
For larger $p$ use the local partition or the curve-pair count
as in that note. Thus one may omit the additive $q_i$ in its
inequality (3). In particular all blocks of a label cost
$O(e_i q_i^{1/3})$, by splitting vertices at degree $q_i^{1/3}$
and using (4) on the points of higher degree.

Discard labels with $q_i<T^{1-\delta}$. By (3) this costs
$\lesssim B T^{(1-\delta)/3}$, negligible at the selected $\eta$.
The remaining label count is $\lesssim K^8 T^{3+\delta-\eta}$.
Discard blocks using any vertex of degree at most $T^{1/3-\delta}$
in their label. This costs $\lesssim B T^{1/3-\delta}$ by summing
the numbers of unordered neighbor pairs at such vertices. If $v_i$
denotes the number of remaining vertices in a label,
$$
 \sum_i v_i\lesssim K^8 T^{10/3+\delta+17\eta/4}.
$$
Labels with $v_i>T^{1/3+3\delta}$ are negligible too. By (4) their
block count is $\lesssim v_i T^{2/3-6\delta/5}$ per label, so
the total is $\lesssim wT\,T^{17\eta/4-\delta/5}$. Every remaining
label has at most $\lesssim T^{1+9\delta/5}$ blocks by (4).

## 3. Increasing paths

For each remaining label choose one longest directed path in its
used-pair graph. Realize each edge by the subarc of any retained
block using this pair. The concatenation is a continuous piecewise
smooth graph in the first coordinate, since the path is increasing.

**Two such paths in the same list and planar cell, with different
labels, meet at most once.** Take the first node with different
component or sector records.
This node is shared because a fixed sector over a given component
lies in a single chamber. Each path is connected over one component
of the complement of the projection polynomial at that node. If the
paths intersect, these components coincide. On that base component
the open sectors in slope are ordered. Each path follows a single
sector at that node by the extra records. Thus all intersections
have the same strict crossing direction. At a joining point, both
one-sided derivatives are in the recorded sector, so the same
conclusion holds there. Hence the paths can have at most one
common point, by the alternating directions of crossings. This
also handles meetings at endpoints by the corresponding one-sided
orders.

For each $j$ let $m_j$ count these paths in the list and cell.
Their total vertex count there is
$$
 O\big(p_j+m_j+(p_j m_j)^{2/3}\big).
$$
Indeed, include as vertices any extra points of the $p_j$ lying on
each path. Join consecutive points along it, obtaining a simple
graph by the preceding intersection property. Its drawing has
$O(m_j^2)$ crossings, counting pairs, with multiple meetings
separated by local perturbation as necessary. The crossing lemma
gives the bound after including one first point per path. For a
direct proof of this use, take a drawing with minimum crossings,
which may be chosen without crossings of adjacent edges by switching
their initial parts. Euler's inequality implies $E\le 3V+X$ for
edge, vertex and crossing counts. For $E>6V$, retain vertices
independently with probability $a=6V/E$. Applying the inequality
in expectation gives $a^2 E\le3aV+a^4 X$, hence $E^3\ll V^2 X$.

By (2) and the label count, summing over $j$ gives
$$
 \begin{aligned}
 \sum_j(p_j m_j)^{2/3}
 &\le(\sum_j p_j^2)^{1/3}(\sum_jm_j)^{2/3}\\
 &\lesssim K^8T^{29/9+\delta+7\eta/8}.
 \end{aligned}
$$
The linear terms fit this bound as well. Hence the number of labels
with a path on at least $T^{2/9+5\delta}$ vertices is
$\lesssim K^8T^{3-4\delta+7\eta/8}$. By the per-label block bound
their total contribution is negligible. Discard these labels, as
well as those with fewer than $T^{1-2\delta}$ surviving blocks,
which cost $\lesssim K^8T^{4-\delta-\eta}$ by the label count.

There remain $K^8T^{4+o(1)}$ blocks for fixed $\delta$, since
all losses have a fixed power saving and the upper bound follows
from neighbors.md. Every surviving label has at least
$T^{(1-2\delta)/3}$ points by triple uniqueness. Its remaining
original curve count is at least $T^{1-O(\delta)}$ up to subpower
losses by (4) applied with the actual retained curves and the
upper bound on $v_i$. The block count per label also bounds their
number below by $K^8 T^{3-O(\delta)}$ up to subpower losses.
Letting $\delta$ decrease sufficiently slowly proves the statement.

## Limitation of the chain test

An ordered complete tripartite graph on $3a$ vertices, with all
three parts consecutive in the order, has $a^3$ triangles and
longest increasing paths on only three vertices. Thus a dense
supply of triples alone does not contradict the inverse statement.
To improve the incidence theorem via this test one would have to
exclude concentration in such ordered parts, or exploit it in a
different way.
