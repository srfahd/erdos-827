# Five common points and the distinct-circumradii threshold

**Fahd Afwallah · 22 December 2026 · Research note for review**

Let $P$ be a set of $n$ points in the real plane with no three
collinear and no four concyclic. Let $m_R$ count unordered triangles
of circumradius $R$ in $P$. Write $n_k$ for the least size forcing
a $k$-point subset whose triangles have pairwise distinct circumradii,
as in [Erdős 827](https://erdosproblemaday.com/problem/827).

**Theorem 1.** We obtain the following proposed bounds.
$$
 \sum_R m_R^2\le n^{6-410/387+o(1)},\qquad
 |\{R:m_R>0\}|\ge n^{410/387-o(1)},\qquad
 n_k\le k^{387/82+o(1)} .                                      \tag{1}
$$
In particular $387/82=4.719512\ldots$. The order of $n_k$ remains open.

The [six-point argument for Erdős 831](https://github.com/srfahd/erdos-831/blob/1092aba7b0c9fafb96713b3b02df88429e8da0be/incidence.md)
proposed an energy bound with $242/229$ in place of $410/387$.
The sampling argument in §5 would already give $1145/242$ from
that estimate. The [review of phr8fb](https://erdosproblemaday.com/submission/phr8fb)
is marked **UNVERIFIED**. We use the same counting strategy as that
note and [the seven-point argument](seven-threshold.md), with the
new [five-point comparison and cutting theorem](five-meetings.md).
We give the incidence calculation below, including the cost of the
extra pairs that the new choice of parameters allows.

Write $\lesssim$ for a bound allowing a factor $n^\epsilon$ for
each fixed $\epsilon>0$ with its own constant, or $(2+r+w)^\epsilon$
in the incidence estimates. Degrees and dimensions are fixed.
The following geometric and algebraic inputs from the earlier work
are used along with the five-point theorem.

* [Coefficient partition and tangent labels](neighbors.md), §§1–2,
  and Theorem 1 there for the lower-degree components.
* [Three-point comparison](triples.md) and its
  [treatment of the partition wall](cutting.md), §§1–2.
* [Factor classification](incidences.md), §2, and
  [nested partitions](nested.md), §§2–5, as applied in
  [the earlier threshold proof](thresholds.md), §§1–3.

**Theorem 2.** Suppose $r$ and $w$ bound the numbers of distinct
plane points and distinct absolutely irreducible real plane curves
of a fixed degree. Suppose the projective coefficient points lie
on a complex variety of dimension at most eight and bounded degree,
counting the degrees of all components. For $r\ge1$ and
$r^{120/91}\le w\le r^8$, the number of incidences satisfies
$$
 I\lesssim r^{15/38} w^{289/304}.                              \tag{2}
$$

The main count has two stages. Five marks on a short arc determine
a block. We first use this to bound the number of blocks in terms
of the triples they contain. We then bound the cost of those
triples using pairs. Each stage has its own partition of the curves.

## 1. Marks and three partitions of the curves

Put
$$
 T=(r^8/w)^{15/304},\qquad K=(w/T^4)^{1/8},\qquad
 B=r^2K^6/T^2.
$$
The range in Theorem 2 gives $T,K\ge1$. In particular
$$
 r=K T^{91/30},\qquad w=K^8T^4,\qquad
 B=K^8T^{61/15}=wT^{1/15},\qquad B T^{14/15}=wT.
$$
The target in (2) is $wT$.

Apply the point partition of [neighbors.md §1](neighbors.md) at
degree $O(T)$. Each open chamber has $O(r/T^2)$ points. Remove
vertical lines and curves dividing the partition polynomial,
and cut the other curves at wall intersections and exceptional
fibers so that the pieces are regular graphs in open chambers.
This costs $O(r+T^2+wT)=O(wT)$ incidences. Use disjoint blocks of
**nine** consecutive marked points along each graph, dropping fewer
than nine unused points per graph at cost $O(wT)$. The closed arcs
from first to last marks of the blocks are disjoint on each curve.
All pairs in a block are used. There are $O(r^2/T^2)$ distinct
used pairs by the point capacities of the chambers.

The coefficient recursion of [neighbors.md §1](neighbors.md) with
$s=8$ and leaf capacity $w/K^8=T^4$ discards $\lesssim w+B$
blocks and produces disjoint lists of curves, called leaves.
The sum over leaves of the numbers of distinct used pairs
is $\lesssim B$. Indeed the recursion sends each surviving pair
to $\lesssim K^6$ leaves. Its tangent variation test gives rank
two for every pair on a surviving closed arc, so it applies to
all $\binom92$ pairs per block. The restriction to leaf size
$T^3$ in the earlier paper was needed for the cuts *after* this
recursion.

Perform the following three operations independently inside each
leaf. Whenever a cut touches a closed block arc, discard the block.
We include the identity of the coefficient leaf in every label.

1. Apply the [five-point cutting theorem](five-meetings.md).
   Summing the cutting cost over leaves of size $m\le T^4$
   costs $\lesssim\sum m^{5/4}\le wT$. Two final pieces on
   distinct curves meet at most four times. **Any five marks of
   a surviving block determine the block within its leaf**, since
   the blocks on a single curve are disjoint.
2. Run just the first-derivative labeling procedure of
   [neighbors.md §2](neighbors.md) at scale $T$. The slope
   comparison there uses only the common pair. Omit the preliminary
   cuts to two meetings. Each used pair now determines a first
   label in its leaf. The label involves $\lesssim T^2$ curves,
   and the sum of curve counts over labels is $\lesssim wT$.
   The wall charges and discards cost $\lesssim B+wT$.
3. Run the second-derivative partition of [cutting.md](cutting.md)
   to scale $T$. Each used triple determines a second label in its
   leaf by the three-point comparison. In an open terminal label
   there are $\lesssim T$ curves, and the sum of their counts
   over labels is $\lesssim wT$. At an earlier wall terminal the
   cuts of [cutting.md §1](cutting.md) make each surviving triple
   exclusive to its block. No common triple can separate into a
   wall and an open child.

For the label counts, run $\lfloor\log_b T\rfloor$ rounds at
large fixed degree $b$, stopping singletons early. For derivative
order $j=1,2$ there are $O(b^{j+2})$ children of capacity at most
$C/b^{j+1}$ times the parent curve count. Thus the sum of curve
counts at depth $i$ is at most $(C_1 b)^i w$ and a node there
contains at most $(C/b^{j+1})^i T^4$ curves. The constants $C,C_1$
are independent of $b$, so their powers fit the allowed losses.
Cuts on the full regular graphs at one node cost $O_b(1)$ blocks
per curve by disjointness. In the first partition the additional
charges for wall cases use each distinct pair at bounded cost per
depth. This proves the claimed budgets. The two sets of labels
require no bound on curve counts over their intersections.

## 2. From five marks to triples

Take any subset of the surviving blocks and choose five marks
in each. Let $U$ count all distinct triples in those choices,
counted separately in each coefficient leaf. The number of
chosen blocks satisfies
$$
 \#\text{blocks}\lesssim wT+T^{2/5} U .                        \tag{3}
$$

Indeed $U$ also equals the sum of distinct triple counts over the
second labels. The wall labels cost at most $U$. In each open
label form a simple 3-uniform hypergraph with the chosen triples
as edges. A vertex of degree $a$ has a link graph with $a$ edges,
joining two other marks when they form an edge with this vertex.
Each chosen block through the vertex gives a distinct four-clique
in that graph by five-mark uniqueness. Two disjoint edges specify
its four vertices, so there are $O(a^2)$ such cliques. The sum of
degrees over labels is at most $3U$. Thus blocks with any chosen
vertex of degree at most $T^{2/5}$ cost $O(T^{2/5}U)$ in total.
There are at most $3U/T^{2/5}$ higher-degree vertices over labels.

In one open label let $p$ count the higher-degree vertices and
$q$ the curves. The number of blocks with all five marks among
these vertices is
$$
 O(q+p q^{4/5}).                                               \tag{4}
$$
For $p\le q^{1/5}$ count at most $p^5\le q$ choices. For
$p\ge q^2$ count incidences by charging each incidence after
the first at a point to a pair of curves, giving $O(p+q^2)$
by Bézout. In the remaining range partition these $p$ points in
the plane at degree $O(L)$ with
$$
 L=(p^5/q)^{1/9},\qquad 1\le L\le q .
$$
Curves dividing the wall polynomial contribute $O(p+L^2)$ by
the same curve-pair count. On the other curves at most $O(qL)$
closed block arcs touch the wall. Each chamber has $O(p/L^2)$
points, so five-mark uniqueness bounds the remaining blocks by
$O(p^5/L^8)$. The resulting cost is
$O(p+p^{5/9}q^{8/9})=O(pq^{4/5})$, using $p\ge q^{1/5}$.
This proves (4). Summing it with $q\lesssim T$ gives
$\lesssim wT+T^{4/5}U/T^{2/5}$, proving (3).

## 3. From triples to pairs

In each first label form the simple graph of all pairs used in
the nine-mark blocks. Write $B_0\lesssim B$ for the sum of edge
counts over these graphs. Set
$$
 M=T^{8/15},\qquad M^3 T^{2/5}=T^2 .
$$
If a block has at least five vertices of degree at most $M$,
choose five of them. The number of distinct triples in these
choices over first labels is $O(M B_0)$ by summing neighbor
pairs at the low-degree vertices. This is an upper bound for
$U$ in (3). These blocks therefore cost
$$
 \lesssim wT+T^{2/5} M B_0\lesssim wT.
$$

Every other block supplies five vertices of degree greater
than $M$. Choose five. The counts $p$ of high-degree vertices
in first labels sum to at most $2 B_0/M$. Consider one label
with $p$ such vertices and $q\lesssim T^2$ curves. If
$p>MT^2=T^{38/15}$ charge all its chosen blocks to incidences,
costing $O(p+q^2)\lesssim p T^{22/15}$. Otherwise set
$$
 D=\max\{1,(p/M)^{3/5}\}\le T^{6/5}.
$$
When $D>1$ partition the high-degree points in the plane at
degree $O(D)$. As in §2 the cost of divisor curves and arcs
meeting the wall is
$$
 O(p+D^2+qD)\lesssim p T^{22/15},
$$
since $D\le T^2$ and $T^2D\le T^2p/M$. At $D=1$ use the whole
plane without cuts. In both cases the five-mark choices left in
this label use $O(p^3/D^4)$ distinct triples by the point capacities.
We have
$$
 T^{2/5}p^3/D^4\le pT^{2/5}M^2=pT^{22/15}
$$
because $p/D^2\le M$. Apply (3) **once** to all the choices
left over all these labels. Their summed triple counts bound $U$.
Including the costs at the walls and in the larger labels gives
$$
 \lesssim wT+T^{22/15}B_0/M
 \lesssim wT+T^{14/15}B\lesssim wT .
$$
This completes the proof of Theorem 2.

## 4. Counting equal radii

Use the grouping and motion estimates in [nested.md §§2–5](nested.md)
with the input points also serving as pivots. Take
$$
 d=364/1161,\quad D=\lceil n^d\rceil,\quad S=D^{1/3},\quad
 W=n^4/D^4,\qquad u_0=n^{4d-1}=n^{295/1161}.
$$
Here $D$ is the anchor partition scale. The choices give
$$
 W u_0\asymp n^3,\qquad
 n^{15/38} W^{289/304} S^{-15/304}\asymp n^3.                 \tag{5}
$$

For any list of $L\ge D$ radii, discard at most
$\lesssim n^2 D^2$ ordered triangles as in the
[separator count](nested.md). Group the rest by pivot $x$,
the two leaves of the ordered base $ab$, radius and orientation.
There are $\lesssim n L D^3$ groups. Their sum of squared sizes
counts ordered comparisons between triangles $xab$ and $xce$.
Comparisons with a shared anchor cost $O(n^3)$ since the first
triangle and a shared anchor leave at most two choices for the
remaining vertex. Indeed a pair and radius prescribe at most two
circles and each holds at most one more input point.

For four distinct anchors $a,b,c,e$, both $a,c$ and $b,e$ must
be matched pairs, meaning that the copies of each pair in the
anchor partition lie in one leaf. There are $\lesssim W$ such
ordered quadruples. The actual pivot lies on the locus
$$
 Q_a Q_b\ell_{ce}^2-Q_c Q_e\ell_{ab}^2=0 ,
$$
where $Q_a(x)=|x-a|^2$ and $\ell_{ab}(x)$ denotes signed distance
to the oriented line $ab$. We bound the total comparisons by
$\lesssim n^3$.

**Smaller components.** Use the [factor analysis](incidences.md)
and [thresholds.md §2](thresholds.md). Lines, circles and components
irreducible only over the reals have bounded population. For the
remaining components of degree below six, on a dyadic range of
$u$ to $2u$ pivots the coefficient dimension is at most $s$ and
multiplicity is $O(u^j)$, for
$$
 (s,j)=(7,0),(6,1),(5,2).
$$
Here richness is measured in all of $P$. The dimension bound seven
in the first case uses reducibility of the comparison sextic when
the component is a proper factor.

Below $u_0$ all these costs including multiplicities sum to
$\lesssim W u_0$. For $u\ge u_0$ the rich-curve inequality from
[neighbors.md, Theorem 1](neighbors.md) bounds the number of
distinct components in a range by
$$
 \lesssim n/u+n^2/u^3+n^3/u^{11/2}+n^s/u^{(17s-18)/6}.
$$
Indeed, compare $u$ times the component count with that incidence
bound and absorb the linear term using $u\ge n^{295/1161}$.
After multiplication by $u^{1+j}$ the first three terms are
$O(n^3)$ for $1\le u\le n$. For the last term the largest
exponents, in the order above, are
$$
 s-\left((17s-18)/6-1-j\right)\frac{295}{1161}
 \in \left\{\frac{20737}{6966},\frac{1142}{387},\frac{20375}{6966}\right\},
$$
all strictly less than three.

**Absolutely irreducible sextics.** These have bounded multiplicity
and coefficient dimension at most eight. For quadruples whose two
horizontal intervals overlap, [nested.md §3](nested.md) gives
a bound $\lesssim W/D$ on their number. Theorem 2 applies since
$W/D$ has exponent $2824/1161$. It gives a cost
$\lesssim n^{15/38}(W/D)^{289/304}\lesssim n^3$ by (5).

For the other quadruples use the two motion trees of
[nested.md §§3–5](nested.md), as in [thresholds.md §3](thresholds.md).
Each quadruple has unit total weight over the terminal outcomes.
The motion argument puts all relevant pivots on the assigned
terminal list for each outcome apart from $O(J)$ exceptions,
where $J=O(\log\log n)$ is the depth. Thus exceptions cost
$\lesssim JW$ overall. For each fixed stopping schedule and
sequence of losses, let $P'$ be the completed prefix product
and $u$ the sum of the loss indices. Put
$$
 H=P'2^{-u},\qquad E=2^{-u/2}(P'/S)^{1/6},\qquad
 1\le H\le P'\le S .
$$
The motion estimates give at most $C^J H^7$ labels, at most
$C^J n/H$ pivots per label and total weight at most $C^J WE$.
There are $n^{o(1)}$ schedules with their loss sequences.

Raise each label mass to at least $WE/H^7$. The padded masses
still sum to at most $C_1^J WE$. Their lower bound is at least
$W/S^7$, since $E\ge (H/S)^7$. The mass exponents are therefore
between $7016/3483$ and $3188/1161$ up to vanishing errors. The
pivot bounds have exponents between $3119/3483$ and $1+o(1)$.
These upper bounds fall strictly inside the range of Theorem 2.
Fractional weights are allowed here since each curve has weight
at most a fixed constant by bounded multiplicity. For a padded
mass $w_i$ it suffices to count incidences on the $\lceil w_i\rceil$
most incident curves, or all curves if fewer, with a fixed constant
multiplier. This follows by assigning weight to the largest
incidence counts first.

Hölder's inequality over the labels now gives
$$
 \begin{aligned}
 \text{cost}
 &\lesssim (n/H)^{15/38}(H^7)^{15/304}(WE)^{289/304}\\
 &=n^{15/38} W^{289/304} S^{-15/304}
      2^{-259u/608}(P'/S)^{199/1824}\lesssim n^3
 \end{aligned}
$$
by (5). Summing proves the required squared group bound.

## 5. Energy and selection

By Cauchy–Schwarz the number of ordered triangles on the list is
$$
 \lesssim n^2D^2+\sqrt{nLD^3\cdot n^3}
 \lesssim n^2D^{3/2}\sqrt L.
$$
For $L<D$ the two-circle rule gives $O(n^2L)$, which also suffices.
Applying this estimate to the $i$ most frequent radii shows that
the $i$-th multiplicity is $\lesssim n^2D^{3/2}/\sqrt i$.
Squaring and summing over at most $\binom n3$ ranks gives
$$
 \sum_R m_R^2\lesssim n^4 D^3\lesssim n^{6-410/387}.
$$
The distinct radius estimate in (1) follows by Cauchy–Schwarz
and $\sum_R m_R=\binom n3$.

Write $\gamma=410/387$. For fixed $0<\delta<\gamma/5$ retain
each point independently with probability $p=n^{\gamma/5-1-\delta}$.
Call a pair of distinct equal-radius triangles a conflict.
For a union of $v=4,5$ vertices, fix all but one vertex exclusive
to one triangle. The other triangle specifies the radius, so the
two-circle rule leaves at most two possibilities for the last
vertex. This gives $O(n^{v-1})$ such conflicts. For six vertices
use the energy bound. The expected number of sampled conflicts is
$$
 O(n^3p^4+n^4p^5)+n^{6-\gamma+o(1)}p^6=o(np),
$$
since $4\gamma/5<1$ and the six-vertex term divided by $np$ is
$n^{-5\delta+o(1)}$. Deleting one vertex per remaining conflict
leaves some sample with at least $np/2$ points. Inverting and
letting $\delta$ decrease proves $n_k\le k^{387/82+o(1)}$.

[Exact rational checks](experiments/five_threshold.py) verify the
powers used in the proof. The geometric inputs require separate
review. OpenAI Codex (GPT-6) and its subagents developed the
argument and checks under Fahd Afwallah's direction. No independent
human review is claimed.
