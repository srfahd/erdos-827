# Tangent directions of rich comparison curves

**Fahd Afwallah · 21 December 2026 · Research note for review**

On a smooth graph arc of a plane curve lift a point $(u,v)$ to
$(u,v,s)$ with $s=dv/du$. We show how to partition these lifts
down to almost the full scale of the number of incidences per curve.
This gives a necessary condition for sharpness of the
[nested bound](https://github.com/srfahd/erdos-827/blob/93cc8d7e7caccbb7562ce1067182e02054b55c26/nested.md) on [Erdős 827](https://erdosproblemaday.com/problem/827).
The general threshold remains open.

Use $r$ points, called pivots, and $w$ distinct real absolutely
irreducible comparison sextics as in [the visits note](https://github.com/srfahd/erdos-827/blob/93cc8d7e7caccbb7562ce1067182e02054b55c26/visits.md).
The two numbers can be upper bounds. Select any incidences, called
marks, possibly a different subset on each curve. In the range

$$
 n^{0.87}\le r\le n^{1.02},\qquad n^{1.75}\le w\le n^{2.8}
$$

put

$$
 t=(r^8/w)^{1/18},\qquad k_0=r/t^{5/2},\qquad
 r=k_0t^{5/2},\qquad w=k_0^8t^2 .
$$

Here $t$ grows as a positive power, $w\ge r$ and $k_0\ge t^{1/6}$
since $w\ge r^{5/4}$. Formula (3) of the nested bound gives
$O(wt\log^C n)$ incidences. Use $\lesssim$ for a bound allowing
$n^{o(1)}$ as $n$ tends to infinity, and $\ll$ for fixed factors.

**Theorem 1.** Put $k=\lceil\log(2n)\rceil$ and take $h=k^l\le t$
with $l$ a nonnegative integer. Use a tree of depth $l$ in which
each nonempty node at depth less than $l$ partitions the lifts it receives by the open chambers of
a nonzero polynomial in $(u,v,s)$ of degree at most $k$. Only leaves at depth $l$ give labels. Send each
marked lift to its chamber child. Lifts on walls and marks without
a smooth nonvertical lift receive no final label.

Call the tree balanced if, for an absolute constant $C$, every
child has at most $C/k^2$ times the parent number of distinct
marked curves, and likewise for distinct marked pivots. Such trees
exist. They may also be built on a larger set of marks, then used
unchanged for any subset, with capacities still computed from the
original sets. In this case $r,w$ must still bound the full
populations used to build the tree.

Let $w_j,r_j$ count curves and pivots, respectively, with at least
one selected mark in leaf $j$, using the subset being estimated.
Write

$$
 \lambda=\sum_j(w_j/w)^{3/2},\qquad \sigma=\sum_j r_j/(r\sqrt h).
$$

The number $I$ of selected incidences, **including all unlabeled
ones**, satisfies

$$
 I\lesssim wt\left(\min\{\lambda^{1/3},\sigma^{4/9},1\}+h/t\right). \qquad (1)
$$

In particular, if $I\ge wt n^{-o(1)}$ and $h\le tn^{-c}$ for fixed
$c>0$, then

$$
 \#\{j:w_j>0\}\gtrsim h^3,\qquad
 \sum_j w_j\gtrsim wh,\qquad
 \sum_j r_j\gtrsim r\sqrt h . \qquad (2)
$$

These demands hold in **every** balanced tree. In the first two
bounds the powers of $h$ are maximal by the branching and capacity
estimates. Under the same scale restriction $h\le tn^{-c}$, selecting only the marks on curves using at most
$h n^{-a}$ leaves, or only those at pivots using at most
$\sqrt h\,n^{-a}$ leaves, costs a power in $I$ for any fixed $a>0$.

## 1. A local separation property

At one node use its squarefree polynomial $H$ and denote the degree budget by $b$.
Use $w_*,r_*$ for its incoming curve and pivot counts. In the $(u,v)$-plane take a projection polynomial $J$ as follows. Include all factors independent of $s$ and, for the remaining product, its leading coefficient and discriminant as a polynomial in $s$. Empty products give no restrictions. These are nonzero by squarefreeness and Gauss's lemma, with total degree $O(b^2)$ by the determinant formula for the resultant. Over each connected component of $J\ne0$ the real roots are simple, locally analytic and globally ordered. Thus every sector between two consecutive roots, including the two unbounded sectors (or the entire fiber if there are no roots), is connected over that component and belongs to a single chamber of $H\ne0$.

Discard curves contained in $J=0$ at cost $O(r_{*}b^2)$, by degree. On all other curves cut at points of $J=0$, singularities and vertical tangencies, losing $O(w_{*}b^2)$ points and obtaining $O(b^2)$ smooth open graph pieces per curve. This follows by Bézout and bounded degree of the original curves. For precise graph decomposition cut also the bounded number of exceptional lines at the critical abscissae of the original curve and zeros of its leading coefficient in $v$, before making the $J$ cuts.

If the equation of a curve is $F=0$, substitute $s=-F_u/F_v$ into $H$, clearing denominators. The resulting polynomial has degree $O(b)$. If it does not vanish identically on the curve, cut at these zeros too, losing another $O(w_{*}b)$ points. Otherwise the lifted graph follows one of the analytic roots above. At a fixed pivot off $J=0$ and for a fixed simple root, at most one such curve can occur. Indeed graphs through that point following the root $s=R(u,v)$ solve the same locally Lipschitz first-order differential equation and agree on a neighborhood by uniqueness. Bézout then identifies their irreducible curves. Thus all remaining marks on these latter curves cost $O(r_{*}b)$ and can be discarded.

The remaining graph arcs project into open components of $J\ne0$ and have slopes in single sectors. If two closed subarcs of them share the same two distinct endpoints, they lift into the same chamber of $H\ne0$. Indeed the endpoints specify the same component of $J\ne0$ for both paths. If their sectors differ then at **every** crossing, including the endpoints, the derivative of their difference has the same strict sign because the two slopes have a strict order. The arcs are graphs over the same abscissa interval. A differentiable function on that interval with zeros at both endpoints cannot have all its zeros simple with the same direction of crossing. This proves the claimed uniqueness. It uses no projection of $J$ to one dimension.

## 2. Iteration down to scale $h$

To construct a tree, at each node use
[Guth's Theorem 0.3](https://arxiv.org/pdf/1410.8871#page=2) in
dimension three separately for the curves and the vertical lines
above the pivots, with degree $\lfloor k/2\rfloor$ each, and multiply
the polynomials. For the curves use the real algebraic sets

$$
 F=F_u+sF_v=0.
$$

They have dimension at most one by irreducibility, and dimension
one whenever they contain a smooth nonvertical lift. Distinct such
curves give distinct sets by projection and Bézout. Use only marks
with these lifts when constructing the tree. Each open chamber
of the product lies in a chamber of each factor. The bounds for
visits therefore give the required capacities.

At depth $i$ there are $\lesssim k^{3i}$ nodes by the real component
bound for degree $k$ walls. Each has at most $\lesssim w/k^{2i}$
curves and $\lesssim r/k^{2i}$ pivots. Indeed $C^l=n^{o(1)}$ for
every fixed $C$. Thus the sums of the two populations are at most
$\lesssim wk^i$ and $\lesssim rk^i$ respectively. This remains true
for arbitrary sublists of the original marks.

Initially split into smooth graphs, at cost $O(w)$. Apply §1 within
the incoming pieces at every node. The extra splits and losses per
curve are bounded by counting on the entire original graph locus,
even if several pieces of the curve are in that node. Pass on only
pieces with marks. Discarding an entire curve at one node means
discarding its marks there alone. Hence the total losses of marks
and the final number of pieces are each at most

$$
 O(w)+\sum_{0\le i<l} n^{o(1)}(r+w)k^{i+2}
 \lesssim wh .
$$

Each surviving piece has one final label throughout. Any two
subarcs that share endpoints have the same label, since a first
separation at a node is impossible by §1. The proof uses
$O(k^2)$ local cuts per curve per node. A single partition of
degree $h$ with that cost would give a loss of order $wh^2$.

## 3. Counting pairs and pivots

We can suppose $\lambda<1$ for the first estimate in (1), by
the nested bound. Set

$$
 \mu=\max\{\lambda,(h/t)^3\},\qquad T=t\mu^{1/3}\ge h,\qquad
 K=k_0\mu^{1/6}.
$$

If $K\ge1$, partition the pivots in the plane at degree $O(T)$
with at most $O(r/T^2)$ pivots per open chamber. Discard curves
contained in the wall at cost $O(rT)$. Cut the other curves at
the wall, costing $O(wT)$ additional pieces or marks. Connect
consecutive surviving marks on each remaining open piece,
charging the first point per piece separately. Every arc has
both endpoints in one planar chamber, and the same pair cannot
serve two different leaves. Thus the numbers $U_j$ of distinct
endpoint pairs used in the leaves satisfy

$$
 \sum_j U_j\ll r^2/T^2 .
$$

Apply Lemma 2 of [the visits note](https://github.com/srfahd/erdos-827/blob/93cc8d7e7caccbb7562ce1067182e02054b55c26/visits.md) with $s=8$ within
each leaf and sum. Its curves have the required parameter dimension
by [the incidence note](https://github.com/srfahd/erdos-827/blob/93cc8d7e7caccbb7562ce1067182e02054b55c26/incidences.md) §2. We obtain

$$
 I\lesssim wT+(r^2/T^2)K^6+w^{3/2}\mu K^{-4}
 \ll wt\mu^{1/3}.
$$

Indeed all three terms are equal by substitution.

If $K<1$, use [Sharir and Zahl, Lemma 3.1](https://arxiv.org/pdf/1604.07877#page=14)
in each leaf. By Hölder, $\sum r_j\lesssim rh$ and
$\sum w_j^2\le w^2\mu^{4/3}$,

$$
 I\lesssim wh+(rh)^{2/3}w^{2/3}\mu^{4/9}+rh+w^{3/2}\mu.
$$

After division by $wt\mu^{1/3}$ the second term becomes
$h^{2/3}k_0^{-2}\mu^{1/9}$. Since $h/t\le\mu^{1/3}<k_0^{-2}$,
this is at most $t^{2/3}k_0^{-4}\le1$. The last term has ratio
$k_0^4\mu^{2/3}<1$. This proves the $\lambda$ estimate.

For the other estimate we may take $\sigma<1$. Apply
[Sharir and Zahl, Theorem 1.3](https://arxiv.org/pdf/1604.07877)
for $s=8$ to the underlying curves and pivots of each leaf.
After clearing squared lengths, the projective coefficient map
uses eight anchor coordinates. Its image closure has bounded
complexity and dimension at most eight. If needed, adjoin a
projective eight-plane as in [the incidence note](https://github.com/srfahd/erdos-827/blob/93cc8d7e7caccbb7562ce1067182e02054b55c26/incidences.md) §3.
Use $w_j\lesssim w/h^2$ and Hölder over $\lesssim h^3$ leaves.
The two nonlinear terms sum to at most

$$
 \begin{aligned}
 \sum_j r_j^{4/9} w_j^{17/18}
 &\lesssim (r\sqrt h\,\sigma)^{4/9}h^{5/3}(w/h^2)^{17/18}
 =wt\sigma^{4/9},\\
 \sum_j r_j^{2/3}w_j^{2/3}
 &\lesssim (r\sqrt h\,\sigma)^{2/3}h(w/h^2)^{2/3}
 =r^{2/3}w^{2/3}\sigma^{2/3}
 \le wt\sigma^{4/9}.
 \end{aligned}
$$

Arbitrarily small fixed power losses in the incidence theorem
are absorbed in the subpolynomial notation, and linear terms
cost $\lesssim wh$. This proves (1). For (2) also use
$\lambda\lesssim h^{-1}\sum_j w_j/w$ and
$\lambda\lesssim h^{-3}\#\{j:w_j>0\}$.

## 4. Consequence for circumradii

For a set of $n$ points in general position let $E$ be the sum of
squares of the multiplicities of circumradii of unordered triples.
If $E\ge n^{1018/205-o(1)}$, then
[the rich comparison theorem](https://github.com/srfahd/erdos-827/blob/93cc8d7e7caccbb7562ce1067182e02054b55c26/pivots.md), Theorem 2, supplies
$w=n^{556/205+o(1)}$ distinct sextics with at least
$n^{59/205-o(1)}$ genuine pivots each, taking the parameter in
that theorem to zero sufficiently slowly and selecting this many
curves. Use $r=n$. Here $t=n^{(8-556/205)/18+o(1)}$ is **larger**
than $n^{59/205}$, so (2) does not follow directly on the global
list. We next obtain smaller lists to which it applies.

Here are details of that localization. Use the matched quadruples
from the proof of the rich comparison theorem with one representative
per sextic. Use its §2 notation, so that
$S=n^{22/205+o(1)}$, $W=n^{556/205+o(1)}$.
Discard horizontally overlapping pairs, which cost at most
$W n^{-66/205+o(1)}$ quadruples as there. Use the assignments
of the nested bound §5 with the modified schedule and orientation
wall of the rich comparison theorem §2. We spell out the inputs
from those arguments.

* Each remaining quadruple distributes unit weight over terminal
outcomes, failures included. Each assigned pivot list contains all
but $O(\log\log n)$ of its actual comparison pivots.
* For a given stop sequence, with completed prefix $P'$ and total
dyadic loss $u$, set $H=P'2^{-u}$. There are $\lesssim H^7$ labels,
each with at most $\lesssim n/H$ pivots. The total assigned weight
of the sequence is

$$
 \lesssim W\min(2^{-u},P'/S)\le W\sqrt{H/S}
$$

up to subpolynomial factors. The last bound is by geometric mean.

There are only $\exp(O((\log\log n)^2))$ sequences. Hence for
any fixed $\epsilon>0$ the outcomes with $H<S n^{-\epsilon}$
have negligible total weight compared with the number of chosen
curves. Only curves having no positive-weight outcome at the
larger scales need to be removed, each costing one full unit of
that negligible mass. Letting $\epsilon$ decrease sufficiently slowly, assign
each of $n^{556/205+o(1)}$ distinct curves once to a label with
$H=S n^{-o(1)}$ and positive weight. We now have at most
$n^{154/205+o(1)}$ lists, each with at most $n^{183/205+o(1)}$
pivots. Each assigned curve has $n^{59/205-o(1)}$ or more marks
in its list.

No list receives more than $n^{402/205+o(1)}$ curves. Indeed if
it gets $w'\ge n^{1.75}$, formula (3) of the nested bound gives

$$
 w'n^{59/205-o(1)}\le
 n^{4(183/205)/9+o(1)}(w')^{17/18},
$$

using the upper bound on list size. Here
$8\cdot183-18\cdot59=402$. Conversely a list with
$n^{402/205+o(1)}$ curves needs $n^{183/205+o(1)}$ pivots, by
the same estimate padding its actual pivot count up to $n^{0.87}$
if necessary.

Since $154+402=556$, discarding lists below a sufficiently slowly
decreasing exponent threshold leaves $n^{154/205+o(1)}$ lists
with disjoint curve sets and possibly overlapping pivot sets,
each with

$$
 r=n^{183/205+o(1)},\qquad w=n^{402/205+o(1)},\qquad
 t=n^{59/205+o(1)},\qquad I\gtrsim wt .
$$

Thus (2) applies to each of them. The estimates leave open whether
such simultaneous distributions of tangent directions can occur.
