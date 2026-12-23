# A limit on reconstructing several vertices at once

**Fahd Afwallah · 23 December 2026 · Research proof for review**

The [three-base lemma](one-side.md#1-recovering-a-pivot-from-disjoint-bases)
recovers a pivot from three disjoint bases on which its labels
agree. Could a few freely chosen points start a long reconstruction
using only repetitions of labels, perhaps by solving for whole
blocks of new points simultaneously?

We give an obstruction for **abstract colorings of all unordered
triples**. Even the necessary count of equations for an isolated
complex solution can prevent growth. The obstruction allows
adaptive choices, polynomially large blocks and arbitrarily many
rounds. We charge one unit for each seed vertex and each
freely supplied color value.

For proper colorings with $O(n^g)$ colors the worst-case seed
exponent for reaching $n-o(n)$ vertices under the counting
rule below with bounded blocks is exactly $(2g-1)/9$ for
$1<g\le5/4$. This tends to the
[sample-trees exponent](../sample-trees.md) $1/6$ as $g$ tends
to $5/4$ from below. For the [ordered block model](../block-colors.md)
at $g=9385/8747$ we also determine the worst-case seed exponent
for making the ratio of discovered vertices to cost unbounded.
It is $2(g-1)/7$. No planar construction is asserted.

## 1. A rule using only the color classes

Let $\chi$ color the triples on $n$ vertices. For a vertex set $U$
write $C(U)$ for the colors of its triples and put
$$
       D(U)=\binom{|U|}{3}-|C(U)|,\qquad
       D_A(U)=\binom{|U|}{3}-|C(U)\setminus A|.
$$
Thus $D$ counts all occurrences after the first in each color.
The set $A$ consists of colors whose numerical values are supplied
freely. A process may reveal seed vertices and supply colors
adaptively. With $U$ already known, allow a block $V$ of new
vertices whenever
$$
                D_A(U\cup V)-D_A(U)\ \ge\ 2|V|.             \tag{1}
$$
All vertices in the block then become known. This rule can be
tested on the coloring alone.

**Why (1) is necessary.** Suppose the old coordinates and supplied
values are fixed. Try to recover the $2|V|$ new complex coordinates
by equalities of squared circumdiameters on $U\cup V$, including
equalities to supplied values. Use the rational formula from
[the label-degree proof](../label-degree.md), with all required
denominators nonzero. Allow any additional polynomial
nonvanishings.

For a color occurring on $a>0$ triples meeting $V$, its
equalities require at most $a$ scalar equations if the color
was supplied or occurred on $U$, and at most $a-1$ otherwise.
In the first case compare to the known value, in the second
to one of the new triples. Even if only some comparisons are
used, take a spanning tree in each connected group of compared
expressions, identifying fixed constants within the group at a
solution. The sum of the upper bounds is the left side of (1).

Clear denominators on the open set in question. By Krull's
height theorem, $e$ polynomial equations in $2|V|$ variables
give every component through a solution dimension at least
$2|V|-e$. The open conditions do not decrease that local
dimension. Thus an isolated complex solution for the whole
block requires (1). In particular this covers finite lists
obtained by these equations. The rule grants a block whenever
the count permits it, without requiring the equations to be
independent or even realizable.

This dimension argument does not cover isolation only over
the reals, projections with freely moving auxiliary vertices,
or extra numerical relations among labels.

## 2. Two models

For fixed $1<g\le5/4$ consider the first row below. For the
second row fix $g=9385/8747$ as in
[the harmonic estimate](../harmonic-threshold.md).
Write $m_i,m_{x,i}$ for the number of triples of color $i$ and
the number containing $x$, respectively. Call a subset rainbow
if all its triples have distinct colors. A common pivot of
agreement for three pairwise disjoint bases $e_1,e_2,e_3$ is
a vertex $x$ outside their union with
$$
                   \chi(xe_1)=\chi(xe_2)=\chi(xe_3).
$$
The common color can change with $x$.

**Theorem.** For either row and any fixed $0<\delta<\delta_*$
there are colorings for arbitrarily large $n$ with the following
properties.

| Model | $\delta_*$ | Upper bound on common pivots for any three disjoint bases |
|---|---:|---:|
| Uniform proper coloring | $(2g-1)/9$ | $5$ |
| [Ordered block coloring](../block-colors.md) | $2(g-1)/7$ | $34$ |

* The coloring is proper, meaning no color repeats on a vertex
  pair. There are $\Theta(n^g)$ colors, $\sum_i m_i^2\asymp n^{6-g}$
  and $\sum_{x,i}m_{x,i}^2\asymp n^{5-g}$.
* The largest rainbow size lies between $c n^{g/5}$ and
  $C(n^g\log n)^{1/5}$ for positive constants $c,C$.
* Every process of §1 using at most $r$ seed vertices, at most
  $q$ supplied colors and blocks of size at most $n^\delta$
  discovers at most $O_{g,\delta}(r+q)$ vertices in total whenever
  $r+q\le n^\delta$.

The ordered model can retain all the simultaneous properties
in [the block-color theorem](../block-colors.md), including
its separator property. Both rows respect the upper bound of
36 common pivots in the three-base lemma. For $g<5/4$ the
energy exceeds $n^{19/4}$ by a power and the rainbow size is
below $n^{1/4}$ by a power.

Both exponents for the linear bound $O_{g,\delta}(r+q)$ are
sharp up to arbitrarily small powers. With $n^{\delta_*+\epsilon}$
seeds available, singleton steps and no supplied colors suffice
to reach $n-o(n)$ vertices in the first setting (§6), or to
gain an unbounded factor over the number of seeds used in the
second (§7). These converse statements are deterministic.

## 3. Counting repetitions uniformly on small sets

In the first model use $W=\lceil n^g\rceil$ colors. Make a
graph on the triples by joining distinct triples sharing a
vertex pair. Choose a uniformly random proper $W$-coloring of
this graph. Its maximum degree is at most $3n=o(W)$, so such
colorings exist by greedy coloring.

In the second model use [block colors §1](../block-colors.md#1-the-probability-space).
Here $n=N^2$, with $N$ blocks of size $N$ indexed by
$N,\ldots,2N-1$. A triple from blocks $i,j,k$ has a fixed bin
$\lfloor(ij+jk+ki)/N\rfloor$. Only triples sharing a vertex
pair and in the same bin are joined. Choose a uniformly random
proper coloring of this graph with $W=\lceil n^{g-1/2}\rceil$ colors and
take the bin and random color together as the full color.
The graph has maximum degree at most $3N=o(W)$ by strict
increase of the bin in each index.

In both cases, conditional on all other triples, a triple's
random color is uniform on at least $W/2$ options. The upper
bound $2/W$ for any particular color also holds conditional
on any observations on the other triples, by averaging.

Write $\beta=g$ or $g-1/2$ respectively, so $W\ge n^\beta$.
Choose $\delta<\rho<\delta_*$ and $1<\lambda<2$ sufficiently
close to 2 that
$$
              1-\lambda\beta+(5\lambda-j)\rho<0,
       \qquad j=1\ \text{in the first model},\quad
              j=3\ \text{in the second}.
$$
This is possible since $\delta_*=(2\beta-1)/(10-j)$.
In both cases $5\rho<\beta$. We claim that with probability
tending to one,
$$
        D(U)<\lambda |U|\quad\text{for all }
                             1\le |U|\le n^\rho.              \tag{2}
$$
**Uniform model.** Fix $t$ vertices and put $a=\lceil\lambda t\rceil$.
If $D(U)\ge a$, choose $a$ triples that are not first in
their color, using a fixed order on triples. For each, name
an earlier triple of the same color. Exposing in that order,
each named comparison costs at most $2/W$, even if an earlier
triple participates in several tests. A union bound over sets,
triples and names gives at most
$$
 \binom nt\binom{t^3}{a}(t^3)^a(2/W)^a
 \ \le\ (en/t)^t(C t^5/W)^a
 \ \le\ \big(C' n^{1-\lambda\beta}t^{5\lambda-1}\big)^t .
$$
Here $t\le n^\rho$ gives $t^5/W=o(1)$, so replacing $a$ by
$\lambda t$ in the exponent is valid for large $n$.
The last bound is at most $n^{-c_0t}$ for some $c_0>0$,
proving (2) by summation.

**Ordered model.** Take an inclusion-minimal nonempty violation
$U$ of (2) with $t=|U|$. Form a graph on its triples by joining
each occurrence of a color after the first to its first
occurrence. This forest of stars has $a=D(U)\ge\lambda t$
edges, called comparisons. A comparison involves six vertices
of $U$, or five if the two triples have a common vertex.
Properness excludes any larger intersection. Let $k$ count the
five-vertex comparisons.

Every vertex $v$ of $U$ participates in at least two comparisons.
Indeed $t>1$ and minimality gives
$D(U)-D(U\setminus\{v\})>\lambda$. The loss is at most the
number of comparisons involving $v$, since the surviving edges
still form a forest within color classes. Thus at most $k/2$
vertices occur **only** as common vertices of their comparisons.
Each of these uses at least two of the $k$ common positions.

Fix such a forest on $t$ numbered slots. To assign actual vertices
to the slots, repeatedly take a comparison in which some
unassigned slot occurs in just one triple. Assign all its
unassigned slots, leaving that slot until last. Use fixed
tie-breaking depending only on the forest. Once the other slots
are assigned, equality of bins restricts this last slot to at
most one block by strict monotonicity. There are at most $N$
choices instead of $n$. Each step assigns at most six slots,
and by the end all the slots ever occurring in just one triple
of a comparison have been assigned. Fill the remaining slots
arbitrarily. The number of injections consistent with the bins
is therefore at most
$$
                     n^t n^{-(t-k/2)_+/12}.
$$
For each such assignment the probability of the color equalities
is at most $(2/W)^a$ by exposing each star center first.

The number of possible forests for given $t,a,k$ is at most
$$
          \binom{t^6}{a-k}\binom{C t^5}{k}
                \le C_1^a t^{5a-k}.
$$
Indeed count arbitrary comparison sets of the two kinds and
use $1/((a-k)!k!)\le 2^a/a!$ with $a\ge t$. Divide the count
of labeled realizations by $t!$, since each minimal violation
can be numbered in $t!$ ways and all the resulting forests are
included. Here $\rho<2(g-1)/7=1276/61229<1/24$, so $t^2\le n^{1/12}$
and hence
$$
            n^{-(t-k/2)_+/12} t^{-k}\le t^{-2t}
$$
also when $k\ge2t$. Summing first over $0\le k\le a$ and then
geometrically over $a\ge\lambda t$, the probability of such
a violation of size $t$ is at most
$$
   (en/t)^t t^{-2t}\sum_{a\ge\lambda t}(C_2 t^5/W)^a
             \le \big(C_3 n^{1-\lambda\beta}t^{5\lambda-3}\big)^t .
$$
This again sums to $o(1)$, proving (2).

**Adaptive growth.**
Now grant the final set $A$ of supplied colors from the
start. This can only increase the left side of (1), since
newly appearing supplied colors no longer cost a representative.
Adding a seed never decreases $D_A$. Hence at every stage
with $t$ known vertices,
$$
             2(t-r)\le D_A(U)\le D(U)+q .
$$
While $1\le t\le n^\rho$, (2) implies
$t<(2r+q)/(2-\lambda)$. As $r+q\le n^\delta$ and each step
adds at most $n^\delta$ vertices, this bound prevents the
first crossing of $n^\rho$ for large $n$. This proves the
assertion for arbitrary numbers of rounds, simultaneously
for every choice of seeds, colors and blocks.

## 4. Agreement counts

For three disjoint bases and $h$ distinct common pivots,
the $3h$ triples are distinct. At each pivot expose the
entry of the first base and require the other two to match.
The total probability is at most $(2/W)^{2h}$.

For the first model use $h=6$. There are at most $n^{6+h}$
choices and $12-12g<0$, giving the first bound.
For the second model, first specify one pivot and one base.
Each other base must be in the same bin at that pivot.
Its first endpoint is arbitrary and then the second endpoint
is restricted to at most one block. There are at most
$nN=n^{3/2}$ choices per base. Including the other $h-1$
pivots gives at most $n^{5+h}$ choices. For $h=35$ the
exponent in the union bound is
$$
           5+35-70(g-1/2)=-925/8747<0.
$$
This proves both agreement bounds with probability tending
to one.

## 5. Multiplicities and rainbow sizes

For the ordered model the requisite events hold with
probability tending to one by
[block colors §§2–4](../block-colors.md#2-multiplicities).
They therefore hold simultaneously with §§3–4 above.
We include the direct proof for the first model.

For any specified color and pool of $M$ triples the chance
of at least $a$ occurrences is at most
$\binom Ma(2/W)^a\le(2eM/(aW))^a$. Use all triples or all
triples at one vertex, with $a$ a sufficiently large constant
multiple of $n^{3-g}$ or $n^{2-g}$ respectively, rounded up.
A union bound over colors and vertices gives
$m_i\ll n^{3-g}$ and $m_{x,i}\ll n^{2-g}$ simultaneously.
Summing and applying Cauchy–Schwarz gives the stated energies
and number of used colors.

There are no conflicts of equal colors on four vertices.
The counts on five and six vertices are $O(n^{5-g})$ and
$O(n^{6-g})$ respectively by the two energies. Sample vertices
with probability $p=c_1 n^{g/5-1}$. For a sufficiently small
constant $c_1>0$, the expected number of sampled vertices
minus surviving conflicts is $\gg n^{g/5}$. Deleting one
vertex per conflict gives the lower bound.

For the upper bound fix $k=\lceil C(W\log n)^{1/5}\rceil$
vertices. There are $\gg k^6$ pairs of disjoint triples.
Test their colors for inequality one pair at a time.
Conditioning on all previous successes leaves the uniform
proper coloring on the graph with these earlier test edges
added. The maximum degree stays at most
$3n+\binom k3=o(W)$. For the next test its two triples
are nonadjacent. Given all other colors, they have independent
uniform choices from palettes with intersection of size at
least $W/2$. Thus the conditional probability of equality is
at least $1/(2W)$. The probability of any rainbow set of size
$k$ is at most
$$
              n^k\exp(-\Omega(k^6/W))=o(1)
$$
for $C$ large enough. This completes the proof of §2.

## 6. Sharpness for the counting rule

**Converse.** Fix $1<g\le5/4$ and $\epsilon>0$. In every
proper coloring on $n$ vertices with $O(n^g)$ colors,
there is a choice of at most $n^{(2g-1)/9+\epsilon}$
seed vertices from which (1) with singleton blocks and
no supplied colors reaches $n-o(n)$ vertices.

We adapt the combinatorial parts of
[sample trees §§1, 2 and 5](../sample-trees.md).
We include the changes and the sampling argument to specify
exactly where geometry can be omitted. By decreasing $\epsilon$
assume $0<\epsilon<1/100$. Set
$$
 c=\frac{2(5-g)}9-\frac{\epsilon}{2},\qquad
 d=5-g-\nu,\qquad 0<\nu<\epsilon/100,\qquad a=\nu/100 .
$$
Choose
$$
        c<b<(3-g-6a)/2,\qquad
        F=\lfloor n^d\rfloor,\qquad M=\lceil F n^{-b}\rceil .
$$
This interval is nonempty since
$(3-g)/2-2(5-g)/9=(7-5g)/18>0$.

### Lists of equalities

Take any vertex set $H$ with $|H|\ge n^{1-a}$. Its color
energy satisfies $E(H)\gg n^{6-g-6a}$ by Cauchy–Schwarz.
Properness gives at most $n$ triples per color at a vertex,
so equal-color pairs sharing any vertex cost $O(n^4)$.
There are therefore $\gg E(H)$ records, where a record is a
pair of disjoint triples of equal color in $H$.

At any step on a current set $U$, form at each vertex $x$
a greedy list of up to $F$ distinct records through it in
$U$. Never use another record containing $y\ne x$ once $y$
has occurred $M$ times on that list. Stop a list early only
when no further record can be added. Fewer than $n^{1-a}$
vertices can have short lists. Otherwise take those vertices
as $H$ and draw an arrow from each $x$ to each saturated
partner in $H$, giving outdegree $L\le5F/M\le5n^b$.
Call a record blocked if every vertex in it has an arrow
to another of its vertices. By
[the blocking estimate](../sample-trees.md#2-short-lists-cannot-block-the-records)
the number blocked is
$$
             O(nL\sqrt{nE(H)}+n^3 L^2)=o(E(H)).
$$
That estimate uses only bounded completions on a fixed pair
and color. The last equality follows from $3+2b<6-g-6a$.
Every unblocked record must have been taken by at least one
of the short lists, but $nF=o(E(H))$ since $6a<\nu$.
This is a contradiction.

Starting with the whole set, retain only the vertices with
full lists at each step. After any fixed number $h$ of steps
there are still $n-o(n)$ vertices. A row at $x$ consists of
the five slots $(u,v,y,z,w)$ of a record
$\chi(xuv)=\chi(yzw)$ in a fixed order. With $j$ specified
slots fixed the number of possibilities for the row is at
most a constant times
$$
         F,\quad M,\quad n^2,\quad n,\quad 1,\quad 1
                     \qquad (j=0,\ldots,5).
$$
For $2\le j\le4$ choose all but one free slot and use
properness. With all five slots fixed there is also at
most one possible $x$ across all lists.

### Trees and their leaves

At a root surviving step $h$ choose two rows independently
from its step-$h$ list, with replacement. Each of the ten
slots becomes the root of a depth-$(h-1)$ tree using the
preceding step's lists, continuing to depth zero. For fixed
$h$ a proportion $1-o(1)$ of trees have disjoint bases
$uv$ in the two rows at every internal node. Indeed the
second row hits either given endpoint with probability at
most $2M/F=o(1)$, and there are boundedly many nodes.
Call these trees good.

Knowing all leaves of a good tree suffices under (1).
Process the internal nodes from the bottom up, skipping
any vertex already known. At a new $x$ the two distinct
triples $xuv$ both have colors already present on known
triples $yzw$. Thus the increment of $D$ is at least two,
even when the two colors coincide.

For each of the $10^h$ leaf positions, sample vertices
independently with probability $p=n^{-c}$, independently
also across positions. Fix a root and let $Z$ count good
trees whose leaf values belong to the respective samples.
We show that $\operatorname{Var}Z=o((\mathbb E Z)^2)$
uniformly over the roots.

Fix a first good tree. For a second tree mark a subset of
the leaf positions required to agree with the first tree.
For an exact overlap of $l$ positions the joint sampling
probability divided by the product of individual probabilities
is $p^{-l}$. It suffices to show for every nonempty marking
that the proportion of unrestricted second trees agreeing on
at least those positions, multiplied by $p^{-l}$, is $o(1)$.
Indeed the restriction to good trees costs a factor $1+o(1)$,
and different positions have independent samples even when
their vertex values are equal.

Call a marked leaf forced and an internal node forced when
at least one of its two rows has all five children forced.
Every forced node has at most one possible value from the
marked data by properness. For a subtree of depth $i$ and
given root, weight its agreement probability by $p^{-1}$ for
each mark below or at the root. The bound for a forced root
is $O_h(n^{c_i})$, where
$$
             c_0=c,\qquad c_{i+1}=2\max(0,5c_i-d).
$$
For an unforced root it is $O_h(1)$ and is $o(1)$ if there
is any mark in the subtree.

To check the induction, the leaf case holds directly.
In a row with $j$ forced children the fixed-slot bounds
give a proportion $O(n^{-C_j})$, with
$$
              (C_0,\ldots,C_5)=(0,b,d-2,d-1,d,d).
$$
Conditionally on the row, the child trees contribute at
most $O_h(n^{jc_i})$ by independence. Since $c<2d/9$,
the sequence $c_i$ is nonincreasing. For $1\le j\le4$
we have $C_j>jc$ by the choice of $b$ and $d>18/5$.
Such a row costs $o(1)$. A row with $j=0$ costs $o(1)$
if it contains any mark in a child tree. For $j=5$ the
cost is $O_h(n^{5c_i-d})$. Multiplying for the two rows
proves the induction.

Until $c_i$ reaches zero, the gap from $2d/9$ grows by
a factor of ten at each positive step. Choose a fixed
$h$ with $c_{h-1}=0$. A forced root at depth $h$ now also
costs $o(1)$, since at least one row has $j=5$ and exponent
$-d$. This proves the claimed variance bound by summing
over the finitely many overlap types.

Each root therefore fails with probability $o(1)$.
The expected number of failed roots is $o(n)$ and the
expected total size of the leaf samples is
$$
          10^h n^{1-c}=o(n^{(2g-1)/9+\epsilon}).
$$
By Markov's inequality we can choose samples satisfying
both desired bounds. Their union supplies the seeds,
proving the converse.

### Transversality in an actual realization

Suppose in addition that a proper coloring in the converse
is realized by circumradii of real points in general position.
One can then use two equations of full Jacobian rank at each
new vertex. To see this, strengthen the choice of good trees.

At $x$, at most $O(n)$ bases $uv$ give a right angle $uxv$,
since a choice of $u$ puts $v$ on a prescribed line through
$x$. Also, for any given tangent at $x$, at most $O(n)$ bases
give that tangent to the circumcircle. Indeed, after choosing
$u$ the center lies on the normal through $x$ and on the
perpendicular bisector of $xu$. These lines are distinct, and
the resulting circle through $x,u$ allows at most one $v$.
Each base has $O(n^2)$ witness triples by properness.
So the right-angle exclusions and the tangent exclusions for
a second row after fixing the first each cost $O(n^3)=o(F)$
rows. Requiring nonright angles and distinct tangents at all
internal nodes still leaves a proportion $1-o(1)$ of trees.

For a row with fixed witness value $s=4R(yzw)^2$, the cleared
equation at a variable $X$ factors up to a nonzero constant
as the product of the two circle equations
$$
       (X-u)\cdot(X-v)\ \pm
       \sqrt{s/Q(u-v)-1}\ \det(X-u,X-v)=0 ,
       \qquad Q(z)=z_1^2+z_2^2 .
$$
At a nonright angle just one factor vanishes at $x$, with
nonzero gradient normal to its circle. The chosen tangents
give independent gradients. Across all singleton steps the
Jacobian in the new coordinates is block triangular with
invertible diagonal blocks, since a step uses only the new
vertex and earlier vertices. This is a statement conditional
on the existence of the realization.

### What the exponent says

At $g=5/4-\xi$ the first row of §2 gives
$$
          \frac{2g-1}{9}=\frac16-\frac{2\xi}{9}.
$$
For arbitrarily small fixed $\xi>0$ the model still has
rainbow size below $n^{1/4}$ by a power. Its obstruction
approaches the sample-trees exponent from below. The
converse shows that no extra fixed power beyond $1/6$
is available for an obstruction using (1) alone in this
range. Even the stronger necessary tests obtained by
fixing part of each new block cannot stop the singleton
steps used in the converse.

The distinction between counting and geometry is essential.
The two equations in a singleton step have the right count
for isolation. In a real general-position realization their
actual circumcircles from disjoint bases would be distinct,
so those equations would give a finite complex list at the
known parent positions. Abstract colors need not admit such
a realization. The count proves neither realizability nor
uniqueness. The geometric [sample-trees theorem](../sample-trees.md)
also obtains rational maps and uses additional arguments
for those conclusions.

## 7. Sharpness of the linear bound for ordered blocks

Let $n=N^2$, $g=9385/8747$, $\beta=g-1/2$ and
$W=\lceil n^\beta\rceil$. Consider **any** proper coloring with
a set $B$ of $N$ vertices such that for each $x\notin B$
the triples $xuv$ with $u,v\in B$ take at most $W$ colors.
The palette may depend on $x$. Every coloring of the ordered
model has this property for each individual block, since the
bin at $x$ is fixed on its pairs.

**Converse for linear growth.** For any fixed
$$
       \frac{2\beta-1}{7}<d<\min\{\beta/4,1/6\}
$$
there are $t=\lfloor n^d\rfloor$ seeds in $B$ making
$\gg nt^8/W^2$ outside vertices immediately available by
singleton steps under (1), with no supplied colors.
The ratio to $t$ is $\gg n^{1+7d-2\beta}$, which tends to
infinity. Taking $d$ arbitrarily close to $(2\beta-1)/7$
from above gives the sharpness assertion of §2.

Fix $x\notin B$. By Cauchy–Schwarz the number of unordered
pairs of distinct bases in $B$ with equal entries at $x$
is at least
$$
             \frac12\left(\binom{N}{2}^{\!2}/W-\binom{N}{2}\right)
                    \gg N^4/W .
$$
Properness makes the two bases disjoint. A four-element
support permits at most three pairings. Retain a family
$\mathcal F_x$ of $M\asymp N^4/W$ distinct supports, discarding
any surplus. Every three specified vertices belong to at most
three supports, since in each possible pairing one base is
known and its color at $x$ forces at most one completion
of the other base. Thus the maximum numbers of supports
containing $j$ specified vertices for $j=1,2,3,4$ are
$O(N^2),O(N),O(1),O(1)$ respectively. In particular there
are $\asymp M^2$ disjoint pairs of supports since $M\gg N^2$
with a power margin.

Choose a uniform $t$-subset $S$ of $B$ and put $p=t/N$.
Let $X$ count unordered disjoint pairs of supports of
$\mathcal F_x$ contained in $S$. We have
$$
              \mathbb E X\asymp M^2 p^8\asymp t^8/W^2 .
$$
Condition on $Q\subseteq S$ for the eight-element union $Q$
of any one disjoint pair. Any specified $j$ further vertices
outside $Q$ are included with probability at most $p^j$
by sampling without replacement. Thus
$$
 \mathbb E[X\mid Q\subseteq S]
 \le\left(\sum_{e\in\mathcal F_x}p^{4-|e\cap Q|}\right)^2
 \ll (Mp^4+N^2p^3+Np^2+p+1)^2=O(1).
$$
The first inequality uses disjointness in each counted pair.
For the last bound $Mp^4\ll t^4/W=o(1)$ and
$N^2p^3=t^3/N=o(1)$ by the choice of $d$. Summing over
the first pair gives $\mathbb E X^2\ll\mathbb E X$, so
Cauchy–Schwarz yields $\Pr(X>0)\gg t^8/W^2$.

The same random $S$ serves all outside vertices. By linearity
of expectation some $S$ succeeds at $\gg nt^8/W^2$ of them.
At each successful $x$ the two disjoint supports give two
comparisons on four distinct new triples through $x$.
These yield an increment of at least two in $D$, even
if all four triples have the same color. They continue to
do so as other outside vertices are added. This proves the
converse.

**Reaching almost all vertices.** The preceding argument
concerns the ratio of output size to seed cost. For the
ordered model itself, a separate upper bound for reaching
$n-o(n)$ vertices is $n^{(4\beta-1)/18+\epsilon}$ seeds for
each $\epsilon>0$. Take $B$ to be an individual block.
All triples inside $B$ use one bin, so apply §6 with exponent
$2\beta\in(1,5/4)$ and slack $2\epsilon$ to reach $N-o(N)$
vertices of $B$. Each outside vertex now gives
$\Theta(N^2)$ new triples on pairs there using at most
$W=o(N^2)$ colors, and can be added singly. We do not
determine the sharp exponent for this larger target in the
ordered model.

The [exact checks](../experiments/block_limits.py) verify the
critical powers, the tree recurrence and small finite examples
of the two counts used in §§3 and 7. Run
`python3 -B -O experiments/block_limits.py` from the
repository root.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
