# Pairs of points inside triples on algebraic curves

**Fahd Afwallah · 21 December 2026 · Research note for review**

Let $r,w\ge1$ be upper bounds for the numbers of distinct planar
points and distinct absolutely irreducible real plane curves of a
fixed degree. Suppose the projective coefficient points lie on
a complex variety of bounded degree and dimension at most $s$, for
a fixed integer $s\ge3$. Degree here counts the sum of degrees of
all irreducible components, including the lower-dimensional ones.
Write $\lesssim$ for a bound allowing a
factor $(2+r+w)^\epsilon$ for every $\epsilon>0$ with a constant
depending on $\epsilon$, the degree bounds and $s$.

**Theorem 1.** The number of incidences satisfies

$$
 I\lesssim r+w+(rw)^{2/3}+r^{6/11}w^{9/11}
             +r^{6s/(17s-18)} w^{1-6/(17s-18)} . \qquad (1)
$$

In particular for $s=8$ and $r^{18/17}\le w\le r^8$ this gives

$$
 I\lesssim r^{24/59}w^{56/59}.
$$

The corresponding estimate in [the second derivative note](https://github.com/srfahd/erdos-827/blob/961847ddabb887dad37ea5e35454da18fb93df0d/curvature.md)
had exponents $24/55$ and $52/55$, respectively.

We explain the geometric input. In the [coefficient partition](https://github.com/srfahd/erdos-827/blob/961847ddabb887dad37ea5e35454da18fb93df0d/visits.md)
the parameter points for curves containing a given pair of points
occupy few leaves, apart from a bounded loss per curve at each
step. In one such leaf we can enforce two more conditions.
We split curves into pieces with at most two common points per
pair of pieces. At the same time we attach labels using a partition
of the tangent directions. Any pair of marks in a surviving block
determines its label within the leaf. The triple determines the
block. We count triples at points with few neighbors inside the
label, then apply a second planar partition on the remaining points
of each label.

The main input is the theorem of
[Cutting algebraic curves to at most two intersections](https://github.com/srfahd/erdos-827/blob/961847ddabb887dad37ea5e35454da18fb93df0d/cutting.md),
which itself depends on [three-point comparison](https://github.com/srfahd/erdos-827/blob/961847ddabb887dad37ea5e35454da18fb93df0d/triples.md).
We use the cutting conclusion only. In particular (1) is independent
of the coefficient-family incidence application in that note.

## 1. Selecting triples and partitioning coefficients

Take $1\le T\le w$ and $1\le K\le w^{1/s}$ for now and set

$$
 A=w/K^s,\qquad B=r^2 K^{s-2}/T^2 .
$$

We shall use $A\le T^3$. Delete vertical lines at a cost of at most
$r$ incidences. Use a [planar point partition](https://arxiv.org/pdf/1410.8871#page=1)
of degree $O(T)$. Each open chamber has $O(r/T^2)$ points.
At most $O(T)$ defining forms divide the partition polynomial.
Their incidences cost $O(r+T^2)$ by charging each incidence after
the first at a point to a pair of those curves and using Bézout.
For all other curves cut off the intersection with the partition wall
and the exceptional fibers in the first coordinate of the leading
coefficient and discriminant in the second. These cuts cost $O(wT)$
points and give $O(wT)$ open graph arcs, including the initial
decomposition cost. Curves with finite real locus cause no problem.

On each open graph take consecutive disjoint blocks of three points
in the order of the first coordinate, leaving at most two points
unused. Represent a block by the closed subarc between its two outer
points, with all three marks recorded. Call these selected arcs.
Distinct selected arcs on the same curve are disjoint, including
their endpoints. All three of the pairs in a block are called
used pairs. There are $O(r^2/T^2)$ distinct used pairs since
each is in a single open chamber. It suffices to bound the number
of blocks, up to an additive $O(r+wT)$.

**Coefficient leaves.** We can discard $\lesssim w+B$ blocks
and group the remaining curves into disjoint lists of size at most
$A$ so that

$$
 \sum_{\text{lists}} \#\{\text{distinct used pairs in this list}\}
 \lesssim B . \qquad (2)
$$

This is the recursion of [Visits to clusters, §1](https://github.com/srfahd/erdos-827/blob/961847ddabb887dad37ea5e35454da18fb93df0d/visits.md)
stopped before the ordinary leaf cuts. We detail how to use it
on all three pairs.

In a node on an irreducible coefficient variety of dimension $d\ge2$,
pass singular or exceptional parameters to a bounded number of
lower-dimensional children as in that proof. At each remaining
smooth parameter choose two independent tangent variations of the
equation in an affine chart. First cut at every zero of the
denominator variation on the curve, including common zeros.
Bézout bounds their number by independence modulo the original.
On the remaining real graph arcs the ratio of these variations
has a strictly monotone real or imaginary part after a bounded
number of cuts. Indeed constancy of the ratio would contradict
independence modulo the original equation by Bézout, and poles
and zeros of the derivative of a nonconstant part cost only
boundedly many cuts by implicit differentiation. Work in a fixed
degree throughout so that divisibility of a variation by the
curve equation means proportionality. Discard blocks touching
any cut, costing a bounded number per curve. All pairs of marks
in each remaining block give evaluations of rank two on the
tangent space.

Consequently a given surviving pair uses only components of dimension
$d-2$ in the intersection of the parameter variety with its two
evaluation hyperplanes. At each ordinary step project generically
to $d$ coordinates, injectively on the finite input, and partition
at degree $O(k^{s/d})$, with open child capacity $w_*/k^s$ for
node population $w_*$. By the projected component count in
[the coefficient recursion](https://github.com/srfahd/erdos-827/blob/961847ddabb887dad37ea5e35454da18fb93df0d/visits.md), the pair goes to at most
$C k^{s(d-2)/d}\le C k^{s-2}$ open children. Here $C$ depends
on the degree before the step. The wall splits into a bounded
number of lower-dimensional children for fixed $k$. Stop immediately
on lists of size at most $A$. At a larger node of dimension one,
there are only boundedly many points common to all its curves,
by Bézout on two of them. Discard blocks touching such points
at bounded cost per curve. Each remaining pair then occurs on
boundedly many curves by a proper hyperplane section, so discard
these blocks at bounded cost per pair. Dimension zero components
are singletons.

Choose the fixed $k$ at each dimension successively downwards
as in that recursion. Absorb the open-step constants into
$k^\delta$ for arbitrarily small $\delta>0$. Over the open steps
in a path the product of the $k$ is $O(K)$ including the last
step by the stopping rule. Dimension drops occur at most $s$
times, with fixed costs each time. There are polylogarithmically
many step patterns. Thus each initial pair occurs in at most
$\lesssim K^{s-2}$ terminal nodes, counting the dimension-one
charges too. The curve costs sum to $\lesssim w$ over the depths.
This proves (2).

## 2. Tangent labels inside a coefficient list

First use the [two-intersection cutting theorem](https://github.com/srfahd/erdos-827/blob/961847ddabb887dad37ea5e35454da18fb93df0d/cutting.md)
on each list of $m\le A$ curves. Discard every block whose closed
arc touches a cut. This costs a total

$$
 \lesssim \sum m^{4/3}\le w A^{1/3}\le wT.
$$

Every remaining triple of marks occurs in at most one block
in its list. In fact each selected arc lies on one of the open
pieces in the cutting theorem. On one original curve the
selected arcs are disjoint, and two pieces on different curves
have at most two common points.

We next show that after discarding $\lesssim wT+B$ further blocks,
we can attach a label to each remaining block such that

* a label specifies a coefficient list,
* within one list, any used pair occurs under only one label,
* each label involves at most $\lesssim Q$ original curves for
  $Q=\max\{1,A/T^2\}$,
* the sum of those curve counts over the labels is $\lesssim wT$.

Use the first-jet partition of
[Tangent directions, §§1–2](https://github.com/srfahd/erdos-827/blob/961847ddabb887dad37ea5e35454da18fb93df0d/contact.md), only balancing curves.
At each node lift the incoming curves in coordinates $(x,y,p)$
with $p=dy/dx$. Partition their full regular lifts by a nonzero
polynomial $H$ of large fixed degree at most $b$ using
[Agarwal, Aronov, Ezra and Zahl, Theorem 3.6](https://arxiv.org/pdf/1812.10269#page=13).
Equivalently take the product in their
[Proposition 2.5](https://arxiv.org/pdf/1812.10269#page=6).
An open chamber lies in a single strict sign condition.
The lifts are one-dimensional semialgebraic sets of bounded
complexity by the equations $F=F_x+pF_y=0$, $F_y\ne0$.
There are $O(b^3)$ open chambers, each meeting at most $C/b^2$
times the incoming number of distinct curves. Here $C$ is independent
of $b$.

The following details allow us to handle the walls without any
separate bound on the number of point occurrences. Make $H$
squarefree. In the plane use the product $J$ of its factors
independent of $p$ and the leading coefficient and discriminant
in $p$ of the remaining product. Omit the latter tests if
there are no remaining factors. Then $J\ne0$ by squarefreeness.
The curves whose forms divide $J$ are $O_b(1)$ in number. Charge
their blocks at this node to used pairs at bounded cost per pair,
and remove those blocks.

Discard blocks touching $J=0$ on the other curves. Also discard
ones touching $H=0$ in the lift unless the lifted graph follows
$H=0$ identically. These discards cost $O_b(1)$ blocks per original
curve at this node, even if it contributes many incoming blocks.
This follows by Bézout and substitution of $p=-F_x/F_y$ on
the full regular graphs, with identically zero tests kept separate.

Over a component of $J\ne0$, real slope roots are ordered analytic
functions of position. Each surviving block follows one root or
lies in one open sector. Two blocks on different curves with a
common pair of marked points are over the same component. If their
sectors or roots differ, the two slopes have the same strict
ordering at every intersection between and including these
points. Their graph difference cannot then have zeros at both
points, by the alternating directions of simple crossings.
If they follow the same root, uniqueness for its smooth first-order
differential equation identifies the curves locally and hence
globally by Bézout. Thus blocks following roots may be charged
at most once per used pair and discarded. Any two remaining
blocks with a common pair go to the same chamber child since a
whole open sector over a connected component is connected.

Take $\lfloor\log_b T\rfloor$ steps in each list. At each depth
each used pair within a given list occurs in at most one node
by induction, so (2) pays for all pair charges at all depths.
At depth $i$ the summed curve count is $O(C_1^i w b^i)$ by
branching and capacity, and the maximum is
$O(C^i A/b^{2i})$. The constants raised to $i$ are independent
of $b$. Taking $b$ sufficiently large absorbs them within
arbitrarily small power losses. All other constants depending
on $b$ occur just as fixed multipliers in the cost. The terminal
nodes give the required labels.

## 3. Low and high degrees

On the points in each label form a simple graph whose edges are
the used pairs. Write $B_0$ for the sum of its edge counts over
labels. By (2) and uniqueness of labels for pairs, $B_0\lesssim B$.
Each block gives a triangle of the graph, and different blocks
within a label give different triangles.

Set $M=Q^{1/3}$. Blocks using a vertex of degree at most $M$
number at most $M B_0$ in total, by summing $\binom{d}{2}$ over
such vertices with degrees $d$. In each label keep just the blocks
whose three points all have degree greater than $M$. Write $p_i$
for the number of these high-degree points in label $i$, and $q_i$
for the number of original curves in it. Then

$$
 \sum_i p_i\le 2 B_0/M,\qquad
 \max_i q_i\lesssim Q,\qquad \sum_i q_i\lesssim wT .
$$

We can ignore labels without any remaining blocks.

**Local count.** In a label with $p$ high-degree points and $q$
curves the number of remaining blocks is

$$
 O(q+p q^{2/3}). \qquad (3)
$$

In fact, for $p\le q^{1/3}$ the distinct triples cost at most
$p^3\le q$. For $p\ge q^2$ the incidence count is $O(p)$ by
charging excess incidences to curve pairs. Otherwise partition
these $p$ points in the plane at degree $O(L)$ with
$L=(p^3/q)^{1/5}$, so $1<L<q$. Divisors of the partition
polynomial contribute $O(p+L^2)$ incidences. On other curves
at most $O(qL)$ blocks touch the wall since the selected arcs
are disjoint on each curve. Each remaining block is in a single
chamber containing $O(p/L^2)$ points. By triple uniqueness these
blocks number $O(p^3/L^4)$ in total. The resulting bound is
$O(p+p^{3/5} q^{4/5})$, which gives (3) since $p>q^{1/3}$.
This argument counts on each original curve regardless of how
many pieces the earlier cuts made.

Summing (3) and including the low-degree count and earlier losses
now gives

$$
 I\lesssim r+wT+B Q^{1/3}. \qquad (4)
$$

This is where it matters that a pair determines the same
tangent label for every block using that pair, even when it
occupies different positions in their triples.

## 4. Balancing the terms

For $r>w^2$ the pair-of-curves estimate gives $O(r)$, so take
$r\le w^2$. Set

$$
 T=\max\{1,(r^2/w)^{1/3},(r^6/w^2)^{1/11},
                   (r^s/w)^{6/(17s-18)}\},
 \qquad K=\max\{1,(w/T^3)^{1/s}\}.
$$

Each entry in the maximum is at most $w$ since $s\ge3$ and
$r\le w^2$. Then $A=\min(w,T^3)$ as required.

For $K=1$, the bounds $T^3\ge r^2/w$ and $T^{11}\ge r^6/w^2$
give

$$
 B Q^{1/3}=\frac{r^2}{T^2}\max\{1,(w/T^2)^{1/3}\}\le wT.
$$

For $K>1$ we have $Q=T$, and

$$
 \frac{B Q^{1/3}}{wT}
 = r^2 w^{-2/s} T^{-17/3+6/s}\le1
$$

by the last entry of the maximum. This gives (1). When $s=8$,
the last entry dominates over the stated range by comparison of
the powers, proving the special case.

For $r=w=N$ the bound is $N^{15/11+o(1)}$ for every fixed
degree, by taking the full parameter space and increasing $s$ to
at least three. In particular the proof of this balanced case
uses $K=1$, so it needs no partition of the coefficient space.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments at Fahd Afwallah's request. They await external review.
