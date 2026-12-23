# Distinct circumradii in the plane

[**Reconstruction**](output/pdf/reconstruction.pdf) · [**Incidence bound**](output/pdf/circumradii.pdf) · [**Curve supplement**](output/pdf/curves.pdf) · [Problem 827](https://www.erdosproblems.com/827) · [Research log](RESEARCH.md) · [Submission record](SUBMISSION.md)

**Fahd Afwallah · 22 December 2026 · Partial results for external review**

Let $n_k$ be the least size of a planar point set that guarantees a subset of
$k$ points whose triangles have pairwise distinct circumradii. General position
means no three collinear and no four concyclic.

**Six anchors · [Proof guide and exact checks](six-anchor-review.md) · 23 December 2026**

For unrestricted inputs we reduce the exponent-four question to
[counting two transverse radius equalities](notes/linked-pairs.md)
on six prescribed points and one pivot. The needed estimate
remains open. For a [local field degree condition](notes/six-anchors.md)
on at most six earlier points we prove the threshold $O(k^{5/2})$
with cutoff 18 in place of 28. A real intersection can have
degree exactly 18. A separate [estimate on gradient lines](notes/gradient-lines.md)
controls the contribution of tangencies in the earlier twelve-point
method.

**Two rainbow classes · [Review guide and checks](online-review.md) · 23 December 2026**

There are three [sharp local degree thresholds](notes/online.md)
for guaranteeing a choice from any two colors at each arrival.
We prove the sharpness of each even for ordinary two-coloring
with the whole input available. For arbitrary inputs, a
[single pass](notes/fewer-anchors.md) recovers each skipped
point on a list of at most 28 candidates using only earlier
retained points. [Six input slots](notes/many-outputs.md)
can still give $\Omega(s^4)$ outputs from $s$ retained points.
[Repeated recovery](notes/repeated-recovery.md) gives a stronger
necessary condition for a small rainbow number.
A separate [joint recovery proof](notes/joint-sides.md)
reduces the exceptional set in the next result below the cubic
power, using up to 28 inputs per certificate. The unrestricted
threshold remains open.

**Unique recovery · [Review guide and checks](unique-review.md) · 23 December 2026**

If $n>C\alpha^3$, [three comparisons per point](notes/global-pivots.md)
recover at least $n/8$ points from one sample of size $O(\alpha)$.
This reduces a cubic upper bound to the class of sets recovered
from $O(k)$ sample points. The bound on that class is open.
[Two fixed pivots](notes/two-pivot-energy.md) give at least
$\Omega(n^{4/3})$ distinct pairs of radii on any input in general
position. In the reverse direction, away from a cover by two
plane equations and with unequal nonzero lengths, at most
[two pairs of unordered bases](notes/two-bases.md) are possible.
The latter bound is sharp.

**Finite recovery in both directions · [Review guide](fiber-review.md) · 23 December 2026**

If $\alpha\le n^{1/4+1/10000}$, [almost every equal-radius
pair](notes/all-fibers.md) admits finite reconstruction in
each of nine ways. The two opposite pivots admit at most
1296 possibilities given enough bases. The four base endpoints
admit at most $10^8$ possibilities given enough paired pivots
and unequal base lengths. The [ellipse example](notes/ellipse-obstruction.md)
shows why unconstrained pivot data can leave infinitely many
solutions. Joint reconstruction remains open.

**Dimension of motions · [Review guide](marked-review.md) · 23 December 2026**

If $\alpha\le n^{1/4+1/20000}$ for sufficiently large $n$, the
[marked comparison proof](notes/marked-rank.md) bounds the
dimension of infinitesimal motions on all but fewer than
$n^{1-1/20000}$ points by $n^{23/200}$, improving the earlier
exponent $1/8$. The equations are imposed on the entire input.
[Five pivots on a dense family of bases](notes/dense-bases-rank.md)
handle a separate critical case. The [four-seed proof](notes/four-seeds.md)
and [lists on sides](notes/side-lists.md) give further results
when information on the radii is available. These are partial results.

**Reconstruction from a single link · [Review guide](recovery-review.md) · 23 December 2026**

[Three disjoint bases](notes/one-side.md) allow at most 36 positions
for a pivot at which the three circumradii agree. Under the
arithmetic input U5, the [local list bound](notes/several-lists.md)
crosses the exponent four threshold when each heavy triangle
can use one of at most $n^{1/4-\delta}$ bounded-complexity
lists at one of its vertices. No such cover is known in general.

**Sums, products and low multiplicative rank · [Review guide](expansion-review.md) · 23 December 2026**

If $A$ is the set of realized circumradii, each of $A+A,A-A,AA,A/A$
has size at least $n^{23/36-o(1)}|A|^{1/2}$ by the
[product](products.md) and [sum](sums.md) arguments.
A [separate bound](cosets.md) for lists of low multiplicative
rank gives a conditional threshold exponent $15/4$.
The [new grid coloring](notes/grid-colors.md) limits what can
be obtained from the comparison counts alone. The sharp
threshold remains open.

**Three-pivot multiplicities · [Review guide and checks](triples-review.md) · 22 December 2026**

On any input one can keep $\gg_\epsilon n^{125/149-\epsilon}$
points with [bounded multiplicity for every three-pivot signature](notes/three-exceptions.md),
including repeated levels. The proof bounds the number of frequent
signatures summed over all pivot triples. At high energy it forces
[large families of pair agreements](robust-pairs.md) even after
forbidding extra agreements. An alternative [condition on rows](row-masses.md)
suffices for a threshold $k^{75/19+o(1)}$ at subpower cost.
The condition remains open. None of these conclusions gives a
general rainbow threshold below the fourth power.

**Four and five pivots · [ubny7t](SUBMISSION.md) · [Review guide and checks](lists-review.md) · 22 December 2026**

Given $m$ allowed radii at each pivot, [four pivots](notes/four-columns.md)
can realize all $m^4$ rows on disjoint bases in general position.
[Five pivots](five-columns.md) allow at most $m^{39/11+o(1)}$
bases. With [two entries fixed](notes/three-levels.md), the
other three lists give $O(m^{12/7})$ bases. A new
[rank condition](rank-width.md) suffices for a threshold
$k^{59/15+o(1)}$ within the class satisfying it at subpower
width. This condition is unproved on unrestricted inputs.

**Curves and simultaneous agreements · [Review guide and checks](curve-pivots-review.md) · 22 December 2026**

On any [algebraic curve of fixed degree](curve-threshold.md)
we obtain a threshold at most $k^{140/47+o(1)}$.
The [two-pivot excess](exterior-tail.md) above a constant
cutoff is $O_D(n^2)$ when the endpoints lie on one such curve,
even with arbitrary pivots. For general point sets we improve
the [selection exponent for two pivots](two-pivot-refinement.md)
to $152527/393615$. The full rainbow problem remains open.

**Agreement at several pivots · [hg6sqa](SUBMISSION.md) · [Review guide and tests](pivots-review.md) · 22 December 2026**

A [two-pivot criterion](paired-pivots.md) suffices for a
rainbow subset of size $\Omega(n^{1/4})$. We also obtain a
subset of size at least $n^{8429/21780-o(1)}$ on which two
different bases can give the same radius at at most one pivot.
For three fixed pivots we get at least
[$n^{20/11-o(1)}$ distinct vectors of radii](three-pivot-refinement.md).
[Four prescribed entries](pivot-signatures.md) determine at
most 648 bases. These partial results leave the general
threshold below unchanged.

**Repeated circumradii · [96cmmz](SUBMISSION.md) · [Review guide and tests](harmonic-review.md) · 22 December 2026**

For all sets in general position the [new proposed bounds](harmonic-threshold.md)
are
$$
       n_k\le k^{8747/1877+o(1)},\qquad h(n)\ge n^{9385/8747-o(1)},
$$
where $h(n)$ is the guaranteed count of distinct radii in
[831](https://erdosproblemaday.com/problem/831). The first exponent
is approximately $4.66010$. A shorter proof gives $968/207$.
Both use [shared marks](marked-jets.md), a [harmonic-number
incidence estimate](harmonic-incidence.md) and [interpolation
at four anchors](proper-factors.md). A [separate rank estimate](star-rank.md)
limits the joint transcendence degree near exponent four. These
are partial results awaiting external review. The general
threshold remains open.

**Follow-up on a possible obstruction.** The [disk trace count](trace-candidates.md)
and [example with all pivots](experiments/all_pivots.py) test
a possible way to cross four. They explain why the test loses
information and leave the submitted exponent unchanged.

**Sparse samples and two fixed points · [58mf63](SUBMISSION.md) · [Review guide and tests](sparse-review.md) · 22 December 2026**

If $n\ge k^{4-\delta}$ and there is no rainbow $k$-subset, a
[rainbow sample](small-models.md) of size at most $k^{2/3+\epsilon}$
generates all but a power-saving fraction by rational maps.
There is an effective algebraic realization preserving all radius
ties on those labels. Here $\delta>0$ depends on $\epsilon>0$.
Under a separate [two-distance assumption](two-pins.md) we obtain
a threshold $O(k^3/\log(2k))$ and [at most $n^{1+o(1)}$ triangles
of any one radius](pin-multiplicity.md). [Explicit obstructions](harmonic.md)
show why rational generation alone cannot supply that assumption.
The unrestricted threshold remains open.

**Fourth derivatives and motions · [vuetra](SUBMISSION.md) · [Review guide and tests](motion-review.md) · 22 December 2026**

We propose $n_k\le k^{2785/593+o(1)}$ for arbitrary sets in general
position. See [the calculation](seven-jet-threshold.md) and its
[geometric input](fourth-jets.md). The sharp threshold is open.
[The rank argument](motion-rank.md) gives a necessary condition
at exponent four. The [seven-cube projection](cube-motion.md) has
exactly 16 independent motions preserving the radius equalities
to first order. These results await external review.

**New geometric results · [gn4ed9](SUBMISSION.md) · [Review guide and tests](geometry-review.md) · 22 December 2026**

A [center sweep](center-sweep.md) gives an exponent below four for
sets with a bound on disk splits. The [general reduction](many-radii.md)
requires many large equal-radius families to coexist if four cannot be
beaten. A [strictly convex example](convex-obstruction.md) rules out
a uniform block count. The unrestricted problem is still open.

**General threshold · [6vzcxv](SUBMISSION.md) · 22 December 2026** · [Proposed bound](four-threshold.md) · [Four common points](four-meetings.md) · [Scope of the cube method](matching-labels.md)

We propose $n_k\le k^{395/84+o(1)}$ for arbitrary point sets in
general position. This is a partial result awaiting external review.
The general threshold remains undetermined. The finite cube and the
argument for the general upper bound are logically independent.

**Three layers of the six-cube** · [Proof and code](orbit/three.md)

Applying $f(7)=24$ to pairs of layers leads to a planar example
of 192 points in general position whose largest rainbow set has
exactly 31 elements. Thus $n_{32}\ge193$. The construction also gives
$n_{10m+2}\ge64m+1$ for $m\ge3$ and the cube estimate $f(8)\le41$.
These extensions are new claims for review.

**Binary seven-cube supplement [ame9zv](SUBMISSION.md) · 22 December 2026** · [Proof and reproduction](orbit/README.md) · [Symmetry lemmas](orbit/symmetry.md)

The finite claim in [sxx72z](https://erdosproblemaday.com/submission/sxx72z)
is $f(7)=24$. This supplement documents both original filters and gives
a short new computation plus an independent check of coverage.
The [external review](https://erdosproblemaday.com/submission/ame9zv)
reports **VERIFIED** for the cube value using its own exhaustive search.
The general problem remains open.

**Earlier submission [8nyeek](SUBMISSION.md)** · [Threshold](output/pdf/thresholds.pdf) · [Pairs within triples](output/pdf/neighbors.pdf)

The form and confirmation email placed both notes in the review
queue on 21 December 2026. We requested one review with cpnmvn.
The [review of 8nyeek](https://erdosproblemaday.com/submission/8nyeek)
reports **UNVERIFIED**. The exponent calculations were checked, while
the underlying incidence argument was outside the review.

**Earlier submission [cpnmvn](SUBMISSION.md)** · [Second derivatives](output/pdf/curvature.pdf) · [Comparison](output/pdf/triples.pdf) · [Cutting](output/pdf/cutting.pdf)

The form and confirmation email placed the three notes in the review
queue on 21 December 2026. We requested consolidated review with
yud68a and 5jprxb. The new upper bound awaits a verdict.

**Earlier submission [5jprxb](SUBMISSION.md)** · [Visits to clusters](output/pdf/visits.pdf) · [Tangent directions](output/pdf/contact.pdf)

The form and confirmation email placed both papers in the review
queue on 21 December 2026. We requested grouping with
[sxx72z](SUBMISSION.md) on the [binary seven-cube](output/pdf/cubes67.pdf)
and [chord directions](output/pdf/chords.pdf). The unrestricted problem
remains open.

## Current bounds for arbitrary point sets

[Partial update yud68a and supplements 4869ne, 8x27nj and mjwfs3](SUBMISSION.md)
are in the review queue. We requested that 8x27nj be reviewed
in place of 4869ne and that the rich comparison bound in mjwfs3
be grouped with the upper bound in yud68a.

[Definable curves and the finite product theorem, x4gexe](SUBMISSION.md)
are also in the queue. The [submitted PDF](https://github.com/srfahd/erdos-827/blob/e7661cace18922a986a455bfbf416232286bf271/output/pdf/definable.pdf)
is a partial result. The notes about the remaining obstruction
are separate from that submission.

[Three arrays and displacement grids, k49w3m](SUBMISSION.md) were
submitted together as a partial update to the upper-bound work.
The form and email acknowledged receipt.

[Shared groups and projection estimates, 7t9a73](SUBMISSION.md) were
submitted together as a partial update to the upper-bound work.
The form and email acknowledged receipt.

[Distance scales and conditional ranks, q8np4w](SUBMISSION.md) were
submitted together as a partial update to the upper-bound work.
The form and email acknowledged receipt.

[Circumdisks, two hierarchies and dense lattices, uc2t8y](SUBMISSION.md) were
submitted together as a partial update on both bounds.
The form and email acknowledged receipt.

[Three nonlinear projections and rounded heights, n656v4](SUBMISSION.md) were
submitted together as a partial update on both bounds.
The form and email acknowledged receipt.

[Separated trees, common scales and fixed phases, az6gvw](SUBMISSION.md) were
submitted together as a partial update on both bounds.
The form and email acknowledged receipt.

[Unequal trees and digit grids, huh4bn](SUBMISSION.md) were
submitted as a partial amendment to az6gvw. We requested a
single review and publication decision.
The form and email acknowledged receipt.

[**Lower bound**](output/pdf/projection.pdf) · [**Proposed upper bound**](harmonic-threshold.md) · [**Four common points**](four-meetings.md) · [**Cutting theorem**](output/pdf/cutting.pdf) · [**Previous results and reviews**](SUBMISSION.md)

For natural logarithms the current estimates proposed here are

$$
 \liminf_{k\to\infty}\frac{n_k\log k}{k^2\log\log k}
 \ge \frac{(6\pi/e)^{3/2}}{8e^2}
 =0.308909319651716\ldots ,
$$

$$
 n_k\le k^{8747/1877+o(1)},\qquad h(n)\ge n^{9385/8747-o(1)}.
$$

Here $h(n)$ is the least number of distinct circumradii on
$n$ points in general position, [problem 831](https://www.erdosproblems.com/831).
The proposed upper exponent for $n_k$ drops from the seven-mark estimate $2785/593$ to about **4.66010**. The sharp order
and the exact general values remain open.

* [Shared marks and harmonic numbers](harmonic-threshold.md) gives
  the proposed energy bound $\sum_R m_R^2\le n^{43097/8747+o(1)}$.
  See [the exact powers](experiments/harmonic_threshold.py).
* [Seven marks and fourth derivatives](seven-jet-threshold.md) gives
  the proposed energy bound $\sum_R m_R^2\le n^{2749/557+o(1)}$.
  See [the exact powers](experiments/seven_jet_threshold.py).
* [Four common points](four-threshold.md) uses the [comparison
  theorem](four-meetings.md) on third derivatives and establishes
  the proposed energy bound $\sum_R m_R^2\le n^{390/79+o(1)}$.
  See [the exact powers](experiments/four_threshold.py).
* [Five common points](five-threshold.md) gives $387/82$ using the
  [transition between scales](five-meetings.md).
* [Seven positions and two stages of labeling](seven-threshold.md)
  uses pairs, triples, and [cuts at seven meetings](seven-meetings.md)
  on the same curves. This intermediate bound is
  $\sum_R m_R^2\le n^{6-558/529+o(1)}$.
  [Rational checks](experiments/seven_threshold.py) cover the exponents.
* [Matching classes on pairs](matching-labels.md) gives a limitation
  on extending the cube by counting labels alone. Any fractional
  cover of this kind has cost at least $n\exp(c(\log n)^{1/9})$.
  The [tangent example](experiments/matching_labels.py) shows why
  midpoints and translations alone do not describe the classes.
* [Tangent labels and the previous upper bound](thresholds.md) · [PDF](output/pdf/thresholds.pdf).
  Counting lower-degree components separately now gives
  $\sum_R m_R^2\le n^{6-79/75+o(1)}$. This uses the motion
  assignments of [nested partitions](nested.md) without a
  change in their construction.
  See [the rational checks](experiments/thresholds.py).
* [Pairs inside triples](neighbors.md) · [PDF](output/pdf/neighbors.pdf).
  Inside a list of curves, a used pair determines the tangent
  label and a triple determines the block. The resulting bound is
  $r^{24/59}w^{56/59}$ up to subpower losses for $r$ points
  and $r^{18/17}\le w\le r^8$ comparison sextics. For equal
  numbers $N$ of points and curves of any fixed degree the
  incidence bound is $N^{15/11+o(1)}$, assuming distinct absolutely
  irreducible curves. See [the finite tests](experiments/neighbors.py).
* [Comparison of second jets](triples.md) proves a uniform cut
  bound at fixed degree of the partition. Two pieces sharing three
  points have jets in the same chamber or both on the wall.
  See the [exact tests](experiments/triples.py).
* [Counting incidences by triples](curvature.md) applies this
  to comparison sextics. The proof uses [endpoint pairs](visits.md)
  §1 and [nested partitions](nested.md) §§2–5. It gives
  $\sum_R m_R^2\le n^{6-217/209+o(1)}$.
  See the [determinant and exponent checks](experiments/curvature.py).
* [Cutting to two intersections](cutting.md) gives a second proof
  of the incidence estimate using the same comparison theorem.
  It also proposes a proof of the bounded-degree $k=2$ case of
  [Zahl's Conjecture 5](https://arxiv.org/pdf/1807.06580#page=2).
  See the [perturbation and parameter checks](experiments/cutting.py).

In the earlier work below, references to the general selection
exponent or near equality use the bound in force in the relevant
note. In particular hypotheses requiring saturation of the older
exponent $212/205$ up to $n^{o(1)}$ become vacuous asymptotically
under the new bound. The older notes retain their original statements.

* [Random circumdisks](disks.md) · [PDF](output/pdf/disks.pdf).
  Measure the distance between two points by the probability that
  a random open circumdisk separates them. If a set nearly attains
  the general selection exponent, then almost every point has
  small balls in this pseudometric at polynomial scales.
  See the [pencil and sampling checks](experiments/disks.py).
* [Three projections](binary.md) · [PDF](output/pdf/binary.pdf).
  Balanced binary trees with arbitrary angles and distances
  comparable to $r^l$ at common prefix length $l$, $0<r\le n^{-100}$,
  admit a fixed power gain over the general selection bound.
  See the [energy and scale checks](experiments/binary.py).
* [Three integer evaluations](special.md) · [PDF](output/pdf/special.pdf).
  On a product of two length-$d$ binary digit sets of ratio
  $0<r\le d^{-12}$, $n=4^d$, every general-position perturbation
  of size at most $r^{10d}$ admits a rainbow subset of size
  $n^{1/2-o(1)}$. See the [exact tests](experiments/special.py).
* [Dense lattices](packing.md) · [PDF](output/pdf/packing.pdf).
  With $L=\log k/\log\log k$ the lower bound exceeds the optimized
  continuous shell benchmark by a relative $(2-o(1))\log L/L$.
  The leading explicit constant above stays unchanged.
  See the [finite tests](experiments/packing.py).
* [Many distance scales](annuli.md) · [PDF](output/pdf/annuli.pdf).
  For any origin put $B$ equal to the maximum occupancy of
  $r\le |p-o|\le2r$ over $r>0$, and $L=\min(n/B,n^{11/16})$.
  There is a subset with distinct circumradii of size at least
  $(n^{212/205}L^{3569/50840})^{1/5}$ up to logarithmic losses.
  For lacunary distances the exponent is $859/3968$.
  See the [exact tests](experiments/annuli.py).
* [Separated clusters](gaps.md) · [PDF](output/pdf/gaps.pdf).
  An explicit power gain holds for balanced clusters at a
  sufficiently large gap between the scales of distances
  within and between clusters. The gap hypothesis is strong.
  It includes the binary hierarchies with distances comparable
  to $\exp(-2^j)$ at the first differing digit $j$.
  See the [exact tests](experiments/gaps.py).
* [Joint partitions and conditional ranks](joint.md) · [PDF](output/pdf/joint.pdf).
  The exponent in the sufficient test for the fraction of
  occupied group pairs at a pivot and radius drops from
  $122/205$ to $104/205$ for balanced groups. A second test
  uses just one grouped endpoint. See the [checks](experiments/joint.py)
  and the separate [digit grid example](notes/digits.md).
* [How many groups must share a radius?](shared.md) · [PDF](output/pdf/shared.pdf).
  On any list of $L$ radii there are at most
  $n^3\min(1,(L/n^{212/205})^{205/367})$ triangles up to
  logarithmic factors. For $m\le n^{11/16}$ balanced groups,
  the paper bounds the energy in terms of how many group
  triples share each radius. See the [checks](experiments/shared.py).
* [Two projection estimates](tubes.md) · [PDF](output/pdf/tubes.pdf).
  In the unit disk suppose every ball of radius
  $n^{-0.43}\le r\le1$ contains at most $C n r^\tau$ points,
  for fixed $C,\tau>0$. Then there is a subset of size
  $\gg n^{(212/205+\epsilon)/5}$ with distinct triangle radii
  for some $\epsilon>0$ depending only on $C,\tau$.
  The proof includes points arbitrarily close to one circle.
  The dispersion condition on balls is essential to this
  argument. See the [exact tests](experiments/tubes.py).
* [Three arrays and group tables](arrays.md) · [PDF](output/pdf/arrays.pdf).
  Fill $X_{ij},Y_{jk},Z_{ki}$ from the points, injectively in
  each row and column of each $s$-by-$s$ array. Even with one
  prescribed radius per $i$, only $O(s^{3-1/63})$ index triples
  can give that radius. For a fixed radius the saving is $1/56$.
  Any three injective labellings by the same finite group have
  $\gg s^{1/56}$ distinct radii on the genuine triangles indexed
  by $(g,h,(gh)^{-1})$. See the [exact examples](experiments/arrays.py).
* [Displacement grids](displacement.md) · [PDF](output/pdf/displacement.pdf).
  Normalize the diameter to one. If there are only
  $n\log^{O(1)}(2n)$ ordered pairs within distance
  $n^{-450239/832710}$, then $k^{693925/144254}\log^{O(1)}(2k)$
  points suffice in this class, with exponent about **4.81044**.
  The paper gives a family of exponents for more general measurements,
  examples outside the criterion and an estimate using intervals
  of radii on triples of clusters. See the [checks](experiments/velocity.py).
* [Definable curves](definable.md) · [PDF](output/pdf/definable.pdf).
  On a member of any fixed definable family of dimension at
  most one in an o-minimal expansion of the real field,
  $O(k^{40/13}/(\log(2k))^{8/13})$ points suffice. This includes
  a fixed compact regular analytic arc. Theorem 2 applies to
  arbitrary finite sets in general position. In a sufficiently
  large complete product of equal-radius comparisons, the pivot
  pairs lie on at most two isometry graphs outside a bounded-degree
  algebraic exception. Both isometries can be necessary. The
  [exact checks](experiments/definable.py) cover 46-point and
  20-point examples.
* [Rich comparisons](pivots.md) · [PDF](output/pdf/pivots.pdf).
  Count the other points $x$ giving $R(xab)=R(xcd)$ for each
  ordered quadruple of distinct anchors. If the total excess
  above a fixed allowance per quadruple is $O(n^3)$, then
  $O(k^4/(\log(2k))^{4/5})$ points suffice. In general we
  prove necessary conditions for the upper exponent to be
  sharp. Many distinct comparison sextics must each pass
  through many points, even after excluding a prescribed
  set of pivots. The example in the code has 38 pivots for
  one quadruple among 42 points.
* [Projection kernels](projection.md). Sections 1–3 prove the lower
  bound. We use a mean cosine estimate from the projection argument
  of [Ten Advances, Chapter 2](https://cdn.openai.com/pdf/ten-proofs-oai.pdf#page=53).
  Sections 4–5 give limitations of continuous energy tests and
  the transition for a semidefinite relaxation of Sidon selection
  on typical lattice shells. A feasible fractional solution need
  not give an actual subset.
* [Fourth moments](moments.md) · [PDF](output/pdf/moments.pdf).
  On the same random shells the transition is unchanged even
  with positivity on every square of a quadratic and zero weights
  on parallelograms. These moments extend to consistent local
  laws through $k^\alpha$ indices for each $0<\alpha<1/2$.
  Section 13 rules out positive squares of cubics for every
  extension with the same restriction on nearby points. It does
  not rule out other extensions or actual Sidon sets.
* [Local distributions](local.md) · [PDF](output/pdf/local.pdf).
  Above that transition, consistent Sidon selection laws on up
  to $k^\alpha$ indices exist for every fixed $0<\alpha<1/2$.
  They satisfy the size and difference constraints under local
  conditioning. The family we construct cannot come from a global
  law, as shown by a second moment obstruction.
* [Nested partitions](nested.md). At each scale count compatible
  cells of positions and motions together. This gives
  $\sum_R m_R^2\ll n^{6-212/205}(\log(2n))^C$ for the numbers
  $m_R$ of triangles with radius $R$. The proof includes the
  path and incidence arguments and uses the factor classification
  of [the original note](incidences.md) §2.
* [Independent finite check](experiments/moreno.py). The
  [56-point example of Fernando Moreno Ruiz](https://github.com/f3rnandomoreno/erdos-827-distinct-circumradii/blob/1cb87c4ea5cb0612ab1cfc87f582593e088e9c3c/finite.tex)
  has a rainbow 15-set and no rainbow 16-set, so $n_{16}\ge57$.
  See [the verification record](PRIOR-ART.md).
* [Earlier angular proof](angular.md). A weighted pair of shifts in a
  high-dimensional ball has separation concentrated at a factor
  $m_*=1.32037180152926\ldots$ of the reference radius. The
  [appendix](angular-limit.md) minimizes the factor and proves
  a matching limit for the stated class of angular squares.
  Its lower coefficient was $0.30436538\ldots$.
* [Close triples](close.md). For points on any real algebraic curve
  of bounded degree $D$ the threshold is
  $O_{D,\epsilon}(k^{3+\epsilon})$ for each $\epsilon>0$. On a
  rectangular hyperbola the exponent improves to $50/17+\epsilon$.
  The proof controls repeated comparisons using a second incidence
  estimate. Section 6 applies the hyperbola estimate to reduce the
  algebraic degree bound for models of arbitrary counterexamples.
* [Product rigidity](rigidity.md). After removing ties with a common
  side length, the relation on three copies of $P^2$ has no complete
  tripartite product of sufficiently large size. Grouping two parts
  together still allows arbitrarily large complete bipartite graphs.
  Section 8 gives an example.
* [Fourier proof](frequency.md). The order and random lattice
  construction come from [Ranbaixin](https://github.com/Ranbaixin/distinct-circumradii-lower-bound/blob/5fe4bea576d09f87afb7f7a8319f263b048c546f/PAPER.md).
  The earlier Fourier argument gave
  $0.2710954794\ldots$ by improving the radial coefficient by a factor
  $64/e^4$. The proof takes three pages.
  It is independent of the upper estimates and of the arithmetic
  input below.
* [Nash inequality](nash.md) and [translation tests](barrier.md).
  These identify limits of two methods of proof. Neither bounds
  the true size of the largest Sidon subset of every shell.
* [Repeated motions](motions.md). Parametrizing two endpoint
  paths independently by time makes it possible to repeat the
  comparison using a smaller list of pivots. The proof uses
  [the planar lemma](paths.md), [its refinement](scales.md),
  [the derivative argument](tangent.md) and [the transfer](filter.md).
* [Three metrics](three.md) leaves joint degree at most two at
  $n\ge C_\epsilon k^{95/34+\epsilon}$. [Two forms](two.md)
  forces both normalized metric coefficients to belong to the
  field of input coordinates when
  $n\ge C k^{10/3}(\log(2k))^{-2/3}$ if there is no rainbow
  $k$-subset. [An alternative algebraic proof](pencils.md)
  extends the comparison estimate to every partition scale.
* [Arithmetic bounds](arithmetic.md). In polynomial-size integer
  boxes up to similarity, $O(k^3/\log(2k))$ points suffice.
  The earlier argument on any fixed-degree curve gave
  $O(k^{10/3}(\log(2k))^{-2/3})$. Separately, under the uniform
  genus-five input U5 stated in the paper, individual degree at
  most $D$ gives $O_D(k^{15/4}(\log(2k))^{-3/4})$ with no
  height restriction. We have not replayed the external Lean proof.

The tests below check identities, exponents, finite examples and
sample histories. The angular and Fourier tables use floating point.
The proofs use analytic bounds. Arb independently encloses the scalar
constants in the angular theorem.

~~~sh
python3 -B experiments/disks.py
python3 -B experiments/binary.py
python3 -B experiments/special.py
python3 -B experiments/packing.py
python3 -B experiments/annuli.py
python3 -B experiments/gaps.py
python3 -B experiments/joint.py
python3 -B experiments/digits.py
python3 -B experiments/shared.py
python3 -B experiments/tubes.py
python3 -B experiments/ranks.py
python3 -B experiments/arrays.py
python3 -B experiments/velocity.py
python3 -B experiments/definable.py
python3 -B experiments/resistance.py
python3 -B experiments/minimax.py
uv run --with sympy==1.14.0 python -B experiments/pivots.py
uv run --with python-flint==0.9.0 python -B experiments/moments.py
python3 -B experiments/local.py
python3 -B experiments/projection.py
python3 -B experiments/neighbors.py
python3 -B experiments/thresholds.py
python3 -B experiments/triples.py
python3 -B experiments/curvature.py
python3 -B experiments/cutting.py
python3 -B experiments/nested.py
python3 -B experiments/moreno.py
python3 -B experiments/angular.py
uv run --with python-flint==0.9.0 python -B experiments/angular_interval.py
uv run --with sympy==1.14.0 python -B experiments/close.py
uv run --with sympy==1.14.0 python -B experiments/rigidity.py
python3 -B experiments/motions.py
uv run --with sympy==1.14.0 python -B experiments/frequency.py
uv run --with sympy==1.14.0 python -B experiments/three.py
uv run --with sympy==1.14.0 python -B experiments/two.py
uv run --with sympy==1.14.0 python -B experiments/pencils.py
uv run --with sympy==1.14.0 python -B experiments/arithmetic.py
~~~

### Binary seven-cube and finite thresholds

[Proof](cubes67.md) · [PDF](output/pdf/cubes67.pdf) · [First enumeration](experiments/cubes67.cpp) · [Alternate enumeration](experiments/cubes67_alt.cpp) · [Planar witnesses](experiments/cubes67.py)

The maximum size of a Sidon set in $\{0,1\}^7$ with ordinary integer
addition is 24, by two exhaustive implementations using a common
reduction. The explicit configurations of 64 and 128 planar points
have maximum rainbow sizes 15 and 24. Consequently $n_{16}\ge65$
and $n_{25}\ge129$. Section 1 gives further bounds for products
with a simplex. See [the research log](RESEARCH.md) for counts,
references and limitations.

### Chord directions and repeated circumradii

[Proof](chords.md) · [PDF](output/pdf/chords.pdf) · [Finite checks](experiments/chords.py)

If in some projective chart in the unit square every rectangle of
dimensions $n^{-1/4}$ by $n^{-1/2}$ contains $O(n^{1/4})$ points,
$O(k^{80/17}(\log(2k))^{-16/17})$ points suffice. Radii are always
measured in the original coordinates. The paper also gives an
unrestricted necessary condition via a seventh moment of counts of
chord directions. Section 5 shows why small moments on a large
subset cannot be assumed for scalar tests in a fixed definable family.

### Counting pairs of triangles on digit grids

[Two triangles at once](output/pdf/pairjets.pdf) allows
perturbations up to $t^{1.398d}$ in the grid below.
The method combines weighted ranks with extra equations
obtained at rank deficiencies. The [check](experiments/pairjets.py)
uses only the Python standard library.

### Recovering digits from equal radii

[Truncated comparisons](output/pdf/jets.pdf) give a power gain
on a growing digit grid with larger perturbations than allowed
by integer specialization. This uses the exact ties between
triangles and the earlier energy bound for exceptional sets.
[Finite checks](experiments/radiusjets.py) verify the determinant,
exponent margins and sample ranks.

### Unequal trees and a limitation of disk tests

[The tree theorem with variable scales](output/pdf/asynchronous.pdf)
allows different populations and depths and a separate scale at
each split. It requires uniform comparisons to that scale and
strong contraction from parent to child. The proof uses
[one dispersed group](output/pdf/single.pdf), which also gives
a necessary condition on local distances without any tree
assumption. [A digit grid](notes/diskcodes.md) defeats a direct
extension of the disk criterion to every large sample even though
integer evaluation works there. See [the log](RESEARCH.md) for
the remaining obstruction and reproduction instructions.

### Separated trees and common scales

[The tree theorem](output/pdf/hierarchy.pdf) removes the restriction on
directions in the earlier projection theorem. It covers arbitrarily
flat splits in trees of fixed branching, including binary ones.
[Three clusters](output/pdf/boxes.pdf) and [common scales](output/pdf/sync.pdf)
give structural conditions on arbitrary near-extremal sequences.
The [fixed-phase bound](output/pdf/phase.pdf) improves the factor for
continuous kernel tests on rounded graphs from 2 to 7/5.
None changes the unrestricted exponents. The [research log](RESEARCH.md)
records the remaining gap and reproduction commands.

### Nonlinear projections and height tests

[Three nonlinear projections](output/pdf/transverse.pdf) improve the
selection exponent for separated hierarchies of any fixed branching
with uniformly nonflat splits, including arbitrary gaps between
scales. [The angle argument](output/pdf/gradient.pdf) gives a separate
proof with an additional finite hypothesis. [Rounded heights](output/pdf/height.pdf)
give a sharp limit on a class of lower bound constructions. The
general bounds above are unchanged. See [the log](RESEARCH.md)
for assumptions, limitations, review and reproduction instructions.

## Earlier bounds and the six-point Sidon theorem

[Consolidated submission p439nn](SUBMISSION.md) is in the review queue.

[**General bounds**](output/pdf/bounds.pdf) · [**Six-point selection**](output/pdf/sidon.pdf) · [**Arithmetic restrictions**](output/pdf/fields.pdf) · [Previous path lemma](output/pdf/paths.pdf)

That submission gave

$$
\liminf_{k\to\infty}\frac{n_k\log k}{k^2\log\log k}
\ge \frac{(6/e)^{3/2}}{8\sqrt\pi}=0.23127049\ldots,\qquad
n_k\ll k^{2725/562}(\log(2k))^{(144\kappa-545)/562}.
$$

Here $\kappa\ge1$ is any fixed logarithmic exponent valid in degree six
in [Sharir–Zahl, Lemma 3.1](https://arxiv.org/pdf/1604.07877#page=14).
The upper exponent is about $4.84875$. The sharp order is unknown.

* [Upper bound](scales.md). A fractional assignment balances
  the possible paths in position and velocity. Successive scales
  deal with the remaining comparisons. The same proof gives
  $h(n)\gg n^{562/545}(\log(2n))^{-144\kappa/545}$ for
  [problem 831](https://www.erdosproblems.com/831).
* [Lower bound](radial.md). Counting collision energy by radial
  intervals gives the explicit coefficient above. The order and
  the lattice shell method are due to
  [Ranbaixin](https://github.com/Ranbaixin/distinct-circumradii-lower-bound/blob/5fe4bea576d09f87afb7f7a8319f263b048c546f/PAPER.md).
* [Conjugate metrics](five.md) and [translated triangles](translate.md).
  For $n\ge C k^2$ the two ratios of an exceptional metric have joint
  degree **at most four** over the field of all input coordinates.
  This strengthens the earlier six in the projective supplements.
* [Sidon selection](six.md), [four disjoint pairs](four.md)
  and [the four-cycle](cycle.md). If
  $n\ge C_\epsilon k^{95/34+\epsilon}$ the exceptional degree
  is **at most three**. The selection theorem applies to any
  $n$-element subset of a torsion-free abelian group. It yields
  expected size $\gg\sqrt n$ with probability $O(n^{-v/2})$
  of keeping any prescribed $v$ points, for every $1\le v\le6$.
* [Quadratic extensions](quadratic.md). If a set has no rainbow
  $k$-subset then some $O(k^2)$ of its points generate a field
  over which every point has degree at most two. The remaining
  degree-two points lie on $O_\epsilon(k^{4/5+\epsilon})$
  rectangular hyperbolas. The result gives no size bound on the
  part of the set already defined over the field.

The geometric arguments are independent of the following tests.
The radial quadrature is numerical. The exponent, polynomial and
small-prime tests are exact.

~~~sh
python3 -B experiments/six.py
python3 -B experiments/reciprocal.py
uv run --with sympy==1.14.0 python -B experiments/displacements.py
python3 -B experiments/scales.py
python3 -B experiments/translate.py
uv run --with sympy==1.14.0 python -B experiments/jets.py
uv run --with sympy==1.14.0 python -B experiments/refinements.py
~~~

## Projective images and exceptional degrees

[Supplement vfmhq3](SUBMISSION.md) is in the queue for review.

[**Combined supplements**](output/pdf/images.pdf) · [Projective proof](projective.md) · [Degree proof](degrees.md)

For $n\ge C k^2$, at most $O(k^{20})$ projective images up to
similarities are in general position and have no rainbow $k$-set.
In a fixed affine class, an exceptional metric must have coordinate
ratios of joint degree at most six over the field generated by all
point coordinates. This restriction still allows the original
Euclidean metric.

~~~sh
uv run --with sympy==1.14.0 python -B experiments/images.py
~~~

## Quadratic threshold outside finitely many affine images

[Submission 78fsg2](SUBMISSION.md) is in the queue for review.

[**Five-page paper**](output/pdf/metrics.pdf) · [Proof](metrics.md) · [Exact checks](experiments/metrics.py)

Fix any planar point pattern with no three collinear and vary its
invertible affine image, up to similarity. For $n\ge C_0 k^2$,
at most $O(k^{10})$ images in general position lack a rainbow
$k$-subset. On a fixed line of metrics the count is $O(k^5)$.
The exponent two is optimal for the variant allowing finitely
many exceptions. The original metric could lie in that finite list.

~~~sh
uv run --with sympy==1.14.0 python -B experiments/metrics.py
~~~

## A smaller exponent for the upper bound

The [site review of cdvk4f](https://erdosproblemaday.com/submission/cdvk4f)
marked this unverified. It checked the arithmetic and left the path
lemma and the comparison estimate unchecked.

[**Combined paper with path lemma**](output/pdf/paths.pdf) · [Application](tangent.md) · [Path lemma](paths.md) · [Arithmetic checks](experiments/tangent.py)

Put $\gamma=28003/27200$ and $A=9\kappa/34$, with $\kappa\ge1$
any fixed logarithmic exponent valid for degree six in
[Sharir–Zahl, Lemma 3.1](https://arxiv.org/pdf/1604.07877#page=14).
For

$$
K=k^{136000/28003}(\log(2k))^{(A-1)/\gamma}
$$

we obtain $n_k=O(K)$ and an exact algorithm using $\exp(O(K))$
bit operations. The minimum number of circumradii on $n$ points
is $\gg n^\gamma(\log(2n))^{-A}$.
These are partial results. The sharp order of $n_k$ is unknown.

The paper improves the exponent $34/7$ by $102/196021$.
To compare two nearby bases, move both endpoints along a path in
one chamber of a polynomial partition in positions and velocities.
Each pivot uses its own instant along this path. This avoids the
[obstruction to one common tangent](proximity.md).
The earlier [incidence](incidences.md), [exchange](exchange.md)
and [extension](filter.md) notes supply the inputs.

~~~sh
python3 -B experiments/tangent.py
~~~

## Lower bounds on one rectangular hyperbola

The [site review of y4dv9r](https://erdosproblemaday.com/submission/y4dv9r)
marked this verified after independent numerical checks of the
constructions. It limits the eight-point check to the combinatorics.
The review was automated.

[**Read the six-page paper**](output/pdf/hyperbola.pdf) · [Proof and certificates](hyperbola.md) · [Reproduction guide](experiments/SCAN.md)

Write $H_k$ for the least size forcing a rainbow $k$-set on $xy=1$.
For every $k\ge5$ we get

$$
n_k\ge H_k\ge 1+2\max\left\{
\left\lfloor\frac{12(k-1)}7\right\rfloor,
\left\lfloor\frac{11(k-2)}6\right\rfloor\right\}.
$$

| $k$ | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Lower bound | 13 | 17 | 21 | 25 | 27 | 31 | 35 |

On one branch **eight** is the largest size for which a fixed radius
can occur at least twice in every six-set. With multiple radii the
threshold remains open. The first construction uses seven explicitly
certified blocks. The second keeps the same radius across arbitrarily
many blocks. The [five-point precedent and the analytic method](PRIOR-ART.md#finite-configurations-and-prescribed-radii)
are due to previous work. The known planar lower bound is stronger
asymptotically.

~~~sh
python3 -B experiments/witnesses.py
python3 -B experiments/common.py
python3 -B experiments/nine.py
~~~

These checks require only Python 3.10 or later. They verify the
rational data and finite combinatorics in the paper. The [CUDA and
CPU searches](experiments/SCAN.md) are separate discovery experiments.

### Nine points on one branch

The [finite proof](nine.md) shows that the maximum multiplicity of
one radius on nine positive-branch points is **nine**, and gives a
configuration attaining it. A counterexample on nine such points
to the existence of a rainbow six-set would have at most 73 distinct
radii. The [common-base supplement](units.md) excludes several
families of geometric progressions of squared abscissae.

~~~sh
python3 -B experiments/cover10.py
python3 -B experiments/multiplicity.py
~~~

## Earlier upper bounds and reconstruction

The [site review of hw549x](https://erdosproblemaday.com/submission/hw549x)
marked the consolidation unverified. The mixed estimate and recursive
filter had not been read in that review.

[**Counting possible extensions**](output/pdf/filter.pdf) · [**Single exchange**](output/pdf/exchange.pdf) · [Proof of the bounds](filter.md) · [Proof of the reconstruction](exchange.md)

These notes reduce the input to a single round of intersections from
at most $2(k-1)$ anchors. They also give an upper bound and an exact
evaluation algorithm on a common scale. Set

$$
K=k^{34/7}(\log(2k))^{(9\kappa-34)/35},
$$

where $\kappa\ge1$ is any fixed logarithmic exponent valid in
[Sharir–Zahl, Lemma 3.1](https://arxiv.org/pdf/1604.07877#page=14)
for degree six. We obtain $n_k=O(K)$ and a cost of $\exp(O(K))$ bit
operations to compute $n_k$. The numerical value of $\kappa$ is not
specified in the lemma. The algorithm uses no such constant as input.
The upper bound has improved from an arbitrary power loss to a
polylogarithmic loss. This version has main exponent $34/7$.

The proof bounds simultaneous collisions between an anchor set and
potential additions, even when the new points fail general position
among themselves. This lets the algorithm exclude points with too few
conflicts and enumerate all remaining choices recursively. The argument
also gives $h(n)\gg n^{35/34}(\log(2n))^{-9\kappa/34}$ for
[problem 831](https://www.erdosproblems.com/831).

~~~sh
python3 -B experiments/mixed.py
python3 -B experiments/filtering.py
python3 -B experiments/prior37.py
uv run --with sympy==1.14.0 python -B experiments/exchange.py
uv run --with sympy==1.14.0 python -B experiments/proximity.py
~~~

* The power calculations use rational arithmetic. The filter agrees with
  brute force on every size in the four-cube and in small synthetic
  tables. An independent nine-point example exercises positive cutoffs
  directly. The recursive split first allows a positive cutoff at size 44.
* The exchange check tests 23 maximum rainbow sets across two examples,
  including a choice of removed anchor that would repeat the same
  hyperbola. It uses rational intersection points. It does not construct
  all the possible sextic components.
* The [proximity check](proximity.md) treats the local rank of the
  sextic family. Even very close corresponding endpoints need eight
  parameters for the full family. This follow-up explains a limitation
  of a possible improvement and is separate from the submitted estimates.
* The 37-point test concerns [an external claim about an intermediate bound](PRIOR-ART.md#follow-up-searches-and-independent-37-point-check).
* The reference function uses the original circle tables with the new
  recursive filter. The complexity theorem allows either family of tables.


## Exact reconstruction and finite formula

[Read the nine-page paper](output/pdf/reconstruction.pdf) · [Markdown proof](reconstruction.md) · [Reference code](experiments/threshold.py)

Any set without a rainbow $k$-subset can be reconstructed from
$O(k\log k)$ of its own points, using one round of circle intersections.
Allowing successive constructions reduces the starting set to at most
$\lfloor 3(k-1)/2\rfloor$ points. Section 2 determines the maximum
number of points having fewer than two witness bases, for every $k$.

Sections 3–5 turn reconstruction into an exact arithmetic formula.
For a finite list of realizable tables, $B_T$ is the independence
polynomial of a hypergraph on the point slots. Both the list and the
hypergraphs are specified from $k$ alone. The result is

$$
n_k=1+\deg\left(\sum_{T\in\mathcal T_k} B_T(z)\right)
\quad(k\ge4).
$$

Section 6 proves that even recording just the rainbow six-subsets gives
$n^{(10+o(1))n}$ different labelled tables in the unrestricted problem.
The reconstructed list only needs to cover the obstructions.

**Scope.** This is an algorithmic determination. The formulas and
experiments have not produced a new evaluated small threshold or a sharp
asymptotic. The earlier [proposal by asieke](https://github.com/lefttosolve2/open-math-agents/pull/261260)
already gave an arithmetic approach. We make no claim of priority for
computability or of an accepted full resolution.

### Reproduce the reconstruction checks

Use Python 3.10 or later, with assertions enabled.

~~~sh
python3 -B experiments/sharp.py
python3 -B experiments/seeds.py
python3 -B experiments/contacts.py
python3 -B experiments/radical.py
python3 -B experiments/table.py
uv run --with python-flint==0.9.0 --with sympy==1.14.0 python experiments/hermite.py
uv run --with python-flint==0.9.0 --with sympy==1.14.0 python experiments/threshold.py
uv run --with python-flint==0.9.0 --with sympy==1.14.0 python experiments/replay.py
~~~

| Check | What is verified |
|---|---|
| Exceptional points | The six integral points have exactly three collisions, one witness base per point and no rainbow five-subset. |
| Generating sets | The projected four-cube has 400 minimum generating subsets of size seven. Both centres are verified for every external point. |
| Ten anchor choices | The constructed 22-point set has exactly four prescribed repeated radii. All 128 queries have the predicted answers. |
| Radical signs | Nested and dependent square roots, both tangencies, near-zero signs and degenerate inputs. |
| Table counts | Direct counts agree with inclusion–exclusion on a small table. A separate exhaustive check validates the pruning by block index. |
| Hermite traces | Multiple roots, nonreal conjugate pairs, three-parameter interval certificate, two roots $2^{-201}$ apart and an excluded boundary. |
| Predicate replay | On a four-anchor restriction with one intersection, 1,442 predicates agree after eight substitutions, including three disabled branches. This local test bypasses sign sampling. |
| Composition | The initial values, fixed six-point data, a variable coincidence test and intersections in homogeneous coordinates. |

The command-line scripts run small examples. The function
`threshold(k)` is a reference implementation of the composition.
**Do not run the unrestricted construction for $k\ge4$ on a workstation.**
The memory and time requirements are prohibitive. The proof gives the
algorithm in arbitrary-precision arithmetic. This Python version also
faces ordinary machine and library size limits. It stores conflict
supports sufficient for the hypergraph calculation. It does not emit
the full equality patterns counted in Section 6. The optional
`hermite.py --full` only exercises the three formal parameters on
one variable and can take substantial time.

## Quantitative bounds for the original problem


Before the logarithmic refinement above, the incidence note gave, for every
$\varepsilon>0$ and all sufficiently large $k$,

$$
c\, k^2\frac{\log\log k}{\log k}
\ \le\ n_k\ \le\ C_\varepsilon k^{34/7+\varepsilon}.
$$

The asymptotic gap remains open. **Priority correction, 21 December 2026.**
The lower bound and its method were already given by [Ranbaixin, 16 December 2026](https://github.com/Ranbaixin/distinct-circumradii-lower-bound/blob/5fe4bea576d09f87afb7f7a8319f263b048c546f/PAPER.md).
The first release missed that paper. The contribution submitted for
assessment concerns the **upper bound**, the concentration theorem and the separate result on algebraic curves.

* [Upper bound](incidences.md). If $T$ triangles among $n$ points use a list
  of $L$ radii, then $T^2\ll_\varepsilon n^{169/34+\varepsilon}L$.
  The proof groups bases by cells and bounds the number of times a comparison
  curve can occur. Taking all radii gives a lower bound of
  $c_\varepsilon n^{35/34-\varepsilon}$ distinct radii for
  [problem 831](https://www.erdosproblems.com/831).
* [Points on a curve](curves.md). If all points lie on an algebraic curve of
  fixed degree at most $D$, the threshold is at most $O_D(k^{10/3})$.
  There are $\Omega_D(n^{3/2})$ radii. The degree restriction is essential
  to this argument and is absent from the general question.
* [How the exponent was optimized](RESEARCH.md#balance-and-obstruction). The first submission gave $200/41$ in the exponent. The revision uses an explicit irreducible sextic to reduce it to $34/7$, with an arbitrarily small positive loss in both bounds.
* [Prior lower bound, reproduced](construction.md). A thin lattice shell has no three collinear
  points. Counting its translates rules out large Sidon subsets. A generic
  projection gives a planar set where every $k$ points contain a parallelogram.

[Context and attribution](overview.md) · [Internal review and remaining gap](RESEARCH.md)

### Reproduce the quantitative checks

The proofs do not rely on code. Use Python 3.10 or later. The first three
scripts use only the standard library. Each remaining script uses SymPy and should
be run with assertions enabled.

~~~sh
python3 experiments/exponents.py
python3 experiments/cube.py
python3 experiments/shell.py
uv run --with sympy==1.14.0 python experiments/factors.py
uv run --with sympy==1.14.0 python experiments/sextic.py
uv run --with sympy==1.14.0 python experiments/curves.py
~~~

| Check | Expected outcome |
|---|---|
| Exponent audit | All nine incidence exponents are at most 3 before epsilon losses. The three negative controls detect invalid changes. |
| Irreducible sextic | Both polynomial gcds are one, the smooth point has $x$-derivative 209382888 and all three negative controls are caught. |
| Differential test | Determinants $3/10$ and $18657/60746933$ on the parabola and hyperbola grids. The circle has constant radius and both separated controls have zero determinant. |
| Projected 4-cube | All 12,870 eight-point subsets have repeated radii. The largest subset with distinct radii has size 7. This reproduces [sallerk's example](https://www.erdosproblems.com/forum/thread/827#post-9156). |
| Lattice shell | In dimension 6 the script counts 143,237 points in the shell, 13,789 shifts and 4,745,916 possible support points. The translates argument applies with $k=6162$. |
| Comparison curves | On twelve points of $xy=1$, the hyperbola occurs in 30 of the 1,485 comparisons of disjoint chords. Generic and parallel controls are included. |

The shell check counts vectors in $\mathbb Z^6$ by squared norm and
$\sum_{i=1}^6 i x_i\bmod 13$, adding one coordinate at a time. Use residue
one at squared norms 194 through 196. The kernel has squared minimum three,
so the shell has no three collinear points. Take kernel shifts of squared norm
at most 32. For pairs with nonpositive inner product the sum has squared norm
at most 228 and residue one. The support size is strictly below $6162^2/8$.
This illustrates the finite counting argument, without a claim of priority for
this numerical instance.

## Build the PDFs

With Pandoc 3.15 on the executable path, run

~~~sh
uv run --with typst==0.15.2 --with reportlab==5.1.3 --with pypdf==7.4.2 python build_pdf.py
~~~

The script typesets the Markdown sources and writes the 28 documents in
[output/pdf](output/pdf). See [build_pdf.py](build_pdf.py) for the exact
source files of each PDF.

## Authorship and review

OpenAI Codex (GPT-6) and a team of subagents performed the research, drafting,
computations and internal adversarial review at Fahd Afwallah's request.
No independent human review, priority certification or Lean verification
of this note is claimed.
