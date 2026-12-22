# Seven marks, fourth jets and distinct circumradii

**Fahd Afwallah · 22 December 2026 · Proposed partial result for [Erdős 827](https://www.erdosproblems.com/827) and [Erdős 831](https://www.erdosproblems.com/831)**

Let $P$ consist of $n$ points in the real Euclidean plane with no
three collinear and no four concyclic. Write $m_R$ for the number
of unordered triangles of circumradius $R$ in $P$. Let $n_k$ be the
least size guaranteeing a subset of $k$ points whose triangles have
pairwise distinct circumradii.

**Theorem 1.** With the geometric inputs specified below, we obtain
$$
 \sum_R m_R^2\le n^{2749/557+o(1)},\qquad
 |\{R:m_R>0\}|\ge n^{593/557-o(1)},\qquad
 n_k\le k^{2785/593+o(1)} .                                   \tag{1}
$$
Here $2785/593=4.69645868\ldots$. The sharp order of the threshold
remains open.

The [four-mark argument](four-threshold.md) uses cuts at cost
$N^{5/4+o(1)}$ to ensure that four common marks identify a block.
The new [fourth-jet cutting result](fourth-jets.md) costs
$N^{6/5+o(1)}$ and requires seven marks for that conclusion.
This permits larger coefficient lists. To control the extra choices
we use the [four-meeting theorem](four-meetings.md) at an intermediate
stage, where four common marks need only identify a third-jet label.
Section 2 counts the blocks recursively from pairs through triples
and four-sets to seven-sets.

Throughout, $\lesssim$ permits a factor $n^\epsilon$ for every
fixed $\epsilon>0$ with its own constant. In the incidence argument
the factor is $(2+r+w)^\epsilon$. Degrees and dimensions are fixed.
The cutting, comparison and motion results cited here are inputs
from the linked research notes and require separate review.

## 1. The incidence estimate and the three labelings

**Theorem 2.** Let $r,w\ge1$ bound the numbers of distinct real
plane points and distinct absolutely irreducible real plane curves
of a fixed degree. Suppose the projective coefficient points lie
on a complex variety of dimension at most $s\in\{5,6,7,8\}$ and
bounded degree, counting the degrees of all components. Put
$$
 \rho=\frac{271}{84},\qquad A_s=s\rho-5 .
$$
For $r^{420/271}\le w\le r^s$ the number of incidences satisfies
$$
                 I\lesssim r^{s/A_s}w^{1-1/A_s}.                 \tag{2}
$$
In particular $A_8=437/21$ and $I\lesssim r^{168/437}w^{416/437}$.

Set
$$
 T=(r^s/w)^{1/A_s},\qquad K=(w/T^5)^{1/s}.
$$
The upper bound on $w$ gives $T\ge1$ and the lower bound
$w\ge r^{5/\rho}$ gives $K\ge1$. Thus
$$
 r=K T^\rho,\qquad w=K^s T^5,\qquad
 B=\frac{r^2 K^{s-2}}{T^2}=w T^{-23/42},\qquad
 B T^{65/42}=wT .                                              \tag{3}
$$
The target in (2) is $wT$.

**Blocks and coefficient lists.** Use the [planar point partition](https://arxiv.org/pdf/1410.8871#page=1)
of degree $O(T)$, with $O(r/T^2)$ points per open chamber. Vertical
lines cost at most $r$ incidences. The $O(T)$ curves dividing the
partition polynomial cost $O(r+T^2)$ incidences by charging each
incidence after the first at a point to a pair of curves and applying
Bézout. On all other curves cut at the partition wall and at the
exceptional fibers of the leading coefficient and discriminant in
the second coordinate. This costs $O(wT)$ incidences and gives
$O(wT)$ regular open graphs. All these costs are $O(wT)$.

Take disjoint blocks of **49 consecutive marked points** along
each graph, dropping fewer than 49 points per graph. Represent a
block by the closed arc from its first to its last mark. On any
one curve these arcs are disjoint, including their endpoints.
Use every pair of marks in each block. There are $O(r^2/T^2)$
distinct used pairs since each lies in one chamber.

Apply the coefficient recursion of [neighbors.md §1](neighbors.md)
with leaf capacity $w/K^s=T^5$. After discarding $\lesssim w+B$
blocks, the surviving curves are in disjoint lists called leaves.
The sum over leaves of the numbers of distinct used pairs is
$\lesssim B$. Indeed the tangent variation cuts there give
evaluation rank two for **every** pair on a surviving block arc.
The recursion routes each such pair to $\lesssim K^{s-2}$ leaves
including the dimension-one charges. Its bounds use only the fixed
block size and the stopping capacity. The restriction on that
capacity in the subsequent cutting step of the earlier note is
replaced here.

**Seven-mark uniqueness.** In each leaf of size $m\le T^5$ apply
the [fourth-jet cutting theorem](fourth-jets.md) giving at most six
meetings of any two resulting pieces from distinct curves. Discard
each block whose closed arc touches a cut. This costs
$$
             \lesssim\sum_{\rm leaves}m^{6/5}\le wT .
$$
Seven marks in a surviving block now determine that block in its
leaf. Distinct blocks on one curve are disjoint, and otherwise
the two uncut arcs would have at least seven common points.

**Labels.** Independently inside each leaf perform three
partitions, indexed by $j=2,3,4$. For index $j$ lift the full
regular graphs to their jets of order $j-1$ in dimension $j+1$.
A label includes the identity of the coefficient leaf. We need
the following properties after at most $\lesssim wT+B$ further
block discards.

* Within a leaf, any $j$ common marks force the same label of
  index $j$.
* A terminal label off the wall involves at most
  $q_j\lesssim T^{5-j}$ curves. For each index the sum of these
  curve counts over the labels is $\lesssim wT$.
* At a wall terminal, any $j$ marks determine their block in the
  label.

Here are the details. At a node with more than one curve partition
the full regular lifts by a polynomial of large fixed degree at most
$b$ using [Agarwal, Aronov, Ezra and Zahl, Theorem 3.6](https://arxiv.org/pdf/1812.10269#page=13).
These lifts are one-dimensional semialgebraic sets of bounded
complexity by implicit differentiation. There are $O(b^{j+1})$
open chambers, each meeting at most $C/b^j$ times the parent number
of curves. Apply the relevant graph cuts on full regular graphs
before restricting to incoming blocks. Each cut discards at most
one block of its curve.

For $j=2$ use the slope comparison of [neighbors.md §2](neighbors.md),
omitting its preliminary cuts to two meetings. Over each component
of the complement of the planar discriminant and leading-coefficient
tests, distinct slope sectors or roots give the same strict slope
ordering at every common point. Two simple crossings in succession
cannot have the same direction. Two graphs following the same
root and meeting must agree locally by uniqueness for the corresponding
first-order equation. Thus common pairs determine the same open
child after the wall charges there. The exceptional divisor curves
and graphs following roots cost a bounded number of blocks per
distinct used pair per depth. This totals $\lesssim B$, since a
pair within a leaf reaches at most one node at each depth.

For $j=3$ use the [three-meeting comparison](triples.md) and
[wall cuts](cutting.md) §§1–2. For $j=4$ use the
[four-meeting comparison](four-meetings.md) and the perturbation
argument of [seven-meetings.md §8](seven-meetings.md) with four
meetings. In either case pieces sharing $j$ marks cannot separate
into different chambers or into a wall and an open child. Finish
the graphs following the wall at that node. To recall why this
requires only boundedly many cuts per graph, perturb by $\pm e q(x)$
with $q$ of degree at most $j-1$, positive near the finitely many
meeting abscissae. At one position per graph the evaluation map on
the coefficients of $q$ to its jet is invertible. A generic choice
therefore moves each graph off the wall as an identity for all
small $e>0$. Apply the comparison cuts and take limits of the cut
lists as $e$ tends to zero along a subsequence. If two remaining
wall pieces had $j$ meetings, the two signs of the perturbation of
one graph would give at least $2j$ meetings in total with the other,
inside a common uncut interval. At a crossing both signs work, and
at a contact one sign gives two meetings. This contradicts the
comparison between a wall piece and a piece off the wall.

Use $\lfloor\log_b T\rfloor$ rounds, stopping singletons early.
At depth $i$ the total curve count is at most $(C_1 b)^i w$,
and a continuing node contains at most $(C/b^j)^i T^5$ curves.
Here $C,C_1$ are independent of $b$. Their powers fit the allowed
losses on taking $b$ sufficiently large. All other cut costs are
$O_b(1)$ per curve per node, proving the stated budgets. The three
labelings may be formed separately and then restricted to the
common surviving blocks. No bound on intersections of their lists
is required.

## 2. Recursion on the number of marks

For $j=2,3,4,7$ respectively put
$$
            \ell_2=49,\quad\ell_3=25,\quad\ell_4=13,\quad\ell_7=7 .
$$
At each step $(j,k)=(2,3),(3,4),(4,7)$ we have
$\ell_j=2\ell_k-1$. Given any subcollection of the surviving
blocks, choose $\ell_j$ marks per block and let $U_j$ count
the distinct $j$-subsets of these choices, summed over coefficient
leaves. We claim uniformly in the choices that
$$
          \#\text{blocks}\lesssim wT+T^{\theta_j} U_j,           \tag{4}
$$
where
$$
 \theta_7=0,\qquad
 \mu_j=\frac{5-j-\theta_k}{k},\qquad
 \theta_j=\theta_k+(k-j)\mu_j .
$$
The values in descending order are
$$
 \begin{array}{c|ccc}
 j&4&3&2\\ \hline
 \mu_j&1/7&11/28&61/84\\
 \theta_j&3/7&23/28&65/42
 \end{array}
$$
For $j=7$ this follows from seven-mark uniqueness.

Suppose (4) holds at $k$. Set $M=T^{\mu_j}$, so that
$$
 M\ge1,\qquad T^{\theta_k}M^k=T^{5-j},\qquad
 T^{\theta_k}M^{k-j}=T^{\theta_j}.                              \tag{5}
$$
By the label property, $U_j$ also counts the distinct $j$-sets
summed over labels of index $j$. Pay at most $U_j$ for all blocks
at wall terminals. In each open label form the simple $j$-uniform
hypergraph of these $j$-sets. Call a vertex low if its degree
is at most $M^{j-1}$, and high otherwise. In every block choose
$\ell_k$ marks all low or all high. This is possible by the
choice of $\ell_j$.

**Low vertices.** At a vertex of degree $a$, its link consists of
$a$ different $(j-1)$-sets. Every $k$-set through that vertex in
the new choices gives a $(k-1)$-set all of whose $(j-1)$-subsets
belong to the link. There are $O(a^{(k-1)/(j-1)})$ such sets.
Indeed choose uniformly an ordered tuple of the $k-1$ distinct
vertices of any such set, if this collection is nonempty. Every
projection on $j-1$ coordinates has at most $(j-1)!a$ possibilities.
By the entropy chain rule the sum of the projection entropies is
at least $\binom{k-2}{j-2}$ times the entropy of the full tuple.
Expose coordinates in order, and use that conditioning on only
the earlier coordinates of the projection gives at least the
entropy conditional on all earlier coordinates. Each coordinate
is included $\binom{k-2}{j-2}$ times. The asserted bound follows
on dividing by that number and exponentiating.

For a low vertex the bound is $O(a M^{k-j})$. The sum of degrees
is at most $jU_j$, so all the low choices together contribute
$O(M^{k-j}U_j)$ distinct $k$-sets over the labels.

**High vertices.** Write $p$ for the number of high vertices in
one open label and $q$ for its curve count. Over all such labels
$$
                 \sum p\le j U_j/M^{j-1}.
$$
For $p>M$ partition these vertices in the plane at degree $O(L)$
where $L=\sqrt{p/M}$. As in §1 the curves dividing the wall
cost $O(p+L^2)$ incidences with the high vertices. This pays for
their selected blocks, each having a high mark on a disjoint arc.
On all other curves $O(qL)$ closed block arcs touch the wall by
Bézout. The entire cost in this label is
$$
 O(p+L^2+qL)\lesssim p T^{5-j}/M ,
$$
since $q\lesssim T^{5-j}$, $L\le p/M$ and $T^{5-j}\ge M$.
For $p\le M$ use $L=1$ and make no cuts. In either case the
remaining high choices have all their marks in a single chamber
per block. By the point capacities they use at most
$$
                O(p^k/L^{2k-2})=O(p M^{k-1})
$$
distinct $k$-sets in the label.

**Combining the choices.** The high wall costs summed over labels
are $\lesssim U_j T^{5-j}/M^j=T^{\theta_j}U_j$ by (5).
Over both kinds of choices left after these payments, the count
of distinct $k$-sets summed over coefficient leaves is at most
$$
             O\left(M^{k-j}U_j+M^{k-1}\sum p\right)
                    =O(M^{k-j}U_j).
$$
Counting separately in the labels can only increase this upper
bound. Apply (4) at $k$ **once** to the union of the surviving
choices. Equation (5) now proves (4) at $j$, with just one
additive $wT$ term. At $j=2$ we have $U_2\lesssim B$, so (3)
gives $\lesssim wT$ blocks. Including all discards proves (2).

## 3. Grouping by radius and ordered base

We use the anchor partitions and motion estimates in
[nested.md §§2–5](nested.md), denoted by N, with the original
$n$ points also serving as pivots. These parts of N use the
partition scale $D$ before applying an incidence bound. Take
$$
 d=\frac{521}{1671},\qquad D=\lceil n^d\rceil,\qquad
 S=D^{1/3},\qquad W=n^4/D^4,\qquad u_0=n^{4d-1}=n^{413/1671}.
$$
The two balances needed below are
$$
 W u_0\asymp n^3,\qquad
 n^{168/437} W^{416/437} S^{-21/437}
     = n^{1832/437}D^{-1671/437}\asymp n^3.                    \tag{6}
$$

Fix a list of $L\ge D$ radii. For an ordered triangle $xab$ call
$x$ its pivot and $ab$ its ordered base. Let $Q_a(x)=|x-a|^2$
and let $\ell_{ab}$ be signed distance to the oriented base line.
The area formula gives
$$
 f_x(a,b)=\frac{\ell_{ab}(x)}{\sqrt{Q_a(x)Q_b(x)}},
                \qquad |f_x(a,b)|=\frac{1}{2R(xab)} .
$$
Choose one separator strictly between each two successive radii
on the list, avoiding the finitely many actual radii.

In N §2 the anchors are partitioned on arbitrarily close generic
copies, preserving their horizontal order after a rotation and
the strict comparisons with the separators. The pivots, signs and
radii used for counting are the originals. The partition degrees
along a path multiply to $\asymp D$, with $J=O(\log\log n)$
intermediate levels and one final level. The open children record
the local chamber at their own level. There are $\lesssim D^2$
leaves of size $\lesssim n/D^2$. The loss is $\lesssim D^2$
anchors, since a wall of local degree $b$ contains $O(b^2)$
generic copies by independence of monomial evaluations. This
removes at most $\lesssim n^2D^2$ ordered triangles.

Group the surviving ordered triangles on the list by pivot, the
two ordered leaves of the base, the exact radius and the sign of
$f_x$. For a fixed pivot and ordered pair of leaves the number
of groups is at most twice one plus twice the number of separators
between its extreme realized radii. For every such separator $t$,
the wall in the four coordinates of the two anchor copies
$$
 |a-b|^2 Q_a(x)Q_b(x)-4t^2\det(a-x,b-x)^2=0
$$
meets the product of their local open chambers at every level.
Indeed the polynomial has opposite signs at two base pairs in
that product and the product is connected. At a fixed parent pair
there are $O(b^3)$ possible child pairs of local degree $b$ by
[Barone–Basu, Theorem 1.1](https://arxiv.org/pdf/1104.0636#page=3)
applied on this bounded-degree wall with the product of the two
partition polynomials, as in N §2. Multiplying down the tree gives
$\lesssim D^3$ leaf pairs per separator and pivot. The number of
groups is therefore
$$
                 \lesssim n(D^4+LD^3)\lesssim n L D^3 .         \tag{7}
$$

The sum of squared group sizes counts ordered comparisons of
$xab$ with $xce$. A pair of points and a radius specify at most
two circles, and each circle holds at most one more input point.
Consequently comparisons sharing an anchor cost $O(n^3)$, by
fixing the first triangle and the roles of the shared anchor.

With four distinct anchors the pairs $(a,c)$ and $(b,e)$ must
each be matched, meaning that the two copies in the pair lie
in one leaf. There are $\lesssim n^2/D^2$ matched ordered pairs
and thus $\lesssim W$ quadruples, independently of the pivot.
Equality of the signed values of $f_x$ implies
$$
                Q_a Q_b \ell_{ce}^2 - Q_c Q_e \ell_{ab}^2=0 .  \tag{8}
$$
This is a nonzero polynomial in $x$ of degree at most six by
[incidences.md §1](incidences.md). We will bound the total
comparison cost for (8) by $\lesssim n^3$.

## 4. Incidences with the comparison curves

**Proper components.** Use the [factor classification](incidences.md)
§2 as in [thresholds.md §2](thresholds.md) and N §6. Lines and
circles contain boundedly many points of $P$. A real irreducible
factor splitting over the complex numbers has bounded real locus
by Bézout on distinct conjugate factors. The remaining components
of degree below six are in boundedly many families. Separating by
degree and taking complex coefficient closures, the dimension
bound $s$ and multiplicity bound $O(u^j)$ per component of
richness in $[u,2u)$ have the following pairs of exponents
$$
                     (s,j)=(7,0),(6,1),(5,2).
$$
Richness counts points on the component in all of $P$. The
seven-parameter bound uses reducibility of the homogeneous
comparison sextic whenever the component is proper.

Including multiplicities, components of richness below $u_0$
cost $\lesssim W u_0\lesssim n^3$, since each quadruple has
boundedly many components. In each remaining dyadic range and
family let $w$ count distinct components. We have $w\lesssim W$
and $uw\le I$ for incidences with $P$. Their cost with
multiplicity is $O(wu^{1+j})$.

First let $u\le10\sqrt n$. If $w<n^{420/271}$, use
$\widehat w=n^{420/271}$ as the curve bound in (2) with $r=n$.
At this endpoint $T=n^{84/271}$, so
$$
       wu^{1+j}\le Iu^j\lesssim n^{504/271}u^j
                       \lesssim n^{775/271}\le n^3 .
$$
If $w\ge n^{420/271}$, then $w\le n^s$ for large $n$. Applying
(2) directly gives $w\lesssim n^s/u^{A_s}$. Thus the cost is
$\lesssim n^s/u^{A_s-1-j}$. Its largest exponents occur at
$u_0$ and are, in the order of the three families,
$$
 s-(A_s-1-j)\frac{413}{1671}
 \in\left\{\frac{58177}{20052},\frac{9845}{3342},
                       \frac{59963}{20052}\right\},
$$
all strictly below three.

For $u>10\sqrt n$ let $a_x$ count the distinct curves of the
class containing $x$. Cauchy–Schwarz and Bézout give
$$
 (wu)^2\le n\sum_{x\in P} a_x^2\le n(2uw+36w^2).
$$
The off-diagonal terms count ordered pairs of distinct curves
through each common point. Absorbing the last term gives
$w=O(n/u)$, so $wu^{1+j}=O(nu^j)=O(n^3)$. This finishes the
proper components, including the logarithmic number of ranges.

**Absolutely irreducible sextics.** These have bounded multiplicity
by [incidences.md §2](incidences.md) and coefficient dimension
at most eight by the anchor parametrization. The matched pairs
give horizontal intervals on the copies. By N §3 at most
$\lesssim D$ leaves can straddle a fixed vertical line, by
multiplying the line crossing bounds through the partition tree.
Thus at most $\lesssim n^2/D^3$ matched pairs straddle a given
coordinate. If the two intervals overlap, one endpoint lies in
the other interval. This accounts for $\lesssim W/D$ quadruples.
The exponent of $W/D$ is $4079/1671$, strictly between $420/271$
and eight, so (2) bounds their cost by
$$
             \lesssim n^{168/437}(W/D)^{416/437}\lesssim n^3
$$
using (6).

For the other quadruples apply the two motion trees of N §§3–5.
We spell out the inputs to the incidence calculation. Each
quadruple has unit total weight on terminal outcomes. Along each
outcome all relevant pivots apart from $O(J)$ exceptions lie on
the assigned pivot list. Indeed the derivative of the signed
radius comparison along a nonconstant motion of a base uses a
nonzero polynomial of degree at most five in the pivot. As in
N §3, Bézout and compactness on the finite pivot sets allow at
most 30 near-zero exceptions per round on an irreducible sextic.
With weights this costs $\lesssim JW\lesssim n^3$ altogether.

Fix the stopping level and the loss indices of the completed
steps. Let $P'$ be the product of their partition degrees and
$v$ the sum of those indices. Put
$$
 H=P'2^{-v},\qquad E=2^{-v/2}(P'/S)^{1/6},
                \qquad 1\le H\le P'\le S.
$$
The motion estimates of N §5 give at most $C^J H^7$ terminal
labels with at most $C^J n/H$ pivots per label. The total weight
is at most $C^J WE$, by taking the geometric mean of the bounds
$C^J W 2^{-v}$ and $C^J W(P'/S)^{1/3}$ there. There are
$n^{o(1)}$ schedules with loss indices, since $J=O(\log\log n)$
and each index is $O(\log n)$.

Raise each label mass to at least $WE/H^7$. The padded masses
$w_i$ still sum to $O(C_1^J WE)$, and each is at least $W/S^7$
because $E\ge(H/S)^7$. For the pivot upper bound $r_i=C^J n/H$
the ranges are therefore
$$
 n^{10153/5013+o(1)}\le w_i\le n^{4600/1671+o(1)},\qquad
 n^{4492/5013+o(1)}\le r_i\le n^{1+o(1)} .
$$
In particular $r_i^{420/271}\le w_i\le r_i^8$ with room for
rounding. Each curve has weight at most a fixed constant in one
label, by bounded multiplicity and the unit total weight per
quadruple. Thus the weighted incidence count is bounded by a
constant times the incidence count on the $\lceil w_i\rceil$
most incident curves, or all curves if fewer. This follows by
assigning the available weight in decreasing order of incidence
count.

Applying (2) and then Hölder's inequality over the labels gives
$$
 \begin{aligned}
 \text{cost}
 &\lesssim (n/H)^{168/437}(H^7)^{21/437}(WE)^{416/437}\\
 &= n^{168/437} W^{416/437} H^{-21/437} E^{416/437}\\
 &= n^{168/437} W^{416/437} S^{-21/437}
       2^{-187v/437}(P'/S)^{145/1311}\lesssim n^3
 \end{aligned}
$$
by (6). Summing over schedules and including the earlier cases
proves that the sum of squared group sizes is $\lesssim n^3$.

## 5. Energy and selection

By (7) and Cauchy–Schwarz, including the discarded triangles,
the number of ordered triangles on a list of $L\ge D$ radii is
$$
 \lesssim n^2 D^2+\sqrt{nLD^3\cdot n^3}
 \lesssim n^2 D^{3/2}\sqrt L.
$$
For $L<D$ the two-circle rule gives $O(n^2 L)$, which suffices
for the same bound. Apply it to the $i$ most frequent radii.
Their $i$-th multiplicity is $\lesssim n^2 D^{3/2}/\sqrt i$.
Squaring and summing over at most $\binom n3$ ranks gives
$$
            \sum_R m_R^2\lesssim n^4 D^3\lesssim n^{2749/557}.
$$
Write $\gamma=2-3d=593/557$, so $4+3d=6-\gamma$.
Since $\sum_R m_R=\binom n3$, Cauchy–Schwarz gives at least
$n^{\gamma-o(1)}$ distinct radii.

For fixed $0<\delta<\gamma/5$ retain each point independently
with probability $p=n^{\gamma/5-1-\delta}$. A conflict consists
of two distinct triangles of equal radius. For a union of
$h=4,5$ vertices, fix all but one vertex exclusive to one triangle.
The other triangle gives the radius, and the two-circle rule
allows at most two choices for the last vertex. There are thus
$O(n^{h-1})$ conflicts of this type. For six vertices use the
energy bound. The expected number of sampled conflicts is
$$
          O(n^3p^4+n^4p^5)+n^{6-\gamma+o(1)}p^6=o(np),
$$
since $4\gamma/5<1$ and the six-vertex term divided by $np$ is
$n^{-5\delta+o(1)}$. Some sample therefore has size minus its
conflict count at least $np/2$. Removing one vertex from each
remaining conflict leaves that many points with distinct
circumradii. Inverting the size bound and letting $\delta$
decrease gives $n_k\le k^{5/\gamma+o(1)}=k^{2785/593+o(1)}$,
completing (1).

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments under Fahd Afwallah's direction. They await external review.
