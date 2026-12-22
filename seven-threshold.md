# Seven common points and the general distinct-circumradii threshold

**Fahd Afwallah · 22 December 2026 · A proposed partial bound for
[Erdős 827](https://erdosproblemaday.com/problem/827)**

Let $P$ consist of $n$ points of the real plane with no three collinear
and no four concyclic. Write $m_R$ for the number of unordered triples
of circumradius $R$ and $n_k$ for the least size forcing $k$ points
whose triangles have pairwise distinct circumradii. Our proposed bounds are

$$
 \sum_R m_R^2\le n^{6-558/529+o(1)},\qquad
 |\{R:m_R>0\}|\ge n^{558/529-o(1)},\qquad
 n_k\le k^{2645/558+o(1)} .
$$

The threshold exponent changes from the earlier proposed $375/79$
to $2645/558=4.740143\ldots$. No assumption about the spread or
coordinates of the points is made. The gap to the lower bound is
still polynomial. In particular these estimates leave the problem
of determining $n_k$ open.

## Inputs and proof order

This is a research proof for external review. It builds on several
earlier arguments in this repository. In particular, the
[review of 8nyeek](https://erdosproblemaday.com/submission/8nyeek)
checked the arithmetic of that submission and left its incidence
proof unverified. The present argument requires the following inputs.

* The new [comparison at seven meetings](seven-meetings.md), including
  its cutting consequence in §8.
* The [comparison at three meetings](triples.md) and its
  [wall argument](cutting.md), for second derivatives.
* The [coefficient recursion and slope labels](neighbors.md), §§1–2,
  and that paper's incidence bound for the lower-degree components.
* [Factor classification](incidences.md), §2, and the
  [nested partition argument](nested.md), §§2–5, as applied in
  [the previous threshold estimate](thresholds.md).

The new proof uses three different levels of information within the
same list of curves. A pair of points identifies a first derivative
label, a triple identifies a second derivative label, and seven
points determine a whole selected block after the new cuts.
The last two counts are used afresh after retaining points of large
degree in the preceding count.

Write $\lesssim$ for a bound allowing arbitrary fixed positive
power losses. Take at most $r$ distinct plane points and at most $w$ distinct absolutely
irreducible real plane curves of a fixed degree. Assume that their
projective coefficient points lie in a bounded-degree complex variety
of dimension at most eight, counting the degrees of all components.
For the incidence count $I$ we use
$r^{168/125}\le w\le r^8$. Set
$$
 T=(r^8/w)^{21/416},\qquad K=(w/T^4)^{1/8}.
$$
Thus $T,K\ge1$, $r=KT^{125/42}$, $w=K^8T^4$.
We prove
$$
      I\lesssim wT=r^{168/416}w^{395/416}.                     \tag{1}
$$

## 1. Three separate operations on a coefficient leaf

First use the planar point partition at scale $T$ in neighbors.md
§1, selecting disjoint blocks of thirteen consecutive marks on each graph arc.
As there, throw away $O(r+wT)$ incidences and represent each block
by its closed graph arc. The arcs are disjoint on each original
curve. The number of distinct pairs among these marks is $O(r^2/T^2)$
since all marks of a block are in one chamber. Apply the coefficient
recursion of neighbors.md §1 with threshold $T^4$ per coefficient
leaf. The old restriction $A\le T^3$ is used only after the
coefficient recursion there. The recursion itself needs just the
pair tests and $K\ge1$. There are a fixed number of pairs per
block. Apart from $\lesssim w+B$ discarded blocks we have total
distinct pair count over the leaves
$$
            \lesssim B=r^2 K^6/T^2=K^8 T^{83/21}.
$$

Within each coefficient leaf run three operations.

* Cut to at most six meetings using the new cutting theorem.
  Summing costs $\lesssim wT$ since each leaf has at most $T^4$
  original curves. Discard any block touched by a cut. Every
  seven-element subset of marks in a surviving block now identifies
  that block within the coefficient leaf.
* Use only the first-jet labeling construction of
  [neighbors.md §2](neighbors.md#L156) at scale $T$. Omit the
  preliminary cut to two meetings there, which would cost up to
  $wT^{4/3+o(1)}$ on these larger lists. The slope-ordering
  argument for a pair needs just the two shared positions.
  Within the coefficient leaf each used pair determines one label,
  having $\lesssim T^2$ curves. The sum of curve counts over
  these labels is $\lesssim wT$, and discards cost
  $\lesssim wT+B$. Here and below a label includes the identity
  of the coefficient leaf.
* Independently build second-jet labels at scale $T$ using
  triples.md and the wall argument in cutting.md. Iterate a
  fixed-degree $b$ partition for $\lfloor\log_b T\rfloor$
  rounds. At depth $i$ there are at most $(C b^4)^i$ nodes per
  leaf, and an individual node has at most $(C/b^3)^i$ times
  that leaf's curve count. The sum over all depths costs
  $\lesssim wT$ curves, hence also $\lesssim wT$ discarded
  blocks by cutting on the full graphs at each node, for fixed
  sufficiently large $b$. Each open terminal label has
  $\lesssim T$ curves. A common triple forces the same path
  by the three-point comparison. At any earlier wall terminal
  use the cuts giving at most two meetings per pair there, as
  in cutting.md, so each surviving triple occurring at such a
  terminal is exclusive to its block within the coefficient
  leaf. A common triple cannot occur both on the wall and off it.

These are separate operations. No bound on a sum of curve counts
over intersections of first and second labels is needed.

## 2. Paying for blocks by triples

Choose any collection of the surviving blocks and pick one
seven-subset in each chosen block. Write $U$ for the sum over
coefficient leaves of the numbers of distinct triples in the
chosen seven-subsets. The same count is obtained over second-jet
labels since a triple has only one such label within its leaf.
The number of chosen blocks is
$$
                      \lesssim wT+T^{4/7} U.                   \tag{2}
$$
Charge wall terminals directly to $U$. In each open second label,
use as edges only the distinct triples contained in the chosen
seven-subsets. Their total degree over open labels is at most $3U$.
A vertex of degree $d$ has a link graph with $d$ edges. Each chosen
seven-subset through the vertex gives a distinct six-clique of
the link, by seven-subset uniqueness. There are $O(d^3)$ such
cliques, by choosing three of their disjoint edges forming a
matching. Thus vertices of degree below $T^{2/7}$ cost
$O(T^{4/7} U)$ in total. The number of remaining vertices over
labels is at most $3U/T^{2/7}$.

In a label with $p$ remaining vertices and $q\lesssim T$ curves,
the number of remaining blocks costs $O(q+p q^{6/7})$.
Indeed for $p\le q^{1/7}$ use $p^7\le q$. For $p\ge q^2$
use the incidence bound $O(p+q^2)$ from pairs of curves.
Otherwise partition the $p$ points in the plane at degree
$O(L)$ with $L=(p^7/q)^{1/13}$ between one and $q$.
Divisors of the partition wall cost $O(p+L^2)$ by curve pairs.
On all other curves at most $O(qL)$ selected closed arcs touch
the wall, and the rest have at most $O(p^7/L^{12})$ distinct
seven-subsets available by summing inside chambers. This gives
$O(p+p^{7/13} q^{12/13})=O(p+p q^{6/7})$ in this range.
Summing gives (2).

## 3. Paying for triples by pairs

In each first-jet label form the graph of all pairs used in the
thirteen-mark blocks. Set $M=T^{10/21}$. If at least seven marks
of a block are of degree at most $M$, choose seven of them.
Their total triple count over first-jet labels is
$O(M\sum d)\lesssim MB$ by counting neighbor pairs at such a
vertex. This also bounds the triple count over coefficient leaves.
By (2) these low blocks cost
$\lesssim wT+T^{4/7}MB\lesssim wT$.

Every other block supplies seven marks of degree greater than
$M$. The total number of high-degree vertices over first labels
is $\lesssim B/M$. For a label with $p$ such vertices and
$q\lesssim T^2$ original curves take the following steps.
When $p>T^{52/21}$ charge all its remaining high blocks directly to
$O(p+q^2)\lesssim pT^{32/21}$ by curve pairs. Otherwise put
$$
       D=\max\{1,(p^3 T^{4/7}/T^2)^{1/5}\}
          =\max\{1,(p/M)^{3/5}\}.
$$
For $D>1$ partition those points in the plane at degree $O(D)$
and discard blocks on divisor curves or touched by a cut.
This costs $O(p+D^2+q D)\lesssim p T^{32/21}$ since
$D\le T^2$ and $T^2D\le p T^{32/21}$. At $D=1$ use the
whole plane with no cuts. The remaining chosen marks use
$O(p^3/D^4)$ different triples in this first label. In either
case
$$
              T^{4/7}p^3/D^4\le pT^{32/21}.
$$
Use (2) once globally with the sum of these triple counts,
which bounds $U$. Including all preceding costs, the high blocks
therefore cost
$$
           \lesssim wT+ T^{32/21} B/M\lesssim wT .
$$
This proves (1).

## 4. General position

Use the grouping and motion estimates in thresholds.md §§1–3,
keeping neighbors.md for lower-degree components only. Set
$$
   d=500/1587,\quad D=\lceil n^d\rceil,\quad W=n^4/D^4,
   \quad S=D^{1/3},\quad u_0=n^{4d-1}.
$$
Then $Wu_0\asymp n^3$ and
$$
 n^{168/416} W^{395/416} S^{-21/416}
       =n^{1748/416}D^{-1587/416}\asymp n^3.                    \tag{3}
$$
For the smaller components use the same rich-curve inequality
and the three pairs $(s,j)=(7,0),(6,1),(5,2)$ as in
[thresholds.md §2](thresholds.md#L79). Measure richness in the full
point set before restricting pivots. For the bounded-multiplicity
family it is essential that a proper divisor forces reducibility,
giving dimension at most seven by [the dimension argument](incidences.md#L124).
For richness $u\ge u_0$ the
number of curves is bounded up to power losses by
$n/u+n^2/u^3+n^3/u^{11/2}+n^s/u^{(17s-18)/6}$. The first
three terms after multiplying by $u^{1+j}$ are $O(n^3)$ for
$1\le u\le n$. For the fourth term the exponent
$s-((17s-18)/6-1-j)(4d-1)$ remains strictly below three
for each pair. In order these values are $27419/9522$, $1522/529$
and $27373/9522$. Smaller richness costs $O(Wu_0)$ up to power
losses by summing with multiplicities.

The horizontal-overlap sextics cost
$\lesssim n^{168/416}(W/D)^{395/416}\lesssim n^3$.
For the remaining sextics the schedules in nested.md §5 have
at most $C^J H^7$ labels, pivot bound $C^J n/H$, and total
weight at most $C^J WE$, where
$$
 H=P'2^{-u},\qquad E=2^{-u/2}(P'/S)^{1/6},
 \qquad 1\le H\le P'\le S.
$$
After padding each label weight to at least $WE/H^7$ the minimum
is at least $W/S^7$, whose exponent $4-19d/3$ exceeds two.
The pivot bound lies between $n/S$ and $n^{1+o(1)}$, so the
range of (1) holds for padded weights and also for the horizontal
overlap bounds. Apply (1), with the same bounded-multiplicity
and fractional-weight convention as in thresholds.md. In detail,
at a label of padded mass $w_i$ each curve has weight at most
a fixed $C\ge1$. The sum of weighted incidences is bounded by $C$
times the unweighted count on up to $\lceil w_i\rceil$ curves
with largest incidence counts. This follows by moving the weight
to the highest counts first. Padded masses still sum to at most
$C_1^J WE$ and each has exponent at most $4-4d+o(1)<3$.
Hölder gives cost
$$
 \begin{aligned}
 &\lesssim n^{168/416} W^{395/416} H^{-21/416} E^{395/416}\\
 &= n^{168/416} W^{395/416} S^{-21/416}
       2^{-353u/832} (P'/S)^{269/2496}\lesssim n^3 .
 \end{aligned}
$$
Summing schedules and handling exceptional pivots as there gives
the same $n^{3+o(1)}$ squared group bound. For any list of $L\ge D$ radii, at most
$\lesssim n^2D^2$ ordered triangles were omitted. Grouping by
pivot, ordered pair of leaves, radius and sign gives
$\lesssim nLD^3$ groups by [the separator argument](nested.md#L146).
Cauchy–Schwarz bounds the number of ordered triangles on the list by
$$
 \lesssim n^2D^2+\sqrt{nLD^3\cdot n^3}\lesssim n^2 D^{3/2}\sqrt L.
$$
For $L<D$ the two-circle rule gives $O(n^2L)$, which also suffices.
Using a list of the $i$ most frequent radii, the $i$-th multiplicity
is at most $\lesssim n^2 D^{3/2}/\sqrt i$. Summing squares gives
$$
 \sum_R m_R^2\lesssim n^4 D^3\lesssim n^{6-558/529}.
$$
Cauchy–Schwarz with $\sum_R m_R=\binom n3$ gives
$n^{558/529-o(1)}$ distinct radii.

## 5. Selecting points and the remaining obstruction

Write $\gamma=558/529$. Choose points independently with probability
$p=n^{\gamma/5-1-\delta}$ for any fixed $0<\delta<\gamma/5$.
For unions of equal-radius triangles on $v=4,5$ vertices, fix all
but one vertex exclusive to one triangle. The other triangle fixes
the radius and at most two circles pass through the two known
vertices of the first triangle with this radius. Each has room for
at most one more input point. This yields $O(n^{v-1})$ such unions.
For six vertices use the energy bound above. The expected number
of sampled conflicts is at most
$$
 O(n^3p^4+n^4p^5)+n^{6-\gamma+o(1)}p^6=o(np).
$$
Indeed, the three exponents relative to $np$ are
$3\gamma/5-1-3\delta$, $4\gamma/5-1-4\delta$ and
$-5\delta+o(1)$. Delete one vertex per remaining conflict.
Some sample retains $\gg n^{\gamma/5-\delta}$ points, proving
$n_k\le k^{2645/558+o(1)}$ by letting $\delta$ decrease.

**Limitation of this estimate.** Suppose the incidence step still
budgets a linear term $W=n^4/D^4$ and aims for total comparison cost
$n^{3+o(1)}$. This requires $D\ge n^{1/4-o(1)}$. Even the smallest
allowed $D$ gives an energy budget $n^4D^3$ of exponent at least
$19/4$. The corresponding sampling calculation cannot give an
upper exponent below $5/(6-19/4)=4$ by improving only the nonlinear
incidence term. This is a limitation of that calculation, with no
implication that $n_k$ is at least quartic.

[Exact arithmetic checks](experiments/seven_threshold.py) cover the
powers in the argument. They do not prove the comparison lemmas.
OpenAI Codex (GPT-6) and its subagents developed the argument and
checked it under Fahd Afwallah's direction. No separate human review
is claimed.
