# Research log · Erdős 827

## 23 December 2026 · Six anchors, two transverse equalities

[Review guide and reproduction](six-anchor-review.md) · [Publication status](SUBMISSION.md)

**Unrestricted question.** The current proposed upper power
of $k$ is still $8747/1877$. The [two-equality reduction](notes/linked-pairs.md)
counts six distinct anchors admitting
$R(xab)=R(xcd)\ne R(xah)=R(xci)$ at one other input point.
Only transverse, absolutely irreducible sextics and nonright
triangles count. The sum of squared pinned multiplicities
satisfies
$$
          E'\le C_\epsilon n^{5257/1452+\epsilon}
                    + C n^{3/2}\sqrt{S(P)} .
$$
A power below $9/2$ for $S$ would cross the fourth power.
The direct bound is $1+34350/8747=4.9270607\ldots$ as an
exponent. Bounding the number of possible pivots per sextuple
by 18 only saves a constant.

**New geometry.** An exact planar partition, including the
partition wall, handles bounded-fiber graphs defined by a
gradient line. For collinear gradients a given base has
only boundedly many parallel equal-length partners on that
line. Removing these partners changes the worst component
multiplicity from quadratic to linear in its input population.
For the [twelve-point method](notes/twelve.md), the
[pivot tail](notes/pivot-tail.md) gives exponents 8.852622
and 8.813695 on the input and a suitable half respectively.
[Gradient lines](notes/gradient-lines.md) gives 8.237745
and 8.198819 for records with any tangency. All four decimals
are rounded. When restricting to a pivot subset, estimating
component multiplicity by the restricted population fails.
The corrected proof in §7 uses all anchors to bound the
second moment of weights before restricting incidences.

Instead of pairing two disjoint triples, keep two opposite
anchors in common. A comparison now contributes in four cells.
If it has the preferred direction in all four, charge a
monochromatic rectangle by its degree and the size of one
line of gradients. For the other comparisons pair across
directions in one cell. Omitting the preferred direction
from the second slot would invalidate the lower bound.
This proof only uses the maximum-line estimate and ordinary
point-line incidence, independently of the cubic moment.

**Degree cutoff.** The [new local test](notes/six-anchors.md)
gives the same $\alpha\gg n^{2/5}$ as the older six-anchor
test with cutoff 18 in place of 28. Assign each triangle to
its last point, then count exceptional components by selecting
one of the four possible cells using the zero pattern.
Two distinct components through the pivot use at most six
earlier inputs. Two isotropic cross points improve the residual
degree bound from 20 to 18. An integer example has four real
roots of a degree-18 irreducible polynomial. A perturbation
makes the anchors algebraically independent. This proves
sharpness for that intersection step alone. The six-slot
list rules in §5 hold even on rational inputs, for which
the degree test itself fails.

**Checks and prior work.** Adversarial reviews covered the
incidence ranges, singular and reducible comparisons, the
partition wall, shared anchors, overlaps and the exact example.
An independent modular calculation reproduced the resultant.
The 17-point fixture with eight collinear gradients rules out
assuming that all triples of gradients are noncollinear.
The two-equality fixture and the degree-18 example check
existence only. No GPU was needed. A renewed search of
[the catalogue](https://erdosproblemaday.com/problem/827),
the literature and GitHub, including [Ye and Tao](https://github.com/yeezy888/erdos827-lean),
[janm67](https://github.com/janm67/erdos-827-lean) and
[Moreno Ruiz](https://github.com/f3rnandomoreno/erdos-827-distinct-circumradii),
did not identify a proof of the general threshold.

**Public archive.** At [c52a442](https://github.com/srfahd/erdos-827/tree/c52a44274634fff4fb913202b5bd4b2c32c36703)
all eleven changed files matched the public archive and all
four programs passed from that copy. The form reached its daily
intake cap, with no new receipt. See [the record](SUBMISSION.md).

**Email follow-up.** With explicit authorization, one message
on 23 December at 04:29 UTC combined the three outstanding
amendments for xvnepu, including the degree-18 test and proof.
The sent copy matched the prepared body. See [the record](SUBMISSION.md).
There is no verdict on these amendments yet.

**Next experiment.** In §5 of the two-equality reduction take
$B=\lfloor n^{1/8}\rfloor$. Split the first free endpoint $b$
in each cell into $B$ consecutive ranges by $R(xab)$. Treat
the second endpoint $d$ in the same order forced by the tie.
A size bound on the ranges gives only $B S_B\ll nE'$.
Test whether simultaneous ordering on the other three cells
forces a saving, first on comparisons whose other three cells
also contain many distinct directions. The missing step is a
power bound on eligible sextuples, even when both equations
meet simply. Neither the finite examples nor the algebraic
degree hypothesis controls that count on arbitrary inputs.

## 23 December 2026 · Twelve points and one pivot

[Proof](notes/twelve.md) · [Guide](online-review.md) · [Release record](SUBMISSION.md)

**Where the reduction stops.** Let $W$ count ordered lists of six
disjoint bases grouped in triples as in the proof. At one common
input pivot the three radii in each group agree, the two values
differ and all six pair comparisons are distinct absolutely
irreducible sextics smooth at that pivot. The pivot itself does
not contribute a multiplicity to $W$. We obtain
$$
          E'\ll n^{7/2}+n^{7/4}W^{1/4}
$$
for the sum of squared radius counts pinned at each vertex.
A uniform $W=O(n^{8-\delta})$ for $0<\delta\le1$ would imply
$n_k=O(k^{20/(5+\delta)})$. The existing pinned estimate gives
only exponent $5+34350/8747=8.9270607\ldots$ for this count.
The gap is in an exponent, so it cannot be closed by improving
the number of possible pivots by a constant factor.

**Failed approach and progress.** Direct use of proper factors
left a term $n^4$ in the pinned energy. On real incidences,
irreducible real factors splitting over the complex numbers
force singularities. The directions of the gradients, including
a separate count at diameters, reduce all singular incidences
to $O(n^3)$. Selecting triples and then pairing them gives the
bound above. Two adversarial checks verified the counting,
the exclusions and the probabilistic step. The two common
endpoints further reduce the candidate count from 28 to 20.

**Next step.** The factor $n^5 E'$ in the upper bound for $W$
comes from maximizing both the number of triples at a pivot
and the number of choices of a third base. Replace one of
these maxima by a distributional bound. For fixed two bases
of the first triple, restrict the pivot to their smooth sextic
and count the possible second triples there, separating those
whose comparison curves share a tangent. Bounding each pair
of curves by Bézout already loses the required power. The
combinatorial estimate in §3 uses no restriction on tangencies.
There is no general solution at present.

**Checks and delivery.** The 28 files changed since a56212f at
[4788a69](https://github.com/srfahd/erdos-827/tree/4788a692423ddeec49a5db3dbc671b7d759b7c58)
matched a fresh download. All six exact programs passed on that
copy using Python 3.13, SymPy 1.14.0 and disabled assertions.
The twelve-point argument was added afterward. No RunPod
compute was used in this round. The form reached its daily cap
on the prior attempted amendment. This later supplement is
public on GitHub and has no separate receipt.

## 23 December 2026 · Internal recovery on half the input

[Guide](online-review.md) · [Proof](notes/repeated-recovery.md)
· [Delivery record](SUBMISSION.md)

**Latest step.** The previous log entry asked for more than one
representation. We can now force many at once. If
$\alpha\le n^{1/4+o(1)}$, there is a single set of at least
$n/2$ points where each point has at least $n^{3/8-o(1)}$
disjoint supports with at most six inputs. At eight, nine
and ten inputs the exponents are $7/12,11/16,3/4$.
All the input points lie in this same set. The stronger sampling
version allows any one deletion set of the stated size before
sampling. Reversing the removal order converts every failure
into a positive probability of retention in the earlier single
pass. An adversarial review verified all quantifiers, probabilities,
the size bound, and the use of the original target $k$ at the end.

**Unresolved.** We have not proved that repeated supports among
the outputs force a larger rainbow set. The many-output example
uses independent anchors and only rules out counting one
representation. The new argument recovers vertices as one of
a bounded number of possibilities. It neither singles out the
actual candidate in each list nor makes the supports independent
as algebraic data. In particular full knowledge of the coordinate
field cannot exclude sets of rational points. There is still no
unconditional improvement here to the general proposed exponent
$8747/1877$. This is a genuine missing geometric estimate.

**Next test.** On the common subset, distinguish the supports
that use three bases of equal radius through their output from
the other rule types. For a fixed output and two disjoint
supports of that type, eliminate the output from four sextics.
Seek an upper bound on the number of such simultaneous
incidences on the actual input, including tuples with a common
factor. The count must use at least two representations per
output to avoid the example below. The unreviewed abstract
model is not an input to this argument.

## 23 December 2026 · A geometric obstruction to counting outputs

[Construction](notes/many-outputs.md) · [Exact Jacobian](experiments/many_outputs.py)

We tried to bound the number of skipped points using the short
lists alone. In general position $\Omega(s^4)$ points can be
generated from $s$ retained points, using six inputs per output
and two genuine radius comparisons. With eight inputs the count
can reach $\Omega(s^{16/3})$. Each of its own inputs is essential
to make an output algebraic over the remaining anchors.
Two adversarial reviews checked the private input argument, the
selection of supports, the transverse example and the scope.
An independent symbolic computation confirmed $45660/96679$.

**Blocker and next test.** Counting such outputs cannot give a
subquartic bound. The construction imposes no small rainbow
number among the outputs. A useful next test would force a large
rainbow set among outputs with *many different* six-input
representations, or prove that a configuration with no such
rainbow set has too few representations. In the example, removing
any one of the six specified anchors makes the output
transcendental over the rest, so even a second representation
missing one would fail. For general inputs, the one-pass bound
alone gives no guarantee of a second representation. The
[separate exploratory model](audit/disjoint-sums-draft.md) uses
abstract colors with two additive coordinates. That draft is
unreviewed and excluded from all claims about radii.

The results above and below on two colors and joint sides postdate
the form attempt recorded under the cubic exceptional set. They
are public research notes with internal checks only.

## 23 December 2026 · Sharp thresholds for two colors

[Two colors](notes/online.md) · [Short lists](notes/fewer-anchors.md)
· [Reproducible examples](experiments/online.py)

**Status.** The problem of determining $n_k$ for unrestricted sets
is open. We can now guarantee two rainbow classes by three local
degree conditions in any chosen order. The degree of each new point
over any at most eight predecessors must exceed 28, over any nine
must exceed 16, and over any ten must exceed eight. Each threshold
is separately necessary for the universal two-color conclusion.
This holds even comparing adversarial lists of two colors in the
upper bound with ordinary offline two-colorability in the examples.
It does not assert that every colorable configuration needs these
degrees.

**How we got there.** The first intersection count gave 36.
Removing the two circular points at infinity gives 28. A common
component seemed to prevent recovery. Substituting anchors from
one comparison into another recovers a different, earlier point.
For sharpness a transverse example alone only forces a bad partial
coloring. Four-point blocks and sparse hypergraphs with no short
cycles force failure for every coloring. To keep the extension
degree in the presence of earlier intersections, free two private
anchors per relevant earlier edge.

Two adversarial reviews checked the 384-line version and the code.
A separate exact check via Sylvester determinants, interpolation
and Sturm sequences reproduced the triples of degrees, gcd degrees
and real counts $(28,0,14),(16,0,8),(8,0,6)$. We added the
midpoint specialization to make the nonzero-polynomial test
explicit. Two further checks covered the shorter tests and their
selection probabilities. The substitution proof replaces the
original orbit count of 12 by four in the six-anchor case.

**Unconditional output.** A single pass in any order retains at
most $2\alpha$ points with ten slots per list, or
$O(\alpha^{5/4}),O(\alpha^{5/3}),O(\alpha^{5/2})$ with nine,
eight or six slots respectively. Every skipped point is on a list
of at most 28 candidates using only earlier retained inputs, with
no exceptions. This follows by skipping just the finite geometric
witnesses used in the proofs. No oracle for field degrees is needed.

**Prior work checked.** The [catalog](https://www.erdosproblemaday.com/problem/827)
and [archive](https://aixiv.online/problems/erdos-827) still track
the unrestricted problem as open. The follow-up GitHub search
included the [five-point result](https://github.com/dennisjtaylor/erdos827-n5-le-56/commit/7f4e3fe354e464f6d87b1cc5d63ba635655934b0)
and the [axiom-based entry](https://github.com/rjwalters/lean-genius/commit/a8995f604abe5b51db765a8f7992b25386829ea0).
Neither claims the general estimate needed here.

## 23 December 2026 · Joint recovery up to the curve exponent

[Proof](notes/joint-sides.md). For any fixed $1/3<g<47/140$
the same sampling principle leaves $O_g(\alpha^{1/g})$ exceptions.
The extra certificate has three unknowns at the ends of two
incident sides. Four tests give a finite list for one side, and
three on the other side remove false projections. When the common
endpoint is known the other endpoint is unique by a separate
application of the two-level argument. Both auxiliary points
are thus recovered in the same seven tests, with up to 28 inputs.
The sample size is $O_g(\alpha(1+\log^+(n/\alpha^{1/g})))$.

The original one-point variance bounds failed at large side
multiplicities. Marking both incident sides and sampling witnesses
of frequent radii in a second independent step avoids this loss.
Two independent reviews checked the projection argument,
the five-point incidence costs and the sampling. A further pass
checked joint uniqueness and the restricted-class reduction.
The energy loss on curves prevents taking $g=47/140$ here.

This improves the exceptional set in a structural reduction only.
The size of the reconstructed class is open. We are testing whether
ordering the inputs can force a rainbow set, through a local
degree condition for successive extensions. The form attempt
recorded below predates this note.

## 23 December 2026 · Reduction with cubic exceptional set

[Guide and checks](unique-review.md) · [Global reconstruction](notes/global-pivots.md) · [Two-pivot energy](notes/two-pivot-energy.md)

**Delivery.** We compared all 17 changed files with the
[public archive](https://github.com/srfahd/erdos-827/tree/afea84b35ed02a9171243d72df1dccc80bf48005)
and ran the three checks on that copy. The form reached its
daily intake cap. See [the record](SUBMISSION.md) for status.

**Additional exact example.** [Three tests](experiments/three_tests.py)
uses 15 rational inputs in three disjoint groups to recover the
origin uniquely. It checks all triples and quadruples of the 16
points for general position. Each equation factors into two
circles. For each of the eight choices of circles the two linear
differences are independent, and only the origin passes the
remaining quadratic. This is a finite illustration of the first
certificate type. Run `python3 -B -O experiments/three_tests.py`.
This additional example postdates the archived form attempt.

**Result.** For $P$ of size $n$ and rainbow number $\alpha$ we
can reconstruct all but $O(\alpha^3)$ points from one sample of
size $O(\alpha(1+\log^+(n/\alpha^3)))$. Each recovered point is
the unique complex solution of three comparisons with at most
15 distinct inputs. On any $n>C\alpha^3$ points, a sample of
$O(\alpha)$ points suffices for at least $n/8$ recoveries.
Consequently an upper bound $O(k^3)$ in the class reconstructed
from $O(k)$ sample points would suffice for the general upper
bound $O(k^3)$. This implication leaves the sharp threshold open.

**Path.** We removed the concentration term in the two-pivot
estimate by separating supports and treating mixed pairs using
a fixed exceptional polynomial. For arbitrary sets in general
position the squared norm for two pivots is $O(n^{8/3})$,
whereas for one real pivot and two bounded-degree eligible
curves it is $O_D((mn)^{5/4})$ for populations $m,n$.
The opposite points on a rectangular hyperbola show why a
change at just one pivot can preserve all entries. A list
estimate still limits the number of records that also agree
with an unchanged pivot to $O(n^{19/7})$.

**What did not work.** Using only rich pairs of pivots gave
$O(\alpha^{35/9})$ exceptions. Removing triangles on rich
hyperbolas brought this to $O(\alpha^{15/4})$. Treating
heavy vertices on the diagonal, choosing light vertices one
at a time and using their own current energy instead gives
the cubic exception count. The smallest margins in the
hyperbola and false-location arguments are $1/60$ and $1/24$.
A uniform second-moment bound for two pivots alone cannot
give the needed tail on nearby pairs in [the rank test](paired-pivots.md).

**Review.** Independent adversarial passes checked the choices
of complex pivots, signs and lengths, the resultant and
partition, the selected incidence count, the two types of
tests, all exponent margins and the reduction. We made the
common-radius condition in the diagonal tests explicit.
The remaining open step is to bound the number of reconstructed
points with no rainbow $k$-subset. Next, order their certificates
by the intersections of their input sets. Count repeated
two-point inputs using the fixed-pivot estimate, and check
whether large disjoint subfamilies can force a rainbow set.
We have no proof of such an implication. The method would have
to use the geometry of the comparisons since mere membership
in a common coordinate field does not restrict rational inputs.

**References checked.** [Statement](https://erdosproblemaday.com/problem/827),
[popular curves](https://arxiv.org/pdf/1504.05012#page=8),
[four variables](https://arxiv.org/pdf/1607.03600#page=2),
[proximity](https://arxiv.org/pdf/2211.13294#page=5).
A new GitHub pass included [Ye and Tao](https://github.com/yeezy888/erdos827-lean),
[janm67](https://github.com/janm67/erdos-827-lean) and
[Moreno Ruiz](https://github.com/f3rnandomoreno/erdos-827-distinct-circumradii).
We did not identify a solution to the unrestricted threshold.

## 23 December 2026 · Shared choices in the reconstruction

**Progress.** [At most two unordered base pairs](notes/two-bases.md)
are possible away from a cover of total degree 216 when both
squared lengths are nonzero and unequal. This is sharp even
over the reals by [the two-chart construction](notes/two-options.md).
Three candidates on a component projecting dominantly to both
planes force [independent sign changes](notes/angle-cycles.md).
The resulting equation of the label surface determines all
three lengths. The perpendicular exception over the complex
numbers needs its own calculation.

In the opposite direction [the derivative argument](notes/two-pivot-jets.md)
gives the bound $O(n^{8/3}+n^2\mu_D)$ on the number of records
accepting any one false pair of pivots. Here $\mu_D$ is the
maximum population of a plane curve of fixed bounded degree.
The proof uses a nonzero resultant modulo 1009 at the full
degrees, then handles nonreal pivots separately. This reduces
1296 possibilities to **one** for every pivot pair of the
[retained family](notes/all-fibers.md).

**Failed routes.** Generic rank alone cannot give uniqueness,
and two bases cannot be determined uniquely from arbitrary
pivot data even with strong nonconcentration. Taking products
of local field degrees misses overlaps. To coordinate them we
propagate the action on unordered bases through connected
components, use the inverse reconstruction for free vertices
and then change which vertices are treated as pivots. The
[short certificates](notes/short-cuts.md) and [joint recovery](notes/joint-fields.md)
passed internal review. Next, try to remove the dependence on
$\mu_D$ in the derivative estimate. No new threshold exponent
is claimed.

## 23 December 2026 · Finite recovery from comparisons

**Release.** The [form and confirmation email](SUBMISSION.md)
both gave **xvnepu**. We requested joint review with zx9z83.
All 11 changed files matched the public [archive](https://github.com/srfahd/erdos-827/tree/4ace11f3d629ebef058f4b0159f10f842761b49f)
and the two new programs passed on that copy. The receipt
confirms intake only.

**Result.** [Guide, proofs and experiments](fiber-review.md).
The [two-way theorem](notes/all-fibers.md) under
$\alpha(P)\le n^{1/4+1/10000}$ retains $E-O(n^{4.748})$
ordered equalities out of $E\gg n^{4.7495}$. For every retained
pair of triangles and every choice of one pivot on each,
the two pivots have at most 1296 possibilities given their
opposite base comparisons. Conversely the four base endpoints
have at most $10^8$ possibilities with their paired pivots
prescribed and unequal nonzero base lengths. There are
$\gg n^{0.748}$ certificates on disjoint sets of 16 points
for each actual tuple. This gives a finite analogue of the
marked elimination without requiring a nonsingular Jacobian.

**Failed approach.** A translated copy permits the two
endpoints to move arbitrarily with their copies. Requiring
unequal lengths still fails for two ellipses, even if all
distances are distinct. We found an [explicit family](notes/ellipse-obstruction.md)
with rank seven and arbitrarily many equations. The 56-point
rational instance has 1540 distinct distances, and its only
ties are the 26 prescribed ones. We also verified a rank-eight
configuration with nine nonzero maximal minors.

**Resolution of the local question.** A moving endpoint forces
algebraic dependence across the pivot planes. A critical
value gives the [real-pivot proof](notes/two-mark-fiber.md).
The [complex-pivot argument](notes/complex-pivots.md) uses
two zeros of a discriminant and gives total covering degree
1296. Thus infinitely many alternatives require a cover of
the pivot pairs by two plane equations. The available exponent
$3/10$ for curves was too weak at this density. The stronger
[estimate on curves](curve-threshold.md) puts fewer than
$n^{0.746}$ points on each such equation, which suffices.

**Review and limits.** Separate adversarial reviews checked the
curve and discriminant arguments, the [converse pivot lemma](notes/one-mark-fiber.md),
the ellipse construction, the simultaneous pruning and the
[marked-group certificates](notes/marked-certificates.md).
No internal objections remain under the stated assumptions.
The two scripts check exact examples, exponents and symbolic
identities. They do not prove the asymptotic statements.
The computations used CPU only.

**Remaining obstruction.** Even after the local finite lists are
established the different certificates can all depend on the
same field extension. A product of the degree bounds grows
exponentially with the number of tuples, beyond what the
arithmetic approach can use. The [abstract obstruction](notes/local-blocks.md)
also rules out starting solely from the count of independent
equations in bounded blocks. Next, fix two distinct candidate
base pairs with the same pivot data. Study the two simultaneous
equations on the four-dimensional space of paired pivots and
test which doubly dominant components permit a third candidate.
The critical-value proof above used infinitely many alternatives
to force separated coordinates and does not resolve that case.
The unrestricted threshold remains open.

## 23 December 2026 · A power saving below one eighth

**Release.** The [form and confirmation email](SUBMISSION.md)
both gave **zx9z83** for the partial supplement. All 13 changed
files matched the public [archive](https://github.com/srfahd/erdos-827/tree/dc73787e4c9c8e8df5a6f960b2eaa6320e90b429)
and all four checks passed on that copy. The submission also
links the previous supplement on three bases. External review
is pending.

**Status.** [Proof guide and finite checks](marked-review.md).
The [motion theorem](notes/marked-rank.md) gives
$$
      \alpha(P)\le n^{1/4+1/20000}
       \quad\Longrightarrow\quad
      \dim\pi_V(\ker J_P)\le n^{23/200},\qquad
      |P\setminus V|< n^{1-1/20000}
$$
for large $n$. The projected dimension bounds the transcendence
degree of the coordinates on $V$. This saves $1/100$ compared
with [the star argument](star-rank.md). No U5 is needed here.
The [unrestricted threshold estimate](harmonic-threshold.md)
has not changed. The [problem page](https://erdosproblemaday.com/problem/827)
still lists #827 as open. We repeated the repository searches for
Erdős 827 and distinct circumradii and compared with our
[prior checks](PRIOR-ART.md). We found no verified general solution.

**Attempts and changes.** Pairing triangles one radius at a
time stalled at two limiting densities. A side can have almost
all points as completions when the triangle count is near
$n^{23/8}$. [Eliminating that side](notes/dense-bases-rank.md)
requires five pivots. It helps to retain the common scalar
derivative at each radius. The other obstruction occurs near
$n^3$ triangles with $n^{7/4}$ uses per radius. Eliminating
the center of one star still costs the inverse of its degree
and stalls at $n^{7/8}$. We now mark positions with large
overlap and cancel up to four vertices in a group of comparisons.
Three marks contradict the known energy bound on smaller sets.

The first proof gave an unspecified saving, then $39/320$.
A reviewer suggested weighting by actual vertex degrees and
orienting each violating comparison toward a witness of lower
degree at its radius. These changes give $23/200$. Two other
agent reviews checked both this version and the alternative
$39/320$ in §6, including the use of the pinned estimate beyond
the range of its final corollary. Both proofs are subject to
their cited incidence results. No unresolved internal objections
remain. External review is pending.

**Other results.** [Four seeds](notes/four-seeds.md) give rational
recovery of large blocks if radius labels are supplied. Without
labels, [the block obstruction](notes/local-blocks.md) shows
why the equation count alone cannot lower the sampling exponent
in the abstract setting. Under U5 [one list per side](notes/side-lists.md)
works by counting every occurrence of each assigned label. Each
value used has its own polynomial certificate. The [embedding
tests](notes/log-embeddings.md) allow many choices of tests
at each side. Pairing raw axes after sampling defeats the block
test in the multiquadratic example.

**Checks and remaining step.** Four programs passed on Python
3.13 with assertions disabled, including rational radius checks
and both sets of exponent margins. No GPU was needed. Low
transcendence degree does not bound algebraic extension degrees.
The immediate problem is to exploit *redundant equations* in
the marked comparison groups to control finite alternatives
as well as derivatives. Test the $h=2$ case by fixing the free
vertices of nine comparisons and analyzing the common fiber
in the eight marked coordinates. Check whether many further
comparisons exclude spurious solutions uniformly. Ordinary
Bézout counts alone grow exponentially when iterated across
many groups.

## 23 December 2026 · A single link and many local lists

**Release check.** All 16 changed files were byte-identical in
the [GitHub archive](https://github.com/srfahd/erdos-827/tree/789ad0bcbe86e9a2f8c5e9b534248c3afcc4b999).
All five programs passed again on that copy with assertions
disabled. The [form](SUBMISSION.md) reported the daily intake
cap. No new reference was issued. The separate earlier
amendment to hg6sqa had already been sent by email.

**Current result.** [Review guide and reproduction](recovery-review.md).
The [several-list theorem](notes/several-lists.md) under U5 gives
$$
          E_{\mathcal H}\ll_{D,\eta}n^{14/3}+B n^{9/2+\eta}
$$
for triangles that can each choose a vertex with one of its
$B$ lists containing their label. Different vertices can have
completely different parameter tuples. The label can also be
replaced by one other statistic under the stated marking rules.
If all heavy triangles qualify and $B\le n^{1/4-\delta}$ for
fixed $\delta>0$, this crosses exponent four. There is still
no unrestricted improvement from this implication.

**How we got there.** With only one angle known, two parents
could give the same line. We restricted the first two rounds
to stars centered away from the angle vertex, and counted
the subsequent exceptions. A known side was harder since
the opposite vertex is unconstrained. A first proof required
20 disjoint bases at a common unspecified radius. Full degree
at each endpoint shows that **three** suffice. This geometric
step does not use U5. One attempted example with radius five
failed the position test. The replacement uses radius 65 and
passes all determinant and radius tests.

To allow different parameters at each vertex, we first tried
to propagate them to each new vertex. Only the initial link
needs arithmetic data. From then on seven opposite pairs of
the same label contain three disjoint bases. With many lists,
the initial link can be sparse. Choosing extra seeds reduces
the starting degree from a constant times $n^{2/3}$ to
$n^{1/2+\eta}$. Two further rounds recover the lost factor
in the active pair count. This improved the allowed exponent
of $B$ for crossing four from $1/12$ to every fixed number
below $1/4$.

**Review.** Independent agent checks covered the growth,
complex endpoint data, simultaneous specialization, changes
of frame, three-base discriminant and all exponents. The
[Galois argument](notes/galois-labels.md) required a correction
to the degree convention for varieties of mixed dimensions.
We count degrees of all irreducible components, so adding
isolated points costs degree. The removed parts in the
[vertex argument](notes/ordinary-pairs.md) are fixed before
sampling embeddings. The final reviews have no outstanding
mathematical objections under the named assumptions. We did
not independently formalize the results. All five programs
ran on CPU. Experiments check specific assertions, not U5 or
the general theorem.

**Remaining obstruction and next step.** A bounded number
of seeds and two-neighbor steps can expose only boundedly many
vertices in the bipartite point-line incidence graph over a prime
field with nonvertical lines. This limits that rule at degree
$\sqrt{N/2}$. The graph is abstract. We have no general method
to supply even one link with enough bounded-degree descriptions
in a dense family of repeated radii. The orbit argument now
rules out the use of one fixed-degree polynomial obstruction
per pivot in a hypothetical high-energy sequence under U5.
Next test whether *several* vertices and their simultaneous
rank constraints force a bounded algebraic description of a
starting set of pairs, without assuming that any one link
has a dense admissible subgraph.

## 23 December 2026 · Specializing the labels, leaving the points free

**Status.** The [catalogue](https://erdosproblemaday.com/problem/827)
asks for the least threshold $n_k$ and still lists it as open.
[The proof for the labels](label-degree.md) is a new implication
under U5, the uniform genus-five input in [arithmetic.md](arithmetic.md).
It bounds the energy by $O_D(n^{14/3})$ when only the repeatedly
occurring labels have bounded individual degrees. The coordinates
are unrestricted. The full hypothesis allows a common purely
transcendental base and boundedly many further parameters of
arbitrary degrees. A positive scaling is harmless. It gives
$\alpha(P)\gg_D n^{4/15}(\log(2n))^{1/5}$ under the stated
hypotheses, so it crosses exponent four on those inputs.
We do not know that the hypothesis holds in general.

**The failed reconstruction.** One circle through a prescribed
base leaves a free point. Two constraints suffice only after
excluding coincident auxiliary circles. With $(0,0),(4,0),(3,3)$
as seeds and $(3,1)$ as completion, the two relevant labels
are both 20. Both bases allow center $(2,1)$, giving a spurious
whole circle. The true two centers are distinct. The exact
[example and checks](experiments/label_degree.py) also test
pruning and expansion on random abstract systems. Those systems
are not asserted to arise from planar points.

**How the proof changed.** The first approach tried to recover
each point uniquely by doing a second reconstruction. It suffices
to keep bounded lists. The ordered roots on one component
preserve simultaneous zero tests. Recording the ranks of
evaluation rows alone could introduce a rich irreducible curve
after specialization. We instead exclude an irreducible equation
on each small basis using elimination. Counting at an active pair
with different second and third pools costs a fourth root of the
growth ratio. Twelve rounds give $(n/k)^{1/24}$ there, with $k$
the minimum number of completions. Summation over the ranks of
labels still gives the exact energy bound. Two independent
internal reviews checked the specialization and the exponents.

**Independent product estimate.** [A single moving pivot](notes/ratio-motion.md)
improves the exponent at constant density for $|AB|^2/|B|$ from
$23/18$ to $351/274$ by combining disjoint pairing on a base with
a path of duration prescribed by the ratio. An independent
review checked the quartic, the clock term and the failure count.
We clarified that the stationary tree uses capacities before later
wall deletions. The [exact program](experiments/ratio_motion.py)
checks the derivative, the restriction to the line of the pivots
and all seven harmonic inequalities. Large multiplicative doubling
can still absorb this improvement.

**Checks against earlier work.** A new GitHub commit search
for circumradii, 827 and Galois found the five-point projects of
[Ye and Tao](https://github.com/yeezy888/erdos827-lean),
[janm67](https://github.com/janm67/erdos-827-lean) and
[dennisjtaylor](https://github.com/dennisjtaylor/erdos827-n5-le-56).
We checked the stated scope in their READMEs. We have not
replayed these Lean proofs and use no result from them. The
[hyperbola work](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler/commit/e1a584bce4a7122a958d1b8e751ecd66f153a610)
had been considered earlier. We found no proof of the required
general conclusion. We also checked the [project 08 verification
report](https://math.mit.edu/~drew/alpoge-anon-claude/projects/08-uniform-mordell-count/index.html).
We have not independently replayed that project. U5 is an
explicit input. No RunPod GPU was used.

**Next step.** Test whether simultaneous conjugates of highly
repeated labels can lie in low-dimensional algebraic families,
and whether the finite reconstruction works with only one
prescribed angle. An unrestricted obstruction would have to
allow algebraic descriptions whose complexity grows with $n$.

## 23 December 2026 · Adding and multiplying the radii

**Submission.** The form and the confirmation email gave
the same receipt [xu9kjq](SUBMISSION.md). The submission
included the three-pivot package previously blocked by the
daily cap. No duplicate email was needed. All 23 files
changed since the earlier four- and five-list package matched
the public archive, and all six scripts passed there.

**Status.** [New proofs, scope and checks](expansion-review.md).
The [catalogue](https://erdosproblemaday.com/problem/827) still
lists the full question as open. We did not find an answer by
checking for products, multiplicative rank and circumradii on the
web and GitHub. One related use of a unit equation in geometry is
[Schwartz on directions of unit edges](https://arxiv.org/abs/1211.4948).
A prior [internal audit](audit/energia-anclada.md) applied such
equations to parameters of a rectangular hyperbola. Here the
restriction is directly on radii in an arbitrary point set.
We make no claim of established priority. No new external
verdict was visible. All computations ran locally without RunPod.

**From angles to radii.** For a fixed $x,y$, put every other
point in the plane of the two slopes at $x,y$. The ratio of
squared radii becomes a ratio of squared sines. For $L$ prescribed
ratios other than 1 this gives at most
$n^{15/11+o(1)}L^{9/11}$ bases by
[Sharir–Zahl](https://arxiv.org/pdf/1604.07877#page=5).
[Products](products.md) averages the gaps between consecutive
nearby records after scaling by each multiplier in an auxiliary
list. It forces $|AB|^2/|B|\gtrsim n^{23/18}u^{53/18}$
if list $A$ accounts for $u n^3$ records.
[Sums](sums.md) proves the same inequality for $A+B$ by
specializing the variable endpoint at a common complex zero.
That specialization fails for the ratio equation, which
vanishes at $(0,0)$, hence the separate irreducibility check.

**A route for sparse classes.** Trying to constrain a dense list
by equations between four bases suggested using multiplicative
rank. Three disjoint bases suffice. Their three rational radius
functions are algebraically dependent. On any residual curve
where none is constant, two must be multiplicatively independent.
For a common parameter with integral powers, change its sign
of exponent to obtain either three zeros or two poles and a
zero. Both are impossible even at infinity.
[Unit equations](https://arxiv.org/pdf/math/0409604#page=2)
and [weak PFR](https://arxiv.org/pdf/2311.05762#page=2)
give the [cover criterion](cosets.md). The cost of the five-point
conflicts under sampling initially exceeded the budget by $1/15$
with the elementary bound. The previous harmonic theorem
saves $823/131205$ beyond the required exponent. The
conditional threshold is $k^{15/4+o(1)}$ for subpower
multiplicative doubling on the heavy classes. The general
exponent in this project remains $8747/1877$.

**Other routes and objections.** A new
[abstract coloring](notes/grid-colors.md) answers the previous
partition question negatively at the level of counting alone.
It works even for all subfamilies with agreement summed over all
pivots. It need not obey the same incidence estimates for varying
subsets of pivots. A simultaneous anisotropic cut of motion
histories also stalled, since the wall tested at a child depends
on its parent. [Vector collisions](notes/rotated.md) cost
$n^{18/5+o(1)}$ with arbitrary rotations per base. We also
control [relative phases](notes/relative-phase.md) and
[three lists of vectors](notes/vector-lists.md). Symbolic
calculation corrected a derivative at infinity in the last
proof. For lengths alone, two ratios at three fixed pivots
leave two degrees of freedom in the base, so the first endpoint
need not lie on a curve. Four pivots cost three ratios,
giving only a $2/3$ exponent in the corresponding simple
count, below $7/9$. Independent AI adversarial reviews checked
these results, including the probability estimates for the grid
model, both geometric tests for the sum and product proofs, the
bounded-degree constants in the unit equation, and the sample
sizes. No outstanding issue from these checks is known.
External review is still needed.

**Next experiment.** Work with the actual dyadic class, then
the graph on its values of pairs witnessed on a common base at
two nearby pivots. A doubled list of unrestricted values cannot
model that graph. For instance adding one generic pivot creates
quadratically many new radii multiplicatively independent modulo
the old ones, since the functions of this pivot have separate
line poles. Avoid countably many proper algebraic equations.
Padding an arbitrary list with this many independent values
makes its quotient set large without any useful change in
density. Test instead whether dyadic multiplicities and the
actual base labels exclude many distinct differences **and**
ratios on a sparse graph of consecutive ranks. In particular
one wants to charge a pair with a ratio unique on the graph
to a smaller family than all curves for that ratio. A common
gap in the sorted list by itself does not identify a common
difference or ratio.

## 22 December 2026 · Joint three-pivot tail and the limits of counting agreements

**Status.** The [new proofs and checks](triples-review.md) are
partial results. The [form](SUBMISSION.md) reported the daily
intake cap on 22 December, with no new receipt. All three
checks passed on the public archive. The upper exponent in this project is
still $8747/1877$. RunPod was not used. We checked the
[catalogue](https://erdosproblemaday.com/problem/827) and looked
for related GitHub work on pivots, distinct circumradii and
rainbow sets. Hits included [Ranbaixin's construction](https://github.com/Ranbaixin/distinct-circumradii-lower-bound)
and [a note on #831](https://github.com/CraigVG/erdos-831-general-position-circles),
with no complete #827 argument located. This search cannot
establish priority.

**A single endpoint curve controls all three pivots.** The
[exceptional triple lemma](notes/three-exceptions.md) uses the
first endpoint only. At a simple complex point above a pivot,
a square-class obstruction must be tested on that endpoint
curve before any ramification in the curve of pairs. It forces
the location of a pole at the other endpoint. One reflection
can be counted by a circle after fixing a critical value.
Mutual reflections require repeated levels. The
[two-cycle calculation](notes/two-cycle.md) uses the involution
$(v,t)\mapsto(-v,1-t)$ in the image of the second root over a
pivot. An attempted short argument replaced $x(\bar x+\bar y)$
by $\bar x(x+y)$, invalid for noncollinear points. A symmetry
test alone also misses a possible quartic. In the last case
the sum-of-roots identity gives two incompatible limits.
The argument for a fixed pair of equal radii cannot assume a
single rectangular hyperbola for all bases, since that hyperbola
depends on one of the endpoints.

[Joint tail (6)](notes/three-exceptions.md#5-a-joint-tail-over-all-pivot-triples)
counts all combinations of an ordered pivot triple and a
signature on at least $T$ bases at once. At $T=n^{48/149}$ the
bound is $n^{197/149+o(1)}$. Sampling gives the exponent
$125/149-\epsilon$ for bounded multiplicity, including repeated
levels. It still allows equal radii between different triangles.

**Pair consequences.** [Robust pairs](robust-pairs.md) replaces
the earlier argument confined to a third pivot within one cell.
At energy $n^{4.92-o(1)}$ one can take $n^{0.038}$ pivots,
with more than $n^{0.243}$ disjoint witnesses per pair after
arbitrary additional exclusions. The gain uses the second moment
of just the large triple signatures, a width discard before
counting light pairs, and the [Lovász local lemma](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec10-14.pdf#page=3)
to make all the witnesses in one group disjoint. The
[row test](row-masses.md) needs only counts of the largest
multiplicities in each row. It gives exponent $75/19$ at
subpower cost. It loses a little compared with $59/15$ under
the stronger width test. Fixing one of the first three values
in the five-list proof can cause exceptional slices. We charge
$O(B^3)$ total for these, using $B\le L$.

**A failed implication.** Large families of pair agreements
cannot imply small row cost using only the listed combinatorial
constraints. The [block construction](block-colors.md) attains
the present general exponents for both energies and the rainbow
size with proper edge colors, bounded three-pivot signatures and
the separator estimate. It forces row cost and rank width of
order $\sqrt n$ in the normalizations of those tests. Uniform
proper colorings make it possible to condition on the previous
inequalities when testing a candidate rainbow subset. This
construction cannot give a planar lower bound. Even its
equality pattern on any sufficiently large subset is impossible
by the polynomial count in §5.

**Internal checks.** Reviews challenged the pole limits, the
two-cycle exceptional cases, the use of fixed-pivot multiplicity
in a joint count, the packing of the pair witnesses and
independence in both probabilistic arguments. The harmonic
difference in §6 needed an index correction. We fixed it and
checked the maximum by exact fractions. The graph of constraints
for the random coloring now explicitly uses pairs of triples
that share a side **and** a bin. All three scripts in the guide
passed with assertions disabled. The small signed hyperbola
example gives $\Psi=22$ for both classes. Only the class
with $u=39/98$ is above the cutoff at $n=28$.

**Next geometric test.** On $N=\sqrt n$ equal blocks the model
forces $\gg n^{9/2-g}$ equalities through a common pivot with
both endpoint pairs matched. The plane allows at most
$n^{2458/761+o(1)}$ by [§6](block-colors.md#6-a-quantitative-difference-from-the-plane).
The abstract model concentrates these equalities into the same
base pairs at many pivots. For a real set, try to force a
violation at **some** scale under high energy. Specifically,
refine a position partition through degree $n^{2703/8747}$
and slightly beyond. Track off-diagonal coincidences surviving
each refinement. Cauchy alone pays a diagonal of order $n^3$
even when the predicted off-diagonal count is smaller.
A useful lower bound here would need information on how the
same pair of bases recurs across different pivots, beyond the
moment and separator tests in the model.

**Separate unreviewed route.** For a pivot $x$ and base $e$
let $o_e(x)$ be the center, and attach a unit complex number
$u_e$ to each base independently of the pivot. Consider the
vectors $(o_e(x)-x)/u_e$. A candidate vector estimate came
from the observation that any two bases give the same vector
at boundedly many pivots. Write $L_e$ for affine interpolation
of complex conjugation at $a,b$, $D_e(X)=(X-a)(X-b)$ and
$\gamma_e$ for the slope of $L_e$. Then
$(\bar x-L_e(x))/D_e(x)=\gamma_e/(o_e(x)-x)$.
Vector equality gives an equation $\bar x=F(x)$ with $F$
rational of degree at most three. Composing with its conjugate
excludes more than ten solutions except in the Möbius case,
where a line or circle is possible. Investigate partitioning
$(a,b,u_e)$ in dimension five. The fiber at a prescribed
$(x,z)$ is given by $|a-x-u_e z|^2=|b-x-u_e z|^2=|z|^2$.
A potential bound for the vector energy is $n^{11/3+o(1)}$.
It requires a dimension-drop argument on walls. Even a proof
would still need a means of keeping the directional diversity
small across many pivots with the same choices of $u_e$.
No vector estimate is used in the proofs above.

## 22 December 2026 · What changes with five pivots

**Status.** The [new local bounds and conditional application](lists-review.md)
were submitted as [ubny7t](SUBMISSION.md) on 22 December 2026.
The form and confirmation email agree. No verdict yet. These
results postdate the email about curves. The rank hypothesis
remains unproved for arbitrary point sets. The unrestricted exponent in this project remains
$8747/1877$. No new RunPod resource was used.

**Why four pivots stop short.** The proposed short-cycle test
with one radius fixed and repeated entries at two other pivots
can occur even in a full grid. [Four columns](notes/four-columns.md)
realizes any finite pattern of distinct rows on disjoint bases,
including all $m^4$ rows, in general position and inside a single
consecutive block of the ordered global radius list.
The divided-difference check uses unequal limiting parameters
and tests two distinct complete bases as well.

**The fifth pivot.** For arbitrary pivots and lists of size at
most $m$, [five columns](five-columns.md) bounds the number of
admissible bases by $m^{39/11+o(1)}$. Along a rational fiber,
the signed Jacobian minors for three entries give independent
functions, even for the worst choice of pivots. On the regular
part a point, slope and second derivative determine boundedly
many bases. This gives bounded repetition in the incidence
theorem of [Sharir and Zahl](https://arxiv.org/pdf/1604.07877#page=5).
[Two fixed entries](notes/three-levels.md) give the complementary
$O(m^{12/7})$ estimate on three lists. The degrees four and
three of two restrictions to the center parameters are coprime.
This lets one use two different limits to exclude a local
additive identity.

**Internal review.** Reviewers checked the two transformations,
the sign and pole calculations, the singular cases and the
incidence hypotheses. An objection to the unequal-list estimate
was valid. The [published Solymosi–Zahl theorem](https://www.sciencedirect.com/science/article/abs/pii/S009731652300081X)
has a linear term in the longest list that is absent in the
[preprint](https://arxiv.org/pdf/2211.13294#page=2).
We now count actual bases directly by four-entry finiteness
when that list is long. This correction was checked again.
The [coordinatewise formulation](https://arxiv.org/pdf/1504.05012#page=8)
of the additive alternative has been specified.
A separate review of [parameter degree](notes/parameter-degree.md)
checked the singular-parameter argument. The rank-seven test
there is restricted to marks on one piece after cutting.

**Rank widths.** [The conditional result](rank-width.md) now
uses four and five pivots. The first calculation using three
and five gave $63/16$. Four and five improve it to $59/15$ for
subpower widths. The older combination still wins for
$V>n^{2/57}$. Both and the costs of overlaps were checked
independently. The normalized sums in the full-list example
with 108 signed hyperbola points were $15581567/53782704$
in numerical order and $463/26891352$ using separate orders.
This illustrates the allowed reordering only. These finite
values give no general variation bound.

**Next test.** Write $u=n^{-c}$ for the class density in the
rank proof. If $\mathcal E\ge n^{19/4-o(1)}$, a dyadic class
has $L\le n^{5/4-2c+o(1)}$ with $0\le c\le1/4+o(1)$.
Equations (5) and (6) there force, under every allowed pivot
partition and choice of permutations,
$$
 \log_n V\ge \max\{c/3,(5/4-5c)/28\}-o(1).
$$
The minimum occurs at $c=15/172$. For each cell with these
pivots form the hypergraph on pivot and radius labels in which
each base links all its records in that cell. Condition (1)
is exactly an ordering cost for these hyperedges with a
separate permutation in each pivot part. Test whether high
minimum cost forces expansion of the bipartite graphs obtained
from pairs of parts, and whether such expansion is compatible
with the large agreement classes in the next log entry.
The general polynomial partition bound on $V$ is too large.

## 22 December 2026 · A sharp obstruction for one close pair

The [curve and pivot amendment](curve-pivots-review.md) was
[emailed for joint review with hg6sqa](SUBMISSION.md) after the
form reached its daily intake cap. The following diagnostic
postdates that email.

**Test of the proposed shortcut.** The [conic grid](notes/conic-grid.md)
realizes $m^2$ isolated bases, on the products of just $m$
nonsingular conics, at a single pair of consecutive radii with
arbitrarily close pivots. It uses $2m^2+2$ points in general
position. Thus even if we restrict to consecutive ranks,
we cannot replace the quadratic allowance by a smaller order
as a uniform bound on isolated bases for each signature.
This example only gives order $n$ records at the specified
pivot pair. It does not refute an aggregate excess bound.
The [new check](experiments/curve_pivots.py) verifies the
two partial Jacobians, transversality and the leading
concyclicity determinant. Internal review checked the two
complete bases case and the diagonal products.

**What an obstruction at exponent four would require.** The
following counting observation directs the next experiment
toward many pivot pairs simultaneously. Assume along a sequence
that for a fixed $\delta>0$ the energy is at least
$n^{19/4+2\delta}$. A dyadic multiplicity class of $L$ radii
accounts for $u n^3$ pivoted triangles and satisfies
$$
      L\ll u^2 n^{5/4-\delta},\qquad u\gg n^{-1/4+\delta}.
$$
Indeed the class has energy at least $n^{19/4+\delta}$ for
large $n$, at most a constant times $u^2 n^6/L$, and also at
most $O(u n^5)$ by the two-circle rule. Discard pivot and radius
groups of size less than $u n^2/(10L)$, losing at most one tenth
of the incidences.

Use any [pivot partition as in P2 §1](paired-pivots.md) with
$h=n^{\delta/4}/u$. For each base and cell let $p$ count retained
pivots. Cells with $p<n^{\delta/6}$ cost $O(u n^{3-\delta/12})$
incidences in all. For each of the others form all ordered pairs
of distinct retained pivots with different radii. Call a pair
light for its base when its two entries have multiplicity at most
$U=\lceil n^\delta u^{-3/2}\rceil$ across bases. Weight each such
pair by $1/p$. In a dyadic range of $p$ let $A$ be the resulting
light weight. The last rank calculation of P2 §1 applies to any
selected pairs with this cap and gives
$$
 A^2\ll n^{7/2}\sqrt h L^2 U,\qquad
 A/(un^3)\ll n^{-7\delta/16}.
$$
In particular even after summing the logarithmically many ranges,
all but $o(un^3)$ incidences belong to base and cell groups with
light fraction at most $n^{-\delta/3}$ among their $p^2$
ordered choices. There are at least $p/2$ distinct entries in
each such group. Take one representative of each. The fraction
of light pairs increases by at most a constant factor. A random
subset of $\lfloor n^{\delta/8}\rfloor$ representatives has
expected number of light pairs $O(n^{\delta/4-\delta/3})=o(1)$.

Thus a positive fraction of the list incidences belong to groups
in which one base admits a set of $\lfloor n^{\delta/8}\rfloor$
pivots with **every** pair of entries distinct and repeated on
more than $n^\delta u^{-3/2}$ bases. The other bases can change
with the pivot pair. All the indicated pivot and radius groups
are large by the first deletion. This argument assumes neither
a dense list nor bounded multiplicity at a single pivot.

**A test for near saturation of the current bound.** One can
separate agreements at exactly two pivots from those at more
pivots in the same cell if the energy is at least $n^{6-1.08}$.
This tests a smaller improvement than exponent four. Repeat the
argument above with the following parameters, allowing subpower
losses from the dyadic range.
$$
 u\ge n^{-0.08-o(1)},\qquad L\le u^2n^{1.08+o(1)}.
$$

Before choosing the cell size we can improve the estimate of
$u$ to $u\ge n^{-0.033}$. Use [the harmonic threshold proof](harmonic-threshold.md)
§§2–3 restricted to the dyadic class, with $d=0.3176$,
$A_0=280/761$, $B_0=726/761$ and $W=n^{4-4d}$. Its energy satisfies
$$
 E_{\rm class}\lesssim n^{4+2d}+n^{1+3d}
 \left(u n^3+n^{7/2-2d}+W+n^{A_0} W^{B_0} n^{-35d/2283}\right).
$$
Indeed, the position-wall losses cost the first term. In
the squared groups shared endpoints cost $O(u n^3)$ as each
selected triangle gives boundedly many. The ordinary comparison
count before balancing the parameters is the last term in
parentheses. The motion argument is unchanged with $S=n^{d/3}$
since $4-19d/3>980/503$ and $4-4d<8(1-d/3)$ in the padding
test. Overlapping intervals already fit this term by
$B_0>35/2283$.

Here are the changes to [proper factors, §§1,4](proper-factors.md).
In the line case, after relabeling as in §1 there, the base
$ab$ fixes $c$ up to three choices since $|b-c|=|b-a|$.
Then $d'$ is the reflection of $b$ in $ac$ (writing $d'$
for the last endpoint). Charge the selected triangle $xab$.
For components with more than $10\sqrt n$ points, the sum of
populations is $O(n)$ by §4, so there are $O(\sqrt n)$ distinct
such components. At a counted incidence such a component contains
a whole base $ab$ and the pivot $x$. For each component and base, §4 allows $O(1)$ partner
bases. The number of selected $xab$ on the rich components,
counted with repetitions, is $O(u n^3+n)$ since each pair
of components shares only $O(1)$ triples by Bézout. The
remaining terms of §4 give $O(n^{7/2-2d}+W)$. All these charges
use the symmetry between the two bases in the selected class.

In the resulting energy bound every exponent other than the one
with $u$ is strictly less than $4.92$. The ordinary term has
margin $103/1426875$. Since $4+3d=4.9528$ and
$E_{\rm class}\ge n^{4.92-o(1)}$, the improved estimate on
$u$ follows.

Now put
$$
 h=n^{0.024}/u,\quad U=\lceil n^{0.28}u^{-3/2}\rceil .
$$
Keep the same pivot and radius deletion and restrict to $p\ge
n^{0.0238}$. The small groups lose $o(un^3)$ incidences. In the
last rank estimate $A/(un^3)\le n^{-0.024+o(1)}$ for each
range.

For any pivot $x$ and base $e$ flag the incidence if there is
some other pivot $y$ in the same cell such that at least $U/2$
bases $f$ agree with $e$ at $x,y$ and also at some third pivot
in that cell. The third pivot may depend on $f$. There are
$O(nh^2)$ ordered triples of pivots in common cells. By the
[three-pivot second moment](three-pivot-refinement.md) the
number of flags, divided by $un^3$, is at most
$$
 \frac{n^{1+24/11+o(1)}h^2}{U u n^3}
 \le n^{2/11+0.048-0.28+o(1)}u^{-3/2}
 \le n^{-3/4400+o(1)}.
$$
Here $2/11+0.048-0.28+0.0495=-3/4400$.

By Markov, outside groups carrying $o(un^3)$ incidences, at
most a tenth of the $p$ pivot choices are flagged and the
light fraction among ordered choices is at most $n^{-0.0238}$.
Choose one unflagged pivot per available distinct radius. This
retains at least $0.45p$ choices. Their graph of light pairs
has at most $p^2 n^{-0.0238}$ edges. A graph with $V$ vertices
and $E$ edges has an independent set of size $V^2/(V+2E)$
or more, by taking vertices preceding all their neighbors in
a random order and applying Cauchy–Schwarz. Thus we can choose
$r=\lfloor n^{0.0237}\rfloor$ representatives avoiding light
pairs. Each pair has at least $U/2$ bases agreeing with $e$
at precisely that pair within the whole cell. Indeed the pair
is heavy and its first incidence is unflagged.

One can take $\lfloor U/(100 r^2)\rfloor$ such bases per pair
with **all endpoints distinct across all choices**, avoiding
$e$ and the whole pivot cell. Choose greedily. At any step
at most $2+O(h)+U/100$ points are forbidden, as we use
unordered pivot pairs. Each point rules out at most two
candidate bases at the first pivot and prescribed radius.
This is sufficient since $h=o(U)$.

**Next step.** The conclusion is weighted by the number of
retained row incidences. Use it simultaneously for many different
initial bases $e$ in the same cell. The disjointness argument for
one $e$ does not pay for disjoint choices over many $e$.
Study the graph on bases that joins $e$ to its witnesses on
each pivot pair. Each such graph before exclusions is a union
of complete graphs, and all graphs involving a fixed pivot
refine its partition into radius classes. A useful next test is
whether this reuse forces more than $n^{24/11+o(1)}$ agreements
on some triple of rows or a dense family of equalities involving
several different bases and fewer free endpoints.

## 22 December 2026 · Better selection on curves and at two pivots

[Guide and dependencies](curve-pivots-review.md) · [Threshold on curves](curve-threshold.md) · [Pencil](algebraic-tail.md) · [Exterior pivots](exterior-tail.md) · [Simultaneous selection](two-pivot-refinement.md) · [Checks](experiments/curve_pivots.py)

**State.** For points on any real algebraic curve of fixed degree
the proposed threshold exponent is now $140/47<3$. On arbitrary
inputs the two-pivot selection exponent rises from $8429/21780$
to $152527/393615$. The proposed unrestricted threshold bound
$k^{8747/1877+o(1)}$ is unchanged. The earlier finite calculation
at seven points does not give a recurrence for the general case.

**Algebraic route.** Separating the two isotropic coordinates and
using a pencil through the first pivot reduced dependent pairs
to bounded exceptions and the opposite-pivot hyperbola case.
A first count projected the exceptional fibers to algebraic
curves in a plane. With arbitrary pivots and a single bounded
degree support for endpoints, it gave $n^{30/11+o(1)}$ via
the harmonic estimate. A stronger argument follows one endpoint
to an isotropic zero. The apparent escape of the other endpoint
to infinity constrains the pivot via the next term of a Laurent
expansion. This leaves only $O_D(n)$ pivot pairs per component
product with a dominant exceptional fiber. The two-circle rule
then suffices. For a union of $m$ curves the resulting bound
$B_A(C_D m^2)\ll_D n m |A|$ includes both pivots anywhere
in $P$.

**Changing the comparison scale.** In [close triples](close.md)
the term for a four-dimensional family drops from $M^{9/4}$
to $M^{56/25}$ by the [harmonic estimate](harmonic-incidence.md).
The other terms still fit at $M=n^{75/56}$. The first obstacle
to transferring this to selection was the $O(n^3)$ bound on
conflicts along a common side. On a short graph arc the directed
chord differences have consistent sign and magnitude below
$\pi/2$, eliminating such conflicts. Comparisons at a single
pivot over all pivot positions on the curve cost $O_D(n^{7/2})$
by a coarser one-dimensional partition.

**Arbitrary points.** Simply changing the first-moment input
of [the recursion](paired-pivots.md) to the sharper motion bound
would be unjustified. Its positions must be shared with the
endpoint tree and that tree can have many points on its walls.
We separate these cases. Consecutive pieces on a wall have small
disk splitting counts, permitting subdivisions with $L^{4/3}$
and $L^{8/3}$ parts in opposite roles. For the other cases
we reuse the initial positions in the motion tree. Much smaller
steps in the initial levels pay for the obstruction crossings
in the remaining levels. The last step of the original motion
argument by itself would miss this cost.

**Checks and scope.** Internal adversarial review covered the
monodromy input, the three conflict sizes, the pencil and pole
cases, the wall count and the uniform motion steps. We grouped
curves by exact degree and rounded the motion steps to powers
of two. No objection remained in these checks. Exact computation
gave margins $86249962561/2968140502800$ and $13111/472338$
for the early and wall cases, and 6,840 chord tests passed.
A GPU was unnecessary. The earlier [catalogue](https://erdosproblemaday.com/problem/827)
and [community repository](https://github.com/teorth/erdosproblems)
checks were supplemented by a GitHub search for circumradius
submissions, including the [formal-conjectures discussion](https://github.com/google-deepmind/formal-conjectures/issues/9178).
We did not identify a full proof. The external status is
separate from the internal reviews.

**Remaining obstruction and next experiment.** In a union of
$m$ curves, the isolated solutions still cost a constant per
component product per signature. Summing over $m^2$ products
loses $m^{1/5}$ in rainbow selection via the two-pivot criterion.
For arbitrary points, the new moment is also too large by itself.
Its off-diagonal exponent $Z>4$ means even a unit charge per
record can be cheaper. The close-pivot rank argument below
suggests restricting the second moment to pairs of pivots in
common small cells and unequal entries, measuring the excess
above a fixed cutoff before introducing further endpoint cuts.
The terms from identical bases in P2 (6) currently reintroduce
the whole diagonal. A concrete next test is to count the loss
of distinct-base pairs under a single endpoint subdivision,
conditioning on the two prescribed radii, and compare it with
the actual pivot-cell population. It must handle signatures
supported on many isolated products.

## 22 December 2026 · A test using four close pivots

**Scope.** This diagnostic concerns a dense list of radii. It
does not assume that a near-extremal energy is witnessed by
such a list. This note was written after the [hg6sqa submission](SUBMISSION.md).
The submitted results do not depend on this test.

Suppose a list of $L=n^{\gamma+o(1)}$ radii with
$\gamma=9385/8747$ accounts for $u n^3$ incidences of a pivot
and an unordered base, where $u=n^{-o(1)}$. There are four
distinct pivots, a fixed first radius and at least
$n^{2-\gamma-o(1)}$ bases giving this radius at the first pivot
and giving three more radii in a single interval of at most
$n^{\gamma-1/2+o(1)}$ consecutive list positions at the others.

Indeed use [the partition in §1](paired-pivots.md) with
$h=\lceil C/u\rceil$. For each base remove cells with fewer
than four incidences on the list, losing $O(n^3/h)$ incidences
overall. For the others the sum of rank widths (last rank minus
first rank) over cells and bases is $O(n^2 L\sqrt{n/h})$ by
summing over the separators. Cells of width exceeding
$C'L\sqrt{h/n}/u$ therefore cost $O(n^3u/C')$ incidences by
capacity. Take $C,C'$ large in this order. For each surviving
incidence choose three other eligible list pivots in the same
cell. Pigeonhole the ordered four pivots and first radius among
$O(nh^3L)$ choices. The first pivot and base determine the
incidence. The fixed rank of the first radius, enlarged in
both directions by the width threshold, supplies the common
interval.

By [four-entry finiteness](pivot-signatures.md), there are at
least $n^{2-\gamma-o(1)}$ distinct triples in the resulting
product of three lists of size $N\le n^{\gamma-1/2+o(1)}$.
A potential shortcut would be to use the
[proximity estimate for Elekes–Szabó](https://arxiv.org/abs/2211.13294).
There are two problems with this. Even a hypothetical
$O(N^{12/7})$ upper bound would have exponent about $0.98218$
here, above $2-\gamma\approx0.92706$. A contradiction by this
route would need an exponent below $5406/3341$ in $N$.
More fundamentally the
three remaining entries need not lie on a surface. Drop
membership of the endpoints in $P$ but keep general position
with the four pivots. For fixed first radius this real family
of ordered bases, if nonempty, has dimension three. Choose
the center on a circle about the first pivot and the two
endpoints independently on the resulting circle, subject only
to open exclusions. The center is recovered uniquely. The map
to the other three radii has finite fibers by the same four-entry
lemma. By the semialgebraic dimension theorem the image has
interior. A surface constraint would therefore have to exploit
additional information from the finite input.

**Next step.** Try to use the common pool of endpoints across
the rank intervals. At any one pivot and radius each endpoint
occurs at most twice, a restriction lost by treating the
three-dimensional images separately. The [two-pivot criterion](paired-pivots.md)
remains a sufficient target for exponent four.

## 22 December 2026 · Simultaneous equalities at two or more pivots

**Status.** See the [proof guide](pivots-review.md).
The general question remains open. A sufficient condition for
the fourth power and unconditional results on a weaker selection
problem were submitted as [hg6sqa](SUBMISSION.md). The previous general
proposal $8747/1877$ in [96cmmz](SUBMISSION.md) is unchanged.
The latest relevant email check found confirmation of receipt,
with no external verdict for that submission.

**Publication.** The eight changed files at [ccd66b6](https://github.com/srfahd/erdos-827/tree/ccd66b6a6533bb16caa742920da46d3dc67a2e30)
were verified against the public archive. Both tests passed on
that copy. The form recovered after the initial quota error.
The website and the confirmation email acknowledged [hg6sqa](SUBMISSION.md).
The external verdict is pending.

**Approaches that did not close the gap.** We tried to extend
the parameter-space idea of [Chan and Zheng, §3](https://arxiv.org/pdf/2612.08300#page=7).
A curve sweeping tangencies over a moving position visits too
many parameter cells in the proposed extension to sextics.
The attempted saving in the last jet order is lost to duplicate
visits. Concatenating motions in the earlier one-sided failure
argument runs into the [order obstruction](notes/packets.md).
For the [disk test](trace-candidates.md), a comparison with one
pivot contributes nothing to higher factorial moments. These
are limitations of the arguments tested here.

**New method.** Use two columns of the triangle table, indexed
by bases, and count pivots where the columns agree. In the
[first proof](paired-pivots.md) group nearby pivots and bound
changes of rank on each column. Every excess occurrence beyond
$U$ for an ordered pair of different radii is charged at most
once in a given list. If the total excess is $O(n^3)$ for some
constant $U$, this gives $\alpha(P)\gg n^{1/4}$.

For the unconditional selection bound we first obtained an
exponent about $0.3753$ by interpolating incidence bounds.
Partitioning endpoints increased it to about $0.3822$. The
final iteration alternates two uses of Cauchy–Schwarz, first
on pivots and then on endpoint pairs. It gives a subset of size
at least $n^{8429/21780-o(1)}$ with no repeat on two rows.
The terminal estimate uses the eight-mark cut of
[harmonic incidence, §2](harmonic-incidence.md).
The two-row conclusion permits agreements on a single row.

For three fixed rows an initial endpoint-curve argument gave
a second moment exponent $20/9$. One claimed cancellation
test was incomplete when just two radicands varied. With the
third class trivial the product term forces the two other
classes to agree. The [corrected proof](pivot-signatures.md)
also exhibits unbounded multiplicity for a single triple by a
Taylor certificate. A [second incidence count](three-pivot-refinement.md)
using two conics in the dual plane gave $11/5$. Separating
bases with both endpoints on populated curves from the rest
then gave $24/11$. The result holds for every fixed triple.

**Checks.** Internal adversarial readers checked the wall cuts,
the terminal bound, the tangent argument, the two moving classes
after correction and the final exponents. No open objections
remain from these checks. This is AI review. The programs in
the guide use exact rational arithmetic and do not establish
the asymptotic incidence estimates. No RunPod resources were
used in this stage. We found no matching solution in the
catalogue and GitHub checks. The [special case on a rectangular
hyperbola](https://github.com/google-deepmind/formal-conjectures/issues/9178)
does not address the full question.

**Next step.** For each base consider the graph on its eligible
pivots joining two when their entries differ and the base was
omitted at that row pair in the proof of Theorem 1. Only omitted
edges inside the pivot cells used for the current radius list
enter the loss. Prove a bound for the sum of those local
omissions at the needed scales, or find a configuration forcing
them after every choice of representatives. The second moment
bound on the entire input cannot give this directly. Even the
desired $O(n^3)$ aggregate for the full input would yield the
fourth power, leaving a separate problem to determine the sharp
order of $n_k$.

## 22 December 2026 · Testing nearby circumdisks after 96cmmz

**Status.** The new [test by disk traces](trace-candidates.md)
explains a limitation of a possible improvement. It does not
change the estimate submitted in [96cmmz](SUBMISSION.md).
The external review of that estimate is pending. The diagnostic
and two programs were added after the pinned submission.

**Attempt.** For a fixed pivot and radius, order the times at which
other points touch the rotating disk, then group consecutive
times. In the same group the two disks agree on almost the whole
input. First count the ordered choices of the two bases that
permit such disks with **any** crossing, and only afterwards
try to impose an input pivot. Two edges of an arrangement of
planes are on a common cell after sampling. The
[sum of squared cell complexities in dimension three](https://www.csun.edu/~ctoth/Handbook/chap28.pdf#page=11)
bounds the candidate count by $O(n^3(h+1))$ for up to $h$
exceptional points outside the bases.

**Why this fails.** This estimate is sharp for every input. An
initial rotation argument assumed distinct encounter times.
Changing the radius slightly before starting the rotation avoids
simultaneous events and gives the lower bound even at $h=0$.
There are already this many candidates on a set with no ties.
Conversely a single comparison can have all $n-4$ possible
pivots, each the only exceptional point for its own pair of
disks. Multiplicity alone or closeness of traces alone therefore
fails to single out the configurations with many repeated radii.
The necessary common feature is that the very same labels must
work for many different comparisons.

**Checks.** With assertions disabled, the twelve-point example
certifies 1,623 ordered candidates even at zero exceptions.
A rational example gives four prescribed repetitions among
1,140 triples. An independent interval calculation gives twenty
pivots for one pair of bases and exactly twenty repeated
radius classes among 2,024 triples. The first example provides
lower certificates for the finite counts. None of the scripts
proves an asymptotic estimate. Two adversarial readers checked
the arguments, including the final smoothness condition in §3,
with no open objections.

```sh
python3 -B -O experiments/trace_candidates.py
python3 -B -O experiments/all_pivots.py
```

**Next step.** Count $r_Q(h)$ only on the common input as in
[§4](trace-candidates.md#4-what-the-test-loses). With
$h=\lceil n^{1/4+\epsilon}\rceil$, a sufficient target is
$\sum_Q r_Q(h)\ll n^{3+\epsilon-\delta}$ for some fixed
$0<\delta<\epsilon<1/4$. The group bound would then give
$\sum_{x,R}m_{x,R}^2\ll n^{15/4-\delta}$, enough for an upper
exponent below four. A test to try first is to count the
coincidences **between different base comparisons through the
same pivot and radius**. For several disjoint bases at such a
pivot, all pairwise comparisons hold. A bound for these simultaneous
equalities must use the original set of pivots. Allowing a different
external point per comparison loses precisely that constraint.

## 22 December 2026 · Shared marks, harmonic numbers and elimination of a vertex

**Submitted.** The form and email confirmed receipt of
[96cmmz](SUBMISSION.md) for review. The five links point to
[revision 4bb2956](https://github.com/srfahd/erdos-827/tree/4bb2956e47a2eb025d1e595a96f832fe51fec1f1).
All 11 changed files matched the public archive and all three
commands passed from that copy. The receipt gives no verdict.

**Status.** [Erdős 827](https://erdosproblemaday.com/problem/827)
asks for the least size $n_k$ that guarantees a rainbow $k$-subset
in the real plane with no three collinear and no four concyclic.
It remains open. The [new proof for review](harmonic-review.md)
gives the proposed unrestricted upper exponent $8747/1877$
instead of the [earlier](seven-jet-threshold.md) $2785/593$.
It also gives $h(n)\ge n^{9385/8747-o(1)}$ for
[831](https://erdosproblemaday.com/problem/831). These arguments
do not assume any extension of the $f(7)=24$ computation.

**Geometry.** Earlier work compared derivatives on entire arcs.
At high orders the use of two unrelated near centers led to
a difficult transition between scales. Restrict attention to
the finite set of marked abscissae, including them in a binary
tree with the gaps. A depth together with a shared mark identifies
one common separator. Repeating this construction for the nearest
candidates after adjoining preceding separators produces
[comparison at every fixed order](marked-jets.md). A single
color per path controls even the wall outcomes of all polynomial
partitions on that path. With the Wronskian argument for the last
order, the [consecutive-order recursion](harmonic-incidence.md)
now gives $r^{280/761}w^{726/761}$ up to subpower factors in
the range used for the sextics.

**Failed shortcuts and repairs.** A first treatment of proper
factors miscounted the bidegree of the comparison as $(3,3)$.
It can be $(4,4)$, so one must treat a pair of $(2,2)$ factors.
The [corrected argument](proper-factors.md) uses Hermitian
interpolation on the four-by-four grid of anchor coordinates
and separates two zero patterns. One of them allows unequal
base lengths. The symbolic examples test both patterns. For
the upper bound on the number of lifts per chamber we use the
algebraic closures of the rational jets and
[Guth, Theorem 0.3](https://arxiv.org/pdf/1410.8871#page=2).
For the coefficient dimension we use the universal parameter
family, since the finite input alone offers no uniform bound
on degree of its own closure.

**Two routes.** A single position partition in
[§5](harmonic-threshold.md#5-a-shorter-route-to-a-slightly-weaker-exponent)
already gives $968/207$. The stronger route also uses the position
and motion estimates in [N §§2–5](nested.md), before the old
incidence estimate. Its losses are absorbed by the positive
exponents $328/761$ and $86/761$.

**Another direction.** In a single radius class, a heavy vertex
can dominate the overlap count. [Eliminating that vertex](star-rank.md)
with four triangles and choosing different thresholds at different
vertices gives a motion dimension bound $n^{1/8+\epsilon}$ on
almost all labels near exponent four. This bounds transcendence
degree but still allows algebraic configurations of unrestricted
height. We have not deduced the existence of two distance
lists with bounded additive doubling from the motion bound.

**Literature check.** The current catalogue, [community database](https://github.com/teorth/erdosproblems)
and GitHub searches for 827 and 831 did not produce a solution
of the full problem. The [hyperbola case](https://github.com/google-deepmind/formal-conjectures/issues/9178)
has extra hypotheses. [Chan and Zheng](https://arxiv.org/abs/2612.08300)
obtain stronger cutting estimates for circles and parabolas.
Their hypotheses do not cover the sextics. The
[reported quantitative bound on three-rich unit circles](https://erdosproblems.ai/wiki/library/discrete_geometry/heugh_2026_quantitative_bound_three_rich_unit_circles)
for 104 does not supply a fixed power saving. No claim about its
verification is needed for either proof.

**Checks.** The [reproduction commands](harmonic-review.md#reproduction)
test finite instances by exact arithmetic, including 676,700
separator choices, two possible patterns of factorization and
35 cancellations with nonzero surviving endpoint blocks. The
experiments do not certify the analytic or asymptotic arguments.
Only local CPU checks were needed. Separate adversarial reviews
covered the comparison, the induction on orders, the proper
factors, both routes to the exponent and the elimination lemma.
We adjusted the palette bound at an empty mark list, clarified
the allowable index range and the treatment of discarded anchors,
and updated the scope of the rank conclusion. No internal
mathematical objection remains open. External review of the
compactness argument is especially desirable.

**Next step.** For a partition of degree $D=n^d$ the sweep costs
$D^3$ per pivot and radius. With the present selection step,
crossing four needs $d<1/4$. At that scale the available upper
budget $W=n^4/D^4$ for matched quadruples already exceeds $n^3$.
A bound carrying an additive $W$ cannot suffice on its own.
Separate the comparisons with **exactly one** admissible pivot
from those with many, and try to sum the former across distinct
pivot choices using equality of the original radii. The first
test is to bound the number of matched quadruples with any
admissible pivot at $D=n^{1/4}$, excluding the four anchor
singularities. This is a limitation of the estimate. The true
number of incidences might be much smaller.

## 22 December 2026 · Sparse reconstruction and two fixed points

**Submitted.** The form and email confirmed entry of
[58mf63](SUBMISSION.md) into the queue for external review. The
five links point to [revision 2494ecd](https://github.com/srfahd/erdos-827/tree/2494ecd0d2b1ac998e59012164df66f3327634b0).
All 14 changed files matched the public archive. The five
reproduction commands passed from that archive. The receipt
contains no verdict.

**Status.** The sharp threshold in [problem 827](https://erdosproblemaday.com/problem/827)
remains open. The unrestricted exponent proposed in [vuetra](SUBMISSION.md)
is unchanged at $2785/593$. The new results describe hypothetical
obstructions to crossing four and prove a bound below four with
an additional assumption. No RunPod resources were used for this work.

**New reductions.** For $\alpha(P)\le n^{1/4+\delta}$, almost all
points can be [reconstructed](sample-trees.md) by fixed rational
functions of boundedly many points from a single sample of size
$n^{1/6+\epsilon}$. The sample does not include radius values.
This uses the [center sweep](center-sweep.md), [many-radii.md §1](many-radii.md)
and [weighted incidences](incidences.md), independent of the
proposed fourth derivative estimate. We had to handle partner lists
with large indegrees and false intermediate circle intersections
over the complex numbers. Counting only actual input points in a
child tree would not justify rational reconstruction. The inverse
sampling exponent approaches $2(15/4)/9=5/6$ in the overlap recurrence.

[Small algebraic models](small-models.md) transfer this to all
$n\ge k^{4-\delta}$ via a uniform sample inside a random subset of
size $\min(n,k^4)$. A rainbow sample of size at most $k^{2/3+\epsilon}$
suffices to recover all but a power-saving fraction of a bad set.
The recovered labels have a realization with identical radius ties and
algebraic integer coordinates. The common field degree and logarithmic
heights are bounded by $\exp(k^{2/3+\epsilon})$. We use critical
point equations to bound the joint field degree even at a nonisolated
zero. These bounds are far too large to substitute in the
[divisor estimate](number-field-angles.md).

**A tractable class.** [The two-pin theorem](two-pins.md) uses
bounded-rank generalized arithmetic progressions of polynomial
width for the two squared-distance sets. Bounded doubling of both
sets implies this by [Green and Ruzsa, Theorem 1.1](https://arxiv.org/pdf/math/0505198#page=2).
A sign-preserving specialization reduces the problem to many
quadratic extensions of one field. An initial count of reflections
on rectangular hyperbolas by Bézout gave $O(n^{5/2})$ exceptional
triangles. Factoring the same conic over a field fixed by two
vertices improves it to $n^{2+o(1)}$. This gives $E'\le n^{3+o(1)}$
and the restricted threshold $O(k^3/\log(2k))$.

**Routes that stalled.** In the three-dimensional space of
circle centers and squared radius minus squared center norm,
an input point specifies a plane. Using $O(s^3)$ cells crossed
by $O(n/s)$ planes each and charging a fixed radius to $O(s^2)$
cells gives $s^2s^3(n/s)^5=n^5$ by Cauchy–Schwarz. This does
not save a power. A different approach was to remove dependencies
coming from comparison cycles and shared side lengths. The
[rigid product](rigid-product.md) still has 720 extra dependencies.
It does not refute an asymptotic rank bound with larger losses.

**References checked again.** The earlier [survey of prior work](PRIOR-ART.md)
lists the starting bounds. The [hyperbola submission](https://github.com/google-deepmind/formal-conjectures/issues/9178)
addresses a special case, and the [related radius-count discussion](https://github.com/CGandGameEngineLearner/goldbach-proofs/issues/7871)
is for problem 831. We found no verified general solution there.

**Additional results and checks.** A [second factorization](pin-multiplicity.md)
at the chord midpoint gives $\max_R m_R\le n^{1+o(1)}$ in the
two-pin class. A factor $d$ was missing when clearing the
denominator in §4. The corrected identity is $Qu^2d/4=d(a-bd)$.
It was checked by a separate reviewer and is covered in
[the exact tests](experiments/two_pins.py). The review of the
tree proof led to explicit nonvanishing domains, independence of
all position–point indicators and clarification of the common
coordinate choice for the four pairs of centers.

**Separation.** The [reciprocal examples](harmonic.md) rule out
the inference from rational reconstruction alone to the
two-distance condition, even for one pin, integer points and
bounded populations on each fixed-degree curve. The binary
example uses central binomial coefficients to control overlaps.
The examples are rainbow, so they leave open the effect of many
actual radius equalities. See [the review guide](sparse-review.md)
for dependencies and the five reproducible checks.

**Next step.** For two successful descriptions with disjoint
leaf labels, use the common reconstructed root to obtain
equations in the leaf variables. Bound the number of such
equations that can vanish simultaneously when the points
avoid the two-pin condition. The binary example shows that
counting the arity or the number of descriptions alone cannot
be enough. The equations must use the geometry of the circles.

## 22 December 2026 · Fourth derivatives and first-order motions

**Submitted.** The form and confirmation email placed
[vuetra](SUBMISSION.md) in the review queue. The five links
in the form point to [revision 70299d9](https://github.com/srfahd/erdos-827/tree/70299d9798b57246e4a07017edfe94fa9a86d61a).
All 15 changed files matched the public archive, from which
the seven checks in the review guide passed. This is a receipt
without a verdict.

**Status.** The problem of determining $n_k$ remains open. See
[the review guide](motion-review.md) for all proofs, dependencies
and reproduction commands. For sets in general position we propose
$n_k\le k^{2785/593+o(1)}$, improving $395/84$ in
[6vzcxv](SUBMISSION.md). No independent human verification is
claimed. The findings for the cube below are additional to the
[external review](https://erdosproblemaday.com/submission/ame9zv)
of the Sidon number.

**Geometry.** Directly interpolating the previous third-derivative
and eight-mark counts returned the old $A_8=62/3$. With seven final
marks instead, the recursion $2,3,4,7$ gives $\rho=271/84$ and
$A_8=437/21$. The missing input was an independent
[cut on fourth derivatives](fourth-jets.md), with seven meetings
sufficient to put both fourth jets in the same partition cell.
When a third derivative dominates, two linear weights on adjacent
triples of knots control a quadratic weight on all four. This also
works for coalescing marks. Other cases use local limits and a
transition between near and far marks. The ambient dimension of the
lift is six, as required in the polynomial partition estimate of
[Agarwal et al., Theorem 3.6](https://arxiv.org/pdf/1812.10269#page=13).
The [application](seven-jet-threshold.md) still uses the earlier
comparison and motion estimates.

**The bottleneck.** Paying for all $n^4/D^4$ potential matched
quadruples by a constant per quadruple already forces $D\ge n^{1/4}$
to stay at cost $n^3$. Substitution in the resulting upper estimate
$n^4D^3$ for energy cannot beat the exponent $19/4$ this way.
This is a limitation of that estimate. It is not a lower bound for
the actual energy. Crossing four itself would still leave a gap
to the lower construction.

**Two approaches to simultaneous ties.** Trying to generate a dense
family over the field of the radii using logarithmically many anchors
failed. In a count weighted by the number of partners, the contribution
from a reused endpoint had lost a factor of the side degree. The
[corrected proof](radius-field.md) samples two endpoints and bounds
both overlap terms. It gives exponent $1/8$ with the radii and $1/4$
without them. Its hypotheses do not exclude rational configurations.
The [denominator criterion](denominator.md) works even at unbounded
height, subject to a condition on prime factors.

A different route differentiates *pairs* of equal radii. Adapting
[block matrix scaling](https://arxiv.org/abs/1610.08923) with a
separate charge at each vertex gives [a rank bound](motion-rank.md).
The corollary at exponent four forces a large subset with nullity
at most $n^{413/2228+o(1)}$ using the new incidence estimate.
All 35 four-direction tests on the seven-cube give rank 22.
A [direct cube proof](cube-motion.md) uses the Gram matrices of
triples of columns. It extends local rigidity for translation
comparisons to every general-position projection in dimension
at least four. A separate [cubic pencil](matched-sides.md)
bounds ties at one vertex when the triangles share a side length.

**Priority and review.** Rechecked GitHub. The
[five-point hyperbola proposal](https://github.com/google-deepmind/formal-conjectures/issues/9178)
is restricted to a curve, and a
[reported counterexample](https://github.com/lefttosolve2/open-math-agents/issues/245877)
concerns an intermediate five-point count. The
[proposal for 831](https://github.com/CGandGameEngineLearner/goldbach-proofs/issues/7871)
states a linear lower bound and a box projection upper bound.
These scopes do not settle the present question. None of those
assertions is an input.

Internal adversarial passes checked the cutting argument, the
incidence transfer and the new structural estimates. They caught
the sampling issue above, and led to explicit limits on the interval
of monotonicity in the fourth-jet proof and clarification of the
generic rotation. The exact scripts check finite examples, ranks
and exponents. The chain of analytic and incidence proofs remains
subject to external review.

**Next step.** Take a maximal independent list of rows of the
radius Jacobian. Compare the remaining equations using dependencies
on small supports. Investigate whether a kernel generated only by
similarities on a large set implies a bound on the number of
disjoint ties *without* a common side length. For a test case,
compare the four-face argument to unions of affine cubes with
shared triples. One must handle isolated algebraic realizations
as well. The rank estimate alone gives no upper bound for the
number of constraints on such realizations.

## 22 December 2026 · A moving center and the obstruction at four

**Submitted.** The site and email confirmed [gn4ed9](SUBMISSION.md)
in the review queue. The five links in the form point to the
[public revision](https://github.com/srfahd/erdos-827/blob/b605f840e461cc7be29ea75136bfee8b1ce72b6b/geometry-review.md).
All 11 changed files matched the extracted public archive. Both
new programs and the earlier exponent checks passed on that copy.
The receipt carries no mathematical verdict.

**Status.** The unrestricted threshold is still open. The proposal in
[6vzcxv](https://erdosproblemaday.com/submission/6vzcxv) has no new
verdict in the last mail check. The new results here do not lower
$395/84$ for general sets. They do cross four under additional
hypotheses and give a [necessary condition](many-radii.md) for a
failure to cross four in general.

**Route and dead ends.** Inversion at a pivot replaces reciprocal
radii by distances from a single origin to spanned lines, but does
not control how the repetitions line up at different pivots. The
[spanned-line distance bound](https://arxiv.org/abs/1512.09006)
uses multiple query points. Charging every possible matched
quadruple in position cells still encounters the [old barrier](four-threshold.md).
Instead [sweep the center](center-sweep.md) on its actual circle.
Split the two possible endpoint times before taking spans. Local
depth is then controlled by a disk and two half-planes. This gives
$k^{85/23+o(1)}$ for bounded splits with the weighted incidence
estimate of [incidences.md](incidences.md), or $k^{295/81+o(1)}$
using the additional four-mark input.

**Attempt to remove the hypothesis.** Even on a strictly convex
set, the radial and angular orders can force many splits in any
partition. Restricting attention to actual equalities still cannot
give a uniform bound. The [three-matchings example](convex-obstruction.md)
forces $\Omega(n^{4b/3})$ occupied block pairs for some pivot and
radius, despite convexity. Its examples include a fixed pivot or
a fixed radius. The obstruction only supplies a few exceptional
classes. It does not refute the problem or the averaged approach.

**Parallel results.** The [packet proof](packet-velocities.md)
uses two derivatives with different pivots to allow arbitrary
prescribed directions. It needs sufficiently thin packets. The
[hyperbola argument](four-conflicts.md) gives an unconditional
$\Omega((n\log n)^{1/3})$ set free of conflicts on four vertices.
The [conjugation argument](number-field-angles.md) gives the same
size for all conflicts under explicit integrality, field and
height assumptions. Its §7 requires composita of just two fields.

**Checks and scope.** Twelve agents worked in successive groups.
Independent readers tried to refute the sweep and the many-radii
reduction, the matching construction, the two-vertex test, the
hyperbola count and the number-field estimates. They reported no
remaining gap in these notes, assuming the cited inputs. The
reviews checked applicability of the earlier incidence bounds.
They did not certify their entire proof chains. We specified the
absolute irreducibility and dyadic ranges in the sweep, qualified
the obstruction as a failure of a uniform bound, and distinguished
prescribed edges from additional coincidences. A symbolic check
also corrected a missing factor $1+t^2$ in an initial expected
determinant in the test. The proof already excluded that factor's
zeros. See [the review guide](geometry-review.md) for reproduction.
Only local CPU checks were needed.

**Prior work.** A repeat GitHub search for circumradius submissions
turned up the [hyperbola case for five points](https://github.com/google-deepmind/formal-conjectures/issues/9178)
and [a proposal for 831](https://github.com/CGandGameEngineLearner/goldbach-proofs/issues/7871)
whose stated bounds concern the number of radii. Neither provides
a general solution to 827. We checked the scope against the
[earlier priority log](PRIOR-ART.md). The search is not a priority
guarantee.

**Next step.** For the convex case, take consecutive blocks and
one diameter-based partition of the lifted points. Bound the number
of radii with at least $n^{7/4-\delta}$ surviving triangles that
satisfy all three conditions in [many-radii.md](many-radii.md).
In particular every circumdisk must alternate across more than
$n^{7/68-\delta}$ of the consecutive blocks. A bound of
$n^{3/4-\kappa}$ for any fixed positive $\delta<7/68$ and $\kappa$
would cross four in this class. For unrestricted sets the
half-plane exceptions must be controlled as well.

## 22 December 2026 · Four meetings and three layers

**Submission.** The site and email confirmed [6vzcxv](SUBMISSION.md)
in the review queue. We requested separate assessment of the general
estimate and the finite construction. On the [public revision](https://github.com/srfahd/erdos-827/tree/96661b8cdcef0a53c96d3331d44a99c1550048ce)
all six parts of the exclusion of 32 reproduced the archived logs
byte for byte. The receipt gives no verdict.

**Current status.** The problem of determining $n_k$ is open.
The new [general upper bound](four-threshold.md) proposed for
review is $n_k\le k^{395/84+o(1)}$. This gives
$\sum_R m_R^2\le n^{390/79+o(1)}$ and at least
$n^{84/79-o(1)}$ distinct radii. The geometry awaits external review.

**Comparison with earlier work.** The seven-point argument recorded
below was initially compared only with [8nyeek](https://erdosproblemaday.com/submission/8nyeek).
The [six-point estimate for problem 831](https://github.com/srfahd/erdos-831/blob/1092aba7b0c9fafb96713b3b02df88429e8da0be/incidence.md)
was stronger. Its energy gain of $242/229$ would imply an upper
exponent $1145/242$ in 827. The [external review](https://erdosproblemaday.com/submission/phr8fb)
checked arithmetic and left its geometric proof unverified. It
informed the counting method. The proof here starts anew from the
[seven-point lemma](seven-meetings.md), then compares the transition
between two nearby centers at [five](five-meetings.md) and
[four](four-meetings.md) common points. The resulting threshold
exponents [387/82](five-threshold.md) and [395/84](four-threshold.md)
are both below $1145/242$.

**What changed.** Discarding all meetings on one side of the change
of scale loses too much. We retain growth forced by the first
meetings. It bounds the range of Laurent exponents available on
larger scales. The last step translates the second derivative
coordinate before linearization to handle very close algebraic roots.
Keeping the previous small-component incidence inequality at four
marks would overspend the $n^3$ budget. We instead apply the new
incidence bound also in dimensions five through seven, and use
Bézout directly above richness $10\sqrt n$.

**Direct use of the cube.** The [three-layer proof](orbit/three.md)
uses $f(7)=24$ on every two layers. The exact maximum for the three
layers is 31, giving $n_{32}\ge193$ and $n_{10m+2}\ge64m+1$ for
$m\ge3$. The binary eight-cube upper bound is 41. We first excluded
35, 34 and 33. At 32 the unpartitioned C++ search and all six workers
finished with no witness. The logs are in [runs](orbit/runs/three/).
At 31 worker 1 found a witness, so the redundant searches were stopped.
Direct integer tests give 496 distinct sums, 4,495 different radii
on the selected vertices and general position on all 192 points.

**Review and reproduction.** Adversarial readers checked the
five- and four-point reductions, including the derivative estimates,
the cases of zero limiting forcing and the change of last coordinate.
We specified the common center for the Laurent coefficients, supplied
the convexity ratio and analytic continuation details, and clarified
the new incidence range. Other readers checked the applications,
the orbit argument and the 31-set independently, including a Heron
formula test. These are internal checks by agents. The external
**VERIFIED** for [ame9zv](https://erdosproblemaday.com/submission/ame9zv)
covers only $f(7)=24$. The checks below and the earlier regression
set were run locally. No RunPod resources were needed.

```sh
python3 -B experiments/four_threshold.py
python3 -B experiments/five_threshold.py
python3 -B orbit/three.py
c++ -O3 -std=c++17 orbit/three.cpp -o /tmp/three
/tmp/three 32
```

**What remains.** Neither the fixed-size layers nor the general
covering restriction below closes the gap to the shell lower
bound. Counting more derivatives while still paying one per
comparison curve has an exponent floor of four by
[four-threshold.md §3](four-threshold.md). A next test is to
bound how many matched quadruples have even one admissible pivot
at partition scale $D<n^{1/4}$, before counting incidences with
additional pivots.

## 22 December 2026 · Seven meetings and a barrier for the cube method

**Problem.** Determine $n_k$, the least size forcing a $k$-set with
all $\binom k3$ circumradii different in every planar configuration with
no three collinear and no four concyclic. The
[catalogue](https://erdosproblemaday.com/problem/827) and related
[GitHub data](https://github.com/teorth/erdosproblems) were checked.
A relevant earlier [shell lower bound](https://github.com/Ranbaixin/distinct-circumradii-lower-bound/blob/5fe4bea576d09f87afb7f7a8319f263b048c546f/PAPER.md)
has order $k^2\log\log k/\log k$. No determination of the threshold
was found. We have two new partial arguments.

* [Upper bound](seven-threshold.md). Third derivatives and seven
  shared positions give the [new cutting lemma](seven-meetings.md).
  The previous two-meeting cut would cost $wT^{4/3}$ on the enlarged
  leaves. Instead use the first and second derivative labels separately
  on the same surviving blocks, and count seven-sets via triples via
  pairs. This proposes $n_k\le k^{2645/558+o(1)}$, improving the
  earlier unverified $375/79$. It does not depend on the cube.
* [Limitation on extending the cube](matching-labels.md). Counting
  pair labels misses the simultaneous incompatibilities that forced
  $f(7)=24$. Allowing any four-point tie and arbitrary fractional
  weights still yields a lower cost $n\exp(c(\log n)^{1/9})$ when
  all pairs require unit coverage. The tempting classification by
  sums and differences alone fails. Ten rational tangent pairs on
  a hyperbola exhibit a third type. Even this broader covering test
  cannot reach the order of the shell lower bound.

**Internal checks.** Separate adversarial readers checked the
single-curve comparison and the application, including the second
derivative input and the motion schedules. Corrections made the
algebraic independence assumptions in the linearization precise,
specified one Laurent expansion and one ultrafilter for all scales,
and weakened a claim about distances to the needed center estimate.
The application now explicitly omits the expensive two-meeting cut,
counts only triples of the chosen seven-sets and treats padded
curve masses as upper bounds. The matching proof specifies a uniform
Nash decomposition. No unresolved objection from these readings
remains. Neither these checks nor the arithmetic tests confer an
external verdict on the geometric arguments.

From the root run the following for the new examples, exact powers
and selected dependencies. All passed locally on CPU.

```sh
for f in matching_labels seven_threshold triples neighbors cutting curvature nested visits thresholds
do
  python3 -B "experiments/$f.py" || exit 1
done
```

**Obstacle and next step.** The present grouping pays a linear
$n^4/D^4$ term. Even a perfect nonlinear incidence estimate leaves
the sampling exponent at least four in this argument. Improving
the cuts alone cannot close a polynomial gap to the lower bound.
A concrete next target is to bound the number of sextics hit by
a *first* eligible pivot for distinct comparison quadruples when
$D<n^{1/4}$, using their common four endpoints and the ordering
of radii. Charging every curve once loses precisely this information.

## 22 December 2026 · Return to the general threshold

The [catalogue](https://erdosproblemaday.com/problem/827) asks for the
least size forcing a rainbow $k$-set for every $k$. The
[upper-bound report](https://erdosproblemaday.com/submission/8nyeek)
is **UNVERIFIED**. The reviewer checked the exponent arithmetic, leaving
the incidence argument unread. See also the [internal audit](audit/AUDITORIA.md).
Fresh GitHub searches for erdos-827 and distinct-circumradii found
several small cases and lower bounds but no verified general solution.

The verified seven-cube result gives at most 24 selected points per
fiber. Summing that bound over many copies gives only a linear bound
on their total population for a prescribed cutoff. We are testing how
much can be gained by coordinating labels on pairs across such copies.
The first target is a structural description of label classes all of
whose disjoint edge pairs force some four-point radius collision.

## 22 December 2026 · Binary seven-cube verification

The [review of sxx72z](https://erdosproblemaday.com/submission/sxx72z)
reports that both original programs excluded 25. It left the orbit
argument unchecked. The question here is solely the exact value
$f(7)=24$, with ordinary integer sums. The unrestricted Erdős question
remains open. [OEIS A309370](https://oeis.org/A309370) credits the lower
bound to Christian Sievers. See also [Wilder's repository](https://github.com/jaredwilder/binary-sidon-f7)
and the [prior finite audit](audit/unidades/finite.md). No priority claim.

* [Symmetry proof](orbit/symmetry.md). The primary key is a pair of
  disagreement counts followed by an equivariant sort within blocks.
  The alternative uses endpoint histograms and minimizes the increasing
  list within the two blocks. Combining these rules fails on the
  15-point witness, whose minimizing pairs differ. We prove existence
  separately in each program. Both source files still match 5fc44bd.
* [New computation](orbit/README.md). A least set starts with the least
  image of any of its four-subsets. This gives a short search with no
  costs or nearest-pair choices. The direct rooted census dispenses
  even with the four-point argument. It covers 1,807,489,866,
  205,517,340 and 4,730,850 sets at sizes 13, 14 and 15 and none at 16.
  On the 216,254 disjoint orbits a second search by disjoint translates
  finds no partner extending to 25.
* [Runs](orbit/runs/). Recompiled the two original programs and repeated
  the integer planar test. The new checker passed with both the quartet
  list and the uncapped original filter. Removing the first orbit gave a
  deficit of 1,560 rooted sets. A repeated mask, a non-Sidon mask and a
  truncated line were rejected. The work ran locally without GPU time.

Independent internal AI reviews checked the original filters, the
quartet lemma and implementation, the text and the coverage calculation.
The last review also ran the uncapped producer and census with four
threads. The reviewers' clarifications on mixed sums, early return,
the input domain of the completion table and the attribution of the
lower bound are incorporated. The finite argument has no outstanding
internal objection. External assessment is still required.

The form and confirmation email acknowledged [ame9zv](SUBMISSION.md)
for this single finite claim on 22 December 2026. The submitted
[public revision](https://github.com/srfahd/erdos-827/tree/26eb64af66bcb345dbe43ab95e4dcda76ee87dc7/orbit)
was downloaded and rechecked. The [external review](https://erdosproblemaday.com/submission/ame9zv)
on the same date reports **VERIFIED** for $f(7)=24$. The independent
search starts from five-cube orbit lists. There is no discrepancy in
the reported counts. Other claims in sxx72z are outside its scope.

## Earlier status before the 22 December updates

The unrestricted threshold in [Erdős 827](https://erdosproblemaday.com/problem/827)
remains open. For natural logarithms, the [projection construction](projection.md)
and [bound using tangent labels](thresholds.md) give the proposed bounds

$$
 \liminf_{k\to\infty}\frac{n_k\log k}{k^2\log\log k}
 \ge \frac{(6\pi/e)^{3/2}}{8e^2}=0.308909319651716\ldots ,
 \qquad n_k\le k^{375/79+o(1)}.
$$

The new upper bound uses [pairs in triples](neighbors.md),
[cutting to two meetings](cutting.md) and
[three-point comparison](triples.md). It replaces the older
incidence estimates in every coefficient dimension needed for
the application of [nested partitions](nested.md).

These are partial results. The [review of jdydaa](https://erdosproblemaday.com/submission/jdydaa)
checked the previous angular coefficient $0.30436538386589633\ldots$
and the exponent arithmetic for curves. The
[review of j5hw7v](https://erdosproblemaday.com/submission/j5hw7v)
independently reproduced the 48-point example. Neither verifies
the entire algebraic arguments or the newer general bounds.
[Twelve public review labels](SUBMISSION.md) are recorded with
their scope.

[Submission yud68a](SUBMISSION.md) was acknowledged by the form and
email on 21 December 2026 as a consolidated partial update to jdydaa
and 96dww8. It awaits a verdict. At [64b5bcb](https://github.com/srfahd/erdos-827/tree/64b5bcbe95f8c2d7d79e4affb2ec23c093b21ceb)
all 128 tracked files matched the public archive, all 22 PDFs rebuilt
byte for byte and the regression suite passed from the extracted
archive. These checks do not certify the proofs.

[Supplement 4869ne](SUBMISSION.md) on local distributions was
acknowledged by the form and email. We requested grouping with
yud68a. The public archive at [86a4fc5](https://github.com/srfahd/erdos-827/tree/86a4fc50c491896cd0cdd019042aa925224d5a5e)
matched all 131 tracked files. All 23 PDFs rebuilt byte for byte
and the checks for projection, nested partitions and local laws
passed there. The acknowledgment is not a verdict.

[Fourth-moment supplement 8x27nj](SUBMISSION.md) was acknowledged
by the form and by email on 21 December 2026. We requested grouping
with yud68a and review in place of 4869ne. All 134 files matched
the public archive at [d479a4d](https://github.com/srfahd/erdos-827/tree/d479a4de204c2c3fda120425081880aa5e3d0344).
All 24 PDFs rebuilt byte for byte and the full regression suite
passed there. The acknowledgment is not a verdict.

[Rich comparisons supplement mjwfs3](SUBMISSION.md) was acknowledged
by the form and by email on 21 December 2026. We requested grouping
with the upper bound in yud68a. At
[41e32e5](https://github.com/srfahd/erdos-827/tree/41e32e57201a8ea09b6723c43daafcfad915c893)
all 141 files matched the public archive. All 25 PDFs rebuilt byte
for byte and the regression suite passed there. The site has not
yet issued a verdict on this submission.

[Rich comparisons](pivots.md) give an upper threshold of
$O(k^4/(\log(2k))^{4/5})$ when only $O(n^3)$ comparison pivots
in total exceed a fixed allowance per quadruple. In the general
case the new inverse theorem gives necessary conditions for
near equality in the nested bound. It does not improve the
unrestricted exponent.

[Definable curves, x4gexe](SUBMISSION.md) was acknowledged by
the form and by email on 21 December 2026. We requested grouping
with jdydaa and j5hw7v. At [e7661ca](https://github.com/srfahd/erdos-827/tree/e7661cace18922a986a455bfbf416232286bf271)
all 151 files matched the public archive. All 26 PDFs rebuilt
byte for byte and the regression suite passed from the extracted
archive. The receipt indicates queue placement. No verdict yet.

[Three arrays and displacement grids, k49w3m](SUBMISSION.md) were
submitted as one partial result on 21 December 2026. We requested
grouping with mjwfs3 and yud68a. The form and email confirmed
queue placement. At [25e2489](https://github.com/srfahd/erdos-827/tree/25e248958065db451969e0b9c9aa11e33141220e)
all 159 tracked files matched the public archive. All 28 PDFs
rebuilt byte for byte and the regression suite passed there.
There is no verdict on this submission yet.

[Shared groups and projection estimates, 7t9a73](SUBMISSION.md) were
submitted as one partial result on 21 December 2026. We requested
grouping with k49w3m, mjwfs3 and yud68a. The form and email confirmed
queue placement. At [5442de1](https://github.com/srfahd/erdos-827/tree/5442de1538ef5b92768d4b3fd0be91ac4ad7f7f4)
all 168 tracked files matched the public archive. All 30 PDFs
rebuilt byte for byte and the regression suite passed there.
There is no verdict on this submission yet.

[Distance scales and conditional ranks, q8np4w](SUBMISSION.md) were
submitted as one partial result on 21 December 2026. We requested
grouping with 7t9a73. The form and email confirmed
queue placement. At [461a1d9](https://github.com/srfahd/erdos-827/tree/461a1d9915da075364455816c96f548ba6fca6fc)
all 181 tracked files matched the public archive. All 33 PDFs
rebuilt byte for byte and the regression suite passed there.
There is no verdict on this submission yet.

[Circumdisks, two hierarchies and dense lattices, uc2t8y](SUBMISSION.md) were
submitted as one partial result on 21 December 2026. We requested
grouping with q8np4w and yud68a. The form and email confirmed
queue placement. At [0c1df69](https://github.com/srfahd/erdos-827/tree/0c1df693e527bfc7b410737a26beb5cced180913)
all 193 tracked files matched the public archive. All 37 PDFs
rebuilt byte for byte and the regression suite passed there.
There is no verdict on this submission yet.

[Three nonlinear projections and rounded heights, n656v4](SUBMISSION.md) were
submitted as one partial result on 21 December 2026. We requested
grouping with uc2t8y. The form and email confirmed
queue placement. At [db72b0d](https://github.com/srfahd/erdos-827/tree/db72b0d17c3b89908e810c0f909383bc1761fb4b)
all 207 tracked files matched the public archive. All 40 PDFs
rebuilt byte for byte and the regression suite passed there.
There is no verdict on this submission yet.

[Separated trees, common scales and fixed phases, az6gvw](SUBMISSION.md) were
submitted as one partial result on 21 December 2026. We requested
grouping with n656v4 and uc2t8y. The form and email confirmed
queue placement. At [8ca2893](https://github.com/srfahd/erdos-827/tree/8ca2893e73627dbc7ea103b8ec6461db9870cc75)
all 221 tracked files matched the public archive. All 44 PDFs
rebuilt byte for byte and the regression suite passed there.
There is no verdict on this submission yet.

[Unequal trees and digit grids, huh4bn](SUBMISSION.md) were
submitted as one partial result on 21 December 2026. We requested
grouping with az6gvw. The form and email confirmed
queue placement. At [aba43f2](https://github.com/srfahd/erdos-827/tree/aba43f23ac7be897f54fb1a99beda5520863af46)
all 235 tracked files matched the public archive. All 48 PDFs
rebuilt byte for byte and the supplementary checks passed there.
At [b649ef8](https://github.com/srfahd/erdos-827/tree/b649ef8c57c3c33c4b947004c5c69f1cd542688f)
the full regression suite passed. All previously tested scripts
were unchanged between these two revisions.
There is no verdict on this submission yet.

[Binary seven-cube and chord tests, sxx72z](SUBMISSION.md) were
submitted together as partial results on 21 December 2026. The form
and email confirmed queue placement. No verdict yet. At
[5fc44bd](https://github.com/srfahd/erdos-827/tree/5fc44bdb0a321db90abf4afc3f0bb5e4362b13ac)
all 243 tracked files matched the public archive. All 50 PDFs
rebuilt byte for byte, the regression suite passed and a fresh C++17
build from the extracted archive reproduced every count in the first
enumeration. The alternate enumeration was run separately as recorded
below. No external review of these new results has been received.

[Endpoint pairs and tangent directions, 5jprxb](SUBMISSION.md)
were submitted together on 21 December 2026 as a partial supplement
to sxx72z. The form and email confirmed queue placement. No verdict
yet. At [ce6e2e2](https://github.com/srfahd/erdos-827/tree/ce6e2e22242b0e94d29a204c2942b7a2d63b2f19)
all 249 tracked files matched the public archive. All 52 PDFs
rebuilt byte for byte and the regression suite passed there.

[Second derivatives, cpnmvn](SUBMISSION.md) was submitted as one
partial update to yud68a and 5jprxb on 21 December 2026. The form
and email both confirmed queue placement. No verdict yet.
All 259 tracked files matched the public archive at
[158dd64](https://github.com/srfahd/erdos-827/tree/158dd642d7a2f811a341bf3dc14831af26427578).
All 55 PDFs rebuilt byte for byte there and the three new tests
passed. The full regression suite also passed from the public
archive at [34fca59](https://github.com/srfahd/erdos-827/tree/34fca590dace0d68c11ce68f104437b6c80d3679).
Only the clarification about finite real loci in cutting.md and
its PDF changed between these two revisions.

[Pairs within triples, 8nyeek](SUBMISSION.md) was submitted
on 21 December 2026 as a partial update to cpnmvn. We requested
one review and publication decision. The form and email confirmed
queue placement. There is no verdict on these estimates yet.
At [24fa5f0](https://github.com/srfahd/erdos-827/tree/24fa5f07db7bd5513108485e98fcbe7063153bac)
all 265 tracked files matched the public archive. All 57 PDFs
rebuilt byte for byte and the regression suite passed there.

## Second derivatives and three marked points · 21 December 2026

**Question.** Determine the minimum $n_k$ such that *every* set of
$n_k$ planar points with no three collinear and no four concyclic
contains $k$ points whose $\binom{k}{3}$ circumradii are pairwise
different. The [catalogue](https://erdosproblemaday.com/problem/827)
still reports open. The new upper exponent $1045/217$ improves on
our earlier $1025/212$. We have neither a matching construction nor
an exact formula. Any older inverse problem predicated on asymptotic
equality at $212/205$ must be restated at the new scale.

**Search.** Fresh GitHub searches for #827 and for Erdős circumradii
found recent [Open Math Agents work](https://github.com/lefttosolve2/open-math-agents/commit/64f88e7cc7b684dee13fca8ee4fde98fec8d7574).
The relevant diff concerns a local hyperbola configuration in a
branch of the $k=5$ upper bound. We inspected its scope, did not
compile it and used none of its conclusions. See also the
[separate problem listing](https://aixiv.online/problems/erdos-827).
The searches found no convincing general resolution. They are
incomplete evidence about priority.

**Changing the comparison.** The previous log ends with a question
about recording all sector changes on one path. For a fixed terminal
path, one can take the product of the ancestor polynomials and the
pulled-back planar discriminants, including coefficient tests for
leading terms. In three dimensions its degree is $O(\ell b^2)$
for depth $\ell$ and degree budget $b$ using square-free factors
and resultants. The complement thus has $O((1+\ell b^2)^3)$
components. On a component, simple ordered roots over the base
have a fixed sector for each ancestor. Even after this refinement
the endpoint-pair count gives no demonstrated power saving.
It leaves the possibility of many small pieces in the same sector.

We switched to three marked points. Recording the second derivative
makes the ambient space four-dimensional. The naive comparison
by ordered second derivatives fails because the difference can
oscillate. Even $f=(x^3-x)^2-1/1000$ has six zeros while
$f''+1000 f$ is strictly positive on $[-3/2,3/2]$. Trying to use
just a strict differential inequality after rescaling also fails
at a double Euler root. [The comparison proof](triples.md)
uses uniform cuts defined by tests on individual graphs. A
hypothetical obstruction would have constant semialgebraic types
on a three-intersection interval in a real closed field. The
constant-coefficient and Euler limits have to be algebraic.
At a double root the first variation would make $\log t$ algebraic.
For distinct scales the last secant estimate takes the position
difference at the larger of the two radii. Interchanging those
radii would lose the required uniform bound.

**Two derivations.** [The incidence proof](curvature.md) controls
triples of marks by the rank of tangent evaluations at a coefficient
point. On each regular piece an integral of three derivatives stays
in a complex sector and hence cannot vanish. A second-jet partition
then keeps every repeated triple in a single leaf. Solutions on the
partition wall belong to a parameter family of dimension at most two
by local uniqueness of the associated differential equation.
Counting those solutions separately gives
$I\lesssim r^{24/55}w^{52/55}$ for the required ranges of $r$ pivots
and $w$ distinct comparison sextics.

The [cutting argument](cutting.md) instead applies the comparison
theorem to both signs of a positive quadratic perturbation. This
also deals with curves on the wall, including even order contacts.
It gives $O_{D,\epsilon}(N^{4/3+\epsilon})$ open arcs meeting at
most twice per pair for $N$ distinct irreducible plane curves of
degree at most $D$, the bounded-degree case $k=2$ of
[Zahl's Conjecture 5](https://arxiv.org/pdf/1807.06580#page=2).
A coefficient partition gives a second derivation of the same
estimate, with a more general statement for dimensions $s\ge3$.
Both derivations depend on the comparison proof.

For $D=\lceil n^{67/209}\rceil$, $W=n^4/D^4$ and $S=D^{1/3}$,
the path assignments of [the nested proof](nested.md) give
$$
 n^{24/55}W^{52/55}S^{-3/55}\asymp n^3 .
$$
The lists of radii now give energy at most $n^{6-217/209+o(1)}$.
This also gives $h(n)\ge n^{217/209-o(1)}$ for
[Erdős 831](https://www.erdosproblems.com/831). Random selection and
deletion give the threshold exponent above.

**References checked.** [Coste, Theorem 4.1](https://arxiv.org/pdf/2611.31550#page=62)
gives the semialgebraic triviality used for uniform component tests.
See the [ultraproduct construction](https://plato.stanford.edu/entries/modeltheory-fo/)
for transfer. The partitions use [Guth, Theorems 0.1 and 0.3](https://arxiv.org/pdf/1410.8871)
and [Agarwal, Aronov, Ezra and Zahl, Proposition 2.5 and Theorem 3.6](https://arxiv.org/pdf/1812.10269#page=13).
The coefficient proof uses [Barone and Basu](https://arxiv.org/abs/1104.0636)
and [Sharir and Zahl, Theorems 1.2 and 1.3](https://arxiv.org/pdf/1604.07877).
The new [Chan and Zheng cutting theorem](https://arxiv.org/pdf/2612.08300)
concerns circles and parabolas. Its hypotheses do not cover the
sextics in the application.

**Checks and adversarial review.** Independent agents challenged
the comparison proof, the incidence steps and the unrestricted
application, then separately the wall perturbation and coefficient
dimensions. The proof clarifies the case of zero slope partials,
boundedness in the real representatives, the scope of transfer,
vertical lines and the exact-degree parameter spaces. One objection
was that arbitrarily many absolutely irreducible curves can each
have one real point on a fixed line. For example
$y^2+(x-a)^2+(x-a)^4=0$ has just $(a,0)$ over the reals.
The final incidence proof counts divisors of the partition
polynomial and applies Bézout to all other curves, including this
case. The reviewer rechecked the correction. No open objection
from these internal reviews remains. They are neither external
verification nor formal proofs.

* [Comparison tests](experiments/triples.py) give the six sign
  changes, a positive Bernstein bound on 300 intervals, and 8,352
  rational cases for the secant estimates.
* [Incidence tests](experiments/curvature.py) check the affine
  exponent inequalities at all corners of the input rectangle,
  the final balance and 43,680 determinants in the Gaussian integers.
* [Cutting tests](experiments/cutting.py) certify signs around
  1,296 triples of zeros of prescribed orders, and check 15,136
  exponent choices including 14,040 strict comparisons. These
  are finite controls. In particular no numerical test proves the
  compactness argument or the universal cutting theorem.

**Remaining obstruction and next experiment.** More derivatives
alone look unpromising. Even supposing that curves can be cut at
cost $w^{1+1/j+o(1)}$ to at most $j-1$ meetings and that $j$
evaluations work, the dimension-eight balance in this approach is
$$
 T=(r^8/w)^{1/(24-j-8/j)}.
$$
The denominator is $18,55/3,18$ for $j=2,3,4$. A smaller $T$ is
better. A fourth mark would already lose the advantage. At the
triple balance a full ordinary coefficient leaf has about $T^3$
curves and the predicted total of $T^4$ selected arcs there
matches the cutting cost. For the next experiment count the
**distinct triples actually occupied** in a planar chamber by
curves from the same motion label. The current proof allows every
triple in that chamber. A saving by a fixed power in this count
on labels carrying the bulk of incidences would change the balance.
One must use the geometry of the anchors or another extra condition
to exclude saturation. Even a further improvement here would leave
the gap to the construction and the exact values unresolved.

## Pairs of endpoints and tangent partitions · 21 December 2026

[Visits to clusters](visits.md) counts interior-disjoint graph arcs
using at most $U$ different pairs of endpoints. For $w$ distinct
absolutely irreducible curves in a bounded-complexity coefficient
family of dimension $s\ge2$ the bound is
$$
 n^{o(1)}(w+U K^{s-2}+w^{3/2}K^{-s/2}).
$$
Here $w,K$ are polynomially bounded. The first recursion I tried
charged exceptional pairs by one-pivot incidence, producing a
further term $r K^{s-1}$. On an irreducible coefficient variety
one can instead take the ratio of two tangent variations along
the actual curve. After a bounded number of cuts the ratio is
injective on each graph interval. This gives two independent
evaluation conditions on all remaining arcs. Singular coefficient
points move to lower-dimensional children.

For groups of size at most $n^{21/50}$ in disjoint disks or rectangles,
a fixed power below $n^{567/2050}$ visited groups per component
improves the selection exponent. This replaces the preliminary
$n^{23/100}$ threshold below **for regions with bounded visits per
group**. In the general partition statement we must count both runs
and different groups. Even arbitrary choices of retained marks obey
the inverse conclusion at the end of §3. Run
`python3 -B experiments/visits.py` for the powers, a rank-loss
example on 2,064 parabolas with 41,280 surviving pairs and all
435 minors of order 28 on a sample of 30 centers.

[Tangent directions](contact.md) shows that in any near-extremal
example at least $n^{154/205-o(1)}$ lists with disjoint curve sets
have almost full spread in every balanced partition tree of
position and tangent slope. The lists may overlap in pivots. A
single polynomial of degree $h$ cost $O(h^2)$ discriminant cuts
per curve. Using successive partitions with degree growing like
$\log n$ reduces the total cost to $wh n^{o(1)}$, by summing
the capacities of the nodes. This works to within any small
fixed power of $t$, the target incidence count per curve.
Run `python3 -B experiments/contact.py` for the exponents and
the local separation test. On rational quadratic graphs 6,371
retained arcs use 890 endpoint pairs and each pair determines
one label. Omitting the cuts gives 1,253 pairs with ambiguous
starting labels in the original sample. These computations are
illustrative. Neither proves an asymptotic statement.

Two independent adversarial reviews of each paper found no
outstanding objection, conditional on the cited inputs. I made
the affine chart real, used [Sharir and Zahl, Theorem 1.2](https://arxiv.org/pdf/1604.07877#page=3)
directly on the graph pieces, specified the growth assumption for
the curve count, and made the exponent loss explicit. For the
second proof I fixed the label depth, specified the original
populations used for sublists, and clarified the assignment of
curves with several possible outcomes. The tree uses
[Guth, Theorem 0.3](https://arxiv.org/pdf/1410.8871#page=2) and
the pair bound uses [Barone and Basu](https://arxiv.org/pdf/1104.0636).
These were AI reviews, without formal verification.

Checked [the catalog](https://erdosproblemaday.com/problem/827)
and GitHub commits again. The [latest relevant Lean change found](https://github.com/lefttosolve2/open-math-agents/commit/64f88e7cc7b684dee13fca8ee4fde98fec8d7574)
still concerns the $k=5$ branch. We inspected its scope but did
not compile it. No proof input depends on it. No additional GPU
time was needed for these algebraic arguments.

**Unresolved step.** The global list has
$t=n^{(8-556/205)/18+o(1)}$, strictly larger than the guaranteed
$n^{59/205-o(1)}$ marks, so the sharpness inference is invalid there.
On the localized lists write $a=183/205$, $b=402/205$,
$\tau=59/205$, $z=71/410$. The plane partition at degree just
below $n^\tau$ allows $n^{2a-2\tau+o(1)}$ endpoint pairs.
The new pair bound with $K$ just above $n^z$ requires
$n^{b+\tau-6z-o(1)}$ pairs. Both exponents are $248/205$.
The new tree requires this many pairs to be spread over
$n^{3\tau-o(1)}$ leaves at once. Merely summing their allowed
pair counts gives equality of exponents again.

**Testing two partitions.** Overlaying two balanced trees does
not square their usable number of labels. At a given pair of nodes
the product of the two partition polynomials has degree at most
$2k$. Its open complement has $O(k^3)$ connected components,
each specifying one pair of children. Starting from the roots,
there are only $(Ck^3)^l=h^3 n^{o(1)}$ possible joint paths.
More generally this holds for a fixed number of trees. No hypothesis
of independence of the final counts is available.

**A local obstruction to using abstract graphs alone.** At the
level of exponents set $h=t$, and take a prime $q$ playing the
role of $\sqrt h$. Use $q^2$ blocks, each of size
$B=\lfloor q^{12/59}\rfloor$, in one planar cell. Index the blocks
by the affine plane over the field of order $q$. Each of its
$q(q+1)$ lines gives a label. Its graph is complete multipartite
on its $q$ blocks. All pairs of vertices from two different blocks
occur in exactly one label. A label uses $qB$ vertices, and each
vertex uses $q+1$ labels. The number of ordered or unordered
eight-cliques per label has order $(qB)^8$ as $q$ grows, and any
$j$ vertices with $2\le j\le8$ have at most $(qB)^{8-j}$ extensions
to an unordered eight-clique.

For the localized list the exponents of $q,B,qB$ are
$59/410,12/410,71/410$. The population $q^2 B$ has the required
cell exponent $a-2\tau$. Taking $h^2$ cells achieves the count
exponents for $h^3$ labels, $r\sqrt h$ pivot-label incidences,
$r^2/h^2$ pairs and $wt$ octuples together. The
[direct check](experiments/overlay.py) runs on primes 11, 17 and
31, including a 961-block example with 1,845,120 pairs and
2,003,357,491,200 octuples counted by the formula. This is only
a model for the counts at the limiting exponents. The inverse
theorem applies below that scale, and we have no realization of
these abstract graphs by comparison curves.

**Why the geometry matters.** Here is an elementary test for
one proposed realization. Choose one representative vertex from
each block. Suppose every line could be drawn as a simple path
through its $q$ representatives, and that every two paths meet
at most once, including at a shared representative. No path
can pass through another representative accidentally. Otherwise
a nonparallel line through that representative meets the path
there and at the designated intersection of the two lines.
Nonparallel paths already meet at a designated vertex. Only
parallel pairs can have crossings of edge interiors. Hence
among the $q(q+1)(q-1)$ consecutive edges, deleting at most
$(q+1)\binom q2$ edges suffices to leave a simple planar graph
on $q^2$ vertices. It is simple because a pair of blocks specifies
one line. This would give $(q^3-q)/2\le3q^2-6$, impossible for
$q\ge7$.

That extra path hypothesis is the difficulty. Inside one label,
joining separate pieces at a pivot can change the sector of a
slope root, even if they lift to the same connected chamber.
One cannot apply the two-arc crossing argument across such a
change without further proof. Also a set of dense graphs need
not contain this exact block configuration.

**Next step.** Bound the number of sector changes needed to concatenate
long paths in a label. At a branching node one may refine by sectors
of the ordered roots above the discriminant complement, but repeating
an extra factor polynomial in $k$ at every depth would lose a power.
Test whether a choice of paths using the actual incidence
multiplicities can keep the number of changes subpolynomial.
This experiment and the abstract obstruction are outside submission
5jprxb.

## Binary seven-cube and chord tests · 21 December 2026

**What remains open.** [The catalogue](https://erdosproblemaday.com/problem/827)
asks for $n_k$ itself. Neither a finite Sidon maximum nor a selection
theorem with a distribution hypothesis determines it. The current
unrestricted estimates above have different exponents. The public
[community repository](https://github.com/teorth/erdosproblems)
and the [problem page](https://www.erdosproblems.com/827) were checked
again. A GitHub search for circumradii and problem 827 found no verified
full solution. The [recent Lean work](https://github.com/lefttosolve2/open-math-agents/commit/64f88e7cc7b684dee13fca8ee4fde98fec8d7574)
is a subcase in the five-point variant. We inspected its scope and did
not build it or rely on it. None of these searches proves priority.

**Finite result.** [Binary seven-cube](cubes67.md) · [PDF](output/pdf/cubes67.pdf).
We obtained $f(7)=24$ for Sidon sets in the binary cube with ordinary
integer addition. [OEIS A309370](https://oeis.org/A309370) already
credits Christian Sievers for the lower bound. We checked
[Wilder's repository](https://github.com/jaredwilder/binary-sidon-f7/blob/3cc86365f2864cf8509032a31c529684c2c5c21c/README.md)
including the 300 pair sums of its witness with doubles. That search
leaves 25 unresolved. The new upper calculation is independent of
its solver. In a split of size 25 the larger section has size 13–15.
Even if the individual sections are Sidon their nonzero difference
sets must be disjoint. The budget of 48 for three times the number of
edges plus the number of distance-two pairs, counted within each
section and summed over sections, matters
most in the 13+12 split. Ignoring compatibility gives only 30.

Both C++17 programs were run to completion. The second was written
from the mathematical description without the first source. It uses
ternary arithmetic, different symmetry choices and reversed order
in the second search. Both share the slice lemma and cost thresholds.
The reported first-search leaves and second searches were as follows.

| Larger size | First program, leaves | Second searches | Alternate, leaves | Second searches |
|---:|---:|---:|---:|---:|
| 15 | 579900 | 1019 | 200994 | 21763 |
| 14 | 24938160 | 38405 | 7846306 | 908336 |
| 13 | 195927276 | 281220 | 54172166 | 6906929 |

No compatible completion reached 25. On one local CPU thread these
runs took about 91 and 397 seconds. Exact commands are in the paper.
The alternate source differs from the original run only in a comment
giving the path from the project root. No extra RunPod rental was
needed. The earlier discovery scan on RunPod remains separate.

[Integer projections](experiments/cubes67.py) verify general position
and the witnesses directly, computing centers and squared radii over
the rationals. A second check used primitive circle equations and
the side-length formula. The 64-point set has 9,622 distinct radii,
and the 128-point set has 68,082. The largest rainbow subsets have
15 and 24 members by the slice theorem and the explicit witnesses.
Thus $n_{16}\ge65$ and $n_{25}\ge129$. For $m$ sections the same
argument gives $n_{1+\lfloor(81m+144)/10\rfloor}\ge64m+1$.
Two adversarial AI reviews checked the finite arguments, including
the symmetry rules, costs and the projection. No unresolved objections
remain. These are computational proofs subject to external review.

**Upper result.** [Chord directions](chords.md) · [PDF](output/pdf/chords.pdf).
At scale $L$, partition by position and label ordered chords by
signs of scalar comparisons. A comparison curve splits into $O(L)$
arcs on which these signs agree. A long arc supplies many determining
tuples. Counting all of them instead of disjoint consecutive tuples
absorbs unbounded multiplicities by a power of $L$. This yields
a bound for any point set in terms of a seventh moment. In a chart
satisfying the rectangle condition the exponent for the threshold
is at most $80/17$, with logarithmic gain $(\log k)^{-16/17}$.
The turning-angle method for grids in
[Ezra and Sharir, pp. 6–7](https://doi.org/10.4230/LIPIcs.ISAAC.2025.30)
is a related precedent. The new tests also allow any fixed definable
family. The proof uses the earlier coefficient classification and
energy-to-selection transfer, with the subcollection bound for the
inverse result. Independent adversarial checks gave no open objection
conditional on these inputs. We clarified algebraic containment,
direction counts and the quantifiers on test families.

Run `python3 -B experiments/chords.py` for the power calculations,
mixed moments and finite chain checks. The 16-point cube projection
with two levels per axis gives $M=112$ and $Z=4489744$ with linear
probes, $Z=1968232$ with logarithmic probes. On 32 parabola points
the two lists have equal counts. These examples do not prove any
asymptotic conclusion.

**Failed routes and next step.** The conic bound at a fixed pivot still
costs $n^{21339/6970+o(1)}$ on summing all matched blocks, above the
required $n^3$. A sign test that demands a low moment on a large
subset is also insufficient. Section 5 constructs $n^{0.58}$ groups
of $n^{0.42}$ points, defeating every list of the allowed size from a
fixed definable family, on every subset of $n^{1-o(1)}$ points.
The moment is at least $n^{3.94-o(1)}$ even though a generic choice
has no equal radii. Finally the two-intersection hypothesis in the
[Chan–Zheng preprint](https://arxiv.org/abs/2612.08300) fails here
by [the local example](proximity.md).

**A way past that example.** For the disks in §5 of the chord note
we may also choose the markers with any 28 evaluation rows on plane
polynomials of degree at most six independent. These are finitely many
open dense conditions, since those evaluations span the dual of the
28-dimensional space. By continuity the disks can be so small that
any degree-six curve or curve of smaller degree meets at most 27 disks,
even allowing the points inside to be chosen later. Thus a comparison
curve cannot collect arbitrary contributions from all the disks.

Here is a separate calculation for exploring this step, outside the
two papers. Suppose $P$ has a partition into clusters of size at most
$m=n^{21/50}$, and each relevant irreducible curve meets at most
$H\le n^{23/100}$ clusters. Take $v=n^{47/850}$ and cut off the pivot
counts of individual components at $2Hv$. For the three families
$(s,j)=(8,0),(6,1),(5,2)$ of the incidence note, write $r_i$ for
the curve population in cluster $i$. If $r=\sum r_i>2Hv$, then
$r^{1+j}\le 2^{1+j} H^j\sum_{r_i>v}r_i^{1+j}$.
Sum first within each cluster of size $m_i$. The rich-curve estimate
in §6 of the nested proof gives, for $p_s=(5s-4)/2$, at most
$$
 n^{o(1)}H^j
 \left(nm^{s-1}v^{1+j-p_s}+nm v^{j-2}+nm^j\right)
$$
after summing dyadic richness and using $\sum m_i=n$.
The $m_i/u$ term at local richness $u$ uses $u\le m_i$.
The bound is $n^{3+o(1)}$ for each family. In the first term for
$s=8$ the exponent is exactly $1+7(21/50)-17(47/850)=3$.
Here $n^{o(1)}$ means an arbitrarily small fixed power with
constant allowed to depend on it. Each quadruple has at most six components, so use the cutoff
$12Hv$ in the excess estimate of [rich comparisons](pivots.md).
Bounded-population components lie under the individual cutoff for
large $n$. This gives
$\alpha(P)\ge n^{1/4-o(1)}(Hv)^{-3/20}$, a power improvement even
at this upper limit on $H$. This calculation concerns actual curves
and uses the input incidence theorems. It is not a general bound.

**Next step.** For nongeneric centers a polynomial partition into
$n^{0.58}$ clusters may allow order $n^{0.29}$ visits by a curve.
The calculation only permits $n^{0.23}$. Look for a reduction on
the number of visits to clusters carrying over $n^{47/850}$ pivots,
counting with the true anchor multiplicities. In particular distinguish
a low-degree curve followed by many nearly collinear centers from a
curve supporting many exact ties.

## Pair comparisons below the single-triangle precision · 21 December 2026

[Counting pairs](pairjets.md) gets past the single-triangle
cutoff in the entry below. For arbitrary general-position moves
by at most $t^{1.398d}$ in the same grid, the selection exponent
exceeds $212/1025$ by a fixed amount. The obstruction to the
disk test persists. No improvement in the general exponent
is inferred.

**What changed.** One can compare two formal radii by a single
system of polynomial equations on eight displacement coordinates.
Take independent digit columns starting at the latest positions.
Large rank at each of the chosen cutoffs gives enough weighted
columns. Otherwise one gets a short relation between the two
gradients. Differentiating this additional relation gives more
independent columns even when the first relation has small rank.
Compensating the extra columns only up to the last auxiliary
equation can leave a baseline column unaccounted for. The proof
compensates through $M+3h$ to allow a nonzero order on the
original gradient. The reviewers also observed that the valuation
cutoff itself can be used as the perturbation exponent.

For regular pairs, the lower bounds on the saving in the
exponent, up to $o(1)$, are $1.0349093796875$ and
$1.0359166079375$, both above $212/205$. Run
`python3 -B experiments/pairjets.py` to recompute the
rational bounds and 2156 examples of the column operations.
The proof of a gain for the exceptional part still uses
[the subcollection theorem](shared.md) (1). Three adversarial
AI reviews found no open objection conditional on cited results.

**Remaining problem.** A truncated equality with precision only
$d+o(d)$ on this grid provides only $l+o(d)$ possible ranks
on the top $l$ digits, since their columns vanish through degree
$d-l$. Thus summing the weights of independent columns of the
comparison alone gives at most $1/2+o(1)$ in the exponent.
More fundamentally, arbitrary real points lack the integer
coefficient bounds that turn an exact tie into a formally
vanishing initial segment. The [growing digit grid](notes/diskcodes.md)
also rules out proving a universal gain by forcing heavy disk
vertices in a dense sample. A concrete next step is to study
the radius equations when the same base appears in several
comparisons at different pivots. Look for an additional real
incidence inequality controlling these linked comparisons
without relying on integer specialization. That information
is absent from the eight-coordinate rank test. The gap between
the unrestricted bounds remains open.

## Truncated radius comparisons on the growing grid · 21 December 2026

**Progress on the obstruction below.** [Recovering late digits](jets.md)
proves a selection exponent strictly above $212/1025$ with arbitrary
general-position perturbations of size at most $t^{1.41d}$, where
$t=2^{-d^8}$ and the coordinate digits at position $i$ are integers
of absolute value below $2^{i^2}$. The previous transfer to an
integer grid used $t^{10d}$ and gave a larger selection exponent
on that smaller perturbation range. The failure of the heavy-ball
test persists at the new precision. Neither result addresses all
planar sets.

For most ordered triples the numerator of the four derivatives
of the squared radius has no short polynomial relation to the
needed precision. In a hypothetical relation retain a minimal
set of independent coefficient columns. Extend them to a large
minor using high digit columns, guaranteed by the nonzero
Jacobian. With all remaining digits fixed, the resulting system
has few nonsingular solutions by an elementary perturbation
and a quotient dimension count. At a fixed actual radius this
allows recovery of all four tails of the displacement vector.
A different use of the first derivative recovers most of an
earlier coordinate. The squared multiplicities of exceptional
triangles are handled by [shared groups](shared.md) (1).

Two adversarial reviews found no outstanding objection conditional
on the energy inputs. The regular multiplicity exponent before
rounding is $1.9654469125294996$ to sixteen decimal places.
Run `python3 -B experiments/radiusjets.py` for a separate
calculation by finite differences and exact interpolation.
The test gives Jacobian determinant $-172032000$ and ranks
$4,8,12,16$ on regular examples with deficient controls at
$1,2,3,4$. An initial filename collision with the older
multiple-root check was corrected. That file is unchanged
from b649ef8, and both checks were rerun.

**Next step.** After fixing a first vertex the direct counting
argument with a cutoff at fraction $z$ of the digits pays
$1+3z^3/2$ in the exponent. The precision exponent must exceed
$z+4(1-z)$ for full recovery by this rank test. Thus these
inequalities alone cannot get below
$4-3(2(2-212/205)/3)^{1/3}=1.409434\ldots$. To use only the
natural precision of the labels, count **simultaneous** relations
from several triangles sharing the same radius and some labels.
The repeated radius constraint is missing from the disk argument
and is the next potential source of a saving. This is open.
A separate step is needed to pass from digit grids to arbitrary
sets. The general upper and lower bounds remain far apart.

## Arbitrary separated trees and a limitation of disk tests · 21 December 2026

**Selection.** [The unequal-tree proof](asynchronous.md) now
allows different depths, different numbers of descendants and
scales depending on the individual node. There is no alignment
or angular condition. For fixed $C\ge1$ assume distances of
leaves splitting at $t$ lie in $[\rho_t/C,C\rho_t]$, with
$\rho_s\le r_*(C)\rho_t$ for each internal child $s$.
The selection exponent exceeds $212/1025$ by a fixed amount
depending only on $C$. Packing bounds branching in terms of
$C$. This improves on [the common-level result](hierarchy.md)
in az6gvw. It does not improve the unrestricted exponent.

**Mechanism.** [One dispersed group](single.md) strengthens
[the three-group argument](boxes.md). Fix a common pair of
auxiliary labels. Contradict a power cap in just one group by
comparing two sampled planes sharing only their vertex in that
group. Two independent lists are unnecessary. One list based
on a reference independent of that comparison controls both
errors. Two narrow strips can be tangent to the sphere. The
first estimate lost too much at this step. The repaired proof
uses the cutoff $\delta$ and $2K+3$ approximation steps, which
confine the point to two balls of radius $O_K(\delta^{K+1})$.
Averaging then reduces the disk tests on the remaining sample
to one order. Theorem 2 gives the resulting rapid changes of
mass radii on a large restriction of any near-extremal sequence.

For a tree, combine Theorem 2 and [the common bands](sync.md).
The first version of the argument dropped the factor
$n^{-10(K-1)}$ on returning to original units. The new
$G(a)=2\cdot10^9/a$ in (1) accounts for it. To handle unequal
populations, a stopping partition is regularized **before**
choosing the graph classes. The four-variable induction can
choose a different next split after each child tuple. Charging
each path edge the logarithm of the ratio of occupied word
counts replaces the common-depth loss in the frame selection.

**Obstruction.** [A growing digit grid](notes/diskcodes.md)
rules out a direct extension by heavy disk balls alone.
For every triangle sample the number of its triangles touching
a heavy vertex is $O(n^{3-\kappa})$ with
$\kappa=(\tau\varepsilon/7680)^3/8$, at fixed
$0<\tau\le1/2$, $0<\varepsilon\le1$. This even persists on
arbitrary restrictions of $n^{1-o(1)}$ labels. Replacing the
parameters by smaller ones in the last step would lose the
claimed exponent. The current proof keeps them fixed and uses
the slack in the bad-row probabilities. Integer evaluation
nevertheless gives a rainbow subset of size $\gg n^{1/3}$.
The example separates the sufficient condition from actual
selection.

**Checks.** All three notes passed adversarial AI reviews
conditional on their cited inputs. The revised proofs address
the tangency, restriction and normalization objections above.
The checks below use the Python standard library.

```sh
for name in single asynchronous diskcodes; do python3 -B experiments/$name.py; done
```

These include all 4096 sample tables on a 3 by 4 array,
120 rational tangency tests, 1740 scale comparisons,
195 choices of the normalization exponent, 4623 recursive
blocks checked against exhaustive counts of equal sums in five
pairs of unequal trees, and 720640 sampled pencil comparisons.
They check finite parts only. A second GitHub search returned
the same [five-label branch](https://github.com/lefttosolve2/open-math-agents/commit/64f88e7cc7b684dee13fca8ee4fde98fec8d7574).
No external proof from that branch is an input.

**Next step.** For arbitrary sets a large digit alphabet can
make the local four-variable exponent approach $3/4$.
Specifically $a+b=c+d$ on $[B]$ satisfies both hypotheses of
the finite lemma in [the projection proof](transverse.md) §1
by the range argument. Uniform weights give
$(2B^3+B)/(3B^{4s})$, exceeding one for every fixed $s<3/4$
when $B$ is large. The disk example shows why just finding
a new large sample cannot finish the argument. Use the
additional constraint that near-extremal samples have at most
$n^{212/205+o(1)}$ exact radius values. Test whether a large
family of repeated radii on a digit grid can survive when
only a short initial segment of the digit expansion is fixed.
The integer evaluation argument currently needs precision
through degree $10d$. Even a power gain in the unrestricted
exponent would leave the gap to the lower construction.

## Arbitrary directions and common scales · 21 December 2026

**What changed.** The hypothesis left open in the previous update
is now removed for trees. [Separated trees](hierarchy.md) gives
a fixed power improvement over the subset exponent $212/1025$
on full trees of any fixed branching $B\ge2$ with a common scale
per level, including binary ones. Consecutive ratios need only
be bounded above by a sufficiently small constant depending on
$B,C$. They can approach zero and all splits can be arbitrarily
flat. This does not give a new general upper exponent.

**Two unrestricted structural results.** [The three-cluster
prohibition](boxes.md) first chooses a triangle sample with a
common order of radius multiplicities. Every subcollection of
size $n^{3-o(1)}$ must retain nearly maximal energy. In a product
of three small groups, disk ranks give a short list of planes
approximating the sampled ones. A single absolute tolerance
could be larger than all the plane differences. Instead the
list achieves error relative to an arbitrary reference, and the
argument iterates. In a complete product of 27 triangles two
adjacent ones have separated planes. An independent reference
makes the two list approximations valid at the same time and
their intersection localizes a shared vertex. In a tree this
rules out the slowly varying case after passing to a subtree.
The proof of the local prohibition itself uses no hierarchy.

[Common distance scales](sync.md) concerns all near-extremal
sets. Write $d_t(p)$ for the radius containing the nearest
$\lceil n^{1-t}\rceil$ labels, counting the center. For
$w=10^{14}u<10^{-4}$, a single scale $R$ works on $n^{1-o(1)}$
labels with $n^{-10}d_w(p)\le R$ and $n^{-10}d_u(p)\ge R^{10^7}$
in diameter-one units. The simultaneous version on a large
restriction is in §5. Its radii are taken in successive hosts.
The proof deletes pairs whose intervals of scales intersect
and tests the remaining disk signs after replacing two small
groups. The first estimate of the cutoff was too optimistic.
The referee suggested $S^{2/K}$, which retains the needed
power margins. We used the direct ordered pair test and verified
the revised proof independently.

**The remaining tree case.** In [the hierarchy proof](hierarchy.md)
we use two changes of height, a distribution function of vertical
thresholds and the [one-coordinate projection argument](notes/axis.md).
The coordinate denominator need only stay nonzero on the shell
being tested. The other label enters via the two-dimensional
quotient by its vector, so its auxiliary denominator may vanish.
All six orders in the first case enter the marking procedure,
as the two independent referees pointed out. The use of a
common metric for all labels in the test group is essential.

**Lower construction.** In the continuous kernel test,
[fixed-phase rounding](phase.md) improves the factor for arbitrary
single-phase graphs without an upper Hessian hypothesis from
$2$ to $7/5$ times the [projection coefficient](projection.md).
The sharp factor one holds for central shifts. A smooth
strongly convex counterexample gives a pointwise overlap factor
above $1.05139$ at a noncentral shift. This precludes the
simplest pointwise extension, leaving open the integrated test.
No new lower bound on $n_k$ is deduced.

**Prior work and checks.** The [catalogue](https://erdosproblemaday.com/problem/827)
still reports the full question open. A new search for GitHub
submissions again found the [five-label branch](https://github.com/lefttosolve2/open-math-agents/commit/64f88e7cc7b684dee13fca8ee4fde98fec8d7574)
already inspected, with no change to our general estimates.
The [new higher-dimensional projection preprint](https://arxiv.org/abs/2612.31315)
uses dimension hypotheses and we do not use it as an input.
The mathematical reviews here are adversarial AI reviews
conditional on earlier cited results. For the new finite checks run

```sh
for name in boxes hierarchy sync phase; do python3 -B experiments/$name.py; done
```

These reproduce the product enumeration, the projection differentials
including zero auxiliary denominators, the endpoint replacements
and all 429 rational intervals for the overlap bound. They are
separate from the asymptotic proofs.

**Next step.** The fixed number of children in T §1 supplies a
uniform strict four-variable inequality. Common scales by
themselves need not give this, since a long arithmetic progression
has additive energy of order the cube of its size. Study what
near-equality of the three coordinate counts forces on the
*same* projected set at several resolutions in sync.md §5.
An effective bound must pay for any discarded mass of labels
and for the precision lost when directions are almost parallel.
This remains the obstacle before applying the tree argument
to arbitrary sets. A general improvement in the upper exponent
would still leave the gap to the lower construction.

## Three nonlinear projections and rounded heights · 21 December 2026

**Upper side.** [The new selection theorem](transverse.md) applies
to a balanced tree of fixed branching $B\ge3$ on $n=B^d$ points.
Distances at a first split at depth $j$ are within fixed factors
of $\rho_j$. The ratio $\rho_{j+1}/\rho_j$ can be arbitrarily
small, and is bounded above by a sufficiently small fixed constant.
No strip of width $s\rho_j$ can meet all children, for fixed $s>0$.
There are no restrictions on orientations. Under these assumptions
the exponent in the guaranteed subset size exceeds $212/1025$ by
a fixed positive amount depending on the parameters. The theorem
does not improve the unrestricted exponent.

[The angle proof](gradient.md) first got the result under an
additional finite test on the number of children per strip.
The central coefficient for four lists can be too large, for
example if five children out of six line up. I considered using
incidence bounds for approximate angles. Turning all such incidences
into exact ones simultaneously required an extra gap at a prescribed
precision. The proof in transverse.md avoids that requirement.
If three sufficiently different directions all have few bins,
a large set of points defines a bipartite graph. A row neighborhood
and a column neighborhood inherit separated tree distances.
On their product, a strict four-variable counting inequality bounds
coincidences of the third coordinate even after nonlinear errors.
Summing over rectangles gives a gain beyond one half. Pruning
rich bins makes the disk criterion apply to the surviving triangles.
Two independent adversarial reviews of this proof checked the
exponents and the hypotheses of D, S and N. We clarified the
rapid case hypothesis and the use of template sites before generic
perturbation. The cited earlier results remain inputs.

**Lower side.** [The height test](height.md) lifts the whole base
ball by rounding a strongly convex height. The leading coefficient
in the continuous signed positive definite kernel test cannot
beat that of [the projection construction](projection.md) for
bands, graphs with the stated upper Hessian control, or common
kernels at all phases. One arbitrary phase without that control
costs a factor two in the upper estimate. The same sharp coefficient
holds for any finite number of disjoint radial layers of squared
width at most $B^2$ with distinct discrete labels, even if the
label dimension grows. Here $B$ has the volume normalization of
height.md. The proof uses the horizontal marginal of a product
with an autocorrelation before radializing. The reviewers asked
to make the graph assumptions and the uniformity in the layers
explicit. These are limits specific to these tests.

**Other obstruction.** [Forced motion failures](notes/forced.md)
explains why changing only the last cut or the weights can leave
almost all red pairs failing with old cuts fixed. The blue bound
requires a specified prefix assignment and a certified last step.
Neither colour is asserted to represent actual equal radii.

**Checks.** Run the following in the repository root with Python 3.

```sh
for name in gradient transverse height forced; do python3 -B experiments/$name.py; done
```

These check central coefficients, rectangle counts, fibers, phases
and a two-stage model. They do not prove any asymptotic result.
[The newest k=5 GitHub lead inspected](https://github.com/lefttosolve2/open-math-agents/commit/64f88e7cc7b684dee13fca8ee4fde98fec8d7574)
concerns a local orthocentric configuration. I read the changed
Lean file, did not compile it, and use no result from it. The
[catalogue](https://erdosproblemaday.com/problem/827) still listed
the main question as open at this check.

**Next step.** Remove the strip assumption. When many projections
point in the same direction, their angles can be nearly constant
along a very thin arc. Try the lift and change of chart of
[binary trees](binary.md) on such arcs. The specific difficulty
is that on a tilted chart the two coordinates of a fixed fiber
need not inherit the original prefix gaps together. One must pay
for the extra height information without losing the strict gain
in (2) of transverse.md. Even that step would leave arbitrary
point sets without balanced hierarchies.

**Subsequent local step outside n656v4.** [The horizontal lemma](notes/axis.md)
allows an arbitrary second coordinate and multiple separated
vertical levels above each prefix. Each row or column of the
rounded graph can use at most one label per word, recovering the
gap argument. A referee pointed out that contraction must apply
even at unary levels. The note includes the counterexample to
omitting these checks. In an inverted shell a finite set of
directions gives horizontal separation after a small power loss.
The additional projective-ratio lemma in the same note
now gives a compatible frame for any fixed height transformation
on a subset of the shell. Its review clarified the dependence on
the transformation and the normal constraint. Run
`python3 -B experiments/axis.py` for 3,240 shell comparisons and
1,089 labels over repeated words. Choosing horizontal spacing
20 left a direction with only singleton fibers in the first
test. Spacing 24 creates nontrivial fibers in both directions.
No general bound relies on this choice. The next task is to
control off-subset denominators in homogeneous coordinates and
establish the common disk estimate by the choice of tested graph.
The case of a template collapsing onto a line at
every split remains open for general contraction profiles.

## Circumdisks, two hierarchies and dense lattices · 21 December 2026

[Random circumdisks](disks.md) · [PDF](output/pdf/disks.pdf) · [Checks](experiments/disks.py)

[Binary hierarchies](binary.md) · [PDF](output/pdf/binary.pdf) · [Checks](experiments/binary.py)

[Three evaluations](special.md) · [PDF](output/pdf/special.pdf) · [Checks](experiments/special.py)

[Dense lattices](packing.md) · [PDF](output/pdf/packing.pdf) · [Checks](experiments/packing.py)

**Scope and prior art.** The [catalogue](https://erdosproblemaday.com/problem/827)
still lists this as open. We rechecked the GitHub searches for
“Erdos 827” and for “circumradii” with “erdos”, excluding our repository.
No new full solution surfaced. The earlier finite subproblems and
the cases of 831 and 89 remain distinct from the present question.
The four notes do not claim a new general leading constant or
a new unrestricted exponent. No priority claim is certified.

**An inverse theorem for the unrestricted problem.** Define
$d(a,c)$ to be the probability that a uniformly random triangle
has exactly one of $a,c$ inside its open circumdisk. For
$0<\varepsilon\le1$ and $t=n^\tau$, $0<\tau\le1/1000$, a heavy
point has at least $n/t^{2-\varepsilon}$ points within distance
$1/t$ in this pseudometric. If $\alpha(P)\le n^{212/1025+o(1)}$,
then at most $nt^{-\beta\varepsilon/(200e)}$ points are heavy,
where $\beta=43/205$ and $e=1018/205$. The proof bounds the
energy of triangles touching the heavy points. Its main estimate
also works with the pseudometric defined using any nonempty
triangle subcollection and testing only those triangles.

Earlier rank sampling produced a loss of $3/410$ in the exponent
of the number of groups. Incorporating all the strict sign tests
in the first motion partition counts joint histories even for
disconnected sign classes. This reaches the dimension-two threshold
exactly for the criterion. Changing signs along a pencil of circles
can move a short interval through infinity. Using only the ordinary
interval loses this case. On two sets of 560 and 336 triangles,
76,028 threshold and tolerance tests exercised both kinds of arcs.
The review prompted the explicit sum of test degrees and the
orientation condition in the asymmetric variant.

**The earlier binary target.** For $n=2^d$ and comparable
distances $r^l$ at common prefix length $l$, $0<r\le n^{-100}$,
the proof saves a fixed positive power in selection, uniformly
in the angles. It uses a chart for each distance from a pivot
up to a fixed factor. Inside a block with $V$ children and $B$
distinct prefixes, four projected values satisfying an approximate
additive relation have count at most $n^{6\delta}V^3 B^{-0.4}$.
When $B>V^{0.48}$, three transverse small projections would give
at least a constant times $V^{2.82}n^{-60\delta}$, too many.
For smaller $B$ one controls the slope directly. At the final
common scale the supported products have count at most $M^{1.492}$
per pivot and radius. This beats the required exponent by
$7/10250$. The net gain in selection is much smaller.

The first version had no room for the interval grid in Case 1.
The review exposed this and the final choice $e_1=10^{-24}s_1$
fixes it. A second review checked the modified scales, including
the relaxed hypothesis $r\le n^{-100}$ in place of $\exp(-n)$,
and the hypotheses used from the earlier project notes. The script
checks the margins, 259 finite subtrees, all 4,095 nonempty
graphs in a three by four rectangle and one example with actual
pruning. It does not instantiate the asymptotic regularization.

**Two axes with common digit weights.** On the product of two
binary digit sets with common ratio $0<r\le d^{-12}$, $n=4^d$,
arbitrary general-position perturbations of norm at most
$r^{10d}$ give $\alpha(P)\ge n^{1/2-o(1)}$. This is a different
hypothesis from the arbitrary-angle binary tree. Every actual tie
induces a polynomial identity, so we can evaluate it in several
integer grids. Base 2 alone admits spurious parallelograms
from carries. Together with base $-2$ it detects digitwise sums.
We used [Ghosal, Goenka and Keevash, Theorem 1.3](https://arxiv.org/pdf/2509.06935#page=3)
to count the remaining cyclic quadruples, including those
obtained by a half-turn. At base 3 the pattern count gives
$\sum_S w_S^2\le10^{2d}$. A random affine image of a binary
Sidon set also controls affine-dependent six-label events.
The review checked the source and the probability calculation.
At $d=2$, eleven additional evaluations certify 1,084, 1,880
and 4,220 polynomial ties on four, five and six labels among
the 512 eligible triples.

**A finite-dimensional improvement on the lower side.** For
$L=\log k/\log\log k$ let $U_k$ be the optimized continuous
shell benchmark of packing §6, including signed kernels.
The new lower bound is
$n_k\ge(1+(2-o(1))\log L/L)U_k$. We choose a lattice close
to the packing supremum and smooth the kernel on a fundamental
domain. Its covariance can be anisotropic, so just using an
average radius is insufficient. A quadratic correction to the
host shell absorbs the resulting error at relative cost $O(1/d)$.
The unconditional estimate uses
[Klartag, Theorem 1.1](https://link.springer.com/article/10.1007/s00222-026-01412-w).
The improvement to 3 in the comparison is conditional on
[Gu's preprint](https://hexagonmath.org/pdf/2612.02192v4#page=1).
These factors are relative to the optimized continuous test.
The speed of convergence of the older projection construction
is unknown at that precision, precluding a numerical second
term after $0.308909319651716\ldots$. The review prompted a
clarification of where the upper and lower bounds on the sphere
integral are used. The tests include a signed autocorrelation,
4,067 exact density identities and 45 covariance checks.

**Remaining obstruction and next experiment.** These reviews
were adversarial AI reviews, conditional on the cited results.
Computations test finite steps only. The argument for a binary
tree uses a uniform gap at every digit. With large branching a
long arithmetic progression can have additive energy of order
the cube of its size. The disk criterion still needs a positive
dimension deficit. Try the following local test on an arbitrary
set. Fix two separated pivot and anchor groups. Restrict the
circumdisk distribution to triangles with one vertex in each,
letting the last vertex vary in a third group. Compare the
sign classes in that group for three different pairs of groups.
Either extract heavy points for the restricted disk metric at
a polynomial scale or show that the three induced projections
have too little common concentration to saturate the sign
partition bound. A useful test case is a tree with successively
larger Cartesian grids of children. The main cost to control is
the number of different local tests, since the current bound
can absorb only a small power loss. Even an unrestricted upper
power gain would still leave the lower-bound gap.

### Further tests outside the submission

The [sixteen-copy example](notes/restriction.md) tests the need
to recompute the metric. Place product sets with interleaved
digit exponents at the centers of a four by four grid. On the
whole sample every ball at radius $1/t$ has size $O(n/t^2)$
for $1\ll t\le\sqrt n/4$, because two exterior probe groups
detect intermediate rows and columns. Inside one copy of size
$N=n/16$, sample the triangles again using just that copy. Now
every ball has size $\gg N/t^{3/2}$ at the small polynomial
scales of the theorem. A degree-four determinant can keep the
same leading term after more than half of the two words are
changed. The exceptional determinants require at least two
prefix collisions. This rules out a direct argument by heavy
points on the whole sample alone. It leaves the method on
induced subsets viable.

The [variable distances note](notes/variable.md) separates
prefix length from geometric depth in the binary proof. It
controls both ratios of prefix counts and populations on
the selected intervals. It covers the fourth-power pattern
in the single-copy example. The argument still requires
nontrivial mass at arbitrarily small positive fractions of
the log-distance range, with a vanishing fraction as the
geometric depth goes to zero. Both working notes received
independent adversarial AI reviews. We corrected the two
intermediate exponents for variable depths and confined
the whole-sample claim to an upper bound on ball sizes.

The [finite checks](experiments/restriction.py) found 68 zero
determinants among 1,820 quadruples in an exact, unperturbed
two-digit example, all with at least two prefix collisions.
They checked 24,576 strict exterior probe comparisons and the
multiset property up to four terms for $d=4,10,24$. These
examples do not serve as general-position witnesses.

**Next step.** For four labels $a,x,b,z$ in the complex plane,
test separation by the angle modulo $\pi$ of
$(x-a)(b-z)/((x-z)(b-a))$. The magnitude of its gradient at
label $i$ is the product of the two opposite diagonal lengths
divided by $\prod_{j\ne i}|p_i-p_j|$, with the diagonals taken
in the order of the four factors around the cycle. Test this
first on a balanced tree with four children at each step
forming a uniformly nondegenerate parallelogram. For each of
the three independent sampled labels freeze the prefixes until
its nearest neighbor separates. Try to show that at least one
remaining digit per level changes the angle by a controlled
amount, and bound the simultaneous cancellations by counting
choices on the three trees at the same effective scale. Prove
such a bound or identify which distribution of separation
depths defeats it before applying this to larger branching.
This last proposal has not been verified.

## Distance scales and conditional ranks · 21 December 2026

[Distance scales](annuli.md) · [PDF](output/pdf/annuli.pdf) · [Checks](experiments/annuli.py)

[Separated clusters](gaps.md) · [PDF](output/pdf/gaps.pdf) · [Checks](experiments/gaps.py)

[Joint partitions](joint.md) · [PDF](output/pdf/joint.pdf) · [Checks](experiments/joint.py)

**Scope.** These three partial results leave the general bounds
at the top unchanged. The [problem page](https://erdosproblemaday.com/problem/827)
still lists the problem as open. In a fresh GitHub search, the
[Lean reduction on isolated bowties](https://github.com/lefttosolve2/open-math-agents/commit/e46ada6f1a94e87bc4eb4f98f9dbedb48fb0d2a0)
uses 37 points in a subproblem for $k=5$. The
[hyperbola and Cassini commit](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler/commit/e1a584bce4a7122a958d1b8e751ecd66f153a610)
contains special identities and files for $n_4\le9$.
I checked the scope in the actual changes. I did not compile
those Lean modules and none of our proofs uses them.
The other hits with “circumradii” and “erdos” were again
the problems 89 and 831 and the axiomatized gallery entry
discussed below. No general resolution surfaced. Priority and
human verification are open.

**Results.** Let $\gamma=212/205$, $e=6-\gamma$, and let $\alpha$
be the largest size of a subset with all circumradii distinct.
At any origin let $B$ be the maximum occupancy of a factor-two
annulus. Set $L=\min(n/B,n^{11/16})$. Then up to logarithmic
losses
$$
 \alpha\gtrsim(n^\gamma L^{3569/50840})^{1/5}.
$$
For $\alpha\le n^{\gamma/5+o(1)}$, at **every** origin and
every fixed $0<\tau\le1/2$, all but $O(n^{1-\tau/20})$ points
must be in at most $n^\tau$ dyadic annuli. A first argument
required additional sparsity of the slopes to every pivot.
It could not handle cancellation near circles and lines.
The replacement fits each class to a circle or line in the
coordinates $1,x,x^2+y^2$, works with the signed reciprocal
diameter, and uses an interval covering bound for the terms
where no single residual dominates.

For $0<a<1/100$ put $\epsilon=a/10^6$. In a set of diameter
at most one with $n^{a+o(1)}$ clusters of size at most
$n^{1-a+o(1)}$, suppose the intercluster separation is at least
$\rho\le n^{-10}$ and the diameters at most $\rho^D$ for
$D=(10^{12})^{10^8+10}$. Then
$\alpha\ge n^{(\gamma+43\epsilon/410)/5}$ for large $n$.
One example is a balanced binary hierarchy with pair distances
comparable to $\exp(-2^j)$ at the first differing digit $j$.
The proof first projects the lifted set onto a plane preserving
areas across distinct clusters, even at collinear planar markers.
It then separates the height and direction tests, using conic
arcs in one case and a crossing bound on rich narrow strips in
the other. The gap hypothesis cannot be removed by treating
the fine labels in a cell as exactly coincident.

For the joint bound we pool matched pairs across all first
anchor groups in one motion tree and across all second groups
in another. For two common balanced partitions into $m$ groups
each, the exponent needed on the fraction of supporting group
pairs per pivot and radius falls from $122/205$ to $104/205$,
up to $m=n^{11/17}$. The elementary rank sampling argument
still gives only $1/2$, missing by $3/410$. Using a single
grouped endpoint gives a different conditional test. For a
sequence with energy at least $n^{e-o(1)}$, there must be
$n^{3-o(1)}$ triangles such that for every ordering, changing
the third point uniformly lands within rank distance $u$ at
the first point with probability less than $u^\zeta$. This
holds simultaneously for $n^{-\delta_1}\le u\le n^{-\delta_0}$,
for any fixed $0<\delta_0<\delta_1<1/2$ and $0<\zeta<101/205$.
It does not rule out such configurations.

**A failed dichotomy and a way around the example.**
[Four digit grids](notes/digits.md) block the chart, annulus
and gap criteria even after passage to any subset of size
$n^{1-o(1)}$. They also block the balanced global rank test
on the entire sample. This is a limitation of these methods.
Generic perturbations can make every radius distinct.
Even without genericity beyond general position, one can pick
the pivot by the first nonconstant horizontal digit in a
triangle. This reduces the level set to a thin neighborhood
of a monotone graph. It gives $\alpha\ge n^{263/1230-o(1)}$
for the example and $n^{467/2050-o(1)}$ for a variant.
The first trial with three binary digits and equal base ratios
had only two separated rows at the chosen width. A finer
horizontal scale allowed all eight rows, after reducing the
perturbation to meet the last-digit error bound.
The [exact experiment](experiments/digits.py) checks that
variant. This separate example is outside the three papers.

**Checks and reviews.** The annulus experiment makes 336 exact
comparisons on 168 triangles close to a line or circles of
opposite signed curvature. It prescribes reference fits and
does not optimize them. The joint test uses exact ranks with
ties in the 16-point projection, finding 4,502 valid ordered
witnesses over six trials. The gap test checks exponent margins,
four collinear-marker projections and 32 finite conic tests.
Its local scale $\rho^{200}$ does not instantiate $D$. The
digit test checks 18,816 surviving triples on 64 points.
Separate adversarial reviews of the final notes found no
unresolved objection relative to the cited estimates. Changes
include explicit summation over repeated products, the simultaneous
range of rank scales, a subdivision for subpolynomial size
losses and the independence of the normalized graph test from
the pivot. These are AI reviews and computational checks only.

**Remaining obstruction and next experiment.** Try comparable
horizontal and vertical steps $s_j=\exp(-nj)$ with arbitrary
orientations in a balanced tree. A descent of $o(\log n)$
levels from $j\asymp\log n$ cannot make $s_{j+L}\le s_j^D$,
and the odd-digit estimate no longer controls the determinant
error. For a fixed early pair of branches, record the direction
from one branch to the other. Count pairs of later descendant
subtrees that can both hit a narrow strip through the first
point. The goal is to bound surviving anchor products per
pivot and radius by $m^{2-104/205-\eta}$ outside a power-small
fraction of triples for some fixed $\eta>0$. Sorting the other
endpoint by radius separately at every pivot is insufficient.
The corresponding list of matched comparisons then changes
with the pivot and cannot be fed directly into the incidence
bound of [nested partitions](nested.md). Even a new upper
power would leave the lower-bound gap to be closed.

## Shared groups and two projections · 21 December 2026

[Shared groups](shared.md) · [PDF](output/pdf/shared.pdf) · [Exact tests](experiments/shared.py)

[Projection estimates](tubes.md) · [PDF](output/pdf/tubes.pdf) · [Exact tests](experiments/tubes.py)

**Scope.** These are two partial results. The general upper and
lower bounds at the top are unchanged. Rechecked the
[catalogue](https://erdosproblemaday.com/problem/827), the
[community database](https://github.com/teorth/erdosproblems)
and GitHub commits with “circumradii” and “erdos” or “projection”
outside this repository. Of the apparent matches, the change in
[open-math-agents](https://github.com/lefttosolve2/open-math-agents/commit/958ed085e8f50aafd1263542330d4aeeff7bee51)
concerns problem 89. Those in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/commit/477aa813a552b697c2643eaec02bcf46c18aa402)
and [sallerk's notes](https://github.com/sallerk/erdos-notes/commit/f3bcf27b9ca521e56783728319f6e395d8eb4dbf)
are on problem 831. The [Lean gallery audit](https://github.com/rjwalters/lean-genius/commit/a8995f604abe5b51db765a8f7992b25386829ea0)
records two axioms in its entry on 827, including the previous bound.
The underlying cube and shell constructions are discussed below.
No full solution surfaced. This does not certify priority.

**Unconditional changes.** Write $E$ for the sum of squared radius
multiplicities and $\gamma=212/205$. For an arbitrary subcollection
of $T$ triangles the bound is now
$E\lesssim n^{6-\gamma}(T/n^3)^{43/205}$, allowing polylogarithms.
Consequences include a new estimate on short lists of radii and
moment control up to $367/162$. For a fixed number $n$ of anchors,
increasing the number $q$ of pivots from $n$ to $n^{16/5}$ saves
a factor $(q/n)^{90/205}$ in the mean pinned energy. This uses
both anchor and pivot counts on the lower-degree components.

If the points are grouped into $m\le n^{11/16}$ sets of size
$O(n/m)$, each radius must be shared by many group triples to
sustain the old energy exponent. A uniform support bound
$m^{493/205-\eta}$ outside $n^{3-\eta}$ exceptional triangles
would improve the selection exponent when $m$ grows as a power
of $n$ and $\eta>0$ is fixed. Ordinary polynomial partitioning
gives only $O(m^{5/2})$, missing by $39/410$ in the exponent.
Optimizing just the numerical moment inequalities left this gap
unchanged. A second attempt via [Radon transforms](notes/radon.md)
controls disks for growth exponent greater than one.

**New geometric criterion.** In the unit disk, suppose every
ball of radius $n^{-0.43}\le r\le1$ contains at most $C n r^\tau$
points, with arbitrary fixed $C,\tau>0$. Then for some
$\epsilon>0$ depending only on those constants
$\alpha(P)\gg n^{(\gamma+\epsilon)/5}$. No explicit numerical
value of $\epsilon$ is claimed. The result also allows suitable
projective changes of the paraboloid lift while retaining the
original radii. Its main external input is
[Ren, Theorem 1.13 and Remark 1.14(a)](https://arxiv.org/pdf/2309.04097v1#page=5).
It uses subprobabilities, one exceptional set for all tube radii
and a bound on concentrated pairs restricted to eligible products.

The initial version relied on polynomial separation of some four
lifted points on every large subset. Near a circle that argument
can fail at arbitrarily many successive scales. The new proof
extracts disjoint classes minimizing the vertical slab width.
A much larger population close to a class restores a polynomial
determinant bound after an affine transformation. In the remaining
case fix the last pivot and two earlier classes. Change height
using the pivot and both classes, and restrict to pairs whose
common plane is transverse to both class planes. This suffices
for the second use of Ren even when an individual class projects
close to a line. Normalizing the quadratic on the space of planes
through the pivot and using one row of its matrix when the
gradient is small removes any condition-number loss.

**Adversarial checks.** The first review led to explicit padding
at tiny group sizes and a wall-free bisection argument. Tests now
use 24 distinct partitions and three nonempty collections each.
Three independent adversarial reviews of the projection argument
checked the external theorem, quantifiers, two chart cases and
summation. We made explicit the fixed sets of passing pairs at
each pivot before deletions by other pivots, and the restrictions
on the small exponent and padded size. The second script checks
all 560 triangles in each of two charts, the quadratic pullback,
projected equations and centered differences in exact arithmetic.
These reviews and computations are not external peer review.

**Remaining obstruction and next experiment.** The lacunary
example in §8 defeats all the bounded projective charts on all
large subsets. A [stronger example](notes/lacunary.md) treats
lists of rational and logarithmic measurements. Such examples
can themselves have large rainbow sets. More subtly a multiscale
population profile $F(t)$ as in §2 could have $\inf F(t)/t=0$
even if it is positive at every fixed $t>0$. Normalizing inside
one cell of size $n^{1-c}$ loses a fixed power before the
selection estimate is applied. The present proof cannot absorb
that loss uniformly.

**Additional experiment after 7t9a73.** The
[rank calculation](notes/ranks.md) and [code](experiments/ranks.py)
are working material outside the submission. They give a
sufficient condition in terms of the mean change $V$ of the
empirical radius rank at a fixed pivot after replacing one
anchor by another in its group. The required power is
$V\le m^{-122/205-\eta}$. On three 64-point sets contiguous
grouping did better than interleaving in all nine comparisons.
A second run by an independent reviewer reproduced all 18
entries. The script also checks strict ordering on 1,458 probe
triples in a rational example.

**Why that strategy stops.** A nested sample of circle cuts
gives $V\ll m^{-1/2}\log n$ with balanced group sizes. Four
separated, differently scaled copies of a grid with exponential
gaps can force $V\gg m^{-1/2}$ for every balanced partition of
the full set. Two families of probe triangles independently
read off the row and column of a target. At the same time no
bounded projective chart satisfies the ball condition on a
subset of size $n^{1-o(1)}$. An adversarial check found no
objection to these two estimates. Perturbing generically can
make every radius different, so this is an obstruction to the
method and not to the conjectured selection itself.

**Local check and next step.** For one probing family alone,
row grouping gives rank variation at most $1/l$ with $l$ groups
and an energy saving $l^{-83/205}$ on that product. For the other
family use columns. This uses the same strict separation as the
1,458 exact tests. It leaves out all triangles internal to any
grid. Look for an adaptive partition into $n^h$ coarse pieces,
with $h$ smaller than the new saving, for which almost all
products admit a common choice of anchor groups per product.
A different partition for every single pivot would lose the
shared estimate S (6). A separate
[sign transfer calculation](notes/traces.md) reduces a fixed
sample to seven variables but shows why sampled signs alone do
not limit the number of possible ties.

## Arrays and displacement grids · 21 December 2026

[Three arrays](arrays.md) · [PDF](output/pdf/arrays.pdf) · [Exact tests](experiments/arrays.py)

[Displacement grids](displacement.md) · [PDF](output/pdf/displacement.pdf) · [Exact tests](experiments/velocity.py)

**Scope.** Both results are partial. Neither exponent for the
unrestricted problem at the top of this file has changed.
We checked the [catalogue](https://erdosproblemaday.com/problem/827),
the [community repository](https://github.com/teorth/erdosproblems)
and GitHub commits for circumradii outside this repository. We
again found [Ranbaixin's shell](https://github.com/Ranbaixin/palomar-sidon-shell)
and [open-math-agents](https://github.com/lefttosolve2/open-math-agents),
covered in earlier entries. We found no full solution in this
search. The catalogue still lists the problem as open. For context
see [Erdős's 1975 problem list](https://www.renyi.hu/~p_erdos/1975-41.pdf#page=2).
Searches cannot guarantee novelty.

**Why three arrays.** The abstract product construction in
[the Cartesian reduction](notes/cartesian.md) has each pair in
at most one triple. It could therefore survive the usual
two-circle bound. The new proof excludes a positive density
of those triples even with repetitions outside rows and columns
and one prescribed radius per first index. We fix six auxiliary
indices, obtain algebraic choices from pairs of short records
and use a dimension descent with density loss. Bounded complexity
uses [Guth–Zahl 2.4](https://arxiv.org/pdf/1503.02173#page=3).
At a dominant nonexceptional component, independent conjugates
force three double covers with one common centre of symmetry.
Parity along moving divisors leaves just one type of bidegree
$(2,2)$ curve, which persistent double contacts exclude.
The savings are $1/63$ in the exponent with variable radii and
$1/56$ with one fixed radius. The latter passes to arbitrary
finite groups by a three-index parametrization of multiplication.

The [script](experiments/arrays.py) constructs 12 rational points
in general position realizing all eight triples at $s=2$, and
checks the precise lifting factor for six different labellings of
the group on three letters. The small example rules out extending
a bare forbidden-pattern assertion to all sizes. The proof gives
no bound on how frequently this pattern must occur among arbitrary
equal-radius triangles. That missing implication is substantive.

Section 7 makes the obstruction precise. The low-rainbow abstract
colourings of [rich comparisons](pivots.md) §4 can satisfy the
stronger bound $O(s^{5/2})$ for **every** array and every permitted
list of prescribed colours. A union bound handles partial arrays
with distinct filled entries. Independently sample about $\sqrt s/10$
indices on each axis and blank all repeated entries. Conditional
on a given success being sampled, it survives the blanking with
probability at least one half. This transfers the estimate to
all arrays. An independent adversarial review checked this
argument. Thus trying to force arrays from the earlier numerical
bounds alone cannot work.

**Counting motion failures.** The new argument fixes velocity walls
to compare the change in each measured coordinate with a real cut.
The motion duration is exactly one. This yields a box for the
displacements in each history. In the position tree add a weighted
partition with weights given by numbers of close neighbours at one
scale. The number of occupied measurement cubes a translated
box can see is controlled in the original plane. Thus a list of
polylogarithmic length costs only logarithmic powers even in the
count of cubes. At the endpoint we obtain a sufficient exponent
$693925/144254=4.8104385\ldots$ for the selection threshold when
only $\lesssim n$ pairs are within $n^{-450239/832710}$, allowing
the joint measurements of §1. The proof also gives a separate
angular condition and an estimate for groups of points with
independent measurement lists.

**Rejected calculation.** An early count of the spacing contribution
dropped a factor of $D$ in the diagonal term. It suggested
$t=0.0028$, which this argument does **not** justify. The correct
mass ratio contains $P^2 QD/n$, apart from the degree losses.
Keeping $(P/Q)^2$ in that term and balancing the scale of the
other part gives $t\le146/83271$. The new proof uses this
restriction throughout. Independent adversarial checks also
prompted clarification of the inherited angular intervals, the
sign in the grouping, and the logarithmic overhead for horizontal
overlaps. Reviewers checked the revised proofs and the cluster
extension without outstanding mathematical objections. This was
an internal AI review.

[Finite regressions](experiments/velocity.py) check all affine
exponent margins by rational arithmetic at their corners, 924
ordered minors, 220 distinct radii on 12 points, 90 directed
displacement tests and a configuration of 18 points with 26
ordered overlaps between 20 intervals. The first attempted set
of rotation parameters for the last example had a collinear
triple and was rejected by the exact test. The tests do not
establish the geometric theorems.

**Obstruction and next step.** Section 7 proves that optimizing
all the permitted measurements still misses some sets with every
radius different. Section 8 shows that arbitrarily chosen internal
configurations can satisfy the necessary local concentration
test, even on large subsets. To control actual equalities, §9
bounds the energy using the number $K$ of overlaps between
intervals for triples of clusters. For $m$ balanced clusters
of size $s$ and $e=4+3(66/205)$, the bound is

$$
 E\lesssim s^e K+\min(m^4s^e,n^3s^2).
$$

If the clusters are sufficiently small at fixed markers we can
use the energy of the markers for $K$. With both levels near the
general upper bound this gives no power gain. For general
clusters the intervals may overlap without any actual repetition.
The next step is to count **actual** common radius supports in
pairs of index triples and test whether near saturation forces
many compatible choices across the same three arrays. A weaker
target is a power loss in the union-of-six-clusters estimate
when the same cluster occurs with many different partners.
[Feature tests](notes/features.md) and [thin packets](notes/packets.md)
record two other exploratory approaches. These drafts are outside
both proofs. The latter explains why a change of horizontal
order alone does not force the red paths needed by the previous
combinatorial argument.

## Definable curves and the remaining obstruction · 21 December 2026

[Note](definable.md) · [PDF](output/pdf/definable.pdf) · [Exact examples](experiments/definable.py)

The [catalogue](https://erdosproblemaday.com/problem/827) still
lists the full question as open. We rechecked
[the database](https://github.com/teorth/erdosproblems), searched
GitHub for recent circumradii commits outside this project, and checked
the catalogue for new submissions. The searches again turned up
the earlier work by Ranbaixin and open-math-agents discussed below.
No source we found settled the unrestricted threshold. The four
recent receipts yud68a, 4869ne, 8x27nj and mjwfs3 did not yet have
public review pages at this check. Search coverage is incomplete.

**New results submitted for scrutiny in the note.** On curves from
a fixed o-minimal family we get a rainbow set of size
$\gg n^{13/40}\log^{1/5}(2n)$ and at least $\gg n^{13/8}$
different radii. Uniformity is over a given family. Fitting an
arbitrary finite configuration with an interpolating polynomial
of growing degree would lose control of the constants. The
algebraic pieces use [the previous curve bound](close.md). On
the remaining pieces the new result follows from a structural
theorem for arbitrary point sets, with no definability requirement
in the latter theorem.

* Suppose every pivot pair matches every base tuple in two lists.
  For a sufficiently large base list, apart from pivot pairs whose
  two points lie on one bounded-degree plane curve, all pivot pairs
  belong to at most two graphs of isometries sending all first bases
  to their partners. Two are sometimes necessary. If any paired
  base lengths differ there are no such graphs. The polynomial
  exception is needed, as [the hyperbola example](rigidity.md) §8
  shows. This classifies a complete product. It does not bound the
  total number of comparisons when large products are absent.
* The first draft handled analytic germs via derivatives of the
  Schwarzian. We can avoid that analysis. The signed power of the
  pole rules out nonaffine graphs with more than eight ordered
  tuples in general position. Relative isometries reduce to a
  half-turn. After cutting at changes of monotonicity of absolute
  curvature, the remaining nonidentity graphs meet an arc in only
  boundedly many pairs. We use the finite-list version of the
  incidence theorem and remove identical unordered bases.
* The global and pinned energies on those arcs have exponents
  $35/8$ and $7/2$. In the selection argument a sampling slack
  $1/1000$ absorbs the codegree loss with room to spare. The
  larger slack used for the previous exponent would not follow
  from the same uniform $1/80$ bound.
* Independent AI adversarial reviews checked the finite product
  argument, the role of conjugation and exceptional projections,
  the example requiring two graphs, the incidence hypotheses,
  selection and the revised monotone-curvature proof. We specified
  the grid range, precise independence convention and scope of
  uniformity. There were no remaining objections to this note.
  The earlier algebraic paper has not been independently certified
  in full by the site. No formal or human review is implied.
  Run `python3 -B experiments/definable.py` for exact
  determinant, rational-radius and exponent checks. The integer
  example has 20 pivot pairs and 16 base tuples on 46 points.
  The rational example has six pivot pairs and all eight orders
  for two bases and a nonaffine map on 20 points.

The sources used here include
[Raz](https://arxiv.org/abs/2510.12191),
[Chernikov, Galvin and Starchenko, Theorem 5.14(1)](https://arxiv.org/pdf/1612.00908#page=27),
[Coste, §§2 and 6](https://arxiv.org/pdf/2611.32426),
[restricted analytic functions, Corollary 2.6](https://people.maths.ox.ac.uk/bays/misc/RanQE/RanQE.pdf#page=5)
and [Duke, Lefmann and Rödl](https://onlinelibrary.wiley.com/doi/abs/10.1002/rsa.3240060208).
The scope of the submission is just the new note and its checks.

### Work on arbitrary sets outside the submission

* [Travel](notes/travel.md) addresses the previous next step.
  Holding the six invariants of a straight path fixed does not
  produce a cheap last cut. A globally valid polynomial must
  have travel degree of order at least $h$ for lists of at least
  $h$ pivots. A configuration near circles forces a positive
  fraction of matched straight paths to visit order $h$ chamber
  closures. We can realize about $n^{146/205}$ distinct sextics
  with $n^{59/205}$ pivots each in this picture, far below the
  required $n^{556/205+\eta}$. This does not control curved paths.
  Normalizing one clock by its endpoint gap also failed to give
  a bound. Projecting the speed from a cut of degree $h$ can
  cost degree of order $h^2$, exceeding the available savings.
* [Minimax](notes/minimax.md) fixes a dense collection of failed
  pairs and a second collection of dispersed successful pairs
  **before** the motions are chosen. The two-tree argument also
  gives both colours inside every large subset of surviving leaves.
  On Cartesian sublists with local density bounds we can rebuild
  the motion trees and save the density to the power $17/18$.
  This sharpens the two-block calculation, giving slack $t/108$.
  The [rational check](experiments/minimax.py) covers the density
  and quantifier variants. These are exploratory necessary conditions.
* A purely combinatorial colour argument encounters the
  matrix multiplication pattern even with strong local density.
  [The grid example](notes/grid.md) also realizes the colours
  and balanced motions for a single experiment. It permits a
  reassignment avoiding every failure. Its abstract triples have
  no asserted equal-radius realization.
* [Parameter fibers](notes/fibers.md) is a separate, preliminary
  attempt to control the base side of the algebraic exception.
  It needs review, especially for moving zero divisors. Even the
  proposed estimate does not close the gap in the partition
  calculation. No conclusion in the new paper depends on it.

**Next step.** For $t=50\eta$ use the fixed oriented pair sets
at the end of the minimax calculation. Their average loss would
be at most $n^{-0.46t+o(1)}$ for every admissible experiment.
Seek an assignment giving at least $n^{-0.4t}$ successes on the
fixed red set. In particular test whether the variable slope and
clock construction of the grid example can be made uniform for
arbitrary secant slopes and horizontal gaps with the required
local chamber capacities. A single argument about the number
of crossings of straight paths cannot supply this. The other
direction is to use the exact equal-radius equations to rule out
the required links at once across many pivots. This is the present
mathematical obstruction. The gap between the unrestricted lower
and upper bounds remains.

## A further reduction for the next step · 21 December 2026

[Working calculation](notes/resistance.md) · [Rational check](experiments/resistance.py)

The two-cut calculation now has a stronger consequence for
arbitrary paths. This extends the analysis of the obstacle in
the submitted proof. It was added after the mjwfs3 snapshot.

* For each large first label, cut its own list once more at
  $h=\lceil n^{76\eta}\rceil$. If even one admissible motion
  can stay inside the closures of at most $h^{1/34}$ chambers,
  assign that comparison to each of the chambers in this cover.
  Their combined cost is below the required energy by a power
  of $n$ with exponent $\eta/27$ before logarithmic losses.
  A separate estimate pays for all comparisons with no large
  label. This forces many sextics on which every such motion
  must cross many chambers. The family can depend on the cuts.
* Two independent reviews checked the estimates and the
  closure argument. Using a strict derivative band handles
  witnesses on a wall. Opposite orientations use a spanning
  tree on the closed subsets of the time interval, losing at
  most two pivots per tree edge. The final statement specifies
  the required horizontal separation and the initial overlap
  deletion. Run `python3 -B experiments/resistance.py` to check
  the exponent identities.
* A naive eight-variable cutting at scale $S^{6/7}$ spends
  the full membership budget in (6) and misses the target by
  $n^{11\eta}$ for a typical first list of size $n/S$.
  Reusing a second independent motion partition at each label
  also falls short. The label already correlates the endpoint
  motions and the product crossing estimate no longer applies.

**Next step.** Seek second cuts in seven variables on which
the straight interpolations for many assigned quadruples visit
few chambers. Check whether a partition using the six invariants
of a straight trajectory and the remaining travel coordinate
can limit the number of roots along the trajectory without
losing the needed bound on pivots per chamber. Merely bounding
the number of roots by $O(h)$ is too weak. Try this first in the
remaining [one-sided case](notes/diffuse.md), where the other
endpoint still admits a balanced family of motions.

## Rich comparisons · 21 December 2026

[Proof](pivots.md) · [PDF](output/pdf/pivots.pdf) · [Exact checks](experiments/pivots.py)

* For an ordered quadruple $Q=(a,b,c,d)$ write $r_Q$ for the
  number of other points $x$ with $R(xab)=R(xcd)$. A single
  partition works for all ranks by preserving comparisons
  against the full list of separators. Only $O(D)$ radii can
  occupy too many groups. Apply Cauchy–Schwarz once inside
  each remaining radius. With
  $V=(u^3(1+n^{-3}\sum_Q(r_Q-u)_+))^{1/4}$, we get energy
  $O(n^{19/4}V)$ and a rainbow subset of size
  $\gg n^{1/4}(\log(2n)/V)^{1/5}$. The logarithm uses
  [Duke, Lefmann and Rödl](https://onlinelibrary.wiley.com/doi/abs/10.1002/rsa.3240060208).
* The tempting constant bound for individual $r_Q$ fails at
  every scale. One absolutely irreducible sextic can have
  $n-4$ valid pivots by Bézout and smooth real continuation.
  The reproducible example has 42 points including 38 pivots.
  The verification isolates roots and uses integer interval
  bounds on all 11,480 triple and 111,930 quadruple determinants.
  The smooth rational point in [the original example](incidences.md)
  lies on the line through two anchors. We use it only in the
  argument for irreducibility.
* At $D=n^{66/205}$ the matched sextics satisfy
  $\sum r_Q^{278/73}\lesssim n^{278/73}$. The schedule with
  denominator 10 permits interpolation of selected mass,
  crossing loss and obstruction loss with weights $14,2,1$
  divided by 17. To count both orientations the pivot wall
  includes the determinant of the moving triangle.
* For $0<\eta\le10^{-4}$, energy at least $n^{1018/205-\eta}$
  forces at least $n^{556/205+\eta}$ distinct matched irreducible
  sextics with richness between $n^{59/205-4\eta}$ and
  $n^{59/205+2\eta}$. The lower bound survives the exclusion
  of any $n^{1-5\eta}$ pivots. A single pivot and radius support
  at least $n^{9\eta/5}$ disjoint bases with all these pairwise
  comparisons. Distinctness follows by recovering the second
  line from the polynomial when one base is shared, and by
  intersecting with an auxiliary quartic in the disjoint case.
* Two cuts started from the full pivot set must have large
  intersections of the corresponding lists for almost all
  representatives. A second construction per first label is
  allowed. The sum of intersection sizes is $n^{1+o(1)}S^{12}$
  at most, by the wall crossing bound. Apply the full
  [Sharir–Zahl theorem](https://arxiv.org/pdf/1604.07877#page=5)
  with loss $\eta/72$ to the small intersections. The restricted
  incidence estimate in [the nested note](nested.md) alone
  does not apply at these sizes.
* Uniform proper random triple colorings match the powers of
  the numerical list and energy bounds and have even smaller
  comparison counts. Yet every sufficiently large subset has
  many disjoint ties. This shows a limitation of extraction
  based only on the numerical inequalities. These colorings
  cannot be realized by the point sets in the problem.
* Separate adversarial reviews checked the energy transfer,
  nested counts, smaller components, conditioning on proper
  colorings, the two-cut argument and the finite example.
  The reviewers requested an explicit $n\ge3$, the full
  initial pivot list for each cut, and explicit handling of
  small intersections. We incorporated these and rechecked
  the stronger conclusions about excluded pivots and disjoint
  bases. The reviews are by AI agents. No external human
  review or formal verification is claimed.
* Checked the [catalogue](https://erdosproblemaday.com/problem/827),
  [teorth database](https://github.com/teorth/erdosproblems)
  and GitHub commits mentioning circumradii again. The results
  included the previously examined lower bound of Ranbaixin.
  No complete solution identified. See [prior work and independent
  checks](PRIOR-ART.md) for what we use from other submissions.

**Approaches still short of a bound.** Normalizing the first
motion to its own horizontal length makes the other motion's
clock depend on the first pair and spoils independence of the
two assignments. Projecting out the relative speed introduces
a quadratic cost in the wall degree. Merging histories with
the same pivot list creates correlated pairs of nodes. None
of these attempts justifies another round on the remaining
[one-sided failures](notes/diffuse.md).

* [Two-colour calculation](notes/cartesian.md). Removing vertices
  of low internal weight in one of two classes would suffice
  if the remaining set had size at most $n^{1-3/100000}$ up to
  logarithms. A linear triple system on pairs of indices shows
  why merely changing the pivot need not achieve this.
* [Planar support calculation](notes/support.md). A crossing
  argument limits the number of ordered pairs of test chambers
  occupied after removing some old chambers. The test is a
  polynomial in two variables. We still cannot transfer the
  restriction to an arbitrary cut in eight variables. Both
  calculations are exploratory and outside the submitted proofs.

**Lower-bound direction.** The fourth-moment construction below
reaches the same limit as the earlier pair relaxation. To go
further, write the matrix indexed by triples, including the
six-index entries for disjoint nearby triples. Test the required
mass in these entries by a Schur complement. Another possibility
is to replace the host configuration so the persistent radius
ties are no longer just parallelograms.

## Fourth moments and a cubic obstruction · 21 December 2026

[Proof](moments.md) · [PDF](output/pdf/moments.pdf) · [Exact checks](experiments/moments.py)

For fixed shell parameters $a,r$ away from equality, the transition
at $a=\Phi(\sqrt{2e/\pi}\,r)$ persists under degree-four positivity
on the full set of variables. Above it the same moments extend
to consistent laws on all subsets of size at most $k^\alpha$
for every fixed $0<\alpha<1/2$, with the conditional size and
difference bounds. These results concern a relaxation and leave
the estimates on $n_k$ unchanged.

* The first pair weights controlled only difference classes.
  A forbidden parallelogram can also pair opposite vertices.
  The proof now treats both signs by trace norm duality, including
  a uniform counting argument for sum classes, then restores exact
  row sums by a rank-two change and diagonal correction.
* A product over all edges produced a four-cycle with no
  adequate norm estimate. Summing only over forests eliminates
  it. A three-edge path factors through a bounded diagonal between
  tensor operators. The forest alone can give negative entries
  on a connected quartet. Positive Gram corrections restore
  nonnegativity and absorb the block coupling linear and quadratic
  polynomials. Two linear systems enforce the size identities.
* The extension to local distributions uses orthogonal projections
  through order four and a conditional fourth-moment bound for
  clipping. A first argument against a global law counted triples
  in covering balls. A second version used the imposed bound
  on conditional differences given a selected triple. The final
  version in §13 removes that assumption.
* The normalized overlap kernel of balls of radius $2D$ gives a
  sum of squares of linear forms. Its moments through order $s$
  are log-convex under positivity on squares through degree $s$.
  Counting terms with a repeated vertex forces positive mass
  on $s$ disjoint nearby edges for $s=o(2^{d/2})$. This rules
  out any cutoff below $2s$ nonisolated selected vertices.
  In particular a cutoff at five fails at degree six.
* For Sidon laws, group ordered triples containing a prescribed
  vertex by the difference of the other two. Positivity on
  squares of cubics forces disjoint nearby triples to contribute
  at least $(1-o(1))$ times the squared mean count. The volume
  factors are $(20+o(1))^d$ in the overlap estimate and $25^d$
  in the mean lower bound. Independent adversarial checks
  covered the log-convexity indices, both overlap counts, and
  elimination of the conditional difference assumption.
* An independent adversarial review checked the two signs,
  the row equations, each term of the quadratic form, the
  extension operator and the initial cubic obstruction. We
  clarified the zero extension of the correction coefficients
  and how polynomial factors are absorbed by the exponentially
  small error. A separate review checked the stronger cubic
  argument. The Fourier input is the cited result of Chapter 1
  of [Ten Advances](https://cdn.openai.com/pdf/ten-proofs-oai.pdf)
  as used in [the projection note](projection.md).
* Rational controls use $k=5$, one forbidden quartet, perturbed
  pair coefficients and a discrete test mass for the continuous
  term. For $n=9$ the linear equations hold but four assignment
  probabilities and a matrix pivot are negative. This is outside
  the asymptotic guarantee. For $n=10$ all 3,360 four-index
  assignments are nonnegative and the order-56 matrix has rank
  45 with positive pivots on the pair block. These checks test
  algebra, not the limiting theorem.

### Further attempts on the general upper bound

The [cone calculation](notes/cone.md) and [one-sided reduction](notes/diffuse.md)
are working drafts for further investigation. They have not
passed adversarial review and are outside the submitted proofs.

* At a fixed pivot $x$ translated to zero put
  $L_a=\{u:2u\cdot a=|a|^2\}$. Each matched pair $a,c$ defines
  a conic on the three-dimensional quadric $|u|^2=|v|^2$ by
  $u\in L_a,v\in L_c$. Tied triangles give intersections.
  Even a bound of $M^{3/2}$ at each pivot for $M=n^2/t$ pairs
  gives $n^4/t^{3/2}$ overall. The group count in the planar
  partition has the opposite factor $t^{3/2}$. The powers
  cancel. This approach needs an exponent below $205/139$ or
  a simultaneous gain across pivots. This calculation is
  conditional and makes no incidence claim.
* Appending one more motion step to the nested construction
  leaves a case with only one obstructed history. The
  remaining history can assign very little weight to any one
  anchor. An estimate on pairs of obstructed histories does
  not control this case. A three-dimensional partition by
  slope loses resolution when the relative speeds must be
  ordered for the two endpoints.

## Local selection laws · 21 December 2026

[Proof](local.md) · [PDF](output/pdf/local.pdf) · [Exact checks](experiments/local.py)

This follow-up to §5 of the projection note does not improve the
unrestricted threshold. Above the fractional transition it extends
the pair moments to consistent laws on every set of size at most
$\lfloor k^\alpha\rfloor$ for any fixed $0<\alpha<1/2$.
The conditional size equations and individual difference bounds
survive. The full unconditional covariance is positive semidefinite.
The particular family constructed here admits no global extension.

* A first correction at the top level, summed over all pairs with
  a direct sup norm estimate, lost two extra powers of the level.
  It only gave $\alpha<1/4$. The proof instead uses a norm on the
  first and second projections of a pair function. A conditional
  fourth moment estimate allows clipping and geometric correction.
* The original Lipschitz cutoff error $O(B/D)$ was too large for
  the required far-pair cap. We localized the Gram part by the
  normalized overlap of a ball with itself. Keeping the exact
  smoothed cutoff makes the remaining additive errors
  $k^{-1+o(1)}$. This is separate from the relative errors on the
  diagonal and near-pair terms.
* The constructed laws allow at most one chosen near pair locally.
  Their unconditional moment matrix must assign total ordered
  mass $\gg k2^d$ to near pairs by another ball test. Conditioning
  on a single such pair of positive probability contradicts
  positive semidefiniteness of the full conditional covariance.
  Section 4 also limits any lift with that extra restriction to
  $t=O(\sqrt{k/2^d})$. This restriction is auxiliary.
* Independent adversarial passes checked the charge normalization,
  radialization, all four multigraph estimates, repeated labels,
  cutoff errors and conditioned sums. The pair normalization uses
  $n^{t-2}/(n-2)_{t-2}$ with two fixed labels. The finite check
  uses two disjoint squares in five dimensions and a known
  five-element Sidon law. It checks all 1,697 assignments up to
  size four, along with the independent-label projection on all
  64 ordered rows. This example tests identities, not the limit.

## Projection kernels and the semidefinite transition · 21 December 2026

[Proof](projection.md) · [PDF](output/pdf/projection.pdf) · [Checks](experiments/projection.py)

* [Ten Advances, Chapter 2](https://cdn.openai.com/pdf/ten-proofs-oai.pdf#page=53)
  supplies a positive overlap of projections. Trace Cauchy–Schwarz
  controls the diagonal, and the residual Gram identity controls the
  mean cosine. The cosine need not concentrate. A tangent minorant
  of the shell density as a function of squared distance suffices.
  Their finite levels give distance factors approaching
  $\sqrt{2e/\pi}$ in successive limits. The earlier square of an
  angular polynomial was limited to $1.3203718015\ldots$.
* [Moreno Ruiz](https://erdosproblemaday.com/submission/yq6v7j)
  gave a short choice of lattice and translate. We checked it and
  used it in §3. We also [independently checked](PRIOR-ART.md)
  his $n_{16}\ge57$ using [exact arithmetic](experiments/moreno.py)
  and found a matching rainbow 15-set inside that configuration.
  No external programs were run for these checks.
* Chapter 1 of Ten Advances gives a matching obstruction for the
  continuous test under a positive-part and diagonal budget.
  The first draft used $G-H_1$ as a negative Fourier eigenfunction.
  A reviewer pointed out that it transforms to $H_1$. We corrected
  it to $G-2H_1$ and checked the identity on the two-dimensional span.
* The first discrete converse treated positive semidefinite kernels
  on a lattice using a taper. Weighting by the actual multiplicities
  of differences eliminates the taper. Centering the separating
  matrix then gives a result for the full semidefinite relaxation
  (6), including prescribed row sums. It needs a small-ball estimate
  with two integral norm bounds, since the separator need only be
  positive semidefinite on vectors of sum zero. This proves an
  exact transition for fixed shell parameters away from equality.
  Whether actual Sidon sets exist above it remains open.
* Independent adversarial passes covered the external hypotheses,
  the coefficient, the small-ball argument, separation in the space
  of symmetric matrices, both smoothing arguments and uniformity
  under deletions. The Chapter 1 and 2 theorems are cited inputs.
  The tests enclose the coefficient by rational intervals and
  verify the primal and dual calculations on seven integers.
  Samples at finite hierarchy levels use floating point.

## Nested position partitions · 21 December 2026

[Proof](nested.md) · [PDF](output/pdf/nested.pdf) · [Exact tests](experiments/nested.py)

* The previous calculation left the case of one concentrated
  endpoint history unresolved. A single global position partition
  paid for each motion node independently, losing four powers of
  the prefix scale in the failure count.
* In the new hierarchy, compatible histories of position and motion
  are witnessed in just four dimensions by the initial point of a
  lifted path. A separate final position partition leaves enough
  degree for the obstruction polynomial. This controls the total
  one-sided failure mass through scale $D^{1/3}$ without a uniform
  estimate for individual history weights. The elementary path
  argument with planar degree $O(k_i^{10})$ suffices.
* The tests check the exponent identities, the full parameter
  rectangle for the auxiliary incidence estimate by linearity,
  and 4,597 sample schedules. They do not prove existence of paths.
  The first independent review suggested clarifying which limiting
  polynomial controls failures, which finite choice assigns paths
  and how whole products determine their pivot history.
* Continuing beyond $D^{1/3}$ by the same count would cost at
  least the full mass at the final level. The loss is the factor
  $(P')^2 Q/D$ in (6) even for a bounded final local degree.

* A second reviewer checked the geometric proof, multiplicities,
  crossing theorems and the irreducibility witness modulo seven.
  The final version specifies the Euclidean coefficient norm,
  treats constant projections, restricts claims about pivots to
  the current list and corrects the page for Theorem 1.3.

## Previous update and open approaches · 21 December 2026

[Submission jdydaa](SUBMISSION.md) was acknowledged by the form and
email on 21 December 2026 as a partial update to 96dww8. A verdict
is pending. At [835fd9f](https://github.com/srfahd/erdos-827/tree/835fd9f011c468e2f3df566294e01607988fac0e)
all 116 tracked files matched the public archive, all 19 PDFs rebuilt
byte for byte and the regression suite passed from the extracted
archive. The two new notes are independent of the moving path proof.

The [structural addendum j5hw7v](SUBMISSION.md) was also acknowledged
by the form and email. At [aac41e8](https://github.com/srfahd/erdos-827/tree/aac41e8993444dc5dc45d0bf476c366e7bbe97b5)
all 119 tracked files matched the public archive. All 20 PDFs were
reproduced byte for byte and the new rational test passed from that
archive. Neither acknowledgment is a mathematical verdict.

**Next step.** The [one-sided calculation](notes/one-sided.md)
suggests that the failure of both endpoint assignments can be
handled by discarding a small family of triangles before applying
Cauchy–Schwarz. The open case is a concentrated first endpoint
list at mass $N/D$ and a second list still admitting a balanced
assignment. Try bounding the number of second-list histories
through a fixed anchor that are compatible with prescribed first
cells and pivot tests. Simply classifying a whole fine cell as
obstructed is insufficient, since it can also support successful
paths. The [partition calculations](notes/partitions.md) record
a different conditional approach which fails the exponent test.
Neither exploratory note is part of the submitted proofs.

## Products of circumradius comparisons · 21 December 2026

[Proof](rigidity.md) · [PDF](output/pdf/rigidity.pdf) · [Exact tests](experiments/rigidity.py)

* Forbid ties that share any side length. For four, five and six
  vertices their counts are $O(n^3),O(n^{7/2}),O(n^4)$ respectively.
  The middle case when the shared vertex is opposite both equal
  sides uses weighted Bézout. Sampling retains $\gg n^{1/3}$ points
  without these ties. Other ties can still occur.
* Encode the remaining comparisons as a tripartite relation on three
  copies of $P^2$. It has no $K_{s,s,s}$ for an absolute $s$.
  Enlarging three finite lists using polynomial interpolation
  produces three algebraic correspondences. The key classification
  says the maps in a product preserving all radii come from one
  isometry, with possible independent central signs on one
  rectangular hyperbola. Two signs must agree.
* **Failed simplification.** After grouping two lists as one, there
  can still be arbitrarily large complete bipartite graphs, even for
  disjoint triangles without a common side length. An initial inversion
  example failed because two inverse pairs would be concyclic.
  Section 8 now uses two noncongruent hyperbolas. A sign change on
  one of the target anchors makes the squared base lengths differ by
  ten. The finite rational example checks 64 comparisons, 17,296
  triples and 194,580 quadruples of 48 points by exact arithmetic.
* An independent adversarial review covered the two types of poles,
  the slope maps, real affine compatibility, parameter fibers and
  the sharpness example. The revised proof uses a real line in §6
  and includes the generic finite-fiber justification in §5.
  A second pass checked the finite product theorem, the change of
  sign and the count through a common pivot.
* The product result is independent of the two notes in submission
  jdydaa. It does not improve the unrestricted exponent by itself.
  A search for product identities preserving circumradius and
  related incidence problems did not establish priority.

## Three nearby vertices · 21 December 2026

[Proof](close.md) · [PDF](output/pdf/close.pdf) · [Exact tests](experiments/close.py)

For points on any fixed-degree curve the new threshold exponent is
$3+\epsilon$, improving $10/3$ up to losses. On a rectangular
hyperbola the exponent improves further to $50/17+\epsilon$.
For general configurations we obtain smaller bounds on exceptional
hyperbolas and the degree of algebraic models in [the quadratic
reduction](quadratic.md). No bound on how many points are already
in the smaller field follows from this argument.

* A first draft on curves paid up to $O_D(n)$ for every component
  having a one-dimensional parameter fiber. This gave power
  $60/19+\epsilon$ in the threshold. In the revised proof, generic
  comparisons are irreducible by monodromy. Every combination of
  alternate isotropic zeros is then available. A second incidence
  bound controls the weights, and the exceptional tuples have
  smaller total weight.
* Adversarial review identified two points requiring care. The
  alternate zeros can be complex. Pulling back the curve on the
  pair of isotropic coordinates gives incidences on real pairs.
  Also, the critical-value list now includes the limiting values at
  the two endpoints of a chord, where the original formula is $0/0$.
  The independent hyperbola review checked the reciprocal formula
  and supplied a shorter $O(N^2)$ estimate for four-point ties on
  independent quadratic generators.
* The symbolic test verifies the two-circle identity and limiting
  endpoint formula, and checks disjoint finite branch lists in a
  parabola example. On the hyperbola it checks 5,329 comparisons,
  including the exceptional cases and the injection to 2,342 dual
  cubics. The incidence and sampling powers are checked as fractions.
  These tests illustrate the arguments. Genericity and asymptotic
  incidence estimates require the proofs.
* **Failed extension to the free plane.** Matching all three pairs
  in plane cells leads to four point coordinates and eight parameter
  coordinates. Even if one could rule out all large complete
  bipartite subgraphs, [Fox et al., Theorem 1.1](https://arxiv.org/pdf/1407.5705#page=2)
  would have leading power $24/31+2(28/31)=80/31$ on $m$ pairs
  and $m^2$ hypersurfaces. An initial calculation transposed
  coefficients. At $m=n^{1.22}$ the corrected power exceeds $n^3$.
  There are also actual complete bipartite subgraphs from isometries.
* Replacing the two paths by their sum and difference does not
  circumvent the obstruction in the repeated motion estimate.
  The sum of the two new vertical coordinates can detect a forced
  crossing in the first path regardless of the second.

## Angular construction · 21 December 2026

[Proof](angular.md) · [Limit of the method](angular-limit.md) · [PDF](output/pdf/angular.pdf)

* We used the transform from [Cohn and Zhao, Theorem 3.4](https://arxiv.org/pdf/1212.5966#page=9)
  with the square of a sum of consecutive orthonormal polynomials.
  Its cosine concentrates by the three-term recurrence. The shift
  difference now has length asymptotic in probability to
  $1.3203718015\ldots$ times the reference radius, below the $e/2$
  barrier for the earlier family. The projection and shell ideas
  are attributed in the proof.
* A separate internal reviewer checked both the lower estimate and
  the matching limit for probability mixtures of the specified
  squares. The upper limit uses nonnegative coefficients in the
  orthogonal expansion of the square root. It does not cover all
  positive semidefinite kernels or bound $n_k$ from above.
* [Exact identities and numerical convergence](experiments/angular.py)
  include 3,549 rational integrals. The finite-dimensional table uses
  floating point. [Arb enclosures](experiments/angular_interval.py)
  certify the leading digits both at the stated rational parameter
  and at the unique optimum established by the analytic argument.
* Rechecked the [problem listing](https://erdosproblemaday.com/problem/827)
  and GitHub commits for Erdős 827, distinct circumradii and Sidon
  constructions. No new complete solution was found in the results
  examined. This search cannot establish priority.

## Repeated motions · 21 December 2026

[Proof](motions.md) · [PDF](output/pdf/motions.pdf) · [Tests](experiments/motions.py)

The new bounds are $h(n)\gg n^{94/91}(\log(2n))^{-A}$ and
$n_k\ll k^{455/94}(\log(2k))^{91(A-1)/94}$ for an absolute $A$.
The exponent falls from $2725/562$ to $455/94$.
The logarithmic constant is not optimized.

* The two endpoints now each have their own positive time
  density. Its integral is set to one by interpolation between
  consecutive ordered roots of a projection polynomial.
  If the desired integral occurs exactly on a root, use a
  slightly larger parameter and shorten the horizontal interval.
* Choosing a single good path pair per quadruple would destroy
  the product structure at the next round. Instead, a whole
  product of chambers gives one new list of pivots. A pointwise
  identity preserves total weight in the retained products and
  the two retries. The product of successive degrees reaches
  $D^{1/4}$ up to losses whose tails are summable.
* Two internal reviews checked the recursion, the polynomial
  projection lemma, its multiplicity calculation and the endpoint
  error. We made the terminal scale explicit and checked the root
  mass by Cauchy–Schwarz. The exact test checks the power
  balances and 79,998 terminal states of a finite model of the
  recurrence. This does not verify the geometry by computation.
* The proof continues to use the earlier geometric inputs.
  The [site review of the earlier path note](https://erdosproblemaday.com/submission/cdvk4f)
  did not verify the path lemma, and the [site review of the filter](https://erdosproblemaday.com/submission/hw549x)
  left the mixed estimate and recursion unchecked. Both statements
  are documented here so the dependencies are visible.

## Fourier method, conjugate metrics and arithmetic · 21 December 2026

* [Fourier proof](frequency.md). Take the square of a Fourier
  transform of a radial cutoff in a ball. Rotation averaging lowers
  energy. The exact second moment and a tangent to the limiting
  density force a lower bound for every probability distribution
  on the shell. Parseval bounds the expected lattice sum, and
  conditioning gives the same lattice for all candidate sets.
  Two independent internal reviews recomputed the constant and
  checked the shell density, short vectors, conditioning and
  projection. We made the tolerance and range of the tangent
  estimate explicit.
* [Optimality for a class of Fourier tests](nash.md). The sharp
  Nash inequality bounds the Laplace transform of the mass in a
  small ball by heat flow. This gives a matching obstruction
  for squares of transforms of nonnegative functions, even when
  the dimension and thickness vary. A second argument uses
  Rudin's decomposition for the fixed spectral support condition.
  The reviewer checked the normalization, the two ranges for the
  dimension and the closed support assumption.
* **Failed route.** Reweighting the shifts in the previous radial
  proof cannot achieve the new coefficient on typical shells.
  The [obstruction](barrier.md) applies to all probability weights,
  even chosen after the lattice. It concerns a fractional inequality
  and does not upper-bound the actual threshold. A second review
  of sharpness exposed a possible reliance on a particular
  rounding of the dimension. Taking the shift ball of volume
  exactly $kd^{10}$ fixes this. The bound for general kernels
  uses uniform mass and is only sharp for the wider class with
  $|K(x)|\le K(0)$.
* [Three metrics](three.md) leaves joint degree at most two
  for $n\ge C_\epsilon k^{95/34+\epsilon}$. The case of three
  disjoint pairs uses displacement curves and the first two
  nonzero terms at infinity. The three-cycle case uses a double
  pole. A review checked the two cases, including recovery of the
  class and the possibility of extra components.
* [Two metrics](two.md) forces degree one at
  $n\ge C k^{10/3}(\log(2k))^{-2/3}$.
  Dropping points on the partition wall need not leave a large
  set. We retain smooth arcs and control splits using fibers of
  bounded size. An earlier proof of the exceptional comparison
  bound used the extension note with $W=n^{2.65}$. The reviewer
  found a shorter argument using only Sharir–Zahl Lemma 3.1 and
  the elementary component multiplicity estimate.
* [Alternative proof](pencils.md). Two comparisons sharing an
  irreducible conic require special directions or a translation.
  This removes the incidence estimate from the exceptional cases
  and gives $T(L)\ll n^2 L^{2/3}$ at all relevant scales.
  [Exact identities](experiments/pencils.py) cover the conic
  remainders and the expansion for parallel bases.
* [Arithmetic proof](arithmetic.md). Under the explicitly stated
  genus-five uniformity input U5, the threshold is
  $O_D(k^{15/4}(\log(2k))^{-3/4})$ for bounded individual degree.
  We checked the public Lean statement and the verification report
  separately. We have not run that formal proof. The integer-box
  result $O(k^3/\log(2k))$ and the logarithmic gain on curves
  are independent of U5. The reviewer checked the algebraic
  conjugates, right-angle differential argument, prime ideal and
  unit counts, and sampling. The high-dimensional layer gives
  $n^{3-o(1)}$ four-point conflicts, preventing a fixed power
  saving before removing parallelograms.
* **Tests.** [Fourier](experiments/frequency.py) checks symbolic
  identities and 527 exact beta ratios. Its convergence table is
  numerical only. [Three](experiments/three.py),
  [two](experiments/two.py) and [arithmetic](experiments/arithmetic.py)
  use exact arithmetic. The first toy hyperbola in the last test
  gave only factorizable equations. We added points on
  $(x+y)^2-2y^2=1$ to exercise the other case.
* **Scope.** Degree one over the coordinate field still allows
  any rational configuration in the ordinary Euclidean plane.
  The field argument alone cannot force bounded degree over
  $\mathbb Q$. General position and the constructive and upper
  estimates above do not determine the sharp growth of $n_k$.

## Degree four and a six-point selection · 21 December 2026

The [six-point theorem](six.md) gives a distribution of Sidon
subsets of every $n$-element subset of a torsion-free abelian
group. Expected size is $\gg\sqrt n$. Each prescribed set of
$v\le6$ points is contained with probability $O(n^{-v/2})$.

* The random finite parabola has a precedent in
  [Pach–Zakharov, pp. 4–6](https://arxiv.org/pdf/2409.03128#page=4).
  Their three- and four-point probabilities were checked directly.
  [Bailleul–Riblet](https://arxiv.org/pdf/2605.03181#page=3)
  give a better constant for the size alone. For five and six
  inputs we use a norm circle with directions at infinity that
  cannot both be defined over the quadratic extension. After a
  random invertible affine map of the four-dimensional index
  space we only need **homogeneous** equations on labels.
* **Failed attempts.** Keeping repeated labels and then thinning
  would require a fixed parallelogram to survive with probability
  $O(p^{-5})$ for the original two-coordinate boxes. Choosing
  two independent points in the same box and the third freely in
  a marked box gives probability of order $p^{-4}$ by restricting
  to central subboxes. The fourth point is then marked too.
  We discarded that argument. A later analysis of short integer
  relations required separate counts at primes dividing minors of
  a relation matrix. Averaging over the whole affine group makes
  the prime-by-prime analysis unnecessary.
* **Tests.** The [circle computation](experiments/six.py) checks
  all differences and affine planes at primes 3, 5, 7 and 11. It
  finds 0, 13, 160 and 3344 planes respectively with four labels
  and none containing five. It exhausts the affine dimensions
  of all six-label subsets for 5 and 7. These finite checks are
  separate from the proof.
* **Four disjoint pairs.** The [matching proof](four.md) gives
  the exponent $5/2$. Fixing a triangle leaves at most sixteen
  possible cubics. For a common edge, divide by its linear factor
  and use the pencil of conics through the four metric points.
  [Reciprocal checks](experiments/reciprocal.py) give maximum
  error fiber 10 on the listed examples.
* **Four-cycle.** Interpolation gives a rational function of the
  slope describing all possible squared horizontal displacements
  in each radius class. The [cycle proof](cycle.md) shows that
  these functions have multiplicity at most two and derives a
  six-point count $O_\eta(n^{80/19+\eta})$, after excluding
  $O(n^2)$ triples. See [Sharir–Zahl, Theorem 1.3](https://arxiv.org/pdf/1604.07877#page=14).
  [Exact displacement checks](experiments/displacements.py) on
  165 triples found 45 real residual roots. We verified all 360
  side identities for the other 120 and two double-pole examples.
* **Review.** Independent referees checked the pencil, the
  incidence theorem and the corrected sampling. A separate
  reader reviewed the self-contained homogeneous count including
  parallel columns, the rank-three contradiction, the orbit count,
  the torus transfer and both balances. No internal objection
  remains. For $n\ge C_\epsilon k^{95/34+\epsilon}$ the ratios
  of an exceptional metric thus have joint degree at most three
  over the field of all input coordinates. At $n\ge C k^2$ the
  conclusion remains degree at most four.
* **Next step.** For three disjoint conjugate metric pairs, the
  three quadrics on four cubic coefficients can leave a curve
  of partners. At infinity it meets only the cubics obtained by
  selecting one root from each pair. Test whether their
  displacement curves, after factoring out translation, have
  bounded multiplicity as in the four-cycle. Even a positive
  answer would leave metrics already defined over the coordinate
  field. In particular there is no restriction on the usual
  Euclidean metric on rational sets from these degree bounds.

## Two refinements of the general bounds · 21 December 2026

* [The upper bound](scales.md) is now $O(K_*)$, where
  $K_*=k^{2725/562}(\log(2k))^{(144\kappa-545)/562}$ and $\kappa\ge1$
  is any fixed logarithmic exponent valid for degree six in
  [Sharir–Zahl, Lemma 3.1](https://arxiv.org/pdf/1604.07877#page=14).
  The earlier [simultaneous path argument](output/pdf/paths.pdf) gave
  exponent $136000/28003$. The corresponding number of distinct
  radii is now at least a constant times
  $n^{562/545}(\log(2n))^{-144\kappa/545}$. The exact algorithm
  takes $\exp(O(K_*))$ bit operations.
* The previous attempt to repartition every family with a fresh
  relative error estimate failed. We now use absolute estimates for
  the number reaching each smaller scale. The fractional assignment
  comes from [Guth's simultaneous zero theorem](https://arxiv.org/pdf/1410.8871#page=3)
  applied to the open sets of possible strict sign vectors. Cutting
  the product by the projected wall then uses
  [Barone–Basu](https://arxiv.org/pdf/1104.0636#page=3). Counting
  boundary signs on the critical locus with multiplicities brings
  the planar degree from five powers to four. The scale costs
  have ratio $2^{-131/90}$.
* A first reviewer checked both ingredients separately. A new
  independent reviewer checked the integrated argument and the
  transfer of the logarithm. The text now specifies distinct
  pivots, a fixed final cutoff, a finite choice of witnesses and
  six-point supports. The [rational checks](experiments/scales.py)
  include both degree choices. [Five examples](experiments/jets.py)
  test vanishing orders and slopes. These are checks of calculations.
* For [the lower bound](radial.md) we verified the exact
  [Ranbaixin manuscript](https://github.com/Ranbaixin/distinct-circumradii-lower-bound/blob/5fe4bea576d09f87afb7f7a8319f263b048c546f/PAPER.md)
  again. Its stated order is unchanged. Its proof gives a liminf
  coefficient at least $10^{-4}/640008$. The new radial calculation
  yields $(6/e)^{3/2}/(8\sqrt\pi)=0.2312704947\ldots$ using natural
  logarithms. A full boundary error at the large translated ball
  would exceed the shift count. Instead restrict to the small ball
  and use the continuous Gaussian limit. The order of choosing the
  partition, the lattice and the subset matters. Two independent
  readers checked these points. [Finite quadrature](experiments/refinements.py)
  to mesh $1/1024$ gives $0.2312704886$ on $[-16,16]$. The proof
  uses the exact integral.
* Searches of GitHub commits, the submission tracker and indexed
  literature found no solution of the general problem. The
  [prior work file](PRIOR-ART.md) covers the earlier submissions
  and the issue of priority. These searches give no priority guarantee.

## Coordinates of a bad configuration · 21 December 2026

[Quadratic extensions](quadratic.md) uses at most $O(k^2)$
points to generate a field over which each remaining point has
degree at most two. Greedy adjoining by itself does not allow
one conjugate to move while the rest stay fixed. For degrees at
least three, iterated removal loses a factor of at most two per
point in the joint degree, leaving enough independent motion for
the count. For degree two a real rectangular hyperbola can carry
many exceptional triples. We cap the number of generators with a
given center on each such curve. Points still quadratic are
confined to $O_\epsilon(k^{4/5+\epsilon})$ such curves.

Two independent reviews checked the sampling and field arguments.
We retained all generators of the first greedy list even when some
were removed for counting, made the small-average-degree threshold
depend on the richness cutoff, and spelled out the finite sign
tests for the algebraic model. That model has joint degree at most
$\exp(O(k^{10/3}))$. No bound on heights follows. The symbolic
[tests](experiments/refinements.py) check the hyperbola and circle
identities, 24 ordered angle comparisons and the sampling exponents.
A configuration defined entirely over the base field escapes this
method, in particular when all input coordinates are rational.

**Next step.** For four disjoint conjugate metric pairs, bound
the number of possible partners of a triangle and test a different
Sidon selection using reciprocal coordinates. The open difficulty
is that four equations determine shapes only up to translations.
Independently, test whether the same obstacle can be studied in
the cycle case and for configurations of rational points.

## Translates and five conjugate metrics · 21 December 2026

A Sidon selection can avoid $O(n^{5/2})$ constraints each excluding
all translates of a second triangle whenever the first triangle
is present. A gap check alone did not give this, and summing
probabilities over all translations loses too much. We use both
coordinate homomorphisms on the same additive group of planar
points. Short integer relations among four offsets lead to linear
and quadratic congruences. The only cubic identity in the final
case comes from a relabelling of a translated triangle.

* [Exhaustive checks](experiments/translate.py) at primes 3, 5 and 7
  tested 122, 798 and 2842 rank-two relation spaces respectively,
  after exclusions. The maximum fiber sizes were 36, 100 and 196.
  These computations test the two-row congruence argument only.
* A one-dimensional family of rank-two comparison matrices suffices.
  Its column spaces sweep out a surface of direction cubics. At most
  $O(n^{5/2})$ triangles are on that surface and almost all of them
  have boundedly many partner shapes, where shape means translation
  class. This changes the earlier degree-six obstacle. A positive
  dimensional matrix locus is harmless up to dimension one.
* An independent selection referee checked the probability estimate
  including overlapping triples. A second referee checked the
  direction surface, the rank-three and rank-two conic cases,
  and the conjugate graph. Clarifications cover the one-sided
  probability implication and the six-cycle case. The new necessary
  degree bound over the field of all point coordinates is **four**
  for $n\ge C k^2$. Over a field of twelve points the earlier
  bound nine remains.
* At four disjoint conjugate pairs a two-dimensional matrix locus
  is expected, and the same column-space count can involve all
  $O(n^3)$ triples. Next, quantify how often many translates of
  a specified partner can occur, or obtain a stronger selection
  estimate for pairs of fixed triangles. None of the degree tests
  excludes configurations in which the metric is already defined
  over the coordinate field.

## Projective and arithmetic restrictions · 21 December 2026

[Projective proof](projective.md) · [Degree proof](degrees.md) · [Exact tests](experiments/images.py)

For $n\ge C k^2$ the number of admissible projective images with
no rainbow $k$-set is at most $O(k^{20})$ up to similarity.
Each exceptional ordered pair of inverse circular points has joint
degree at most $39366$ over the coordinates of at most 24 points.
In the affine case the joint degree of the two metric ratios is at
most six over the field of **all** the input coordinates.
Over the smaller field of at most twelve points we retain degree nine.

* **What needed work.** A finite count in a single affine class
  does not add up over infinitely many choices of the inverse
  line at infinity. On a curve where that line moves, poles usually
  distinguish the scores. But a pole can disappear when an input
  point coincides with a moving circular point. The proof isolates
  the resulting exceptional curve and uses residual intersections.
  In degree three it uses the [real cubic group law](https://arxiv.org/pdf/1208.4714#page=16)
  and [Sidon selection](https://arxiv.org/abs/2605.03181).
* **Arithmetic step.** The biform representation identifies comparisons
  with symmetric matrices of rank at most two. The argument for
  degrees seven through nine bounds their possible column spaces.
  The hardest case has seven conjugate metrics. A determinant of
  degree nine cannot have a root of degree fourteen. This excludes
  a common kernel and leaves the conic calculation in §3.
* **Checks.** Two projective referees checked the varying-line
  argument, including curves without a real arc, the specialization
  of the intersection divisor and the four proper cuts. The final
  count for a small number of radii requires at least one radius.
  The separate degree referee checked the determinant and rank
  arguments, including the distinction between the two fields.
  The code tests projective pullback on 60 triangles, a cubic
  residual identity on 20 triples, and matrix identities over
  the rationals. These examples test the formulas, not the theorems.
* **Concrete obstruction.** At degree six with no quadratic
  equation the cubic space can have dimension four. Its rank-two
  locus lies in projective three-space, so the plane argument in
  the degree note no longer applies. In particular six disjoint
  conjugate pairs have no odd cycle. Next, classify the positive
  dimensional rank-two loci for this matching and the special
  case of six metric points on a conic. Even resolving degree
  six alone would leave the rational and lower-degree cases.

## Varying the metric · 21 December 2026

[Proof](metrics.md) · [Exact checks](experiments/metrics.py)

We have $n\ge C_0 k^2$ sufficient outside $O(k^{10})$ admissible
metrics on any fixed affine point pattern, and outside $O(k^5)$ on
any given line of metrics. The exceptional metric ratios must have
joint degree at most nine over the field of at most twelve points.
The optimal exponent for this variant is two, by the
[existing lattice example](PRIOR-ART.md). The theorem also gives
a count for problem 831 in terms of translation classes of triangles.

* Starting with ordinary [Sidon selection](https://arxiv.org/abs/2605.03181)
  only handles identities under every metric. On a diagonal pencil,
  a shared edge can persist by reflection of the remaining slopes.
  A one-coordinate Sidon test has no immediate uniform triple bound.
  The two independent circle maps with half a finite parabola allow
  reflected edge gaps and $O(n^2)$ forbidden triples simultaneously.
* For nonlinear components the key is squarefreeness after restricting
  to one direction line. Three distinct projective directions cannot
  be zeros of a single nonzero binary quadratic. This avoids any
  assumption of smoothness or generic intersection.
* The checks cover eight small primes including repeated labels.
  The worst linear/quadratic fiber reaches $2p$ in each test.
  The examples include a persistent reflected triple, four links on
  a nonsingular conic and a pair of cubic comparisons meeting
  transversely at the Euclidean metric. The last example only realizes
  two ties. It gives no large counterexample to the quadratic threshold.
* Blind review examined the torus measures, small-height cases, signs,
  paired nonreal lines, the field argument, the translation count and
  the scope of the threshold. The revised wording makes the size
  hypothesis explicit in the arithmetic consequence. Further GitHub
  and web searches on affine metrics, Sidon sets and circumradii
  found no matching theorem. The search does not certify novelty.
* **Next step.** Try to exclude low-degree metric exceptions by
  classifying the cubic comparison identities through their conjugate
  metrics. Extending the same argument to all point sets requires
  handling rational configurations as well. Finiteness within an
  affine class alone gives no uniform control over that case.

## Simultaneous paths · 21 December 2026

The [path lemma](paths.md) and [application](tangent.md) give the
candidate exponent $136000/28003$ for $n_k$, up to a fixed power
of $\log(2k)$. The previous exponent was $34/7$, larger by
$102/196021$. The corresponding $h(n)$ exponent is $28003/27200$.
The integer algorithm uses the new bound with no change in its input.

* **What failed.** Restricting the two bases to tiny disks still
  permits order $m^8$ traces. Requiring all pivots to have one
  exact mean-value witness also fails, even on a short segment.
  See [the obstruction](proximity.md). Choosing lifts independently
  per pivot would lose the common list of pivots per chamber.
* **Change of approach.** A compact family of norm-one polynomials
  of degree at most five gives uniform bands on the finite pivot set.
  Put a whole motion in one seven-dimensional chamber. Each pivot
  can now use a different instant along this same motion. Two graph
  constructions, shooting for the speed ratio, and a finite minimax
  argument control incompatible pairs of pairs. Projecting the
  strict bands after trimming the chosen chambers avoids a global
  quantifier-elimination estimate.
* **Dependencies.** The weighted partition follows from
  [Guth, Theorem 1.2](https://arxiv.org/pdf/1410.8871#page=3)
  and [Barone–Basu, Theorem 1.1](https://arxiv.org/pdf/1104.0636#page=3).
  The remaining estimates use [Sharir–Zahl, Lemma 3.1 and Theorem 1.3](https://arxiv.org/pdf/1604.07877#page=14),
  the [extension note](filter.md) and its cited dependencies.
* **Review.** An independent path referee checked the degree chain,
  singular and constant factors, clamping, quantifiers and minimax.
  The text now specifies the rectangle axes, positive half-cylinder,
  joint Lipschitz bound and constant-polynomial trim. The application
  uses tolerance bands because approximating the endpoints only gives
  a small derivative. The routine in [tangent.py](experiments/tangent.py)
  checks the widened incidence range, the padding, the balancing
  exponents and the threshold with rational arithmetic. It does
  not establish any geometric input. A second referee examined the
  application and its dependencies. The final draft fixes the axes
  before choosing the coefficient norm and tolerance, specifies
  distinct entries and pins the link to the path lemma. No internal
  objection remains. No external verification is claimed.
* **Prior art check.** Revisited the [open tracker](https://erdosproblemaday.com/problem/827).
  Recent GitHub hits in open-math-agents
  [e46ada6](https://github.com/lefttosolve2/open-math-agents/commit/e46ada6f1a94e87bc4eb4f98f9dbedb48fb0d2a0),
  [9191011](https://github.com/lefttosolve2/open-math-agents/commit/9191011c398d7819945ecf1ce02d74328b619046)
  and [38d1b33](https://github.com/lefttosolve2/open-math-agents/commit/38d1b335fda8b96e37c7ac2ecb7b0e30669c6db1)
  concern reductions for $k=5$. They supply no general solution.
  This check cannot prove priority.
* **Next step.** Test whether a
  multiscale count can replace the single use of the path lemma.
  Simply reapplying the argument on arbitrary subfamilies is invalid
  because the exceptional-pair estimate is absolute, relative to the
  original endpoint partition.

## Question and status — 21 December 2026

Determine the least integer $n_k$ such that every set of $n_k$ points in the
Euclidean plane, with no three collinear and no four concyclic, has a subset of
size $k$ whose triples have pairwise different circumradii.
The target is the function for general $k$, including both directions of the
threshold. A lower bound alone is partial.

[Catalogue](https://www.erdosproblems.com/827) ·
[Tracker](https://erdosproblemaday.com/problem/827) ·
[Community database](https://github.com/teorth/erdosproblems/blob/7525dcb9f1d9f40a42aee188498dee783cf15984/data/problems.yaml)
(open, no registered formal solution at this snapshot) ·
[Formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/827.lean).

## Selection and prior work

The 20 December tracker snapshot lists 615 open problems, including some
with Lean proofs. After screening graph, sequence and geometry problems,
the team chose 827 for the gap between the known bounds and a testable geometric
construction. The [12 December submission](https://erdosproblemaday.com/submission/rpcxqa)
concerns five points on one branch of a parabola. It does not determine the
general threshold.

* [Martínez and Roldán-Pensado](https://arxiv.org/abs/1402.6276)
  obtain a polynomial upper bound, allowing some collinear triples.
* [SamKorsky, 16 June 2026](https://www.erdosproblems.com/forum/thread/827#post-7019)
  forces a repeated radius by projecting a lifted grid with few differences.
  This gives a lower bound of $k^2$ times
  $\exp(-4\sqrt{(\log 2)\log k}-O(\log\log k))$.
  The projection and parallelogram obstruction are from this post.

## Current result

The [consolidated bounds](#consolidated-upper-and-evaluation-bounds)
replace the arbitrary power loss in the upper bound by a fixed
logarithmic factor and reduce the cost of the general formula.
See [filter.md](filter.md) and [exchange.md](exchange.md).

### Earlier submissions

The [arithmetic reduction](#reconstruction-and-the-general-determination-problem)
and [reference code](experiments/threshold.py) are the current work on
determining the entire sequence. The quantitative results below remain
the bounds on its growth.

The [revised submission hu6tkr](SUBMISSION.md) was acknowledged on 21 December 2026.
The revised note, curve supplement, priority correction and six checks are
[frozen together](https://github.com/srfahd/erdos-827/tree/f94ca0df0fbba73876193ee9d93b56ba9c9ecb4d).
We requested that this replace qncgrv. The external verdict is pending.

The [original partial submission qncgrv](SUBMISSION.md) on 21 December
gave $200/41$ as the upper exponent, up to an arbitrarily small loss.
The [revised note](output/pdf/circumradii.pdf) gives, for all fixed $\varepsilon>0$,

$$
k^2\frac{\log\log k}{\log k}\ll n_k\ll_\varepsilon k^{34/7+\varepsilon}.
$$

The main geometric estimate is $T^2\ll_\varepsilon n^{169/34+\varepsilon}L$
for the number of triangles using any list of $L$ radii. It also gives
$h(n)\gg_\varepsilon n^{35/34-\varepsilon}$ for
[problem 831](https://www.erdosproblems.com/831). Neither threshold is
determined. The [scripts and commands](README.md) distinguish exact finite
checks from the two general proofs.

## Further references and priority check

* [Martínez-Sandoval, Raggi and Roldán-Pensado, Corollary 1(1)](https://arxiv.org/abs/1505.05170)
  gives $O(k^5/\log k)$. The [Math Not Slop note](https://github.com/alexlegeartis/MathNotSlop/blob/e8c1dbbb814cd9b101cf76857bba8d118df9b6ce/results/geometry/erdos-827-rich-circle-transfer/solution.md)
  already relates disjoint equal-radius conflicts to a large subset with
  no repetitions. Random deletion and the comparison polynomial are prior tools.
* The [December 19 receipt for a quantitative extension of 104](https://isitsolved.com/lean/receipts/9973b85029fb)
  records $U(n)\le n^2\exp(-c\log\log n/\log\log\log n)$ for three-rich unit
  circles. Rescaling and counting triples gives $h(n)\ge\binom n3/U(n)$.
  Our estimate concerns the distribution over radii. It does not improve
  the single-radius bound for 104.
* See [the 831 forum](https://www.erdosproblems.com/forum/thread/831#post-7017)
  for a construction in the other direction and
  [the December note on five points](https://doi.org/10.5281/zenodo.25382661)
  for the small-parameter question. The disputed published argument for
  $n_5\le37$ is irrelevant to our bounds and is not used.
* Searches of arXiv, Zenodo, GitHub, the two trackers and adjacent problems
  have not identified an earlier general fixed-power saving on the upper side.
  The original search **missed** [Ranbaixin, 16 December 2026](https://github.com/Ranbaixin/distinct-circumradii-lower-bound/blob/5fe4bea576d09f87afb7f7a8319f263b048c546f/PAPER.md). A targeted GitHub commit search
  for “distinct circumradii” found this prior lower bound. See the
  [verification record](PRIOR-ART.md). Priority of the upper bound remains
  subject to external checking.
* Proof inputs are
  [Coste, §§3–4](https://arxiv.org/abs/2611.31550),
  [Sharir–Zahl, Theorem 1.3](https://arxiv.org/abs/1604.07877),
  [Guth, Theorems 0.1–0.2](https://arxiv.org/abs/1410.8871)
  and [Barone–Basu, Theorem 1.1](https://arxiv.org/abs/1104.0636).

## Attempts and changes of direction

1. Counting every difference of a lifted box introduces an exponential
   factor in the dimension. Short translates give a smaller support.
   A Euclidean ball with nonpositive inner products avoids boundary loss.
   The lift still spends a coordinate on many heights. A modularly filtered
   lattice instead permits a shell of squared width comparable to the
   squared lattice minimum, preserving separation without the extra height.
2. Simply thickening that shell does not remove the remaining loss.
   Every line parallel to a shortest lattice vector contains at most two
   selected points. In a ball of radius $R$ enlarged by the shortest length
   $\lambda$, every such line meeting the original ball contains at least
   $\lfloor 2\sqrt{2R/\lambda+1}\rfloor$ lattice points of the same coset.
   For $R/\lambda$ of order $m$ this already costs a square-root factor
   in dimension in an argument counting the enlarged ball.
3. On the upper side a naive coincidence count includes the diagonal.
   More than $n^{2/3}$ cells can make this contribution alone exceed the
   lower count when $L$ is of order $n$. We keep $n^{11/17}$ cells and
   bound the whole second moment, including that diagonal.
4. Assuming bounded multiplicity for a common component fails. Antipodal
   chords on $xy=1$ supply many copies of one conic. The symbolic experiment
   isolates the issue. Classifying factors by degree first gave a weaker
   exponent. Counting the dimensions of the real fibres over coefficients
   gives the stronger trade-off in Section 2 of the final proof.

## Adversarial review

Twenty Codex subagents worked in batches on screening, constructions,
upper bounds, priority, examples and review. Readers with no verdict
provided were asked to refute the candidate arguments. The final two
independent reads found no outstanding mathematical objection. They were
AI reviews within one model family. The site review and human review are
separate. No proof assistant was used for our arguments.

* The lattice review required explaining independence only for the random
  coset, keeping the full symmetric shift set, and proving the generic
  change of coordinates avoids concyclicity. All are in the construction.
* The geometric review covered parallel bases and intersections at infinity,
  the exceptional complex fibres, and the two uses of uniform finiteness.
  The weighted lemma now explicitly restricts all endpoints to $P$. Allowing
  arbitrary external bases would invalidate it.
* The partition review separated perturbed copies from original pivots,
  checked the wall loss and verified every exponent. The arithmetic script
  uses rational numbers and failed-parameter controls.

Two further independent adversarial reads of the revision covered
the new sextic and the full upper argument without being given a verdict.
The readers recomputed the witness and the table, including an independent
division test against all 399 monic polynomials of degrees 1 to 3 modulo
seven. We made the specialization for the second endpoint, the factor
normalization, the Bézout check for distinct rich curves and the fixed
constant in the weighted lemma explicit. Neither reader reported an
unresolved mathematical objection. All five scripts ran successfully.

## Supplement on points of bounded degree

The [supplement](output/pdf/curves.pdf) gives a separate upper bound
$O_D(k^{10/3})$ for points contained in a plane algebraic curve of
degree at most $D$, as well as $\Omega_D(n^{3/2})$ distinct radii.
The subscript matters. Interpolating a curve through an arbitrary
point set gives growing degree and the constants would depend on $n$.

Our first approach partitioned real arcs into short blocks. It left
the conflicts on five vertices at $O(n^4)$, so it could not justify
sampling with probability of order $n^{-7/10}$. We changed to two
applications of [Raz, Sharir and de Zeeuw, Theorem 1.1](https://arxiv.org/pdf/1607.03600#page=2).
Right angles on the complex curve give a zero of a derivative quotient
in a two-by-two grid with the other three entries nonzero. This rules
out the local additive exception, including for all but $O_D(1)$ fixed
pivots. The two applications give energy $O_D(n^{9/2})$ and five-vertex
conflicts $O_D(n^{11/3})$, sufficient for deletion.

Two adversarial readers checked the hypotheses, projections and sampling.
We specified general position and explicitly excluded the diagonal
$x=b$ before considering projections of the right-angle locus. We also
detailed the degree bounds and the implicit differentiation argument.
No mathematical objection remained. The [exact examples](experiments/curves.py)
are checks on specific curves, independent of the proof.

## Balance and obstruction

The original table lost a power at the dimension-six family of components
with a two-dimensional fibre. The revision identifies an irreducible
homogeneous sextic. Thus divisors of smaller degrees arise only over a
proper closed condition on the quadruple, and the dimensions for positive
fibres drop by one. The new family dimensions are $8,6,5$. The critical
term now comes from curves of multiplicity $O(1)$.

Here is a precise limit on optimizing the parameters in this particular
calculation. Write $t=n^\tau$ and take $n^\lambda$ as the common richness
cutoff. In the large-list estimate, three of the costs retained in
Sections 3–5 give the following expression to minimize, ignoring
arbitrarily small losses.

$$
1+\tfrac32\tau+\max\{3,\ 4-2\tau+\lambda,\ 8-17\lambda\}.
$$

These terms account respectively for shared endpoints, all light
components and the first incidence bound for the eight-dimensional
family at the cutoff. The maximum is at least the weighted mean with
weights $(14,51,3)/68$. After adding $1+3\tau/2$ this mean is identically
$169/34$. Equality holds at $\tau=11/17,\lambda=5/17$, where every other
term also fits by Section 3. This proves an optimum for the displayed
estimate only. It is not a lower bound for the true energy.

Two alternatives have limitations. A uniform bound $O(n^{2-\delta})$
on the number of three-rich unit circles would yield energy
$O(n^{5-\delta})$ by rescaling. This direct route needs $\delta>1/34$
to improve the exponent, beyond the general estimate found for 104.
Also, comparing triples with different pivots by a single incidence
estimate in four and eight dimensions encounters arbitrarily large
complete bipartite subgraphs. For example take a general-position set
symmetric under central inversion, using generic pairs of opposite points
of different lengths. Every pair of opposite pivots $(x,-x)$ and every
quadruple $(a,b,-a,-b)$ away from the pivots give equal radii. One can
keep the pivot pairs disjoint from all the quadruples. Thus an incidence
theorem requiring a fixed forbidden complete bipartite graph cannot
be invoked directly.

**Next step.** For the eight-dimensional family, bound incidences using
the extra restriction that $a,c$ and $b,d$ lie in matched cells. The
current incidence step uses only the number of quadruples after imposing
this restriction. A sharper estimate for this restricted collection near
$u=n^{5/17}$ would address the present bottleneck. A large gap to the
known lower bound remains.

## Return to the exact question

The [1992 restatement, p. 46](https://archive.org/details/eureka-51/page/46/mode/2up)
asks for existence and the best determination possible. The [modern
statement](https://www.erdosproblems.com/827) asks for the least integer
as a function of $k$. The submission page for hu6tkr still returned 404
at this check. That gives no verdict. The [12 December proposal by asieke](https://github.com/lefttosolve2/open-math-agents/pull/261260)
already gives a finite arithmetic approach, using $2n+1$ real variables
before elimination. We have checked its design in the source but have
no independent Lean build or verdict. Simply stating that the function
is computable would add little.

## Reconstruction and the general determination problem

The [reconstruction paper was submitted as e5sruy](SUBMISSION.md) on
21 December 2026. The site acknowledged receipt and placed it in the
queue. The [frozen revision](https://github.com/srfahd/erdos-827/tree/10575dfd138e3586b8f943666eea4c91e7691c92)
was downloaded from public GitHub. All 28 files matched the checkout
byte for byte. All 14 default checks passed. The submission was made as
a partial result, with a specific request for assessment of its scope.

The [new note](output/pdf/reconstruction.pdf) gives a finite arithmetic
formula for every $n_k$, with an explicit input-size reduction for the
geometric step. The proof does not give a new numerical value for
$n_5$ or the sharp asymptotic. The earlier asymptotic submission hu6tkr
is independent of this work.

* **Elimination.** A first idea was to use the sum of squares of all
  radius-discriminant products on $k$-sets. The [12 December proposal
  by asieke](https://github.com/lefttosolve2/open-math-agents/pull/261260)
  already took that route. We inspected its definitions and conclusion,
  without compiling the Lean file. We do not claim priority for a finite
  algorithm. The reference formula here instead reconstructs the possible
  counterexamples from their own points in a much smaller dimension.
* **Geometry.** Retaining only a maximal rainbow subset need not give
  two independent circles for each external point. Two equal triangles
  may have the new point in common. Instead, count bases of an exclusive
  vertex. The initial alteration proof gave fewer than $3k$ exceptional
  vertices. Using disjoint differences from each radius class's common
  intersection gave $2(k-1)$. Padding a hitting-set problem to uniform
  size four and applying [Chvátal–McDiarmid](https://arxiv.org/pdf/1401.4851#page=2)
  improved this to $3(k-1)/2$. The odd equality obstruction and an
  integer configuration of six points give the precise exceptional
  maximum for each residue of $k-1$ modulo four. This maximum is an
  auxiliary quantity and can differ from $n_k-1$.
* **One round and successive rounds.** Averaging within a random
  $(3k+1)$-set gives blocks of $3k$ original points which halve the
  remaining population. The resulting bounded-depth radical tests use
  $O(k\log k)$ real inputs. Successive intersections can start from at
  most $\lfloor 3(k-1)/2\rfloor$ points, but the square roots then nest
  to potentially growing depth. The bound on transcendence degree is
  $\lfloor5(k-1)/2\rfloor$.
* **Bit formula.** Applying the standard [Basu–Pollack–Roy algorithms,
  Chapters 4 and 13](https://mariefrancoiseroy.pages.math.cnrs.fr/bpr-ed2-posted3.pdf#page=554)
  gives a sign list. The note also spells out an integer recipe using a
  single product, three successive parameter choices and Hermite traces.
  A positive ball margin is needed to prevent spurious boundary patterns.
  A more involved approach using all active-constraint subsets and
  Lagrange multipliers was dropped. It required additional regularity
  arguments with no advantage for this stage.
* **Counting.** [Sauermann's Appendix A.1](https://arxiv.org/pdf/1908.11575#page=29)
  states the Alon–Scheinerman sign bound allowing zeros. A construction
  prescribing two circles using ten anchor pools gives the matching
  leading exponent ten for the number of labelled rainbow-query tables
  when $6\le r=o(n)$. This is a lower bound for explicitly enumerating
  these tables, not for evaluation by arbitrary methods. The sum of
  generating block indices is at most twice the size of the witness.
  Pruning by that sum removes a factor of $\log k$ in the base of the
  search bound.
* **Adversarial review.** Independent AI readers examined the sampling
  argument, the exact residue correction, the generic copies and
  position tests, the ten-pool construction, the use of infinitesimals,
  the bit bound and the possibility of circularity. We made the bad-set
  hypothesis explicit in sampling, added the open-ball margin, detailed
  the coefficient norms and clarified what the code actually computes.
  The code's trace signatures use symmetric elimination, and the final
  scan stores only conflict supports. Neither changes the mathematical
  decision. The reviewers found no outstanding mathematical objection
  to the stated reduction. They distinguished this from settling the
  expected order of growth.

### Verification status and next step

The new [experiments](README.md#reproduce-the-reconstruction-checks) are
finite checks. The code generated the restricted table of six points,
reproduced the four-cube seed count and compared the two polynomial
computations on small examples. It has not generated the whole unrestricted
list at any $k\ge4$. Even with the reduced number of variables, the
number of slots per block is an obstacle to direct evaluation. The
faithful scope is an exact structural reduction and arithmetic formula.
There is no verdict of acceptance as a solution of the open problem.

### Additional sign checks after submission

The optional generic trace computation with all three parameters left
symbolic for $p(x)=x$ was interrupted after about 19 minutes of CPU
time in symmetric elimination. It did not return a result. We replaced
that extra check with two independent, exact one-variable calculations.
The unrestricted geometric search was never launched.

* Put $a=\epsilon^2,b=\delta^2,c=1-\delta$, $T=1/\sigma$ and $y=x^2$.
  The scaled derivative of the potential in $y$ is
  $2T f(y)f'(y)-7y^6$ with $f=(c-y)(y-a)(y-b)$.
  Its signs at $a,(3a+b)/4,b,(3b+c)/4,c,2c,+\infty$ alternate
  starting negative, using the parameter ordering of Section 5.
  Six disjoint positive intervals account for all six roots. Thus
  the derivative in $x$ has thirteen distinct real roots including zero.
  The two $y$ roots in $(b,c)$ give two accepted points of each nonzero
  sign. The origin supplies the zero sign.
* In one variable let $F$ be $1-x^2$ times the product of the
  nonzero test polynomials. The roots of $FF'$ meet every sign condition
  in the open interval by Rolle's theorem. The Hermite routine on this
  finite algebra gives the same three signs. It also distinguishes two
  roots separated by $2^{-201}$ near $1/2$ and excludes a zero lying
  only at the boundary. This test is specific to one dimension.

The updated [script](experiments/hermite.py) runs these checks by
default. The optional slow route remains available as `--full`.
Neither extra calculation changes the paper or the submitted claims.


### Next question

A concrete next question is how many **simultaneously selectable**
intersections there can be. In any admissible selection containing the
anchors, two different exterior points cannot use the same circle
through two anchors, by general position. This constraint is lost in
the bound of $O(k^{10})$ slots per block. Encode it as a matching on the
circle records of a chosen block, preserving equal radii across blocks,
and bound the matching size under the absence of a rainbow $k$-set.
The per-block bound from the number of circles alone is $O(k^5)$, already
weaker than the incidence theorem. An improvement must exploit the
compatibility of the different circles and the absence of rainbow
subsets together.

### Return to the growth and evaluation bounds

A repeat GitHub search for “distinct circumradii” still points to
Ranbaixin's lower bound, the rich-circle transfer and the projects
listed in PRIOR-ART.md. The three receipt URLs do not yet display a
public review. This is not a verdict.

The block argument alone stalls. In the range $n\gg k^4$, if a fixed
point belongs to many six-point conflicts then witnesses on a random
block rarely overlap. Given one support of five other points, there are
$O(n^{4-i})$ further supports sharing exactly $1\le i\le4$ of those
points, by completing the last triangle. The conditional expectation of
such overlaps in a block of size $O(k)$ is $O(k^4/n)$. Thus having many
blocks with several witnesses need not improve the count by itself.
Also, a Sidon subset need not be rainbow. In each positive six-point
query of contacts.py, all 15 distances are distinct.

Three candidates are now under investigation.

* Exchange one point of a maximum rainbow subset to construct all
  obstructions in one round from at most $2(k-1)$ anchors. The delicate
  case is a conic component for two bases sharing an endpoint.
* Use a partition of the eight endpoint coordinates after thickening
  incidences. Preserve the diagonal term as a function of actual list
  occupancy. Aim for a polylogarithmic loss in place of arbitrary
  $k^\varepsilon$.
* To test a whole table, build a bad set recursively from a half-size
  subset. Keep candidates with large disjoint-conflict degree. Calibrate
  the filter by the minimum edge count already computed at a smaller
  size. The key new estimate needed is for arbitrary candidate pivots,
  which can have collinear and concyclic subsets even when the anchors
  are in general position.

Next step: check these proofs separately, including the geometric
exceptions and the actual cost of testing a negative instance.


### Consolidated upper and evaluation bounds

[Single exchange](exchange.md) and [counting possible extensions](filter.md)
now contain the arguments. Write $\kappa\ge1$ for any fixed valid
logarithmic exponent in [Sharir–Zahl, Lemma 3.1](https://arxiv.org/pdf/1604.07877#page=14)
for degree six. For

$$
K=k^{34/7}(\log(2k))^{(9\kappa-34)/35}
$$

the threshold satisfies $n_k=O(K)$, with an $\exp(O(K))$-bit-operation
evaluation. This saves the extra $\log k$ in the exponent one would
incur from testing arbitrary subsets of polynomially many slots at
that upper bound. The mixed estimate allows $q$ candidate pivots among
which collinear triples and concyclic quadruples can occur. The gain
$(q/n)^{15/68}$ over scaling the energy linearly is essential to filtering
the tables. A direct application of the old theorem to their union would
assume joint general position. The new partition avoids this assumption.
The diagonal estimate retains the actual list count, and matching the two
decreasing lists removes a harmonic sum.

**Internal reviews.** Separate reviewers received the exchange proof,
the mixed incidence proof and the counting algorithm without the
authors' verdict. Their objections and changes were as follows.

* Padded or coincident anchors can give an identically zero product.
  The final construction explicitly disables invalid anchor inputs,
  zero equations and pairs using either. A rectangular hyperbola with
  two opposite anchors requires choosing one of them for removal. In
  the negative control of [exchange.py](experiments/exchange.py)
  a different removal repeats the same hyperbola.
* The mixed estimate requires $n\le q\le n^{1.01}$. Without the upper
  restriction, many individual additions on a circle through two anchors
  would violate the second list bound. The theorem and the list estimates
  specify this range. A reviewer simplified the circular-component
  argument using the sine rule and continuity, including tangencies.
* The independent review of the transfer checked
  [Lefmann, Theorem 2](https://www.tu-chemnitz.de/informatik/ThIS/downloads/publications/lefmann_no_three_submitted.pdf#page=5)
  and the small-degree case. The recursion enumerates all sizes, including
  failed searches. Removing duplicate slots can change coefficients.
  Weighting each output by its numbers of copies restores them.
  Filtering by a block index would break heredity and is disabled in this
  version.

No mathematical objection remained in these reviews. The exact checks,
including the 37-point test in [the prior art record](PRIOR-ART.md),
are documented in the README. A positive degree filter was tested on a
small core, separately from the full recursion. No new numerical threshold
has been calculated. The earlier arithmetic approach on GitHub remains
relevant to the scope of any claim to have determined the sequence.

**Next step.** The range between the lattice construction and $O(K)$
remains wide. A route to a smaller main power is to improve the local
incidence bound in the dual partition when $M$ sextics inside one cell
meet about $M^{5/4}$ pivots. There the two terms in the weak bound balance.
Removing a logarithm alone cannot improve the power. Test whether the
sextics in such a cell, all from bases paired in the original endpoint
partition, have fewer lenses than general plane curves. The new
pseudo-circle result does not by itself establish this.

### Publication of the consolidated results

The [public snapshot](https://github.com/srfahd/erdos-827/tree/2df4eb6e09469ee9b2a1fdc5843906999f32a333)
was downloaded from GitHub and all 36 files were compared byte for byte
with the local copies. The 17 default checks and the separate 37-point
calculation passed. The form acknowledged the [partial update hw549x](SUBMISSION.md)
on 21 December. The acknowledgement confirms queue entry only.
The proposed page is `/submission/hw549x` if published. No external
verdict was available at submission time. The next mathematical target
is the local incidence estimate above.

### An obstruction after hw549x

[Local comparison analysis](proximity.md) · [Exact check](experiments/proximity.py)

Simply putting matched endpoints into two arbitrarily small disks does
not reduce the parameter rank from eight to seven. The projective
coefficient map has full rank on an open piece even with these disk
restrictions. Eight independent pivot evaluations give at least
$\lfloor m/8\rfloor^8$ traces on an $m$-point pivot set. Even inside a small
arc one can make every pair of $M$ graphs intersect at least seven times
by perturbing the eight heights alternately. The construction imposes
no bound on how many distinct anchors must be used over all traces.

The tempting replacement of a short secant by one tangent also fails.
Four exact comparisons can hold at arbitrarily close paired bases while
the four gradient rows at the midpoint are independent. In the example
the corresponding zeros given by Rolle's theorem already differ at
quadratic order for the first two pivots. A separate reviewer checked
the rank proof and the Taylor coefficients, and independently confirmed
the determinant orders certifying general position. This is a check on
a failed proof strategy, not an additional claim in hw549x.

**Remaining question.** A size constraint on the common pool of anchors
could still help. In the regime of the upper bound there are about
$n^{46/17}$ candidate comparisons formed from just $n$ anchors. Any
argument based on sharpness of the entire continuous family must explain
whether a comparable set of rich curves can occur with so much anchor
reuse. A next test is to fix a near pair $a,c$ and count the allowed
partners $b,d$ for which many different pivots from the same pool give
equality, summing over the first pairs only after controlling the overlap
of their pivot sets.

### Scope of the tangent obstruction

An adversarial check found a distinction between the midpoint and the
whole segment. With four of the example pivots the Jacobian *does*
become singular away from the midpoint, at
$s=-(3791/6)t^2+O(t^4)$. A fifth pivot, of abscissa $-4$, rules out
a common null direction even there. The code now tests the extra
minor and all the new general-position determinants. An independent
reviewer reproduced the calculation. For irreducible sextics there
is a shorter obstruction at any base when there are at least 23
pivots. A tangent polynomial of degree at most five must already
spend eight of its 30 possible intersections at the circular points.
For generic pivots, eight suffice by dimension. The exact trace count
in the continuous family is $\Theta(m^8)$ even in the two-disk
restriction. The remaining lead is to use the size of the common
anchor pool, which this obstruction does not constrain.

## Finite lower bounds · 21 December 2026

[Proof](hyperbola.md) · [PDF](output/pdf/hyperbola.pdf) ·
[Exact checks](experiments/witnesses.py) · [Varying the labels](experiments/common.py)

The current lower result concerns even the restriction to a single
rectangular hyperbola. Write $H_k$ for that threshold. For $k\ge5$,

$$
n_k\ge H_k\ge 1+2\max\left\{
\left\lfloor\frac{12(k-1)}7\right\rfloor,
\left\lfloor\frac{11(k-2)}6\right\rfloor\right\}.
$$

The first term includes the known twelve-point example. The second
has a common-radius construction for $k\ge6$. On one branch, eight
points are the maximum for forcing two triangles of a *fixed*
radius in every six-set. General rainbow avoidance is different.
We have no matching upper bound even for $H_6$. The new results
leave the general asymptotic gap open.

### Search and change of approach

* For the upper estimate, a proposed grouping by tangent comparisons
  would need a seven-parameter bound on the number of relevant groups
  after sampling pivot walls. The rank and secant counterexamples above
  rule out the straightforward version. A tangent arrangement need not
  control the original secants. No unconditional upper improvement
  follows from this step.
* On the lower side we used the antipodal construction and quadratic
  limit of [Ye and Tao, §6](https://zenodo.org/records/25382661/files/Ye_Tao_Erdos827_EN.pdf#page=14).
  [Atreides-coder](https://github.com/Atreides-coder/erdos827-hyperbola)
  gives the first six-label pattern and the curve threshold for five.
  We checked both the explicit example in §6 and a smaller integral
  centre in the same pattern. These are precedents.
* The [integer experiment](experiments/SCAN.md) on RunPod gave, among
  other candidates, certified 14- and 18-point obstructions at $k=6,7$.
  The latter requires transitivity in a class of four triples. Using
  only the eight directly imposed equations misses four of the
  36 seven-sets. The ten-label extension rows from this run fail
  the independent cover test. Extending only integral seeds was too
  restrictive. Negative results from that scan apply only to its
  particular ranges and ancestry.
* We reversed the search. Choose the triples combinatorially, then
  solve for real labels. The 10-label pattern can be found by looking
  for a triangle-free cubic graph whose complement decomposes into
  triples. Cyclic patterns give the larger examples. Early candidates
  with multiple classes gave 22 and 26 points for $k=8,9$. The final
  single-class examples give 24 and 26. The numerical approximations
  are just centres of boxes. Verifying a contraction with exact
  fractions gives an actual root with a nonsingular Jacobian.
  The analytic argument is needed to pass from the quadratic limit
  to exact circumradii.
* Independent scales preserve general position when adjoining blocks,
  but can destroy a common radius across blocks. A preliminary way to
  match radii was to search for many distinct roots of the same
  normalized 11-variable system. A stronger solution keeps ten
  prescribed triangles and lets the eleventh vary. All eleven
  coordinates then move, so arbitrarily many nearby copies fit on
  one branch with exactly the same marked radius.
* A translated array of $q$ copies of any signed hyperbola configuration
  gives a separate bound. Large rows have no repeated label, and two
  large rows share at most two labels, since three would give identical
  radii by translation. With $r$ rows of size at least four, the
  total is at most $m+r(r-1)+3(q-r)$ with $m$ labels per row.
  This approach leaves the curve and does not improve the known
  asymptotic lower bound for the plane.

### Refutation attempts and next test

Independent checks used integer central differences, signed minors
and a subset transform. All 16,743 selections in the first table passed.
The minimum separation or four-sum at the seven centres exceeds
$0.0001047$. A reviewer corrected a gap-count assertion in the draft.
Four deleted vertices on a 13-cycle can have gaps $1,4,4,4$. A single
short gap suffices in this case. In the proof about five triples on
eight labels, a second reviewer observed that the degree sum alone
only forces three of the four high degrees to equal three. This is
enough for all six pairs to hit at least four triples. Both changes
are in the paper. A separate exact check of the moving block confirmed
the last-column minimum exceeds $0.0278$, and checked four-sums with
unrestricted repetitions.

**Next mathematical step.** For nine labels the independent
equations cannot force a repetition on every six-set, even allowing
transitive ties and several classes. The [enumeration](experiments/nine.py)
gives an upper bound of 81 of the 84 six-sets. To test $H_6=17$,
work on nine positive abscissae, which one branch must contain out
of seventeen points. Enumerate *dependent* multi-class covers,
beginning with cost nine. For each class, use the collinearity
model of §5 and eliminate its radius by subtracting the first
triple's score. Exclude only solutions violating strict ordering or
the product restrictions. The full problem would still require
a bound for configurations off the curve.

## Nine-label refinements · 21 December 2026

The [cost and multiplicity supplement](nine.md) rules out
a cover of all 84 six-sets on nine positive-branch labels with
cost at most ten. Cost here is the sum of class sizes minus one
per class. A single class has at most nine triples and nine is
attainable. Two reviewers checked the sign pruning, the convex
inequalities and the analytic lift. A separate enumeration confirmed
the surviving counts. The verifiers now assert the intermediate
counts, sign 2357 in the split case and positivity of multipliers.
Both [cover10.py](experiments/cover10.py) and
[multiplicity.py](experiments/multiplicity.py) passed locally.

The [power-label supplement](units.md) examines a different approach.
An equality with distinct absolute exponents forces a unit by
weak majorization. For a common base at least two all ties combined cover
at most 27 of the 28 six-sets on eight separated labels. This also applies through a positive real conjugate
or its reciprocal. An independent reviewer checked the repeated
magnitudes, the negative-norm case and the count. The unrestricted
nine-point case stays open. Next, enumerate minimum covers of cost
eleven under the two sign tests. A dependence among equalities
can absorb an excess equation, so cost alone does not determine
realizability.
