# Erdős Problem a Day submission log

## Six anchors and a degree-18 example · form at capacity

On 23 December 2026 the [form](https://erdosproblemaday.com/submit)
reported the daily intake cap after submission of this partial
result. It assigned no new ID. We requested publication under
Fahd Afwallah's name and joint review with **xvnepu**.

The public archive at [c52a442](https://github.com/srfahd/erdos-827/tree/c52a44274634fff4fb913202b5bd4b2c32c36703)
matched the local copies of all 11 files changed since 5930a6d.
All four checks in the [guide](six-anchor-review.md) ran successfully
from that archive with Python 3.13, SymPy 1.14.0 and optimization
enabled. The earlier [verified review of the seven-cube](https://erdosproblemaday.com/submission/ame9zv)
covers only the exact value $f(7)=24$.

### Links entered in the form

- [Guide](https://github.com/srfahd/erdos-827/blob/c52a44274634fff4fb913202b5bd4b2c32c36703/six-anchor-review.md)
- [Six earlier anchors](https://github.com/srfahd/erdos-827/blob/c52a44274634fff4fb913202b5bd4b2c32c36703/notes/six-anchors.md)
- [Modular and integer checks](https://github.com/srfahd/erdos-827/blob/c52a44274634fff4fb913202b5bd4b2c32c36703/experiments/six_anchors.py)
- [Two transverse equalities](https://github.com/srfahd/erdos-827/blob/c52a44274634fff4fb913202b5bd4b2c32c36703/notes/linked-pairs.md)
- [Gradient lines](https://github.com/srfahd/erdos-827/blob/c52a44274634fff4fb913202b5bd4b2c32c36703/notes/gradient-lines.md)

### Text entered in the form

Partial result for #827. Please review together with xvnepu. The unrestricted threshold is open.

In some ordering of n points in general position, suppose the two coordinates of each point have joint degree greater than 18 over the field of every set of at most six earlier points. I obtain O(n^4) for the sum of squared radius multiplicities and a rainbow subset of size Omega(n^(2/5)). For arbitrary inputs a single pass keeps O(alpha^(5/2)) points and recovers each skipped point on a list of at most 18 candidates from at most six earlier retained points, where alpha is the maximum rainbow size.

Two radius comparisons with opposite anchors a,c in common have at most 18 residual intersections in the coprime sextic case. An exact example with integer anchors attains field degree 18 at a transverse real intersection. This establishes sharpness for the intersection step only. The first three links give the guide, main proof and verifier.

A separate reduction for unrestricted sets counts six anchors with two transverse equalities R(xab)=R(xcd) and R(xah)=R(xci) at a common input point x. The remaining estimate below the power 9/2 is open. The guide links the full conditions and dependencies.

### Disclosure

OpenAI Codex (GPT-6) and its agents developed the proofs, searched for related work, wrote the programs, ran exact checks and performed adversarial reviews. Fahd Afwallah directed the research. No independent human verification is claimed.

## Sharp thresholds for two colors · public supplement, not submitted

The [review guide](online-review.md) and its proofs and checks
postdate the attempt below. No new receipt or outside review
is claimed. The form reported its daily cap. The following text
is prepared for the same research thread.

### Proposed partial result for joint review with xvnepu

Fahd Afwallah · Erdős 827 · Partial progress

I give sharp sufficient local field degree tests for partitioning a
configuration into two rainbow classes. In any fixed order the
degree of the two coordinates of each arriving point over any
at most eight earlier points must exceed 28, over nine it must
exceed 16 and over ten it must exceed 8. This suffices even for
arbitrary lists of two colors at each arrival. Weakening any one
strict inequality at size 8, 9 or 10 to allow equality can make
even an ordinary two-coloring impossible. The proof combines
intersection counts, the geometry of shared components,
parametrizations of the generic fibers and a sparse hypergraph.
The three computations of intersection degree use exact arithmetic.

For arbitrary inputs with $\alpha\le n^{1/4+o(1)}$, at least
half the vertices can be kept so that each has at least
$n^{3/8-o(1)}$ pairwise disjoint sets of up to six other retained
points giving bounded lists that contain it. One such list per
point alone permits quartically many outputs in genuine general
position. We give a further reduction to two disjoint sets of
six inputs at the same pivot. The unrestricted threshold is open.

OpenAI Codex (GPT-6) and its agents developed the proofs, searched
for related work, wrote the programs, ran exact checks and performed
adversarial reviews under Fahd Afwallah's direction. No independent
human verification is claimed.

## Unique recovery and a cubic exceptional set · attempted amendment to xvnepu

On 23 December 2026 the [form](https://erdosproblemaday.com/submit)
rejected this **partial result** because of its daily intake cap.
It assigned no new ID. We requested publication under Fahd
Afwallah's name and joint review with **xvnepu**.

All 17 changed files since a56212f matched the public archive at
[afea84b](https://github.com/srfahd/erdos-827/tree/afea84b35ed02a9171243d72df1dccc80bf48005).
All three programs passed on that copy using Python 3.13,
SymPy 1.14.0 and disabled assertions.

### Links entered

* [Review guide and checks](https://github.com/srfahd/erdos-827/blob/afea84b35ed02a9171243d72df1dccc80bf48005/unique-review.md)
* [Cubic exceptional set](https://github.com/srfahd/erdos-827/blob/afea84b35ed02a9171243d72df1dccc80bf48005/notes/global-pivots.md)
* [Unconditional two-pivot bound](https://github.com/srfahd/erdos-827/blob/afea84b35ed02a9171243d72df1dccc80bf48005/notes/two-pivot-energy.md)
* [Derivative certificate](https://github.com/srfahd/erdos-827/blob/afea84b35ed02a9171243d72df1dccc80bf48005/notes/two-pivot-jets.md)
* [Sharp reverse bound](https://github.com/srfahd/erdos-827/blob/afea84b35ed02a9171243d72df1dccc80bf48005/notes/two-bases.md)

### Text entered

Please review this partial result on #827 together with xvnepu. The general threshold remains open.

Let alpha be the maximum rainbow size of an n-point set in general position. One sample of O(alpha (1 + log^+(n/alpha^3))) points uniquely determines all but O(alpha^3) points by three equal-radius comparisons per recovered point, using 12 or 15 distinct inputs and no numerical radii. When n > C alpha^3, O(alpha) inputs suffice for at least n/8 recoveries. A cubic bound would still have to be proved for the resulting restricted class.

For any two distinct real pivots, the sum of squared multiplicities of pairs of circumradii on the bases is O(n^(8/3)), including equal entries. More than C n^(19/7) comparisons on prescribed bases uniquely determine a real pivot pair even among complex solutions of the cleared equations. In the reverse direction, with unequal nonzero squared lengths and no two-plane cover of total degree at most 216, there are at most two pairs of unordered bases. Both can occur over the reals.

The first link gives the dependencies and exact checks. The nonzero resultant in the second derivative argument is certified modulo 1009 at full degrees. No external verification is claimed.

### Disclosure

OpenAI Codex (GPT-6) and its agents developed the proofs, searched for related work, wrote the programs, ran exact checks and performed adversarial reviews. Fahd Afwallah directed the research. No independent human verification is claimed.

## Finite recovery in both directions · xvnepu

On 23 December 2026 the [form](https://erdosproblemaday.com/submit)
accepted this **partial result** under Fahd Afwallah's name
with consent to publish. The receipt and confirmation email
both give **xvnepu**. We asked for it to be appended to
**zx9z83**. External review is pending.

All 11 files changed since 0c47aab matched the public GitHub
archive at [4ace11f](https://github.com/srfahd/erdos-827/tree/4ace11f3d629ebef058f4b0159f10f842761b49f).
Both programs in the guide passed on the downloaded copy
with Python 3.13, SymPy 1.14.0 and assertions disabled.

### Links submitted

* [Review guide and checks](https://github.com/srfahd/erdos-827/blob/4ace11f3d629ebef058f4b0159f10f842761b49f/fiber-review.md)
* [Two-way recovery](https://github.com/srfahd/erdos-827/blob/4ace11f3d629ebef058f4b0159f10f842761b49f/notes/all-fibers.md)
* [Unknown bases with complex pivots](https://github.com/srfahd/erdos-827/blob/4ace11f3d629ebef058f4b0159f10f842761b49f/notes/complex-pivots.md)
* [Unknown pivots](https://github.com/srfahd/erdos-827/blob/4ace11f3d629ebef058f4b0159f10f842761b49f/notes/one-mark-fiber.md)
* [Two moving bases on ellipses](https://github.com/srfahd/erdos-827/blob/4ace11f3d629ebef058f4b0159f10f842761b49f/notes/ellipse-obstruction.md)

### Text submitted

Please append this partial result to zx9z83 on #827. It concerns finite alternatives for the local equations, including singular solutions. The general threshold remains open.

For n points in general position let alpha be the largest rainbow size and E the sum of squared radius multiplicities. If alpha <= n^(1/4+1/10000) and n is sufficiently large, keep all but O(n^4.748) of the E ordered equalities, where E is at least a constant times n^4.7495. For each retained equality and all nine choices of one pivot in each triangle, fixing the comparison bases permits at most 1296 pivot pairs. Conversely fixing the paired pivots permits at most 10^8 ordered base tuples with nonzero unequal squared lengths. Each true tuple has many disjoint certificates on 16 other points.

Infinitely many base solutions force a cover by two plane equations. The complex proof recovers a base from two simple zeros of a discriminant. On two ellipses, infinitely many alternatives are possible even with distinct interpoint distances. The 56-point example has rank seven and exactly 26 prescribed ties. Two reproducible checks accompany the proofs. No U5 hypothesis is used.

### Disclosure

OpenAI Codex (GPT-6) and its agents developed the proofs, searched for related work, wrote the programs, ran exact checks and performed adversarial reviews. Fahd Afwallah directed the research. No independent human verification is claimed.

## Weighted comparisons and local lists · zx9z83

On 23 December 2026 the [form](https://erdosproblemaday.com/submit)
accepted this **partial result** under Fahd Afwallah's name
with consent to publish. The receipt and confirmation email
both give **zx9z83**. External review is pending. We requested
joint review with **xu9kjq**. The links include the earlier
supplement on three bases and local lists that had encountered
the intake cap. No separate email was sent for these results.

All 13 files changed since d1abe4d matched the public GitHub
archive at [dc73787](https://github.com/srfahd/erdos-827/tree/dc73787e4c9c8e8df5a6f960b2eaa6320e90b429).
All four programs in the guide passed on the downloaded copy
with Python 3.13 and assertions disabled.

### Links submitted

* [Review guide and checks](https://github.com/srfahd/erdos-827/blob/dc73787e4c9c8e8df5a6f960b2eaa6320e90b429/marked-review.md)
* [Marked positions and the motion bound](https://github.com/srfahd/erdos-827/blob/dc73787e4c9c8e8df5a6f960b2eaa6320e90b429/notes/marked-rank.md)
* [Eliminating dense bases](https://github.com/srfahd/erdos-827/blob/dc73787e4c9c8e8df5a6f960b2eaa6320e90b429/notes/dense-bases-rank.md)
* [Four seeds for a large block](https://github.com/srfahd/erdos-827/blob/dc73787e4c9c8e8df5a6f960b2eaa6320e90b429/notes/four-seeds.md)
* [Independent lists at each side](https://github.com/srfahd/erdos-827/blob/dc73787e4c9c8e8df5a6f960b2eaa6320e90b429/notes/side-lists.md)
* [Earlier supplement on three bases and lists](https://github.com/srfahd/erdos-827/blob/dc73787e4c9c8e8df5a6f960b2eaa6320e90b429/recovery-review.md)

### Text submitted

Partial supplement to xu9kjq for #827. Please review these related results together. The sharp threshold and the unrestricted exponent four question remain open.

Let alpha be the maximum size of a rainbow subset. For all sufficiently large n, if alpha <= n^(1/4+1/20000), the infinitesimal motions preserving equal squared circumradii of disjoint triangles have projected dimension at most n^(23/200) on all but fewer than n^(1-1/20000) vertices. The same bound holds for the transcendence degree of their coordinates. All equations on the original input are used. This improves the previous 1/8 by 1/100. Section 6 gives 39/320 with earlier incidence estimates.

We orient high-overlap comparisons by local radius degrees and record witnesses on at most two positions. A third would violate an energy bound on a smaller set. Five or nine comparisons cancel the marked velocities. A separate dense-base argument retains one scalar per radius. The rank result uses no arithmetic uniformity assumption.

The guides include reconstruction from four seeds per block with given labels and a separate conditional result using the genus-five input U5. In that result the label lists can vary at each side. The three-base proof and the earlier local-list supplement are linked for completeness. The latter was previously declined at intake due to the daily cap. Four new exact-check programs accompany the proofs, including two rational configurations of 22 points.

### Disclosure

OpenAI Codex (GPT-6) and its agents developed the proofs, searched for related work, wrote the programs, ran exact checks and performed adversarial reviews. Fahd Afwallah directed the research. No independent human verification is claimed.

## Three bases and local lists · supplement to xu9kjq

On 23 December 2026 the [form](https://erdosproblemaday.com/submit)
reported that the daily intake cap had been reached. It did
not issue a receipt for this **partial result**. The earlier
receipt **xu9kjq** refers to the previous package only.

All 16 files changed since a0ae8fe matched the public archive at
[789ad0b](https://github.com/srfahd/erdos-827/tree/789ad0bcbe86e9a2f8c5e9b534248c3afcc4b999).
All five programs in the guide passed on that copy using
Python 3.13 and SymPy 1.14.0 with assertions disabled.

### Links entered in the form

* [Review guide and reproducible checks](https://github.com/srfahd/erdos-827/blob/789ad0bcbe86e9a2f8c5e9b534248c3afcc4b999/recovery-review.md)
* [Several lists at each vertex](https://github.com/srfahd/erdos-827/blob/789ad0bcbe86e9a2f8c5e9b534248c3afcc4b999/notes/several-lists.md)
* [The three-base lemma and one side](https://github.com/srfahd/erdos-827/blob/789ad0bcbe86e9a2f8c5e9b534248c3afcc4b999/notes/one-side.md)
* [Simultaneous specialization and counting](https://github.com/srfahd/erdos-827/blob/789ad0bcbe86e9a2f8c5e9b534248c3afcc4b999/label-degree.md)
* [Galois conjugates](https://github.com/srfahd/erdos-827/blob/789ad0bcbe86e9a2f8c5e9b534248c3afcc4b999/notes/galois-labels.md)
* [The product estimate](https://github.com/srfahd/erdos-827/blob/789ad0bcbe86e9a2f8c5e9b534248c3afcc4b999/notes/ratio-motion.md)

### Text entered in the form

Partial supplement for #827. Please review together with xu9kjq. The sharp threshold is open.

Three disjoint bases allow at most 36 complex pivots with the three circumradii equal, even though their common value is unspecified. The endpoint restrictions preserve both partial degrees. A quadratic discriminant of degree at most four would have six distinct zeros. This lemma needs no arithmetic hypothesis.

Under the genus-five uniformity input U5 in the guide, assign B lists to each vertex. A list uses at most D real parameters. It allows all roots of degree-D polynomial equations in the label 4R^2 and the parameters, nonzero in the label after evaluation, with coefficients individually of degree at most D over Q. Each triangle can use a list at any one vertex. For the covered triangles we get energy O_{D,eta}(n^(14/3) + B n^(9/2+eta)). If all triangles of multiplicity at least n^(5/3) are covered and B <= n^(1/4-delta), this beats exponent four for every fixed positive delta. We have no such cover in general.

The proof uses arithmetic data at just one link and then recovers points through the three-base lemma. A simultaneous specialization preserves compatible choices from finite lists. The guide also includes a necessary condition using Galois conjugates and a separate product bound with exponent 351/274 at constant density. Five exact check programs accompany the proofs.

### Disclosure

OpenAI Codex (GPT-6) and its agents developed the proofs, searched for related work, wrote the programs, ran exact checks and performed adversarial reviews. Fahd Afwallah directed the research. No independent human verification is claimed.

## Radius expansion and the three-pivot package · xu9kjq

On 23 December 2026 the [form](https://erdosproblemaday.com/submit)
accepted a **partial result** on #827 under Fahd Afwallah's
name with consent to publish. The receipt and confirmation
email both gave **xu9kjq**. It is in the review queue. The site
named [this URL](https://erdosproblemaday.com/submission/xu9kjq)
for a future public page if published. No verdict yet.

This submission includes the three-pivot work that reached
the intake cap on 22 December. No separate email was sent
for that work. The earlier email on curves is distinct.
All 23 files changed from `183f940` through the
[public commit](https://github.com/srfahd/erdos-827/tree/f5dc4ca2d37d45ea913ab0575935060595d3538c)
matched the downloaded GitHub archive. All six programs in the
guide passed on that copy under Python 3.13 and SymPy 1.14.0
with `python -B -O`.

### Links entered in the form

* [Review guide and checks](https://github.com/srfahd/erdos-827/blob/f5dc4ca2d37d45ea913ab0575935060595d3538c/expansion-review.md)
* [Products](https://github.com/srfahd/erdos-827/blob/f5dc4ca2d37d45ea913ab0575935060595d3538c/products.md)
* [Sums](https://github.com/srfahd/erdos-827/blob/f5dc4ca2d37d45ea913ab0575935060595d3538c/sums.md)
* [Multiplicative groups](https://github.com/srfahd/erdos-827/blob/f5dc4ca2d37d45ea913ab0575935060595d3538c/cosets.md)
* [Three-pivot package](https://github.com/srfahd/erdos-827/blob/f5dc4ca2d37d45ea913ab0575935060595d3538c/triples-review.md)
* [Grid coloring](https://github.com/srfahd/erdos-827/blob/f5dc4ca2d37d45ea913ab0575935060595d3538c/notes/grid-colors.md)

### Text entered in the form

Partial results for #827. Please review these together with ubny7t and hg6sqa. This includes the three-pivot note that reached the intake cap on 22 December and received no ID.

Let A be a finite list capturing u n^3 triangles with a marked pivot. For any nonempty finite positive B we prove that both |AB|^2/|B| and |A+B|^2/|B| are at least n^(23/18-o(1)) u^(53/18). We count ratios or differences at two pivots and average gaps over all multipliers or translates. The two geometric arguments use published partition and incidence theorems.

Independently, a multiplicative coset of rank r, even one chosen separately per base, captures at most exp(O(1+r)) n^(8/3) records. The key is a unit-equation argument at three disjoint bases. This gives a conditional threshold k^(15/4+o(1)) when the heavy radii admit a subpower cover of subpower multiplicative doubling. We have no such cover for general point sets.

The guide includes the joint three-pivot tail, angular estimates and an abstract coloring that limits the partition argument. The coloring gives no planar lower bound. The general threshold remains open.

### Disclosure

OpenAI Codex (GPT-6) and its agents developed the proofs, searched for related work, wrote the programs, ran exact checks and performed adversarial reviews. Fahd Afwallah directed the research. No independent human verification is claimed.

## Three-pivot signatures and the block model · form at capacity

On 22 December 2026 the [form](https://erdosproblemaday.com/submit)
rejected this partial result on #827 at the daily intake cap.
There was no new receipt or reference number. The submission
requested joint review with **ubny7t** and **hg6sqa**.

All eleven files changed since `183f940` at the
[public commit](https://github.com/srfahd/erdos-827/tree/735964b8487543094ddc7f1e840d81ebc9487f3b)
matched the downloaded GitHub archive byte for byte. All three
programs in the guide passed on the archive under Python 3.13
and SymPy 1.14.0 with `python -B -O`.

### Links entered in the form

* [Review guide and checks](https://github.com/srfahd/erdos-827/blob/735964b8487543094ddc7f1e840d81ebc9487f3b/triples-review.md)
* [Joint tail over all triples](https://github.com/srfahd/erdos-827/blob/735964b8487543094ddc7f1e840d81ebc9487f3b/notes/three-exceptions.md)
* [Two-cycle lemma](https://github.com/srfahd/erdos-827/blob/735964b8487543094ddc7f1e840d81ebc9487f3b/notes/two-cycle.md)
* [Excluding additional pivots](https://github.com/srfahd/erdos-827/blob/735964b8487543094ddc7f1e840d81ebc9487f3b/robust-pairs.md)
* [Largest entries of each row](https://github.com/srfahd/erdos-827/blob/735964b8487543094ddc7f1e840d81ebc9487f3b/row-masses.md)
* [Abstract obstruction](https://github.com/srfahd/erdos-827/blob/735964b8487543094ddc7f1e840d81ebc9487f3b/block-colors.md)

### Text entered in the form

Partial result on 827, suitable for joint review with ubny7t and hg6sqa. Count a signature by the three circumradii of a base at an ordered triple of pivots. For T at least a fixed positive power of n, the number of (pivot triple, signature) pairs on at least T bases, summed over ALL triples, is at most n^o(1) times the sum over j=1,...,9 of n^j/T^(j H_j). This includes repeated levels. One can retain n^(125/149-epsilon) points with bounded multiplicity at every triple. The key is that one endpoint curve permits only boundedly many pivot triples. The two-cycle lemma treats a remaining symmetry for repeated levels.

The guide includes consequences for pairs and a weaker sufficient condition for an exponent below four. A random coloring of unordered triples shows why these counting tests alone cannot improve the unrestricted exponent. We prove that the coloring cannot be realized by circumradii. It gives no planar lower bound. The general threshold remains open.

### Disclosure

OpenAI Codex (GPT-6) and its agents developed the proofs, searched for related work, wrote the programs, ran exact checks and performed adversarial reviews. Fahd Afwallah directed the research. No independent human verification is claimed.

## Four and five lists · ubny7t

On 22 December 2026 the [form](https://erdosproblemaday.com/submit)
accepted a partial submission on #827 under Fahd Afwallah's
name with permission to publish. The confirmation email gave the
same reference **ubny7t**. We have no verdict yet.

All twelve files changed since `cbd5fb4` at the
[public commit](https://github.com/srfahd/erdos-827/tree/820967c5a53c4a3ae6d9eadf3e4c4945705b204c)
matched the downloaded GitHub archive byte for byte. All four
checks in the guide passed on the archive under Python 3.13
and SymPy 1.14.0 with `python -B -O`.

### Submitted links

* [Review guide and checks](https://github.com/srfahd/erdos-827/blob/820967c5a53c4a3ae6d9eadf3e4c4945705b204c/lists-review.md)
* [Five lists](https://github.com/srfahd/erdos-827/blob/820967c5a53c4a3ae6d9eadf3e4c4945705b204c/five-columns.md)
* [Four lists](https://github.com/srfahd/erdos-827/blob/820967c5a53c4a3ae6d9eadf3e4c4945705b204c/notes/four-columns.md)
* [Three lists with two fixed entries](https://github.com/srfahd/erdos-827/blob/820967c5a53c4a3ae6d9eadf3e4c4945705b204c/notes/three-levels.md)
* [Conditional threshold](https://github.com/srfahd/erdos-827/blob/820967c5a53c4a3ae6d9eadf3e4c4945705b204c/rank-width.md)

### Submitted text

Partial result on 827, suitable for joint review with hg6sqa. An entry at pivot x for a base ab is R(xab). With m allowed values per pivot, four pivots can realize all m^4 rows on disjoint bases in general position, even inside a consecutive block of radii. For any five pivots and lists I obtain at most m^(39/11+o(1)) bases in the whole plane. Two complex specializations prove a nonzero Jacobian for the point, slope and second derivative of an output curve, bounding repetition in the Sharir-Zahl estimate. When two entries are prescribed the remaining three lists allow O(m^(12/7)) bases by excluding local additive structure.

A rank-width condition combining the four- and five-pivot estimates gives a conditional threshold k^(59/15+o(1)). The required width bound is unproved on arbitrary inputs. The general threshold remains open. See lists-review.md for dependencies, exact checks and scope.

### Disclosure

OpenAI Codex (GPT-6) and its agents developed the proofs, searched for related work, wrote the programs, ran exact checks and performed adversarial reviews. Fahd Afwallah directed the research. No independent human verification is claimed.

## Curves and simultaneous agreements · amendment by email

On 22 December 2026 the [form](https://erdosproblemaday.com/submit)
rejected this amendment at its daily intake cap. It offered
email review. With Fahd's permission we sent the same results
by that route under his name and requested joint review with
**hg6sqa**. The message is in Sent. There is no separate
submission number or verdict for this amendment so far.

The eight changed files at the [public commit](https://github.com/srfahd/erdos-827/tree/92b047cd084bea264a9e82133c50b508024c9fd1)
matched the downloaded GitHub archive byte for byte. All four
programs in the guide passed on the archive under Python 3.13
and SymPy 1.14.0. The new program also passed with assertions
disabled.

### Sent from Fahd Afwallah's account

**Erdős #827 — partial amendment to hg6sqa on algebraic curves and two pivots**

Dear Patrick,

The form reported that the daily intake cap had been reached. Please review this partial amendment together with my submission **hg6sqa** on Erdős #827.

For n points on any real algebraic curve of fixed degree D, I obtain a rainbow subset of size n^(47/140-o(1)), reducing the threshold exponent for this class from 3 to 140/47. A harmonic incidence estimate improves the count for disjoint triangles. On a short convex or concave arc, directed chord angles rule out every tie along a common side.

For bases on m such curves and pivots anywhere in the input, the total excess over C_D m^2 bases per ordered pivot pair and pair of different radii is O_D(n^2 m). The proof specializes one endpoint on an isotropic line and follows the second at infinity. For arbitrary point sets, reusing the endpoint partitions raises the selection exponent for two-pivot agreement from 8429/21780 to 152527/393615. This weaker property still allows equal radii on disjoint triangles. The full problem and the unrestricted fourth-power criterion remain open.

* [Review guide and reproducible checks](https://github.com/srfahd/erdos-827/blob/92b047cd084bea264a9e82133c50b508024c9fd1/curve-pivots-review.md)
* [Below the cubic threshold on algebraic curves](https://github.com/srfahd/erdos-827/blob/92b047cd084bea264a9e82133c50b508024c9fd1/curve-threshold.md)
* [Two-pivot excess with arbitrary pivots](https://github.com/srfahd/erdos-827/blob/92b047cd084bea264a9e82133c50b508024c9fd1/exterior-tail.md)
* [Two-pivot selection in general position](https://github.com/srfahd/erdos-827/blob/92b047cd084bea264a9e82133c50b508024c9fd1/two-pivot-refinement.md)

OpenAI Codex (GPT-6) and its agents developed the proofs, searched for related work, wrote the programs, ran exact checks and performed adversarial reviews. Fahd Afwallah directed the research. No independent human verification is claimed.

You may publish the amendment, my name and the verdict on erdosproblemaday.com. Please keep my contact address private.

Thank you,
Fahd Afwallah

## Several pivots · hg6sqa

On 22 December 2026 the [submission form](https://erdosproblemaday.com/submit)
and confirmation email acknowledged **hg6sqa** on problem 827.
The form recovered after an initial Cloudflare 1027 error.
This is a partial result in the review queue. The
[verdict page](https://erdosproblemaday.com/submission/hg6sqa)
depends on publication. The earlier reference 96cmmz belongs
to the separate general exponent estimate.

The eight changed files at the [public commit](https://github.com/srfahd/erdos-827/tree/ccd66b6a6533bb16caa742920da46d3dc67a2e30)
matched the downloaded GitHub archive byte for byte. Both
programs in the [guide](pivots-review.md) passed on that copy
with assertions disabled.

### Submitted fields

* Problem 827
* Partial result
* Fahd Afwallah, with permission to publish
* Contact address omitted from this public log

* [pivots-review.md](https://github.com/srfahd/erdos-827/blob/ccd66b6a6533bb16caa742920da46d3dc67a2e30/pivots-review.md)
* [paired-pivots.md](https://github.com/srfahd/erdos-827/blob/ccd66b6a6533bb16caa742920da46d3dc67a2e30/paired-pivots.md)
* [three-pivot-refinement.md](https://github.com/srfahd/erdos-827/blob/ccd66b6a6533bb16caa742920da46d3dc67a2e30/three-pivot-refinement.md)
* [pivot-signatures.md](https://github.com/srfahd/erdos-827/blob/ccd66b6a6533bb16caa742920da46d3dc67a2e30/pivot-signatures.md)

### Submitted text

Partial result on 827. For a pivot x and a base ab, tabulate the circumradius of xab. For each ordered pivot pair x,y and each pair of different radii, count bases giving those two entries. If the total excess over a constant cutoff per count is O(n^3), I obtain a rainbow subset of size Omega(n^(1/4)) by partitioning pivots and bounding rank differences. This condition is unproved in general.

Unconditionally, one can retain n^(8429/21780-o(1)) points where two distinct bases agree at at most one retained pivot. The proof iterates separate partitions of pivots and endpoints. For any three fixed pivots there are at least n^(20/11-o(1)) distinct radius vectors. Four prescribed entries allow at most 648 bases, whereas three can allow linearly many. These results leave the general threshold in 96cmmz unchanged. The guide identifies the previous incidence inputs and the two reproducible checks.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed the proofs, searched for related work, wrote the programs, ran exact checks and performed adversarial reviews. Fahd Afwallah directed the research. No independent human verification is claimed.

## Shared marks and harmonic numbers · 96cmmz

The [submission form](https://erdosproblemaday.com/submit) and
confirmation email acknowledged **96cmmz** for
[problem 827](https://erdosproblemaday.com/problem/827) on
22 December 2026. The submission is a **partial result** under
Fahd Afwallah's name with permission to publish. The private
contact address is omitted. The receipt confirms entry into
the queue. The [verdict page](https://erdosproblemaday.com/submission/96cmmz)
depends on publication.

All 11 files changed relative to f38f947 matched the
[public archive](https://github.com/srfahd/erdos-827/tree/4bb2956e47a2eb025d1e595a96f832fe51fec1f1)
byte for byte. All three commands in the [review guide](harmonic-review.md)
passed on that archive with assertions disabled. They check
finite statements and exponent arithmetic.

### Submitted links

* [harmonic-review.md](https://github.com/srfahd/erdos-827/blob/4bb2956e47a2eb025d1e595a96f832fe51fec1f1/harmonic-review.md)
* [harmonic-threshold.md](https://github.com/srfahd/erdos-827/blob/4bb2956e47a2eb025d1e595a96f832fe51fec1f1/harmonic-threshold.md)
* [harmonic-incidence.md](https://github.com/srfahd/erdos-827/blob/4bb2956e47a2eb025d1e595a96f832fe51fec1f1/harmonic-incidence.md)
* [marked-jets.md](https://github.com/srfahd/erdos-827/blob/4bb2956e47a2eb025d1e595a96f832fe51fec1f1/marked-jets.md)
* [proper-factors.md](https://github.com/srfahd/erdos-827/blob/4bb2956e47a2eb025d1e595a96f832fe51fec1f1/proper-factors.md)

### Submitted text

Partial result for #827. This improves the unrestricted exponent proposed in vuetra. Please use the linked guide as the entry point. The sharp order is still open.

For n points in the real plane with no three collinear and no four concyclic, we obtain n_k <= k^(8747/1877+o(1)), with 8747/1877 about 4.66010. A shorter proof gives 968/207, also below the previous 2785/593. The stronger proof gives at least n^(9385/8747-o(1)) distinct circumradii for #831.

The main new input is an incidence estimate for plane curves of bounded coefficient dimension. Encoding separators from the ordered list of marked abscissae lets us compare derivatives at every fixed order. Consecutive orders give harmonic numbers in the exponents. In the relevant range the bound for r points and w distinct absolutely irreducible comparison sextics is r^(280/761) w^(726/761) up to subpower factors. Interpolation on the four anchor coordinates controls reducible comparisons.

The guide includes a separate rank restriction near exponent four. It also links the earlier mathematical dependencies and three reproducible programs. These check finite examples and exponent calculations. The analytic and asymptotic arguments require external review.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed the proofs, searched for related work, wrote the programs, ran exact checks and performed adversarial reviews. Fahd Afwallah directed the research. No independent human verification is claimed.

## Sparse reconstruction and two distance lists · 58mf63

The [submission form](https://erdosproblemaday.com/submit) and
confirmation email acknowledged **58mf63** on 22 December 2026 for
[problem 827](https://erdosproblemaday.com/problem/827). This is
a **partial result** under Fahd Afwallah's name, with permission
to publish. The private email address is omitted. The receipt confirms
entry into the queue. The [verdict page](https://erdosproblemaday.com/submission/58mf63)
is contingent on publication.

All 14 changed files matched the [public archive](https://github.com/srfahd/erdos-827/tree/2494ecd0d2b1ac998e59012164df66f3327634b0)
byte for byte. All five commands in the [review guide](sparse-review.md)
passed from that archive with assertions disabled. The programs do
not certify the general proof.

### Submitted links

* [sparse-review.md](https://github.com/srfahd/erdos-827/blob/2494ecd0d2b1ac998e59012164df66f3327634b0/sparse-review.md)
* [sample-trees.md](https://github.com/srfahd/erdos-827/blob/2494ecd0d2b1ac998e59012164df66f3327634b0/sample-trees.md)
* [small-models.md](https://github.com/srfahd/erdos-827/blob/2494ecd0d2b1ac998e59012164df66f3327634b0/small-models.md)
* [two-pins.md](https://github.com/srfahd/erdos-827/blob/2494ecd0d2b1ac998e59012164df66f3327634b0/two-pins.md)
* [pin-multiplicity.md](https://github.com/srfahd/erdos-827/blob/2494ecd0d2b1ac998e59012164df66f3327634b0/pin-multiplicity.md)

### Submitted text

Partial result for #827. Please read this supplement together with vuetra. The general threshold remains open and our proposed unrestricted exponent is unchanged. The review guide links all proofs, dependencies and tests at one revision.

Let alpha(P) be the largest size of a subset with all circumradii distinct, in a real planar set of n points with no three collinear and no four concyclic.

1. For each fixed eps > 0 there exist delta, eta > 0 such that if k is large, alpha(P) < k and n >= k^(4-delta), a rainbow sample of at most k^(2/3+eps) points generates at least (1-k^(-eta))n points by a fixed finite list of rational maps of bounded arity. No radii are supplied. These labels admit a realization preserving exactly the radius equalities, with algebraic integer coordinates in one field. The field degree and the logarithmic heights are at most exp(k^(2/3+eps)). Hence a power saving below four for this algebraic class suffices for one in general. The proof uses trees of circle comparisons, the earlier center sweep and a critical point argument.

2. Suppose the squared distances to each of two distinct fixed points lie in a bounded-rank generalized arithmetic progression of polynomial length. Bounded doubling of both lists suffices. We obtain at most n^(1+o(1)) triangles of any one radius and alpha(P) >> (n log n)^(1/3). The proof specializes the two lists, reflects a single vertex in exceptional triangles and factors an equation for the chord midpoint.

3. The generic rational-map conclusion alone cannot imply the distance assumption, even on integer sets with bounded populations on every curve of fixed degree. A separate certified 400-point example exhibits 720 extra linear dependencies after removing cycle relations. Neither example disproves a general power saving.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed the proofs, searched for related work, wrote the programs, ran exact checks and performed adversarial reviews. Fahd Afwallah directed the research. No independent human verification is claimed.

## Fourth derivatives and first-order motions · vuetra

The [submission form](https://erdosproblemaday.com/submit) and
confirmation email acknowledged **vuetra** on 22 December 2026 for
[problem 827](https://erdosproblemaday.com/problem/827). Submitted
as a **partial result** under Fahd Afwallah's name with permission
to publish. The private email field is omitted. The receipt confirms
entry into the queue. The [verdict page](https://erdosproblemaday.com/submission/vuetra)
is contingent on publication.

All 15 files changed since the preceding branch tip matched the
[public archive](https://github.com/srfahd/erdos-827/tree/70299d9798b57246e4a07017edfe94fa9a86d61a)
byte for byte. All seven commands in the [review guide](motion-review.md)
passed from that archive with assertions disabled. Exact rational
and symbolic tests do not certify the full proof.

### Submitted links

* [motion-review.md](https://github.com/srfahd/erdos-827/blob/70299d9798b57246e4a07017edfe94fa9a86d61a/motion-review.md)
* [seven-jet-threshold.md](https://github.com/srfahd/erdos-827/blob/70299d9798b57246e4a07017edfe94fa9a86d61a/seven-jet-threshold.md)
* [fourth-jets.md](https://github.com/srfahd/erdos-827/blob/70299d9798b57246e4a07017edfe94fa9a86d61a/fourth-jets.md)
* [motion-rank.md](https://github.com/srfahd/erdos-827/blob/70299d9798b57246e4a07017edfe94fa9a86d61a/motion-rank.md)
* [cube-motion.md](https://github.com/srfahd/erdos-827/blob/70299d9798b57246e4a07017edfe94fa9a86d61a/cube-motion.md)

### Submitted text

Partial result for #827. Please consider this together with 6vzcxv and gn4ed9. The general threshold remains open. All links point to the same revision.

For n points in the real Euclidean plane, no three collinear and no four concyclic, let n_k be the least n guaranteeing k points whose unordered triples have pairwise distinct circumradii. Let m_R count triangles of radius R.

1. Proposed improvement for arbitrary point sets. We obtain sum_R m_R^2 <= n^(2749/557+o(1)) and n_k <= k^(2785/593+o(1)), improving our proposed 395/84 to about 4.69646. The energy bound also gives at least n^(593/557-o(1)) radii for #831. The new input is a fourth-derivative comparison at seven common points. It gives cuts of cost N^(6/5+o(1)) leaving at most six meetings per pair of pieces from distinct bounded-degree curves. The incidence argument recursively counts pairs, triples, four-sets and seven-sets. The earlier geometric inputs are listed in the review guide. The incidence chain still needs external verification.

2. A separate rank theorem in motion-rank.md, sections 1–3. Write E=sum_R m_R^2 and E'=sum_{x,R} m_{x,R}^2, counting triangles through x in the latter. For E >= C n^4, some subset carrying at least half the energy has Jacobian nullity O(n^(5/2)/sqrt(E) + n E'/E) for radius ties between disjoint triangles. This restricts a possible obstruction at exponent four. It does not rule it out.

3. Cube rigidity. For every general-position affine projection of a labelled binary d-cube, d >= 4, comparisons of a triangle and its translate between opposite faces locally force an affine projection. For the specific 128-point projection associated with f(7)=24 the full nullity is 16. The finite Sidon number was reviewed separately in ame9zv.

The guide includes reproduction commands and additional notes on reconstruction, shared lengths and rational denominators. Please assess the separate statements independently where possible.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed the proofs, searched for related work, wrote the programs, ran exact checks and performed adversarial reviews. Fahd Afwallah directed the research. No independent human verification is claimed.

## Center sweep and simultaneous families · gn4ed9

The [submission form](https://erdosproblemaday.com/submit) and
confirmation email acknowledged **gn4ed9** on 22 December 2026
for [problem 827](https://erdosproblemaday.com/problem/827).
The supplement was submitted as a **partial result** under Fahd
Afwallah's name, with permission to publish. The private email
field is omitted. The receipt confirms entry into the review
queue. The [verdict page](https://erdosproblemaday.com/submission/gn4ed9)
is contingent on publication.

All 11 files changed since the preceding branch tip matched the
[public archive](https://github.com/srfahd/erdos-827/tree/b605f840e461cc7be29ea75136bfee8b1ce72b6b).
We reran both new scripts from the extracted archive with assertions
disabled and SymPy 1.14.0. All explicit checks passed, as did
the earlier exponent script. Internal review does not certify
the external references or the complete earlier incidence chain.

### Submitted links

* [geometry-review.md](https://github.com/srfahd/erdos-827/blob/b605f840e461cc7be29ea75136bfee8b1ce72b6b/geometry-review.md)
* [four-conflicts.md](https://github.com/srfahd/erdos-827/blob/b605f840e461cc7be29ea75136bfee8b1ce72b6b/four-conflicts.md)
* [many-radii.md](https://github.com/srfahd/erdos-827/blob/b605f840e461cc7be29ea75136bfee8b1ce72b6b/many-radii.md)
* [center-sweep.md](https://github.com/srfahd/erdos-827/blob/b605f840e461cc7be29ea75136bfee8b1ce72b6b/center-sweep.md)
* [convex-obstruction.md](https://github.com/srfahd/erdos-827/blob/b605f840e461cc7be29ea75136bfee8b1ce72b6b/convex-obstruction.md)

### Submitted text

Partial supplement to 6vzcxv. The unrestricted threshold in #827 remains open. This does not improve the earlier proposed general exponent 395/84. The new results below can be read without the earlier four-mark argument. All files are pinned at b605f840e461cc7be29ea75136bfee8b1ce72b6b.

For n points in the real plane, no three collinear and no four concyclic, let alpha(P) be the largest size of a subset with all circumradii distinct on unordered triples.

1. Short standalone result for review. In four-conflicts.md, Theorem 1 gives Omega((n log n)^(1/3)) vertices avoiding every radius tie between triangles with a common side. The proof removes opposite pairs on very rich rectangular hyperbolas, estimates two squared codegrees and applies Duke–Lefmann–Rödl. Ties sharing one or zero vertices are still possible.

2. New reduction at exponent four. In many-radii.md, if alpha(P) <= n^(1/4+o(1)), then for any subpolynomial list of balanced partitions into ceil(n^(11/17)) blocks, at least n^(3/4-o(1)) distinct radii each have at least n^(7/4-delta) triangles with simultaneous minimum degree, distinct block pairs at every pivot, and large disk or half-plane split counts. Here 0 < delta < 7/68 is fixed. The center sweep and maximal-family extraction use the weighted comparison bound in incidences.md section 3. Bounded disk splits give a restricted upper exponent 85/23+o(1). I cannot exclude the simultaneous families for general sets.

3. The convex example is a limitation of the uniform block argument. Three prescribed matchings force Omega(n^(4b/3)) occupied block pairs at some pivot and radius for every balanced partition at scale n^b, 1/2 < b < 3/4. The example alone does not force the many exceptional radii in part 2.

The review guide links two separate restricted results on thin packets and algebraic coordinates. It contains exact reproduction commands. The checks passed from the public archive. They verify finite examples and identities only. Please assess the standalone claims separately if the earlier incidence inputs cannot be checked.

### AI disclosure

OpenAI Codex (GPT-6) and 12 agents developed the proofs, searched for prior work, wrote the code, ran exact checks and performed adversarial reviews. Fahd Afwallah directed the research. No independent human verification is claimed.

## Four meetings and three layers · 6vzcxv

The [submission form](https://erdosproblemaday.com/submit) and the
confirmation email acknowledged **6vzcxv** for
[problem 827](https://erdosproblemaday.com/problem/827) on 22 December
2026. The site placed the partial result in its review queue. If
published, the [review page](https://erdosproblemaday.com/submission/6vzcxv)
will show its verdict. Submitted under Fahd Afwallah's name with
permission to publish. The private email field is omitted.

The [submitted revision](https://github.com/srfahd/erdos-827/tree/96661b8cdcef0a53c96d3331d44a99c1550048ce)
was downloaded from the public GitHub archive. All 25 changed files
matched. The six runs for size 32 reproduced the archived logs byte
for byte. The planar example, the matching example, the rational
checks for four, five and seven meetings and the regression scripts
listed in [the research log](RESEARCH.md) passed from that copy.

### Submitted text

Partial update to 8nyeek (commit 24fa5f07db7bd5513108485e98fcbe7063153bac), also related to phr8fb for 831. Please assess the following claims separately. The general threshold in 827 remains open.

1. For arbitrary general position sets we propose sum_R m_R^2 <= n^(390/79+o(1)), at least n^(84/79-o(1)) distinct radii and n_k <= k^(395/84+o(1)). The earlier unverified energy bound in phr8fb would imply 1145/242 by sampling. The new argument uses a uniform third-jet comparison at four common positions. For the geometric proof read seven-meetings.md, five-meetings.md, then four-meetings.md. The key steps for review are growth between the two center scales and the finite derivative estimate in four-meetings.md sections 2-5. The application is in four-threshold.md with the partition details in five-threshold.md. Exact arithmetic checks do not certify these lemmas.

2. Independently, using f(7)=24 from ame9zv, the maximum Sidon size in {0,1}^6 times {(0,0),(1,0),(0,1)} is 31. The projected 192-point example has maximum rainbow size 31, giving n_32 >= 193 and more generally n_(10m+2) >= 64m+1 for m >= 3. See orbit/three.md. A direct 31-point certificate and an exhaustive exclusion of 32 are included. Please record a separate assessment of this finite claim if the general bound is beyond review capacity.

3. The companion matching-labels.md proves a limitation of fractional covers of pairs by matchings forcing four-point radius ties. This concerns a particular way of making lower-bound examples.

### AI disclosure

OpenAI Codex (GPT-6) and its subagents developed the proofs, wrote the programs and ran internal adversarial checks under Fahd Afwallah's direction. Codex checked the rational exponents and reran the exhaustive search and planar tests from the public revision. No separate human verification is claimed.

### Links supplied

* [four-threshold.md](https://github.com/srfahd/erdos-827/blob/96661b8cdcef0a53c96d3331d44a99c1550048ce/four-threshold.md)
* [four-meetings.md](https://github.com/srfahd/erdos-827/blob/96661b8cdcef0a53c96d3331d44a99c1550048ce/four-meetings.md)
* [five-threshold.md](https://github.com/srfahd/erdos-827/blob/96661b8cdcef0a53c96d3331d44a99c1550048ce/five-threshold.md)
* [five-meetings.md](https://github.com/srfahd/erdos-827/blob/96661b8cdcef0a53c96d3331d44a99c1550048ce/five-meetings.md)
* [seven-meetings.md](https://github.com/srfahd/erdos-827/blob/96661b8cdcef0a53c96d3331d44a99c1550048ce/seven-meetings.md)
* [orbit/three.md](https://github.com/srfahd/erdos-827/blob/96661b8cdcef0a53c96d3331d44a99c1550048ce/orbit/three.md)
* [matching-labels.md](https://github.com/srfahd/erdos-827/blob/96661b8cdcef0a53c96d3331d44a99c1550048ce/matching-labels.md)
* [experiments/four_threshold.py](https://github.com/srfahd/erdos-827/blob/96661b8cdcef0a53c96d3331d44a99c1550048ce/experiments/four_threshold.py)
* [orbit/three.cpp](https://github.com/srfahd/erdos-827/blob/96661b8cdcef0a53c96d3331d44a99c1550048ce/orbit/three.cpp)
* [orbit/three.py](https://github.com/srfahd/erdos-827/blob/96661b8cdcef0a53c96d3331d44a99c1550048ce/orbit/three.py)


## Binary seven-cube verification · ame9zv

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**ame9zv** for [827](https://erdosproblemaday.com/problem/827) on
22 December 2026. A confirmation email gave the same reference.
It was submitted as a partial result under the name Fahd Afwallah,
with permission to publish. The private email field is omitted.
The [public review](https://erdosproblemaday.com/submission/ame9zv)
reports **VERIFIED** for $f(7)=24$ only. The reviewer used a separate
exhaustive search based on five-cube orbit lists.
We requested reassessment of the exact cube value separately from
the other claims in [sxx72z](https://erdosproblemaday.com/submission/sxx72z).
The public archive at the submitted revision matched the local
`orbit/` directory and the standalone search ran from that copy.

### Submitted text

Verification supplement to sxx72z (commit 5fc44bdb0a321db90abf4afc3f0bb5e4362b13ac). Please reassess only the exact value f(7) = 24 and link this to that review. The unrestricted Erdős problem 827 remains open. This update leaves the chords and general weighted estimates outside its scope.

The claim is that a Sidon subset of the binary seven-cube, with ordinary integer vector sums including doubles, has maximum size 24. The 24 lower bound was known (Sievers, OEIS A309370). The contribution under review is exclusion of 25. This gives the finite example for n_25 >= 129 in the original submission.

orbit/symmetry.md proves the requested orbit-representative step for both original programs. Each program needs its own representative. Combining the filters can actually lose an orbit.

orbit/README.md also gives two ways to verify the result without the original nearest-pair or cost reductions. From orbit/ run

    c++ -O3 -std=c++17 quartets.cpp -o check && ./check

The least image of a set begins with the least image of any of its four-subsets. This gives a short exhaustive search starting from 94 Sidon quartet orbits. A run here took about five seconds.

For a separate coverage check run

    python3 verify.py --jobs 6

This counts every Sidon subset of the six-cube containing zero at sizes 13 through 16. The totals are 1807489866, 205517340, 4730850 and 0. The checker recomputes rooted images under all permutations and choices of origin. The 216254 distinct orbits account for the full counts. A fresh partner search by disjoint translates and internal sums finds no extension to 25. No completeness assumption on the producer is needed. The optional --original flag repeats the check using the first original filter with its cost cap removed.

### Links supplied

* [Symmetry lemmas](https://github.com/srfahd/erdos-827/blob/26eb64af66bcb345dbe43ab95e4dcda76ee87dc7/orbit/symmetry.md)
* [Proof and reproduction](https://github.com/srfahd/erdos-827/blob/26eb64af66bcb345dbe43ab95e4dcda76ee87dc7/orbit/README.md)
* [Code and logs](https://github.com/srfahd/erdos-827/tree/26eb64af66bcb345dbe43ab95e4dcda76ee87dc7/orbit)
* [Pinned revision](https://github.com/srfahd/erdos-827/tree/26eb64af66bcb345dbe43ab95e4dcda76ee87dc7)

### AI disclosure

OpenAI Codex (GPT-6) and its subagents developed the arguments, wrote the supplement and programs, reran both original searches, checked the planar witness, and carried out adversarial reviews and independent computational checks. Fahd Afwallah directed the work. No separate human mathematical verification is claimed.

## Pairs within triples and an improved threshold · 8nyeek

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**8nyeek** on 21 December 2026 in the queue. The confirmation email gave
the same reference. The indicated path if published is
`/submission/8nyeek`. We requested one review with cpnmvn.
It was signed Fahd Afwallah with permission to publish.
The private email field is omitted. All 265 files matched the public
archive at [the submitted revision](https://github.com/srfahd/erdos-827/tree/24fa5f07db7bd5513108485e98fcbe7063153bac).

### Submitted text

**Erdős 827 — a stronger general upper bound using pairs within triples**

Please merge this update with cpnmvn for a single review and publication decision. The two new notes replace the application in curvature.pdf. They use the comparison and cutting theorems from cpnmvn. This is a partial result. The exact threshold and its sharp order remain open.

Let $n_k$ be the least size forcing a subset of $k$ points with all triangle circumradii distinct. For any set of $n$ points in the real plane with no three collinear and no four concyclic let $m_R$ count unordered triples of radius $R$. Our proposed estimates are
$$
 \sum_R m_R^2\le n^{371/75+o(1)},\qquad
 |\{R:m_R>0\}|\ge n^{79/75-o(1)},\qquad
 n_k\le k^{375/79+o(1)}.
$$
This takes our upper exponent from $1045/217$ to $375/79=4.746835\ldots$ without restrictions beyond general position.

**New incidence argument (neighbors.pdf).** For $r$ points and $w$ distinct absolutely irreducible comparison sextics in the range $r^{18/17}\le w\le r^8$ the new incidence bound is $r^{24/59}w^{56/59}$ up to subpower losses. There is also a balanced bound $N^{15/11+o(1)}$ for $N$ points and $N$ distinct absolutely irreducible curves of any fixed degree.

Take disjoint blocks of three marks in planar chambers. Use the two-evaluation coefficient partition from visits.md for all three pairs. Within each coefficient list cut to at most two meetings per pair of pieces. In that list a triple now identifies a block. Also partition the tangent lifts as in contact.md. A pair of marks identifies the terminal tangent label by strict slope order at crossings. Form a graph in each label with edges the used pairs. Count triangles at low-degree vertices by the sum of squared degrees. On the high-degree vertices, a fresh planar partition bounds blocks by $O(q+p q^{2/3})$ for $p$ such vertices and $q$ original curves in the label. The cuts in this step are charged per original curve. Equations (2)–(4) of neighbors.pdf give the main count.

**Application (thresholds.pdf).** Take $D=\lceil n^{71/225}\rceil$, $W=n^4/D^4$, $S=D^{1/3}$. Now $n^{24/59}W^{56/59}S^{-3/59}\asymp n^3$ in the motion assignments of nested.md §§2–5. The previous treatment of proper factors is too expensive here. Use the dimension-dependent incidence estimate in dimensions seven, six and five with the multiplicities from incidences.md §2. Section 4 gives energy and selection.

The two Python scripts use only the standard library. They check exact exponent identities, the numerical ranges, the importance of projection cuts and the pair-counting argument on a finite arrangement. They do not prove the uniform comparison lemma, which remains a key input to review.

### AI disclosure

OpenAI Codex (GPT-6) and its agents designed and wrote the proofs and Python scripts for Fahd Afwallah. Other agents checked the geometry, degree bounds and exponents. Codex tested both scripts and the regression suite on the public archive and rebuilt 57 PDFs byte for byte. No human or formal verification is claimed.

### Links submitted

* [thresholds.pdf](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/output/pdf/thresholds.pdf)
* [neighbors.pdf](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/output/pdf/neighbors.pdf)
* [thresholds.py](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/experiments/thresholds.py)
* [neighbors.py](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/experiments/neighbors.py)
* [cutting.md](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/cutting.md)
* [triples.md](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/triples.md)
* [visits.md](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/visits.md)
* [contact.md](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/contact.md)
* [nested.md](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/nested.md)
* [incidences.md](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/incidences.md)

## Second derivatives and three marked points · cpnmvn

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**cpnmvn** on 21 December 2026 in the queue. The confirmation email gave
the same reference. The indicated path if published is
`/submission/cpnmvn`. We requested grouping with yud68a and 5jprxb.
It was signed Fahd Afwallah with permission to publish.
The private email field is omitted. All 259 files matched the public
archive at [the submitted revision](https://github.com/srfahd/erdos-827/tree/158dd642d7a2f811a341bf3dc14831af26427578).

### Submitted text

**Erdős 827 — a new unrestricted upper bound via second derivatives**

Please treat this as a single partial update to the general upper bound in yud68a and the coefficient argument in 5jprxb. A consolidated review would be appreciated. The current write-up supersedes our earlier unrestricted upper exponent. It does not determine the sharp order or the exact threshold.

For every set of $n$ planar points with no three collinear and no four concyclic let $m_R$ count unordered triples of circumradius $R$. We propose
$$
 \sum_R m_R^2\le n^{6-217/209+o(1)},\qquad h(n)\ge n^{217/209-o(1)},\qquad n_k\le k^{1045/217+o(1)}.
$$
Here $h(n)$ is the least possible number of distinct radii on the entire set (#831). The last inequality concerns the least size forcing $k$ points whose triples all have distinct circumradii (#827). The upper exponent decreases from our previous $1025/212=4.834905\ldots$ to $1045/217=4.815668\ldots$.

**Main point to scrutinize.** Theorem 1 of triples.pdf asserts a uniform cut bound for bounded-degree algebraic graphs and a polynomial wall of fixed degree in $(x,f,f',f'')$. Two uncut pieces with three common points must lift to the same chamber or both to the wall. Compactness gives a common first jet type on a hypothetical obstruction. After rescaling, algebraicity rules out oscillatory constant-coefficient and Euler limits, including a logarithmic first variation at a repeated root. A separate secant comparison treats distinct scales. The constant may depend arbitrarily on the fixed degree.

**Incidences.** Theorem 2 of curvature.pdf gives $I\le n^{o(1)}r^{24/55}w^{52/55}$ for the indicated ranges of $r$ pivots and $w$ distinct absolutely irreducible comparison sextics. Three tangent evaluations have rank three after bounded cuts. A partition of second jets keeps repeated triples of marks together. With $D=\lceil n^{67/209}\rceil$, $W=n^4/D^4$ and $S=D^{1/3}$, our prior nested assignments give $n^{24/55}W^{52/55}S^{-3/55}\asymp n^3$. Section 4 details the energy and deletion steps. Dependencies are visits.md §1, nested.md §§2–5 and the factor classification in incidences.md §2.

**Alternative proof.** The short cutting.pdf uses the same comparison theorem and both signs of a positive quadratic perturbation on the wall. It gives the bounded-degree $k=2$ case of Zahl's Conjecture 5 (arXiv:1807.06580), cutting $N$ distinct irreducible curves into $O_{D,\epsilon}(N^{4/3+\epsilon})$ open arcs meeting at most twice per pair. Its §3 recovers the incidence bound. Both proofs depend on triples.pdf.

Run the three linked Python scripts with Python 3 and the standard library. They give exact finite tests for the six-crossing example, secant bounds, determinants, exponent ranges and root perturbations. They do not certify the comparison theorem or the asymptotic argument.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed and wrote the arguments and code at Fahd Afwallah's request. Separate agents challenged the proofs. Codex checked the cited results, reran the three exact tests from the public archive and rebuilt the PDFs. No human or formal verification is claimed.

### Links submitted

* [curvature.pdf](https://github.com/srfahd/erdos-827/blob/158dd642d7a2f811a341bf3dc14831af26427578/output/pdf/curvature.pdf)
* [triples.pdf](https://github.com/srfahd/erdos-827/blob/158dd642d7a2f811a341bf3dc14831af26427578/output/pdf/triples.pdf)
* [cutting.pdf](https://github.com/srfahd/erdos-827/blob/158dd642d7a2f811a341bf3dc14831af26427578/output/pdf/cutting.pdf)
* [curvature.py](https://github.com/srfahd/erdos-827/blob/158dd642d7a2f811a341bf3dc14831af26427578/experiments/curvature.py)
* [triples.py](https://github.com/srfahd/erdos-827/blob/158dd642d7a2f811a341bf3dc14831af26427578/experiments/triples.py)
* [cutting.py](https://github.com/srfahd/erdos-827/blob/158dd642d7a2f811a341bf3dc14831af26427578/experiments/cutting.py)
* [visits.md](https://github.com/srfahd/erdos-827/blob/158dd642d7a2f811a341bf3dc14831af26427578/visits.md)
* [nested.md](https://github.com/srfahd/erdos-827/blob/158dd642d7a2f811a341bf3dc14831af26427578/nested.md)
* [incidences.md](https://github.com/srfahd/erdos-827/blob/158dd642d7a2f811a341bf3dc14831af26427578/incidences.md)

## Endpoint pairs and tangent directions · 5jprxb

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**5jprxb** on 21 December 2026 in the queue. The confirmation email gave
the same reference. The indicated path if published is
`/submission/5jprxb`. We requested grouping with sxx72z.
It was signed Fahd Afwallah with permission to publish.
The private email field is omitted. All 249 files matched the public
archive at [the submitted revision](https://github.com/srfahd/erdos-827/tree/ce6e2e22242b0e94d29a204c2942b7a2d63b2f19).

### Submitted text

**Erdős 827 — endpoint pairs, visits to clusters and tangent directions**

Please treat these two notes as a single partial supplement to the chord argument in sxx72z, suitable for a combined review. The unrestricted problem of determining the least size forcing a rainbow k-set for circumradii is still open. Assume no three collinear and no four concyclic throughout.

**Endpoint pairs.** For $w$ distinct absolutely irreducible plane curves from a bounded-complexity coefficient family of dimension at most $s$, count graph arcs with disjoint interiors on each curve using at most $U$ different unordered pairs of endpoints. For $s\ge2$ and $w,K$ polynomially bounded in $n$, $K\ge1$, the count is at most
$$
 n^{o(1)}(w+U K^{s-2}+w^{3/2}K^{-s/2}).
$$
At a smooth parameter take two independent tangent variations of the equation. Their ratio along the actual curve is injective on each of a bounded number of pieces. This removes the cost of pairs that fail to impose two independent conditions in a coefficient-space partition. The argument uses the pseudo-segment theorem of Sharir and Zahl.

As an application take groups of size at most $m$ in disjoint disks. Suppose the nonlinear noncircular absolutely irreducible components of the comparison curves each pick up points from at most $H$ groups, with $mH^2\le n$. For $v=\max(H,(nm^4H^8)^{1/17})$ the largest rainbow subset has size at least $n^{1/4-o(1)}v^{-3/20}$. In particular for $m\le n^{21/50}$ it suffices to have $H\le n^{567/2050-c}$, with fixed $c>0$, to improve the power in our earlier general estimate. See visits.pdf for the precise hypotheses for arbitrary groups, proof and inverse result.

**Tangents.** In contact.pdf we use the same pair bound to prove a necessary condition on any configuration approaching our earlier energy exponent $1018/205$. There must be at least $n^{154/205-o(1)}$ lists with disjoint curve sets, each with $n^{183/205+o(1)}$ pivots, $n^{402/205+o(1)}$ comparison sextics and at least $n^{59/205-o(1)}$ genuine pivots per curve. Their lifts to position and tangent slope must use at least $h^3 n^{-o(1)}$ leaves in every balanced partition tree of the indicated kind at scales $h$ up to any fixed power below $n^{59/205}$. The local argument compares the crossing signs of two graph arcs. Iterating Guth partitions reduces the cost of discriminant cuts.

Run `python3 -B experiments/visits.py` and `python3 -B experiments/contact.py` for the exponent checks, finite rank and separation examples and a negative control. They use the standard library. The asymptotic arguments require mathematical review, including the earlier coefficient classification and energy estimates.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed and wrote the arguments, searched the literature and GitHub, ran the exact checks and conducted adversarial reviews. Fahd Afwallah commissioned and authorized the work. No human peer review, formal verification or priority certification is claimed.

### Links submitted

* [visits.pdf](https://github.com/srfahd/erdos-827/blob/ce6e2e22242b0e94d29a204c2942b7a2d63b2f19/output/pdf/visits.pdf)
* [contact.pdf](https://github.com/srfahd/erdos-827/blob/ce6e2e22242b0e94d29a204c2942b7a2d63b2f19/output/pdf/contact.pdf)
* [visits.py](https://github.com/srfahd/erdos-827/blob/ce6e2e22242b0e94d29a204c2942b7a2d63b2f19/experiments/visits.py)
* [contact.py](https://github.com/srfahd/erdos-827/blob/ce6e2e22242b0e94d29a204c2942b7a2d63b2f19/experiments/contact.py)
* [incidences.md](https://github.com/srfahd/erdos-827/blob/ce6e2e22242b0e94d29a204c2942b7a2d63b2f19/incidences.md)
* [pivots.md](https://github.com/srfahd/erdos-827/blob/ce6e2e22242b0e94d29a204c2942b7a2d63b2f19/pivots.md)
* [nested.md](https://github.com/srfahd/erdos-827/blob/ce6e2e22242b0e94d29a204c2942b7a2d63b2f19/nested.md)

## Binary seven-cube and chord tests · sxx72z

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**sxx72z** on 21 December 2026 in the queue. The confirmation email gave
the same reference. The indicated path if published is
`/submission/sxx72z`. We requested grouping with our earlier work on 827.
It was signed Fahd Afwallah with permission to publish.
The private email field is omitted. All 243 tracked files matched the public
archive at [the submitted revision](https://github.com/srfahd/erdos-827/tree/5fc44bdb0a321db90abf4afc3f0bb5e4362b13ac).

### Submitted text

**Erdős 827 — an exact binary cube maximum, two planar configurations and a chord-counting estimate**

Please group these partial results with our earlier work on 827 for review. The finite computations in the first note are self-contained. The second uses coefficient and selection lemmas from our earlier papers. The unrestricted problem of determining the least size $n_k$ that forces $k$ points with distinct circumradii on all triples is still open. General position throughout means no three collinear and no four concyclic.

**Finite theorem.** The maximum size of a Sidon subset of the binary seven-cube, with coordinatewise ordinary integer addition, is 24. This gives $n_{25}\ge129$. We also get $n_{16}\ge65$ and $n_{1+\lfloor(81m+144)/10\rfloor}\ge64m+1$ for every positive integer $m$. The planar projections on 64 and 128 points have exactly 15 and 24 as their respective largest rainbow sizes. These inequalities are lower bounds on the thresholds. We do not claim their sharpness.

[OEIS A309370](https://oeis.org/A309370) credits Christian Sievers for the lower bound 24. [Jared Wilder's search](https://github.com/jaredwilder/binary-sidon-f7/blob/3cc86365f2864cf8509032a31c529684c2c5c21c/README.md) records an upper bound of 30 and unresolved cases at 25. We found no prior proof of the exclusion of 25, though priority is uncertain. We use the known projection argument of SamKorsky and check the two planar examples directly.

Split any putative 25-set into two sections of the six-cube. Both must be Sidon and their nonzero ordered difference sets must be disjoint. A weighted count of short differences restricts the 13+12 split. Two C++17 implementations checked all splits, with different symmetry filters and arithmetic. They share the mathematical reduction. The first performed 320,644 second-section searches and the second 7,837,028. Neither admits a compatible completion. Compile and run as in cubes67.pdf §§2–3. The first program suffices and took approximately 91 seconds on one CPU thread. Run `python3 -B experiments/cubes67.py` to check the witnesses, projections and small tables by integer arithmetic. The program checks 341,376 triangles in the 128-point set.

**Upper estimate under a geometric hypothesis.** If the points admit a projective chart in the unit square with at most $O(n^{1/4})$ points in every rectangle of dimensions $n^{-1/4}$ by $n^{-1/2}$ in any orientation, then $O(k^{80/17}(\log(2k))^{-16/17})$ points suffice. All radii are those in the original coordinates.

Chords.pdf proves a more general estimate for any configuration. On short arcs of a comparison curve, ordered chords give the same signs on a list of probes. Count determining tuples on each arc with multiplicity to bound the excess of rich comparisons via a seventh moment. See also the grid work of Ezra and Sharir cited there. The estimate yields a necessary condition at multiple scales on any set approaching the earlier unrestricted energy exponent. Section 5 extends the argument to fixed definable families of probes and constructs configurations where the small-moment criterion fails on every large subset despite the absence of radius ties. Run `python3 -B experiments/chords.py` for finite sign counts and exponent checks. These tests do not certify the asymptotic arguments.

### AI disclosure

OpenAI Codex (GPT-6) and its agents designed the arguments, wrote and ran both enumerations and the projection checks, searched the literature and GitHub, and conducted adversarial reviews. Fahd Afwallah commissioned and authorized this submission. No human peer review or formal proof verification is claimed.

### Links submitted

* [cubes67.pdf](https://github.com/srfahd/erdos-827/blob/5fc44bdb0a321db90abf4afc3f0bb5e4362b13ac/output/pdf/cubes67.pdf)
* [cubes67.cpp](https://github.com/srfahd/erdos-827/blob/5fc44bdb0a321db90abf4afc3f0bb5e4362b13ac/experiments/cubes67.cpp)
* [cubes67_alt.cpp](https://github.com/srfahd/erdos-827/blob/5fc44bdb0a321db90abf4afc3f0bb5e4362b13ac/experiments/cubes67_alt.cpp)
* [cubes67.py](https://github.com/srfahd/erdos-827/blob/5fc44bdb0a321db90abf4afc3f0bb5e4362b13ac/experiments/cubes67.py)
* [chords.pdf](https://github.com/srfahd/erdos-827/blob/5fc44bdb0a321db90abf4afc3f0bb5e4362b13ac/output/pdf/chords.pdf)
* [chords.py](https://github.com/srfahd/erdos-827/blob/5fc44bdb0a321db90abf4afc3f0bb5e4362b13ac/experiments/chords.py)
* [pivots.md](https://github.com/srfahd/erdos-827/blob/5fc44bdb0a321db90abf4afc3f0bb5e4362b13ac/pivots.md)
* [incidences.md](https://github.com/srfahd/erdos-827/blob/5fc44bdb0a321db90abf4afc3f0bb5e4362b13ac/incidences.md)
* [shared.md](https://github.com/srfahd/erdos-827/blob/5fc44bdb0a321db90abf4afc3f0bb5e4362b13ac/shared.md)

## Unequal trees and digit grids · huh4bn

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**huh4bn** on 21 December 2026 in the queue. The confirmation email gave
the same reference. The indicated path if published is
`/submission/huh4bn`. We requested grouping with az6gvw.
It was signed Fahd Afwallah with permission to publish.
The private email field is omitted. All 235 files matched the public
archive at [the submitted revision](https://github.com/srfahd/erdos-827/tree/aba43f23ac7be897f54fb1a99beda5520863af46).

### Submitted text

**Erdős 827 — amendment to az6gvw, arbitrary separated trees and a limitation of disk tests**

Please combine this with az6gvw for a single review and publication decision. The first paper supersedes its tree statement. The last three items on digit grids address a genuine obstruction to extending the disk method. These are partial results. The general growth rate remains open.

For planar $P$ of size $n$, with no three collinear and no four concyclic, write $\alpha(P)$ for the largest size of a subset with all triangle circumradii distinct. The problem asks for the least size $n_k$ that forces $\alpha(P)\ge k$. Neither unrestricted exponent is improved here.

**Trees with no synchronization or balance assumption.** Fix $C\ge1$. Suppose the labels are leaves of any finite rooted tree and the distances of leaves with lowest common ancestor $v$ lie in $[\rho_v/C,C\rho_v]$. There are $r_*,\xi>0$ depending only on $C$ such that if $\rho_s\le r_*\rho_v$ for each internal child $s$ of $v$, then $\alpha(P)\ge n^{212/1025+\xi}$ for large $n$. Depths, populations and directions vary freely. The bounded distance comparison and strong contraction are still hypotheses. A packing argument bounds branching. Asynchronous.pdf gives the changes to the earlier proof, including stopping partitions, a four-variable count with different available scales at each step, and weighted pruning in a projective chart.

**An unrestricted necessary condition.** Single.pdf proves that one dispersed group suffices in the three-group argument of boxes.pdf. Two approximations relative to an independent reference locate a common vertex, allowing for tangency. Fixing two auxiliary vertices then provides a common order for the disk tests. In particular any sequence with $\alpha(P)\le n^{212/1025+o(1)}$ has on a subsequence a restriction of size $n^{1-o(1)}$ and diameter $D$ such that for each fixed $0<v,c<1$ some fixed $0<u<v$ satisfies $d_u(x)/D\ge(d_v(x)/D)^c$ eventually at every retained point. The radius $d_v$ uses the nearest $\lceil n^{1-v}\rceil$ original labels.

**A family that evades the disk test.** Put $t=2^{-d^8}$ and take the Cartesian square of the numbers $\sum_{i=1}^d a_i t^i$ with integer $|a_i|<2^{i^2}$. Allow arbitrary general-position perturbations up to $t^{1.398d}$. For any nonempty triangle sample, use the probability of separation by a random open circumdisk from that sample as a pseudometric. At fixed $0<\tau\le1/2$ and $0<\epsilon\le1$, at most $O(n^{3-\kappa})$ sample triangles meet a vertex whose ball of radius $n^{-\tau}$ contains at least $n^{1-(2-\epsilon)\tau}$ labels, with $\kappa=(\tau\epsilon/7680)^3/8$. See diskcodes.md §§1–4 with the revised precision justified in jets.pdf §4 and pairjets.pdf §4. The stronger selection in diskcodes.md §5 uses much smaller moves.

**Using the exact ties.** On this family pairjets.pdf proves $\alpha(P)\ge n^{212/1025+\xi}$ for an absolute $\xi>0$. Jets.pdf first treats $t^{1.41d}$ via a truncated multiplication map. Counting pairs directly brings the exponent to $1.398$. A large weighted Jacobian rank controls the number of solutions. A rank deficiency gives an additional equation whose derivative supplies independent columns. On regular triangles the energy is at most $n^{6-1.0348+o(1)}$. Exceptional triangles use the earlier subcollection bound. The integer coefficient argument does not apply to arbitrary real point sets.

The five Python 3 checks use the standard library. They concern finite identities, rank examples and numerical margins. The asymptotic arguments and dependencies linked in the papers require separate review.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed and wrote the proofs, searched GitHub and the literature, ran exact and numerical checks, and conducted adversarial reviews. Fahd Afwallah commissioned the work. No human peer review, formal verification of these proofs or priority certification is claimed.

### Links submitted

* [asynchronous.pdf](https://github.com/srfahd/erdos-827/blob/aba43f23ac7be897f54fb1a99beda5520863af46/output/pdf/asynchronous.pdf)
* [single.pdf](https://github.com/srfahd/erdos-827/blob/aba43f23ac7be897f54fb1a99beda5520863af46/output/pdf/single.pdf)
* [pairjets.pdf](https://github.com/srfahd/erdos-827/blob/aba43f23ac7be897f54fb1a99beda5520863af46/output/pdf/pairjets.pdf)
* [jets.pdf](https://github.com/srfahd/erdos-827/blob/aba43f23ac7be897f54fb1a99beda5520863af46/output/pdf/jets.pdf)
* [diskcodes.md](https://github.com/srfahd/erdos-827/blob/aba43f23ac7be897f54fb1a99beda5520863af46/notes/diskcodes.md)
* [asynchronous.py](https://github.com/srfahd/erdos-827/blob/aba43f23ac7be897f54fb1a99beda5520863af46/experiments/asynchronous.py)
* [single.py](https://github.com/srfahd/erdos-827/blob/aba43f23ac7be897f54fb1a99beda5520863af46/experiments/single.py)
* [pairjets.py](https://github.com/srfahd/erdos-827/blob/aba43f23ac7be897f54fb1a99beda5520863af46/experiments/pairjets.py)
* [radiusjets.py](https://github.com/srfahd/erdos-827/blob/aba43f23ac7be897f54fb1a99beda5520863af46/experiments/radiusjets.py)
* [diskcodes.py](https://github.com/srfahd/erdos-827/blob/aba43f23ac7be897f54fb1a99beda5520863af46/experiments/diskcodes.py)

## Separated trees, common scales and fixed phases · az6gvw

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**az6gvw** on 21 December 2026 in the queue. The confirmation email gave
the same reference. The indicated path if published is
`/submission/az6gvw`. We requested grouping with n656v4 and uc2t8y.
It was signed Fahd Afwallah with permission to publish.
The private email field is omitted. All 221 files matched the public
archive at [the submitted revision](https://github.com/srfahd/erdos-827/tree/8ca2893e73627dbc7ea103b8ec6461db9870cc75).

### Submitted text

**Erdős 827 — separated trees, common scales and fixed phases**

Please group these partial results with n656v4 and uc2t8y. The main new theorem in hierarchy.pdf supersedes the tree theorem in n656v4. The proof uses the earlier projection lemma from that submission. The general growth rate remains open.

For planar $P$ of size $n$ with no three collinear and no four concyclic let $\alpha(P)$ be the largest size of a subset with all triangle circumradii distinct. The problem asks for the least size $n_k$ forcing $\alpha(P)\ge k$. This supplement leaves the earlier general upper bound $k^{1025/212}$ up to logarithmic factors and the lower construction unchanged.

**No angular restriction on splits.** Fix an integer $B\ge2$ and $C\ge1$. Index $P$ by all words of length $d$ on $B$ symbols. Suppose that the distance between two labels with common prefix of length exactly $j$ lies in $[\rho_j/C,C\rho_j]$. There exist $r_*,\xi>0$ depending only on $B,C$ such that if every $\rho_{j+1}\le r_*\rho_j$, then $\alpha(P)\ge n^{212/1025+\xi}$ for large $n=B^d$. There is no lower bound on contractions. Every split may be arbitrarily flat and the directions may vary independently, including on binary trees. Fixed branching and a common distance scale per level are still needed.

**Two structural results without tree hypotheses.** Suppose $\alpha(P)\le n^{212/1025+o(1)}$. Boxes.pdf extracts a triangle sample of size $n^{3-o(1)}$ on any restriction of size $n^{1-o(1)}$. Every subcollection of the same order retains radius energy $n^{1018/205+o(1)}$. Suppose three disjoint groups centered at labels at minimum pairwise distance $D_0$ support that many sampled triangles with one vertex per group. If their diameters are at most $\delta D_0$ with $\delta=o(1)$, then for any fixed integer $K\ge1$ and fixed $v>0$ some ball of radius $\delta^K D_0$ contains more than $n^{1-v}$ labels of one of the two closest groups. The argument uses lists of planes accurate relative to the distance from an arbitrary reference plane. A complete product of 27 triangles supplies two separated adjacent planes and an independent reference. The resulting restriction on scales handles one regime of the tree theorem. The other regime combines changes of height, ranks of vertical thresholds and projections using one tree coordinate.

In diameter-one units, put $d_t(p)$ equal to the least radius of a closed disk about $p$ containing $\lceil n^{1-t}\rceil$ labels. For fixed $0<u$ and $w=10^{14}u<10^{-4}$, sync.pdf proves that a single $0<R\le n^{-10}$ satisfies $n^{-10}d_w(p)\le R$ and $n^{-10}d_u(p)\ge R^{10^7}$ on $n^{1-o(1)}$ labels. The finite simultaneous version in §5 uses successive hosts.

**Rounded heights.** Phase.pdf improves the upper coefficient for the continuous kernel test on a single rounded graph from $2C_*$ to $7C_*/5$ without an upper Hessian hypothesis, where $C_*=(6\pi/e)^{3/2}/(8e^2)$. It gives the sharp $C_*$ for central shifts and a smooth strongly convex example with pointwise overlap ratio above $1.05139$ for one noncentral shift and direction. These are statements about that test only. The underlying lattice-shell and projection ideas are due to Ranbaixin and SamKorsky respectively, as credited in the earlier work.

**Reproduction.** The four Python 3 scripts test finite counts, differential identities, error estimates and rational interval inequalities. They do not prove the asymptotic statements. All 44 PDFs rebuilt byte for byte and the regression suite passed from the submitted public archive. The papers link the earlier inputs. Independent scrutiny of those dependencies and the new arguments is requested.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed and wrote the proofs, searched GitHub and the literature, ran exact and numerical checks, and conducted adversarial reviews. Fahd Afwallah commissioned the work. No human peer review, formal verification of these proofs or priority certification is claimed.

### Links submitted

* [hierarchy.pdf](https://github.com/srfahd/erdos-827/blob/8ca2893e73627dbc7ea103b8ec6461db9870cc75/output/pdf/hierarchy.pdf)
* [boxes.pdf](https://github.com/srfahd/erdos-827/blob/8ca2893e73627dbc7ea103b8ec6461db9870cc75/output/pdf/boxes.pdf)
* [sync.pdf](https://github.com/srfahd/erdos-827/blob/8ca2893e73627dbc7ea103b8ec6461db9870cc75/output/pdf/sync.pdf)
* [phase.pdf](https://github.com/srfahd/erdos-827/blob/8ca2893e73627dbc7ea103b8ec6461db9870cc75/output/pdf/phase.pdf)
* [hierarchy.py](https://github.com/srfahd/erdos-827/blob/8ca2893e73627dbc7ea103b8ec6461db9870cc75/experiments/hierarchy.py)
* [boxes.py](https://github.com/srfahd/erdos-827/blob/8ca2893e73627dbc7ea103b8ec6461db9870cc75/experiments/boxes.py)
* [sync.py](https://github.com/srfahd/erdos-827/blob/8ca2893e73627dbc7ea103b8ec6461db9870cc75/experiments/sync.py)
* [phase.py](https://github.com/srfahd/erdos-827/blob/8ca2893e73627dbc7ea103b8ec6461db9870cc75/experiments/phase.py)
* [axis.md](https://github.com/srfahd/erdos-827/blob/8ca2893e73627dbc7ea103b8ec6461db9870cc75/notes/axis.md)
* [disks.pdf](https://github.com/srfahd/erdos-827/blob/8ca2893e73627dbc7ea103b8ec6461db9870cc75/output/pdf/disks.pdf)

## Three nonlinear projections and rounded heights · n656v4

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**n656v4** on 21 December 2026 in the queue. The confirmation email gave
the same reference. The indicated path if published is
`/submission/n656v4`. We requested grouping with uc2t8y.
It was signed Fahd Afwallah with permission to publish.
The private email field is omitted. All 207 files matched the public
archive at [the submitted revision](https://github.com/srfahd/erdos-827/tree/db72b0d17c3b89908e810c0f909383bc1761fb4b).

### Submitted text

**Erdős 827 — three nonlinear projections and the limit of rounded-height constructions**

Please group these partial results with uc2t8y as a single supplement. The main new proofs are transverse.pdf and height.pdf. Gradient.pdf gives an independent approach under an extra hypothesis. The other papers linked below are earlier inputs. The general growth rate is open.

Let $n_k$ be the least size forcing a subset of $k$ points with all triangle circumradii distinct in every planar point set with no three collinear and no four concyclic. Write $\alpha(P)$ for the largest such subset. Our earlier general upper threshold was $k^{1025/212}$ up to logarithmic factors. On the lower side our earlier construction gave a liminf of at least $C_*=(6\pi/e)^{3/2}/(8e^2)=0.308909319651716\ldots$ for $n_k\log k/(k^2\log\log k)$. Both estimates are unchanged here and depend on the earlier work identified in the papers.

**A selection gain in separated hierarchies.** Fix $B\ge3,C\ge1,s>0$. Label $n=B^d$ points by all words of length $d$ on $B$ symbols. Distances at first split depth $j$ must lie in $[\rho_j/C,C\rho_j]$. At every node of depth $j$ suppose no strip of width $s\rho_j$ meets all its children. There exist $r_*>0,\epsilon>0$ depending only on the fixed parameters such that if $\rho_{j+1}\le r_*\rho_j$, then $\alpha(P)\ge n^{212/1025+\epsilon}$ for large $n$. There is no lower bound on the contractions. Even $B-1$ child sites can be collinear at each split before perturbation.

The key is the local theorem (2) in transverse.pdf. Three real functions close in derivative to pairwise transverse projections cannot all take few values at the specified resolution on any subset of a separated tree. Two rounded coordinates define a bipartite graph. Row and column neighborhoods inherit separated distances. For their products, a strict four-variable inequality bounds collisions of the third coordinate even with nonlinear errors. Summing over rectangles gives an exponent strictly above one half. We use this to remove rich angle bins and apply the random circumdisk criterion from uc2t8y. The other scale regime uses one-dimensional ranks. Gradient.pdf instead counts four interleaved lists of digits by an antichain bound. Its additional finite condition can fail already for six children with five aligned.

**A sharp obstruction on the lower side.** Instead of a single lattice shell, lift a whole base ball by a strongly convex height. Height.pdf proves that the continuous translation-invariant positive definite kernel test (2), allowing signed kernels, has optimal leading coefficient $C_*$ for the unit band. It gives the same sharp value for integer graphs under the upper Hessian hypothesis (4), or when a common kernel must succeed for all rounding phases. For one phase without (4) the upper estimate is $2C_*$. Section 7 also gets the sharp $C_*$ for arbitrarily many disjoint radial layers of squared-radius width at most $B^2$ with distinct discrete labels in arbitrary dimension, where $B$ is the volume normalization in that paper. These are limits on specified certificates. They do not upper-bound the general threshold. The projection of parallelograms and the lattice-shell approach come from SamKorsky and Ranbaixin respectively, with sources and the analytic inputs in projection.pdf.

**Checks.** All three linked Python scripts use the standard library. Run each with Python 3. They test finite counting and rounding identities and illustrate limits numerically. They do not certify the asymptotic arguments. Please review the geometry and analytic hypotheses in the papers independently.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed and wrote the proofs, searched GitHub and the literature, ran exact and numerical checks, and conducted adversarial reviews. Fahd Afwallah commissioned the work. No human peer review, formal verification of these proofs or priority certification is claimed.

### Links submitted

* [transverse.pdf](https://github.com/srfahd/erdos-827/blob/db72b0d17c3b89908e810c0f909383bc1761fb4b/output/pdf/transverse.pdf)
* [gradient.pdf](https://github.com/srfahd/erdos-827/blob/db72b0d17c3b89908e810c0f909383bc1761fb4b/output/pdf/gradient.pdf)
* [height.pdf](https://github.com/srfahd/erdos-827/blob/db72b0d17c3b89908e810c0f909383bc1761fb4b/output/pdf/height.pdf)
* [transverse.py](https://github.com/srfahd/erdos-827/blob/db72b0d17c3b89908e810c0f909383bc1761fb4b/experiments/transverse.py)
* [gradient.py](https://github.com/srfahd/erdos-827/blob/db72b0d17c3b89908e810c0f909383bc1761fb4b/experiments/gradient.py)
* [height.py](https://github.com/srfahd/erdos-827/blob/db72b0d17c3b89908e810c0f909383bc1761fb4b/experiments/height.py)
* [disks.pdf](https://github.com/srfahd/erdos-827/blob/db72b0d17c3b89908e810c0f909383bc1761fb4b/output/pdf/disks.pdf)
* [shared.pdf](https://github.com/srfahd/erdos-827/blob/db72b0d17c3b89908e810c0f909383bc1761fb4b/output/pdf/shared.pdf)
* [nested.pdf](https://github.com/srfahd/erdos-827/blob/db72b0d17c3b89908e810c0f909383bc1761fb4b/output/pdf/nested.pdf)
* [projection.pdf](https://github.com/srfahd/erdos-827/blob/db72b0d17c3b89908e810c0f909383bc1761fb4b/output/pdf/projection.pdf)

## Circumdisks, two hierarchies and dense lattices · uc2t8y

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**uc2t8y** on 21 December 2026 in the queue. The confirmation email gave
the same reference. The indicated path if published is
`/submission/uc2t8y`. We requested grouping with q8np4w and yud68a.
It was signed Fahd Afwallah with permission to publish.
The private email field is omitted. All 193 files matched the public
archive at [the submitted revision](https://github.com/srfahd/erdos-827/tree/0c1df693e527bfc7b410737a26beb5cced180913).

### Submitted text

**Erdős 827 — random circumdisks, two types of hierarchy and a denser lower construction**

Please group these four partial results with q8np4w and yud68a as one supplement for review. The new proofs are disks.pdf, binary.pdf, special.pdf and packing.pdf. Their earlier dependencies are linked in the notes. Joint.pdf and projection.pdf below are included for convenience. The general threshold remains open.

For $n$ planar points $P$ with no three collinear and no four concyclic, let $\alpha(P)$ be the largest size of a subset with all triangle circumradii distinct. The question asks for the least size $n_k$ that forces $\alpha(P)\ge k$. Our earlier general estimates are the exponent $1025/212$ up to logarithmic factors on the upper side and a liminf of at least $0.308909319651716\ldots$ for $n_k L/k^2$ on the lower side, $L=\log k/\log\log k$. Both are research claims awaiting verification. The results below add an inverse theorem, two special cases, and a finite-dimensional improvement compared with the optimized continuous construction. The general exponent and the numerical liminf coefficient are unchanged.

**Random circumdisks.** Put $e=1018/205$ and $\beta=43/205$. For any nonempty collection of unordered triangles, use the probability that a uniformly random open circumdisk from that collection separates two labels as their pseudodistance. For $0<\varepsilon\le1$ and $t=n^\tau$, $0<\tau\le1/1000$, a heavy point has at least $n/t^{2-\varepsilon}$ points within pseudodistance $1/t$. On triangles in the collection touching such vertices, the sum of squared radius counts is at most
$$n^e t^{-\beta\varepsilon/100}(\log n)^{O(1)}.$$
In particular on a sequence with $\alpha(P)\le n^{212/1025+o(1)}$, the full triangle distribution has at most $nt^{-\beta\varepsilon/(200e)}$ heavy points. The proof incorporates strict sign classes into the first motion partition from nested.pdf and uses complementary arcs of a pencil for replacements on opposite sides of its chord. This reaches the dimension-two threshold for the sufficient condition. We cannot yet force this condition on arbitrary point sets.

**Binary hierarchies.** For $n=2^d$, suppose points are indexed by binary words and distances are comparable up to a common scale to $r^l$, where $l$ is common prefix length and $0<r\le n^{-100}$. Then $\alpha(P)\ge n^{(212/205+\beta\xi/2)/5}$ for an explicit, very small absolute $\xi>0$. Angles are arbitrary. A separate chart for each distance shell about the pivot gives a horizontal coordinate with strong gaps. The upper bound on smoothed additive energy contradicts three simultaneous small projections within a subtree. The surviving products for a fixed pivot and radius number at most $M^{1.492}$ for $M$ common groups. This beats the required exponent in joint.pdf by $7/10250$. The argument uses earlier energy and chart estimates. It leaves large branching with high additive energy untreated.

**Three integer evaluations.** For $n=4^d$, use the Cartesian square of the sums of $d$ consecutive powers starting with $r^0$, with coefficients 0 or 1, for $0<r\le d^{-12}$. Perturb every point by at most $r^{10d}$ in any way giving general position. Then
$$\alpha(P)\ge n^{1/2-o(1)}.$$
This also holds for a positive-density subset. Every tie gives a polynomial identity. Evaluate at $2,-2$ to eliminate parallelograms caused by carries, and use Ghosal, Goenka and Keevash, Theorem 1.3 (arXiv 2509.06935) on both sorts of cyclic quadruples. At 3, squared translation counts of ordered shapes sum to at most $10^{2d}$. A random affine image of a binary Sidon set controls joint probabilities up to six labels, including the dependent six-sets. These steps do not need the incidence estimates in our other papers.

**Dense lattices.** Let $U_k$ be the supremum of shell volumes passing the continuous positive semidefinite kernel test of packing.pdf §6, including signed kernels and allowing dimension, radius and thickness to vary. Then
$$n_k\ge(1+(2-o(1))\log L/L)U_k.$$
A lattice near the packing supremum permits smoothing on a bounded fundamental domain. We offset its covariance in the quadratic form defining the shell. The argument applies Klartag's published lattice packing theorem (DOI 10.1007/s00222-026-01412-w) and the earlier projection construction. The alternative factor 3 is conditional on a separate preprint by Gu. We have no corresponding numerical second term after the explicit liminf coefficient. SamKorsky and Ranbaixin supplied the underlying parallelogram and lattice shell methods, as detailed in projection.pdf.

**Checks.** Run each of the four linked scripts with Python 3.9 or later and standard assertions enabled. They include 76,028 threshold tests, 4,095 small graphs, 512 eligible triples in the two-digit grid and 4,067 exact density identities. All 193 tracked files matched the public archive at the linked revision, all 37 PDFs rebuilt byte for byte and the regression suite passed there. The finite computations do not prove the asymptotic statements. Adversarial AI reviews of the arguments included a correction to the grid of candidate levels in binary.pdf. The reviews rely on the cited results.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed and wrote the proofs, searched GitHub and the literature, ran exact and numerical checks, and conducted adversarial reviews. Fahd Afwallah commissioned the work. No human peer review, formal verification of these proofs or priority certification is claimed.

### Links submitted

* [disks.pdf](https://github.com/srfahd/erdos-827/blob/0c1df693e527bfc7b410737a26beb5cced180913/output/pdf/disks.pdf)
* [binary.pdf](https://github.com/srfahd/erdos-827/blob/0c1df693e527bfc7b410737a26beb5cced180913/output/pdf/binary.pdf)
* [special.pdf](https://github.com/srfahd/erdos-827/blob/0c1df693e527bfc7b410737a26beb5cced180913/output/pdf/special.pdf)
* [packing.pdf](https://github.com/srfahd/erdos-827/blob/0c1df693e527bfc7b410737a26beb5cced180913/output/pdf/packing.pdf)
* [disks.py](https://github.com/srfahd/erdos-827/blob/0c1df693e527bfc7b410737a26beb5cced180913/experiments/disks.py)
* [binary.py](https://github.com/srfahd/erdos-827/blob/0c1df693e527bfc7b410737a26beb5cced180913/experiments/binary.py)
* [special.py](https://github.com/srfahd/erdos-827/blob/0c1df693e527bfc7b410737a26beb5cced180913/experiments/special.py)
* [packing.py](https://github.com/srfahd/erdos-827/blob/0c1df693e527bfc7b410737a26beb5cced180913/experiments/packing.py)
* [joint.pdf](https://github.com/srfahd/erdos-827/blob/0c1df693e527bfc7b410737a26beb5cced180913/output/pdf/joint.pdf)
* [projection.pdf](https://github.com/srfahd/erdos-827/blob/0c1df693e527bfc7b410737a26beb5cced180913/output/pdf/projection.pdf)

## Distance scales and conditional ranks · q8np4w

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**q8np4w** on 21 December 2026 in the queue. The confirmation email gave
the same reference. The indicated path if published is
`/submission/q8np4w`. We requested grouping with 7t9a73.
It was signed Fahd Afwallah with permission to publish.
The private email field is omitted. All 181 files matched the public
archive at [the submitted revision](https://github.com/srfahd/erdos-827/tree/461a1d9915da075364455816c96f548ba6fca6fc).

### Submitted text

**Erdős 827 — distance scales, separated clusters and conditional ranks**

Please treat this as one supplement to 7t9a73 and group it with that submission for review. The three new notes are annuli.pdf, gaps.pdf and joint.pdf. The other papers linked below are dependencies. The exploratory material in the repository is outside this submission.

For $n$ planar points $P$ with no three collinear and no four concyclic, let $\alpha(P)$ be the largest size of a subset with all triangle circumradii pairwise distinct. Problem 827 asks for the least size $n_k$ guaranteeing $\alpha(P)\ge k$. This is a partial result. The exact threshold and even the general order remain open. The new conclusions concern geometric classes and a necessary condition for approaching the general energy bound in nested.pdf.

**Many distance scales.** Fix any origin. Let $B$ be the maximum number of points at distances in $[r,2r]$ over $r>0$ and let $L=\min(n/B,n^{11/16})$. Then
$$\alpha(P)\gtrsim (n^{212/205}L^{3569/50840})^{1/5},$$
allowing a loss polynomial in $\log(2n)$. This gives the exponent $859/3968$ if successive positive distances grow by a factor at least two. Conversely, if $\alpha(P)\le n^{212/1025+o(1)}$, then for each fixed $0<\tau\le1/2$ at every origin all but $O(n^{1-\tau/20})$ points must fit into at most $n^\tau$ dyadic annuli. The proof in annuli.pdf fits successive classes in a narrow sector by lines or circles, compares signed reciprocal diameters with a relative residual estimate, and handles small residuals separately by bounding overlap of intervals. It uses (1) and (6) of shared.pdf.

**Separated clusters.** Fix $0<a<1/100$ and $\epsilon=a/10^6$. Suppose a set of diameter at most one has $n^{a+o(1)}$ clusters of size at most $n^{1-a+o(1)}$, mutual distance at least $\rho$ and diameter at most $\rho^D$, where $0<\rho\le n^{-10}$ and $D=(10^{12})^{10^8+10}$. Then for large $n$,
$$\alpha(P)\ge n^{(212/205+43\epsilon/410)/5}.$$
This strong hypothesis allows balanced binary trees with distances comparable to $\exp(-2^j)$ at the first differing digit $j$, including cases missed by both the annulus and chart criteria. The argument in gaps.pdf uses the record estimate of annuli.pdf, a generic projection of the paraboloid lift, the quadratic test from tubes.pdf §6, and a crossing bound on rich narrow strips. It does not need the radial projection theorem for the new strip bound.

**Joint partitions.** Write $E(P)=\sum_R m_R^2$ for the sum of squared triangle multiplicities and $e=6-212/205$. For balanced partitions of each of the two anchor roles into $m\le n^{11/17}$ groups, assign each triangle a pivot and an ordering of its anchors. If at most $m^2 w$ group pairs are occupied at each pivot and radius then
$$E(P)\lesssim n^e m^{104/205}w.$$
Joint.pdf obtains this by combining matched-pair lists across groups in the motion argument of nested.pdf. Treating groups separately previously gave $122/205$. The elementary rank sampling estimate only gives exponent $1/2$, still short by $3/410$.

There is also a test using only one grouped endpoint. For a pivot $x$ let $f(x,a,b)$ be the right cumulative rank, normalized to $[0,1]$, of the radius of $xab$ among all triangles through $x$, extended to zero for repeated labels. If $E(P)\ge n^{e-o(1)}$, fix $0<\delta_0<\delta_1<1/2$ and $0<\zeta<101/205$. There must be $n^{3-o(1)}$ triangles for which, simultaneously for all six orderings and every $n^{-\delta_1}\le u\le n^{-\delta_0}$, the proportion of $b'\in P$ with $|f(x,a,b')-f(x,a,b)|\le u$ is less than $u^\zeta$. This uses an interval covering argument for conditional rank distributions and (1) of shared.pdf. It also applies when $\alpha(P)\le n^{212/1025+o(1)}$ by pivots.pdf §1.

**Checks.** Run each of the three linked Python scripts with Python 3.9 or later from the repository. They check exponent margins, 336 exact comparisons on 168 triangles near a line and two circles, 32 conic tests, and six conditional rank experiments with ties. The conic examples test local estimates at feasible scales. They do not instantiate the gap constant $D$. All 181 tracked files matched the public archive at the linked revision, all 33 PDFs rebuilt byte for byte and the regression suite passed there. The arguments received separate adversarial AI reviews, conditional on their cited dependencies. The finite computations do not prove the asymptotic statements.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed and wrote the proofs, searched GitHub and the literature, ran exact and numerical checks, and conducted adversarial reviews. Fahd Afwallah commissioned the work. No human peer review, formal verification of these proofs or priority certification is claimed.

### Links submitted

* [annuli.pdf](https://github.com/srfahd/erdos-827/blob/461a1d9915da075364455816c96f548ba6fca6fc/output/pdf/annuli.pdf)
* [gaps.pdf](https://github.com/srfahd/erdos-827/blob/461a1d9915da075364455816c96f548ba6fca6fc/output/pdf/gaps.pdf)
* [joint.pdf](https://github.com/srfahd/erdos-827/blob/461a1d9915da075364455816c96f548ba6fca6fc/output/pdf/joint.pdf)
* [annuli.py](https://github.com/srfahd/erdos-827/blob/461a1d9915da075364455816c96f548ba6fca6fc/experiments/annuli.py)
* [gaps.py](https://github.com/srfahd/erdos-827/blob/461a1d9915da075364455816c96f548ba6fca6fc/experiments/gaps.py)
* [joint.py](https://github.com/srfahd/erdos-827/blob/461a1d9915da075364455816c96f548ba6fca6fc/experiments/joint.py)
* [shared.pdf](https://github.com/srfahd/erdos-827/blob/461a1d9915da075364455816c96f548ba6fca6fc/output/pdf/shared.pdf)
* [nested.pdf](https://github.com/srfahd/erdos-827/blob/461a1d9915da075364455816c96f548ba6fca6fc/output/pdf/nested.pdf)
* [tubes.pdf](https://github.com/srfahd/erdos-827/blob/461a1d9915da075364455816c96f548ba6fca6fc/output/pdf/tubes.pdf)
* [pivots.pdf](https://github.com/srfahd/erdos-827/blob/461a1d9915da075364455816c96f548ba6fca6fc/output/pdf/pivots.pdf)

## Shared groups and projection estimates · 7t9a73

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**7t9a73** on 21 December 2026 in the queue. The confirmation email gave
the same reference. The indicated path if published is
`/submission/7t9a73`. We requested grouping with k49w3m, mjwfs3 and yud68a.
It was signed Fahd Afwallah with permission to publish.
The private email field is omitted. All 168 files matched the public
archive at [the submitted revision](https://github.com/srfahd/erdos-827/tree/5442de1538ef5b92768d4b3fd0be91ac4ad7f7f4).

### Submitted text

**Erdős 827 — shared radii and a power improvement under a ball mass bound**

Please group these two partial results with k49w3m and the earlier upper-bound work in mjwfs3 and yud68a. The new papers are shared.pdf and tubes.pdf. Both use the nested partition argument, with the second also using the selection step of pivots.pdf, the one-scale estimate in displacement.pdf and Ren's Theorem 1.13. The exploratory notes in the repository are outside this submission.

Let $P$ consist of $n$ points in the Euclidean plane, no three collinear and no four concyclic. Write $\alpha(P)$ for the maximum size of a subset with all triangle circumradii distinct. Problem 827 asks for the least size $n_k$ guaranteeing $\alpha(P)\ge k$. Neither the exact threshold nor its unrestricted asymptotic order is settled here.

**Selection in the disk.** For any fixed $C,\tau>0$, suppose $P$ is in the unit disk and every ball of radius $n^{-0.43}\le r\le 1$ contains at most $C n r^\tau$ points. Then for some $\epsilon=\epsilon(C,\tau)>0$,
$$\alpha(P)\gg n^{(212/205+\epsilon)/5}.$$
This improves by a power on our general lower bound for $\alpha(P)$ in nested.pdf, without a lower bound on pair distances or on distances to circles. The gain is existential. Theorem 1 of displacement.pdf previously gave an explicit improvement under a one-scale pair-count condition requiring much stronger dispersion for small $\tau$. The theorem of tubes.pdf also allows projective changes of the paraboloid lift under its stated conditions. Radii are always evaluated in the original plane. Section 8 gives examples on which no bounded projective chart satisfies the ball condition on a large subset.

**Unconditional energy estimates.** Write $E$ for the sum of squared radius multiplicities, $\gamma=212/205$ and $e=6-\gamma$. Up to polylogarithms, on any $T$ triangles
$$E\lesssim n^e(T/n^3)^{43/205}.$$
This gives moment bounds up to $367/162$ and at most $n^3\min(1,(L/n^\gamma)^{205/367})$ triangles up to polylogarithms on any $L$ radii. For $n$ anchors and $q\ge n$ pivots, (6) in shared.pdf bounds the mean energy with a pivot fixed by $n^{e-2}\min(q/n,n^{11/5})^{-90/205}$ up to polylogarithms. One consequence for $m\le n^{11/16}$ arbitrary groups of size $O(n/m)$ is that if each radius occurs on at most $D$ group triples, then $E\lesssim n^e D/m^{493/205}$.

**Method.** The proof of the pinned bound tracks the richness of a comparison curve among the anchors separately from its richness among the pivots. For the disk theorem we regularize the populations of dyadic cubes and use a finite consequence of Kevin Ren's radial projection theorem twice. To handle points arbitrarily close to a common circle, we extract successive classes using thinnest slabs. After fixing the last pivot and two earlier classes we can change coordinates to control the projections for eligible pairs. The radius equation becomes a nonzero quadratic on lines in a planar chart. When its gradient is small, a fixed row of its matrix gives a linear substitute. This bounds the number of supporting group pairs per pivot and radius. The exponent needed in this bound is strictly greater than $122/205$ as a fraction of the grouping dimension.

**Checks.** Run "python3 -B experiments/shared.py" and "python3 -B experiments/tubes.py". They verify exponent margins, 72 nonempty finite tests with 24 distinct partitions and exact lift, line and derivative identities on 560 triangles in each of two charts. Adversarial AI reviews led to explicit wall-free bisections, padding and a clarification that passing pairs are recorded separately at each pivot before any deletions by other pivots. All 168 tracked files matched the public archive at the linked revision, all 30 PDFs rebuilt byte for byte and the regression suite passed there. These checks are separate from mathematical proof and human review.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed and wrote the proofs, searched GitHub and the literature, ran exact and numerical checks, and conducted adversarial reviews. Fahd Afwallah commissioned the work. No human peer review, formal verification of these proofs or priority certification is claimed.

### Links submitted

* [shared.pdf](https://github.com/srfahd/erdos-827/blob/5442de1538ef5b92768d4b3fd0be91ac4ad7f7f4/output/pdf/shared.pdf)
* [tubes.pdf](https://github.com/srfahd/erdos-827/blob/5442de1538ef5b92768d4b3fd0be91ac4ad7f7f4/output/pdf/tubes.pdf)
* [shared.md](https://github.com/srfahd/erdos-827/blob/5442de1538ef5b92768d4b3fd0be91ac4ad7f7f4/shared.md)
* [tubes.md](https://github.com/srfahd/erdos-827/blob/5442de1538ef5b92768d4b3fd0be91ac4ad7f7f4/tubes.md)
* [shared.py](https://github.com/srfahd/erdos-827/blob/5442de1538ef5b92768d4b3fd0be91ac4ad7f7f4/experiments/shared.py)
* [tubes.py](https://github.com/srfahd/erdos-827/blob/5442de1538ef5b92768d4b3fd0be91ac4ad7f7f4/experiments/tubes.py)
* [nested.pdf](https://github.com/srfahd/erdos-827/blob/5442de1538ef5b92768d4b3fd0be91ac4ad7f7f4/output/pdf/nested.pdf)
* [pivots.pdf](https://github.com/srfahd/erdos-827/blob/5442de1538ef5b92768d4b3fd0be91ac4ad7f7f4/output/pdf/pivots.pdf)
* [displacement.pdf](https://github.com/srfahd/erdos-827/blob/5442de1538ef5b92768d4b3fd0be91ac4ad7f7f4/output/pdf/displacement.pdf)
* [Ren, Theorem 1.13](https://arxiv.org/pdf/2309.04097v1#page=5)

## Three arrays and displacement grids · k49w3m

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**k49w3m** on 21 December 2026 in the queue. The confirmation email gave
the same reference. The indicated path if published is
`/submission/k49w3m`. We requested grouping with mjwfs3 and yud68a.
It was signed Fahd Afwallah with permission to publish.
The private email field is omitted. All 159 files matched the public
archive at [the submitted revision](https://github.com/srfahd/erdos-827/tree/25e248958065db451969e0b9c9aa11e33141220e).

### Submitted text

**Erdős 827 — three arrays of points, group tables and a one-scale condition for distinct radii**

Please group these two partial results with the upper-bound work in mjwfs3 and yud68a. The new papers are arrays.pdf and displacement.pdf. The geometric theorem of the first is independent of the previous estimates. The second uses the nested partition argument in nested.pdf and the selection lemma in pivots.pdf. The exploratory notes in the repository are outside this submission.

Let $P$ be $n$ planar points with no three collinear and no four concyclic. Write $\alpha(P)$ for the maximum size of a subset whose unordered triples all have distinct circumradii. Problem 827 asks for the least size $n_k$ guaranteeing $\alpha(P)\ge k$. Neither the exact threshold nor its general asymptotic order is settled here.

**Three arrays.** Fill $s$-by-$s$ arrays $X_{ij},Y_{jk},Z_{ki}$ from $P$ with no repetitions in any row or column of each array. Entries elsewhere can coincide. Prescribe any positive numbers $r_i$. Only $O(s^{3-1/63})$ index triples can give genuine triangles with $R(X_{ij},Y_{jk},Z_{ki})=r_i$. For a single fixed radius the bound is $O(s^{3-1/56})$. Consequently for a group of order $s$ and any three injective labellings into $P$, genuine triangles at labels $(g,h,(gh)^{-1})$ determine $\gg s^{1/56}$ different radii for sufficiently large $s$. This applies also to noncommutative groups.

The pattern comes from a combinatorial example for which the two-circle rule alone gives no saving. Six auxiliary comparisons and a dimension descent reduce the estimate to a dominant component with finite choices over pairs of parameters. Independent conjugates force a common centre of symmetry. Parity on moving divisors leaves a bidegree $(2,2)$ case, excluded by persistent tangencies. Section 7 proves a limitation. The abstract colourings of pivots.pdf §4 with small rainbow sets can simultaneously satisfy a stronger bound of $O(s^{5/2})$ for all arrays, so the numerical constraints there together with our new array bounds do not force a better general selection exponent.

**One distance scale.** Normalize the diameter to one and suppose that at most $n\log^{O(1)}(2n)$ ordered pairs have sup-norm distance at most $n^{-450239/832710}$. Then
$$\alpha(P)\ge n^{144254/693925}/\log^{O(1)}(2n)$$
up to a constant. Thus a sufficient exponent for the threshold in this class is $693925/144254=4.8104385\ldots$ up to logarithmic factors, compared with $1025/212=4.8349056\ldots$ in our general bound. Theorem 1 gives a range of exponents and permits simultaneous bounded-degree rational and logarithmic measurements. All radii are computed in the original plane.

We use a partition weighted by the number of close neighbours and impose displacement cuts via the derivatives of the measurements along motions of unit duration. The number of occupied target cubes for a fixed source cube is controlled in the original plane. Sections 6–8 give a necessary local concentration property and prove limitations even when the measurements are chosen after seeing the input. Section 9 uses overlaps between intervals of radii on triples of clusters and proves a bound allowing independent measurements on each cluster.

**Checks.** With standard Python run "python3 -B experiments/arrays.py" and "python3 -B experiments/velocity.py". These check a complete two-by-two example on twelve rational points, group counts for six labellings of S3, the exponent arithmetic, 924 ordered minors, 90 directed occupancy tests and an 18-point example with 26 ordered interval overlaps. An early spacing calculation missed a factor in the diagonal term. The version submitted corrects it, including the endpoint restriction on t. AI reviewers checked the revised arguments. All 159 files matched the public archive at the linked revision, all 28 PDFs rebuilt byte for byte and the regression suite passed there. These checks are separate from mathematical proof and human review.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed and wrote the proofs, searched GitHub and the literature, ran exact and numerical checks, and conducted adversarial reviews. Fahd Afwallah commissioned the work. No human peer review, formal verification of these proofs or priority certification is claimed.

### Links submitted

* [arrays.pdf](https://github.com/srfahd/erdos-827/blob/25e248958065db451969e0b9c9aa11e33141220e/output/pdf/arrays.pdf)
* [displacement.pdf](https://github.com/srfahd/erdos-827/blob/25e248958065db451969e0b9c9aa11e33141220e/output/pdf/displacement.pdf)
* [arrays.md](https://github.com/srfahd/erdos-827/blob/25e248958065db451969e0b9c9aa11e33141220e/arrays.md)
* [displacement.md](https://github.com/srfahd/erdos-827/blob/25e248958065db451969e0b9c9aa11e33141220e/displacement.md)
* [arrays.py](https://github.com/srfahd/erdos-827/blob/25e248958065db451969e0b9c9aa11e33141220e/experiments/arrays.py)
* [velocity.py](https://github.com/srfahd/erdos-827/blob/25e248958065db451969e0b9c9aa11e33141220e/experiments/velocity.py)
* [nested.pdf](https://github.com/srfahd/erdos-827/blob/25e248958065db451969e0b9c9aa11e33141220e/output/pdf/nested.pdf)
* [pivots.pdf](https://github.com/srfahd/erdos-827/blob/25e248958065db451969e0b9c9aa11e33141220e/output/pdf/pivots.pdf)

## Definable curves · x4gexe

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**x4gexe** on 21 December 2026 in the queue. The confirmation email
gave the same reference. The indicated path if published is
`/submission/x4gexe`. We requested grouping with jdydaa and j5hw7v.
It was signed Fahd Afwallah with permission to publish.
The private email field is omitted. All 151 files matched the public
archive at [the submitted revision](https://github.com/srfahd/erdos-827/tree/e7661cace18922a986a455bfbf416232286bf271).

### Submitted text

**Erdős 827 — distinct circumradii on definable curves and a finite product theorem**

Please group this partial result with the algebraic-curve and rigidity parts of jdydaa and j5hw7v. Only definable.pdf and its exact checks are submitted here. The other papers linked are dependencies. The exploratory notes in the repository are outside this claim.

Let $P$ consist of $n\ge3$ planar points with no three collinear and no four concyclic. Problem 827 asks for the least size $n_k$ that forces a $k$-subset with all unordered triples of distinct circumradii. Let $\alpha(P)$ denote the largest size of such a subset. The exact general threshold and its asymptotic order remain open.

**Theorem 1.** On any one member of a fixed definable family of plane sets of dimension at most one in an o-minimal expansion of the ordered real field,
$$\alpha(P)\gg n^{13/40}(\log(2n))^{1/5},\qquad \#\{\text{circumradii on }P\}\gg n^{13/8}.$$
Consequently $O(k^{40/13}/(\log(2k))^{8/13})$ points suffice in this class. Constants depend on the family. This includes any fixed compact regular analytic arc. The previous algebraic result in close.pdf gives stronger estimates on bounded-degree algebraic pieces. The new argument treats the remaining arcs.

**Theorem 2, arbitrary point sets.** Let $U\subset P^2,V\subset P^4$ be nonempty. Suppose $R(Xab)=R(Ycd)$ with both triangles genuine for every $(X,Y)\in U$ and every $(a,b,c,d)\in V$. If $|V|$ exceeds an absolute constant, then outside pairs with both entries on the zero set of one nonzero real polynomial of absolutely bounded degree, $U$ is covered by at most two isometry graphs $Y=g(X)$. Each map takes every unordered first base to the corresponding second base. If two maps work their relative motion is a half-turn. Both can be necessary even for disjoint triangles. A single tuple of different base lengths forces both projections of $U$ entirely onto the algebraic exception.

Sections 1–2 classify irreducible components of the comparison equations. A doubly dominant component yields a fractional linear map after possible reflection. Signed power at its pole excludes nonaffine maps for more than eight ordered tuples. Sections 3–6 cut the nonalgebraic pieces at changes of monotonicity of absolute curvature, then exclude a fixed complete bipartite graph on the actual finite lists after removing identical unordered bases. We use Chernikov–Galvin–Starchenko 5.14(1) with a proximity argument following Raz. The full and pinned energies on these arcs have exponents 35/8 and 7/2. Section 7 gives the selection argument using Duke–Lefmann–Rödl.

**Checks.** Run "python3 -B experiments/definable.py" with standard Python. It checks the exponents and verifies general position, disjointness and equal radii exactly for 320 comparisons on 46 integer points and 48 comparisons on 20 rational points. These examples illustrate the geometry. Sharpness for arbitrary cutoffs uses the generic argument in §2. Independent AI reviewers challenged the proofs and checked revisions. The public snapshot matched all 151 tracked files. All 26 PDFs rebuilt byte for byte and the regression suite passed there. These checks do not certify the proofs. No human referee has verified this note.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed and wrote the proofs, searched GitHub and the literature, ran exact and numerical checks, and conducted adversarial reviews. Fahd Afwallah commissioned the work. No human peer review, formal verification of these proofs or priority certification is claimed.

### Links submitted

* [definable.pdf](https://github.com/srfahd/erdos-827/blob/e7661cace18922a986a455bfbf416232286bf271/output/pdf/definable.pdf)
* [definable.md](https://github.com/srfahd/erdos-827/blob/e7661cace18922a986a455bfbf416232286bf271/definable.md)
* [definable.py](https://github.com/srfahd/erdos-827/blob/e7661cace18922a986a455bfbf416232286bf271/experiments/definable.py)
* [close.pdf](https://github.com/srfahd/erdos-827/blob/e7661cace18922a986a455bfbf416232286bf271/output/pdf/close.pdf)
* [rigidity.pdf](https://github.com/srfahd/erdos-827/blob/e7661cace18922a986a455bfbf416232286bf271/output/pdf/rigidity.pdf)
* [RESEARCH.md](https://github.com/srfahd/erdos-827/blob/e7661cace18922a986a455bfbf416232286bf271/RESEARCH.md)

## Rich comparisons · mjwfs3

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**mjwfs3** on 21 December 2026 in the queue. The confirmation email
gave the same reference. The indicated path if published is
`/submission/mjwfs3`. We requested grouping with the upper bound
in yud68a. It was signed Fahd Afwallah with permission to publish.
The private email field is omitted. All 141 files matched the public
archive at [the submitted revision](https://github.com/srfahd/erdos-827/tree/41e32e57201a8ea09b6723c43daafcfad915c893).

### Submitted text

**Erdős 827 — rich comparison curves and the selection threshold**

Please group this partial result with the upper-bound part of yud68a. It gives a stronger bound on a class of point sets and a necessary configuration for near equality in the general estimate. The unrestricted order and exact value of $n_k$ remain open.

Let $P$ consist of $n\ge3$ points, no three collinear and no four concyclic. The question is the least size $n_k$ forcing a $k$-subset with distinct circumradii on unordered triples. Write $\alpha(P)$ for the maximum size of such a subset, $m_R$ for the number of triangles of circumradius $R$, and $E=\sum_R m_R^2$.

**Excess bound.** For each ordered quadruple $Q=(a,b,c,d)$ of distinct points let $r_Q$ count the other points $x$ with $R(xab)=R(xcd)$. Put $B=1+n^{-3}\sum_Q(r_Q-u)_+$ and $V=(u^3 B)^{1/4}$, for $1\le u\le n$. Then
$$E\ll n^{19/4}V,\qquad \alpha(P)\gg n^{1/4}(\log(2n)/V)^{1/5}.$$
In particular $O(k^4/(\log(2k))^{4/5})$ points suffice if the total excess over a constant cutoff is $O(n^3)$. A single exceptional comparison can have $n-4$ valid pivots. Section 1 uses one partition for all radii, Cauchy–Schwarz inside each nonexceptional radius, and the Duke–Lefmann–Rödl theorem after sampling and deletion.

**Necessary configuration.** Our previous nested partition estimate is $E\le n^{1018/205}\log^{O(1)}n$ up to a constant. For fixed $0<\eta\le10^{-4}$ assume $E\ge n^{1018/205-\eta}$. This follows in particular if $\alpha(P)\le n^{(212/205+\eta)/5}$ for sufficiently large $n$. There must be at least $n^{556/205+\eta}$ distinct absolutely irreducible matched comparison sextics, each with at least $n^{59/205-4\eta}$ and at most $n^{59/205+2\eta}$ valid pivots. The lower bound survives removing any prescribed set of at most $n^{1-5\eta}$ pivots. At a single pivot and radius at least $n^{9\eta/5}$ disjoint bases give pairwise distinct such sextics with disjoint sets of further witnesses of at least half the lower size.

Sections 2–3 of pivots.pdf prove a moment estimate of order $278/73$ using the motion trees of nested.pdf with a modified schedule and an orientation wall. The two-cut estimate (6) constrains intersections of pivot lists, even when the second construction is chosen for each first label. The proof uses the full Sharir–Zahl theorem for small intersections. Section 4 gives proper random triple colorings showing that the numerical list and energy bounds alone permit a largest rainbow set of order $(N^{212/205}\log N)^{1/5}$. These colorings have no planar realization in general position.

**Verification.** Run "uv run --with sympy==1.14.0 python -B experiments/pivots.py". It checks the exponents with rational arithmetic and exhibits 38 pivots on the same sextic in a 42-point set. The example uses exact sign changes and interval determinants for all triples and quadruples. The irreducibility witness is in circumradii.pdf §2. Independent AI reviewers challenged the proofs and checked the revisions. All 141 files matched the public archive, all 25 PDFs rebuilt byte for byte and the regression suite passed there. These checks do not certify the proofs. No human referee has verified this note.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed and wrote the proofs, searched GitHub and the literature, ran exact and numerical checks, and conducted adversarial reviews. Fahd Afwallah commissioned the work. No human peer review, formal verification of these proofs or priority certification is claimed.

### Links submitted

* [pivots.pdf](https://github.com/srfahd/erdos-827/blob/41e32e57201a8ea09b6723c43daafcfad915c893/output/pdf/pivots.pdf)
* [pivots.md](https://github.com/srfahd/erdos-827/blob/41e32e57201a8ea09b6723c43daafcfad915c893/pivots.md)
* [pivots.py](https://github.com/srfahd/erdos-827/blob/41e32e57201a8ea09b6723c43daafcfad915c893/experiments/pivots.py)
* [nested.pdf](https://github.com/srfahd/erdos-827/blob/41e32e57201a8ea09b6723c43daafcfad915c893/output/pdf/nested.pdf)
* [circumradii.pdf](https://github.com/srfahd/erdos-827/blob/41e32e57201a8ea09b6723c43daafcfad915c893/output/pdf/circumradii.pdf)
* [RESEARCH.md](https://github.com/srfahd/erdos-827/blob/41e32e57201a8ea09b6723c43daafcfad915c893/RESEARCH.md)

## Fourth moments on the shell · 8x27nj

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**8x27nj** on 21 December 2026 in the queue. The confirmation email
gave the same reference. The indicated path if published is
`/submission/8x27nj`. We requested grouping with yud68a and review
in place of 4869ne. It was signed Fahd Afwallah with permission
to publish. The private email field is omitted. All 134 files
matched the public archive at
[the submitted revision](https://github.com/srfahd/erdos-827/tree/d479a4de204c2c3fda120425081880aa5e3d0344).

### Submitted text

**Erdős 827 — a degree-four limit for the projected shell construction**

Please group this partial result with yud68a. It strengthens the local-law supplement 4869ne, so reviewing this version in place of that supplement is sufficient. There is no new claim on the unrestricted value of $n_k$.

The target is the least size forcing $k$ points with distinct circumradii on their unordered triples, assuming no three collinear and no four concyclic. For generic planar projections of the lattice shell a rainbow selection is equivalent to a Sidon selection before projection. The parallelogram obstruction is due to SamKorsky, the lattice construction to Ranbaixin and the converse for generic projections to Fernando Moreno Ruiz (§4 of yq6v7j).

**Result.** In the random shell model of projection.pdf §5 take fixed $a,r>0$, $N=ak^2$, $m_0=\sqrt{2e/\pi}$ and $\Phi(s)=e^{-s^2/8}/(\sqrt{2\pi}s)$. Test Boolean moments through degree four with fixed size $k$, zero weight on all parallelograms and positivity on the square of every quadratic polynomial. With probability tending to one, uniformly under the stated deletion budget, the test is infeasible if $a<\Phi(m_0r)$ and feasible if $a>\Phi(m_0r)$. This is the same transition as for the pair test. We make no claim at equality.

Above the transition the same moments extend to consistent Sidon selection laws on all subsets of at most $\lfloor k^\alpha\rfloor$ indices for every fixed $0<\alpha<1/2$. These have the uniform marginals, conditional size equations and conditional difference bounds stated in §9.

**Method.** The proof is in moments.pdf. §§2–3 treat sums and differences together by trace norm duality and the Fourier concentration estimate in projection.pdf (5), using Chapter 1 of Ten Advances. §§4–8 build the cubic and quartic moments from forests, positive Gram corrections and two linear systems. A three-edge path factors through a bounded diagonal between two tensor operators. The Gram term controls the coupling of single indices to pairs. §§9–12 enforce all fourth marginals exactly by orthogonal projections and clipping.

The construction permits at most four nonisolated selected vertices locally in a prescribed proximity graph. In §13, a log-convexity argument shows that positivity on squares through degree $s$ would require mass on $s$ disjoint nearby edges for $s=o(2^{d/2})$. At $s=3$ we also prove a lower bound for disjoint nearby triples using Sidon support. Hence this particular extension cannot be global. Other extensions and integral feasibility above the transition remain open.

Independent AI reviewers checked the construction, extensions and obstructions, conditional on the cited Fourier and shell estimates. No human referee has verified this note.

**Checks.** Run "uv run --with python-flint==0.9.0 python -B experiments/moments.py". This tests finite algebra on rational toy inputs with $k=5$ and one forbidden quartet. A negative control at $n=9$ fails positivity. At $n=10$ all 3,360 assignment probabilities are nonnegative and the full order-56 matrix has rank 45 with positive pivots on the pair block. These checks do not certify the limiting proof. The 134 files of the submitted revision matched the public archive. All 24 PDFs rebuilt byte for byte and the regression suite passed there.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed and wrote the proofs, searched GitHub and the literature, ran exact and numerical checks, and conducted adversarial reviews. Fahd Afwallah commissioned the work. No human peer review, formal verification of these proofs or priority certification is claimed.

### Links submitted

* [moments.pdf](https://github.com/srfahd/erdos-827/blob/d479a4de204c2c3fda120425081880aa5e3d0344/output/pdf/moments.pdf)
* [moments.md](https://github.com/srfahd/erdos-827/blob/d479a4de204c2c3fda120425081880aa5e3d0344/moments.md)
* [moments.py](https://github.com/srfahd/erdos-827/blob/d479a4de204c2c3fda120425081880aa5e3d0344/experiments/moments.py)
* [projection.pdf](https://github.com/srfahd/erdos-827/blob/d479a4de204c2c3fda120425081880aa5e3d0344/output/pdf/projection.pdf)
* [local.pdf](https://github.com/srfahd/erdos-827/blob/d479a4de204c2c3fda120425081880aa5e3d0344/output/pdf/local.pdf)
* [RESEARCH.md](https://github.com/srfahd/erdos-827/blob/d479a4de204c2c3fda120425081880aa5e3d0344/RESEARCH.md)

## Local distributions supplement · 4869ne

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**4869ne** on 21 December 2026 in the queue. The confirmation email
gave the same reference. The indicated path if published is
`/submission/4869ne`. We requested grouping with yud68a. It was signed
Fahd Afwallah with permission to publish. The private email field
is omitted. All 131 files matched the public archive at
[the submitted revision](https://github.com/srfahd/erdos-827/tree/86a4fc50c491896cd0cdd019042aa925224d5a5e).

### Submitted text

**Supplement to yud68a — local Sidon laws on the random shell**

Please group this with yud68a if possible. It is a limitation of the method in projection.pdf §5. It makes no further claim on the value of $n_k$.

Use the same random lattice shell as in that section. Let $a>\Phi(m_0r)$ and fix $0<\alpha<1/2$. With probability tending to one there are consistent probability laws on all subsets of at most $\lfloor k^\alpha\rfloor$ indices, supported on Sidon selections, with uniform one-point probabilities $k/n$ and positive semidefinite full unconditional covariance. The fixed-size equations and per-difference bounds hold under every positive local assignment with room for one and two additional indices respectively.

The construction in local.pdf first uses a localized Fourier estimate to control distant pair entries. It corrects the desired pair marginals directly at the top level using orthogonal projections and a conditional fourth moment estimate. The local laws do not extend to any global law. The obstruction in §4 is that the construction allows at most one chosen near pair locally, whereas positive semidefinite covariance and the size constraint force a large expected number of near pairs globally. This particular auxiliary restriction also gives a limiting exponent of 1/2. Neither obstruction applies to arbitrary Sidon sets.

The independent finite check runs with "python3 -B experiments/local.py". It tests all 1,697 assignments through size four on two disjoint squares and the conditional projection on 64 ordered rows. These finite checks illustrate identities only. All 131 files matched the public archive at the linked revision, and all 23 PDFs rebuilt byte for byte.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed and wrote the proofs, searched GitHub and the literature, ran exact and numerical checks, and conducted adversarial reviews. Fahd Afwallah commissioned the work. No human peer review, formal verification of these proofs or priority certification is claimed.

### Links submitted

* [local.pdf](https://github.com/srfahd/erdos-827/blob/86a4fc50c491896cd0cdd019042aa925224d5a5e/output/pdf/local.pdf)
* [projection.pdf](https://github.com/srfahd/erdos-827/blob/86a4fc50c491896cd0cdd019042aa925224d5a5e/output/pdf/projection.pdf)
* [local.py](https://github.com/srfahd/erdos-827/blob/86a4fc50c491896cd0cdd019042aa925224d5a5e/experiments/local.py)

## General bounds and the semidefinite transition · yud68a

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**yud68a** on 21 December 2026 in the queue. The confirmation email
gave the same reference. The indicated path if published is
`/submission/yud68a`. No verdict has been received. This is a
consolidated partial update to jdydaa and 96dww8, signed Fahd
Afwallah with permission to publish. The private email field is
omitted. All 128 files matched the public archive at
[the submitted revision](https://github.com/srfahd/erdos-827/tree/64b5bcbe95f8c2d7d79e4affb2ec23c093b21ceb).

### Submitted text

**Erdős 827 — improved general bounds and a limit for the shell method**

Please treat this as one consolidated partial update to jdydaa and 96dww8. It supersedes the general bounds in those versions. The sharp order and the exact unrestricted threshold remain open. The two new proofs are independent. If reviewing one first, the lower bound is in the first three pages of projection.pdf.

Let $n_k$ be the least size forcing a $k$-subset whose unordered triples have distinct circumradii, in any planar set with no three collinear and no four concyclic. With natural logarithms the new estimates are

$$
\liminf_{k\to\infty}\frac{n_k\log k}{k^2\log\log k}
\ge \frac{(6\pi/e)^{3/2}}{8e^2}
=0.308909319651716\ldots ,
\qquad n_k\le k^{1025/212}(\log k)^{O(1)}.
$$

**Lower bound.** The parallelogram obstruction and generic projection are due to SamKorsky, the order of lower bound and lattice shell construction to Ranbaixin. We use the short lattice averaging argument in §2 of Fernando Moreno Ruiz's yq6v7j. The previous angular coefficient in jdydaa was 0.30436538…

In projection.pdf §§1–3 we apply the Cohn–Zhao transform to overlaps of projections from OpenAI's Ten Advances, Chapter 2. The residual Gram identity (53) gives a mean cosine estimate. The second moment of the resulting Euclidean density suffices via an affine minorant of the shell overlap density as a function of squared distance. The finite-level packing objectives in that chapter give distance factors approaching $\sqrt{2e/\pi}$.

Sections 4–5 give limitations of the method. Using the Fourier concentration bound from Chapter 1 of Ten Advances, we obtain a matching limit for a continuous energy test allowing signed positive semidefinite kernels. On typical random lattice shells we also find the precise transition, away from equality, for the semidefinite relaxation (6) of Sidon selection. Above the transition uniform fractional marginals admit a feasible pair matrix even after arbitrary deletions of a vanishing fraction. This uses separation, centering the separating matrix and smoothing the resulting signed difference weights. It says nothing about integral feasibility above the transition.

**Upper bound.** In nested.pdf the sum of squared radius multiplicities is at most $n^{6-212/205}(\log n)^{O(1)}$. This gives the stated threshold by sampling and deletion, and at least $n^{212/205}/(\log n)^{O(1)}$ distinct radii for problem 831. The previous threshold exponent was $455/94$.

The proof includes the moving-path argument and the incidence estimates in one note. It does not require the prior multiscale or synchronized path lemmas. We use the factor classification of §2 of the original incidence note (circumradii.pdf) and the elementary line and circle exclusions linked in §6. The key change in §5 is to partition positions in a hierarchy at the same scales as motion chambers. Compatible position and motion histories can be counted in four dimensions by the initial point of a lifted path. This bounds the total failed weight even if individual classes are concentrated. The pivot restrictions reach scale $D^{1/3}$ for planar partition degree $D$ up to constant factors.

**Checks.** All 128 files matched the public GitHub archive. All 22 PDFs rebuilt byte for byte and the regression suite passed from the extracted revision. The new standard-library tests check exponent arithmetic, enclose the coefficient by rational intervals, and verify small primal and dual examples. The finite hierarchy table is numerical. We also independently verified Moreno Ruiz's 56-point example from yq6v7j, including an exact rainbow witness of size 15. These checks do not certify the asymptotic arguments.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed and wrote the proofs, searched GitHub and the literature, ran exact and numerical checks, and conducted adversarial reviews. Fahd Afwallah commissioned the work. No human peer review, formal verification of these proofs or priority certification is claimed.

### Links submitted

* [projection.pdf](https://github.com/srfahd/erdos-827/blob/64b5bcbe95f8c2d7d79e4affb2ec23c093b21ceb/output/pdf/projection.pdf)
* [nested.pdf](https://github.com/srfahd/erdos-827/blob/64b5bcbe95f8c2d7d79e4affb2ec23c093b21ceb/output/pdf/nested.pdf)
* [circumradii.pdf](https://github.com/srfahd/erdos-827/blob/64b5bcbe95f8c2d7d79e4affb2ec23c093b21ceb/output/pdf/circumradii.pdf)
* [README.md](https://github.com/srfahd/erdos-827/blob/64b5bcbe95f8c2d7d79e4affb2ec23c093b21ceb/README.md)
* [projection.py](https://github.com/srfahd/erdos-827/blob/64b5bcbe95f8c2d7d79e4affb2ec23c093b21ceb/experiments/projection.py)
* [nested.py](https://github.com/srfahd/erdos-827/blob/64b5bcbe95f8c2d7d79e4affb2ec23c093b21ceb/experiments/nested.py)
* [moreno.py](https://github.com/srfahd/erdos-827/blob/64b5bcbe95f8c2d7d79e4affb2ec23c093b21ceb/experiments/moreno.py)

## Structural addendum · j5hw7v

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**j5hw7v** for problem 827 on 21 December 2026 in the queue.
The confirmation email gave the same reference. The indicated path
if published is `/submission/j5hw7v`. Sent as a partial addendum
to jdydaa, signed Fahd Afwallah with permission to publish.
The private email field is omitted. All 119 tracked files matched
the public archive at [the submitted revision](https://github.com/srfahd/erdos-827/tree/aac41e8993444dc5dc45d0bf476c366e7bbe97b5).
All 20 PDFs rebuilt byte for byte and the new exact check passed
from the archive.

### Submitted text

**Erdős 827 — a structural addendum on repeated circumradii**

This independent addendum to jdydaa concerns the unrestricted plane. It gives a forbidden configuration for the ties left after deleting a particular class of comparisons. It does not improve the general threshold exponent or claim a solution of 827. It may be grouped with jdydaa.

Let $P$ have no three collinear and no four concyclic. On three copies of $P^2$, make $(p_i,q_i)_{i=1}^3$ an edge if the two genuine triangles on the $p_i$ and on the $q_i$ have equal circumradii but no side length in common. This relation contains no complete tripartite $K_{s,s,s}$ for an absolute $s$. In contrast, grouping the last two parts as one allows arbitrarily large complete bipartite graphs even on disjoint triangles.

The main step is the product theorem in §§1–4. An identity of circumradii on three independent real algebraic curve correspondences, with nonlinear noncircular projections, is induced by a common isometry, allowing independent half-turns on a single rectangular hyperbola. In the latter case at least two signs agree. Section 9 passes to finite sets by lifting the three lists to monomial vectors and interpolating local arcs on the resulting algebraic sets.

Section 8 constructs the bipartite obstruction using two noncongruent hyperbolas. A sign choice makes the squared base lengths differ by ten. Section 10 bounds the numbers of common-side-length ties with four, five and six vertices by $O(n^3),O(n^{7/2}),O(n^4)$ respectively. Sampling can avoid all those ties on $\gg n^{1/3}$ points. Other ties can still occur.

The exact check runs with "uv run --with sympy==1.14.0 python -B experiments/rigidity.py". It verifies a 48-point rational realization with 64 residual equalities, testing general position on every triple and quadruple. The infinite family and the forbidden-product theorem use the proof. The public archive matched the checkout and all 20 PDFs rebuilt byte for byte.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed and wrote the proofs, searched GitHub and the literature, ran exact and numerical checks, and conducted adversarial reviews. Fahd Afwallah commissioned the work. No human peer review, formal verification of these proofs or priority certification is claimed.

### Links submitted

* [rigidity.pdf](https://github.com/srfahd/erdos-827/blob/aac41e8993444dc5dc45d0bf476c366e7bbe97b5/output/pdf/rigidity.pdf)
* [rigidity.md](https://github.com/srfahd/erdos-827/blob/aac41e8993444dc5dc45d0bf476c366e7bbe97b5/rigidity.md)
* [rigidity.py](https://github.com/srfahd/erdos-827/blob/aac41e8993444dc5dc45d0bf476c366e7bbe97b5/experiments/rigidity.py)

## Angular lower bound and close triples · jdydaa

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**jdydaa** for problem 827 on 21 December 2026 in the queue.
The confirmation email gave the same reference. The indicated path
if published is `/submission/jdydaa`. This was a partial update to
96dww8, signed Fahd Afwallah with permission to publish. The private
email field is omitted. All 116 tracked files matched the public archive at
[the submitted revision](https://github.com/srfahd/erdos-827/tree/835fd9f011c468e2f3df566294e01607988fac0e).
All 19 PDFs rebuilt byte for byte from the archive and the regression
suite passed there.

### Submitted text

**Erdős 827 — an angular kernel and close triples on algebraic curves**

Please treat this as one consolidated partial update to 96dww8. The two notes are independent of each other and of the earlier upper bound via moving paths. The first four pages of angular.pdf contain the general lower bound. Neither the sharp growth nor the exact unrestricted threshold is settled.

Write $n_k$ for the least size forcing a $k$-subset whose unordered triples have pairwise distinct circumradii in a planar set with no three collinear and no four concyclic. With natural logarithms we obtain

$$
\liminf_{k\to\infty}\frac{n_k\log k}{k^2\log\log k}
\ge \frac{(6/e)^{3/2}}{2\sqrt\pi\, m_*^4}
=0.30436538386589633\ldots ,
$$

where $m_*$ is the minimum over $\alpha>0$ of

$$
\exp((1+\alpha)\log(1+\alpha)-\alpha\log\alpha)
\sqrt{2-\frac{4\sqrt{\alpha(1+\alpha)}}{1+2\alpha}}.
$$

The parallelogram obstruction and generic projection are due to SamKorsky, the order of growth and lattice construction to Ranbaixin. Our previous Fourier test gave $0.2710954794\ldots$. The new ingredient is to apply the Cohn–Zhao transform from their Theorem 3.4 to the square of a band of orthonormal zonal polynomials. The three-term recurrence forces the cosine between shifts to concentrate. The induced radial kernel gives a uniform energy lower bound by rotation averaging, and the lattice choice works simultaneously for every candidate subset.

The appendix to angular.pdf proves a matching limit for the specified class of mixtures of angular squares. The square roots have nonnegative orthogonal coefficients. The proof uses a degree truncation and a Chebyshev estimate on the compressed multiplication operator. This is a limitation of that test only.

Separately, close.pdf gives threshold $O_{D,\epsilon}(k^{3+\epsilon})$ on any real algebraic curve of bounded degree $D$, and $O_\epsilon(k^{50/17+\epsilon})$ on a rectangular hyperbola. On an absolutely irreducible support the sum of squared radius multiplicities is $O_{D,\epsilon}(n^{13/3+\epsilon})$, improving to $O_\epsilon(n^{43/10+\epsilon})$ on the hyperbola. We adapt Orit E. Raz's proximity argument to three vertices. A critical-value argument bounds the exceptional components of highest multiplicity. For generic comparisons, monodromy gives irreducibility. Lifting matched pairs to alternate isotropic zeros and pulling the image curve back to real pairs then controls weights by a second incidence bound. The hyperbola has an explicit reciprocal identity in place of that argument. Section 6 gives consequences for fields of definition of arbitrary counterexamples.

The README gives reproduction commands and dependencies. All 19 PDFs rebuilt byte for byte from the linked revision, and the regression suite passed there. Arb encloses the scalar constants. The finite tables illustrate the proof and do not certify its asymptotic or geometric steps.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed and wrote the proofs, searched GitHub and the literature, ran exact and numerical checks, and conducted adversarial reviews. Fahd Afwallah commissioned the work. No human peer review, formal verification of these proofs or priority certification is claimed.

### Links submitted

* [angular.pdf](https://github.com/srfahd/erdos-827/blob/835fd9f011c468e2f3df566294e01607988fac0e/output/pdf/angular.pdf)
* [close.pdf](https://github.com/srfahd/erdos-827/blob/835fd9f011c468e2f3df566294e01607988fac0e/output/pdf/close.pdf)
* [README.md](https://github.com/srfahd/erdos-827/blob/835fd9f011c468e2f3df566294e01607988fac0e/README.md)
* [angular.py](https://github.com/srfahd/erdos-827/blob/835fd9f011c468e2f3df566294e01607988fac0e/experiments/angular.py)
* [angular_interval.py](https://github.com/srfahd/erdos-827/blob/835fd9f011c468e2f3df566294e01607988fac0e/experiments/angular_interval.py)
* [close.py](https://github.com/srfahd/erdos-827/blob/835fd9f011c468e2f3df566294e01607988fac0e/experiments/close.py)

## Fourier lower bound and repeated motions · 96dww8

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**96dww8** on 21 December 2026 in the queue. The confirmation email
gave the same reference. The indicated path if published is
`/submission/96dww8`. Submitted as a partial update to p439nn,
signed Fahd Afwallah with permission to publish. The private email
field is omitted. All 108 tracked files matched the public archive at
[the submitted revision](https://github.com/srfahd/erdos-827/tree/e6a5fa9d2efca18eba1efd87cc6dc2bc964ae853).
All 17 PDFs rebuilt byte for byte from that archive and the regression
suite passed there.

### Submitted text

**Erdős 827 — a Fourier lower bound and repeated motions for the upper bound**

Please treat this as one consolidated partial update to p439nn. If reviewing just one part, the first three pages of frequency.pdf give a self-contained improvement and do not depend on the longer path arguments. The exact threshold and its sharp order are still open.

Let $n_k$ be the least size forcing a $k$-subset whose unordered triples have pairwise distinct circumradii in a planar set with no three collinear and no four concyclic. For natural logarithms we obtain

$$
\liminf_{k\to\infty}\frac{n_k\log k}{k^2\log\log k}
\ge \frac{64}{e^4}\frac{(6/e)^{3/2}}{8\sqrt\pi}=0.2710954794\ldots .
$$

The parallelogram obstruction is due to SamKorsky and the order and lattice construction to Ranbaixin. Our previous radial translation test gave $0.23127049\ldots$. The new proof uses a nonnegative kernel $K=|\widehat h|^2$ with nonnegative Fourier transform. Rotation averaging lowers energy. The exact second moment of this kernel and a supporting line for the asymptotic overlap density yield a lower bound for every probability distribution on the thin shell. Fourier series Parseval bounds the expected lattice sum. Conditioning gives one lattice suitable for every candidate subset.

Pages 4–6 show that the coefficient is sharp for this particular universal energy test with nonnegative $h$, via the sharp Nash inequality. The separate barrier.pdf concerns the limits of translation tests. Neither argument establishes sharpness for the Erdős problem.

Independently, motions.pdf gives $n_k\ll k^{455/94}(\log(2k))^{91(A-1)/94}$ and $h(n)\gg n^{94/91}(\log(2n))^{-A}$ for some absolute $A$, where $h(n)$ is the least number of different radii in problem 831. The upper power drops from 4.84875 to 4.84043. Each endpoint now has a positive clock density whose integral is one. A product of two classes of paths certifies a single chamber of the derivative partition, permitting repeated filtering of the pivot list. This proof uses paths.md §2, scales.md §1, tangent.md §§1–3 and filter.md §§1–3. Earlier site reviews left some of these inputs unchecked. The note links to their precise versions.

Two supporting papers address restricted configurations. The fourth link gives energy bounds for two forms, and forces the normalized metric coefficients into the input coordinate field in the exceptional case once $n\ge C k^{10/3}(\log(2k))^{-2/3}$. The fifth link proves an $O(k^3/\log(2k))$ threshold in polynomial-size integer boxes up to similarity. Its separate bounded-individual-degree result is an implication from the uniform genus-five input U5. We checked the public statement and verification report for the external Lean result, without replaying it. Neither general estimate depends on it.

The README gives reproduction commands. All 17 PDFs rebuilt byte for byte from the linked revision and the test suite passed there. The symbolic checks use exact arithmetic. The Fourier convergence table is numerical and plays no role in the proof.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed and wrote the proofs, searched GitHub and the literature, ran exact and numerical checks, and conducted adversarial reviews. Fahd Afwallah commissioned the work. No human peer review, formal verification of these proofs or priority certification is claimed.

### Links submitted

* [frequency.pdf](https://github.com/srfahd/erdos-827/blob/e6a5fa9d2efca18eba1efd87cc6dc2bc964ae853/output/pdf/frequency.pdf)
* [motions.pdf](https://github.com/srfahd/erdos-827/blob/e6a5fa9d2efca18eba1efd87cc6dc2bc964ae853/output/pdf/motions.pdf)
* [barrier.pdf](https://github.com/srfahd/erdos-827/blob/e6a5fa9d2efca18eba1efd87cc6dc2bc964ae853/output/pdf/barrier.pdf)
* [descent.pdf](https://github.com/srfahd/erdos-827/blob/e6a5fa9d2efca18eba1efd87cc6dc2bc964ae853/output/pdf/descent.pdf)
* [arithmetic.pdf](https://github.com/srfahd/erdos-827/blob/e6a5fa9d2efca18eba1efd87cc6dc2bc964ae853/output/pdf/arithmetic.pdf)
* [README.md](https://github.com/srfahd/erdos-827/blob/e6a5fa9d2efca18eba1efd87cc6dc2bc964ae853/README.md)
* [experiments](https://github.com/srfahd/erdos-827/tree/e6a5fa9d2efca18eba1efd87cc6dc2bc964ae853/experiments)

## Published automated reviews of earlier versions · 21 December 2026

The [problem page](https://erdosproblemaday.com/problem/827) lists these
site reviews. Each entry below concerns only the stated version.
A label covers the scope described in that review. It does not certify
other papers or settle the problem.

| Reference | Site label |
|---|---|
| [cdvk4f](https://erdosproblemaday.com/submission/cdvk4f) | UNVERIFIED |
| [y4dv9r](https://erdosproblemaday.com/submission/y4dv9r) | VERIFIED |
| [hw549x](https://erdosproblemaday.com/submission/hw549x) | UNVERIFIED |
| [e5sruy](https://erdosproblemaday.com/submission/e5sruy) | PARTIAL |
| [hu6tkr](https://erdosproblemaday.com/submission/hu6tkr) | PARTIAL |
| [qncgrv](https://erdosproblemaday.com/submission/qncgrv) | PARTIAL |
| [78fsg2](https://erdosproblemaday.com/submission/78fsg2) | UNVERIFIED |
| [vfmhq3](https://erdosproblemaday.com/submission/vfmhq3) | UNVERIFIED |
| [p439nn](https://erdosproblemaday.com/submission/p439nn) | PARTIAL |
| [96dww8](https://erdosproblemaday.com/submission/96dww8) | PARTIAL |
| [jdydaa](https://erdosproblemaday.com/submission/jdydaa) | PARTIAL |
| [j5hw7v](https://erdosproblemaday.com/submission/j5hw7v) | PARTIAL |

The jdydaa review checked the angular lower bound through the
lattice step and recomputed $0.30436538386589633\ldots$. It
checked the curve exponents but left the central incidence and
monodromy arguments unverified. For j5hw7v the site reproduced
the 48-point example independently by exact arithmetic and tested
the hyperbola identity on further rational inputs. It left the
general product theorem and the transfer to finite sets unverified.
The two reviews concern earlier submissions.

The affine and projective reviews checked finite tests and left the
main arguments unverified. The review of p439nn recomputed the
radial coefficient $0.23127049\ldots$. The review of 96dww8
re-derived the Fourier estimate $0.2710954794\ldots$ and found
no gap in that calculation. Both left the general upper bounds
unverified. They do not address the later nested partitions,
projection kernels or semidefinite relaxation.

The hyperbola review reproduced the constructions with high-precision
numerical checks. Its eight-point verdict concerned the combinatorics.
The path and filter reviews did not check the entire arguments. The
entries below preserve the original receipts and submitted text.

## Consolidated general bounds and Sidon selection · p439nn

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**p439nn** on 21 December 2026 in the queue. The confirmation
email gave the same reference. This is a partial update. The indicated path if published is `/submission/p439nn`.
Signed Fahd Afwallah with permission to publish. The private email
field is omitted. All 89 files matched the public archive at
[the submitted revision](https://github.com/srfahd/erdos-827/tree/3327e378eaacf2cf8d7289fcc4daf258567cedba).
All twelve PDFs were rebuilt byte for byte from the archive and
the seven new checks passed there.

### Submitted text

**Erdős 827 — improved general bounds and a six-point Sidon selection**

Please treat this as one consolidated partial update to cdvk4f and the affine and projective supplements 78fsg2 and vfmhq3. The sharp answer remains open.

Let $n_k$ be the least size forcing a $k$-subset whose unordered triangles have pairwise distinct circumradii in a planar set with no three collinear and no four concyclic. The first PDF proves the bounds

$$
n_k\ll k^{2725/562}(\log(2k))^{(144\kappa-545)/562}, \qquad
\liminf_{k\to\infty}\frac{n_k\log k}{k^2\log\log k}\ge\frac{(6/e)^{3/2}}{8\sqrt\pi}.
$$

Here $\kappa\ge1$ is a fixed logarithmic exponent valid for degree six in Sharir–Zahl, Lemma 3.1. The new upper exponent is about 4.84875. The proof counts slope changes on the critical locus with multiplicity and uses a fractional assignment of paths across successive scales. The fourth link gives the earlier path argument it modifies. The same estimate implies $h(n)\gg n^{562/545}(\log(2n))^{-144\kappa/545}$ for problem 831. The lower-bound order is due to Ranbaixin. Our radial calculation gives an explicit coefficient of 0.23127049... for natural logarithms, using that lattice construction and SamKorsky's parallelogram obstruction.

The second PDF starts with an independent selection result. For any $n$-element subset of a torsion-free abelian group there is a distribution on Sidon subsets with expected size $\gg\sqrt n$ in which each fixed set of $v\le6$ points is contained with probability $O(n^{-v/2})$. We use random affine images of a norm circle in four dimensions over the prime field. Pach and Zakharov previously used a random parabola for up to four prescribed points.

Together with the third PDF this restricts exceptional metrics in the affine-class problem. Over the field of all input coordinates, the metric ratios have joint degree at most four for $n\ge C k^2$ and at most three for $n\ge C_\epsilon k^{95/34+\epsilon}$. For degree four, the two possible conjugate graphs require different arguments. These restrictions do not exclude the standard Euclidean metric on rational sets. The third PDF also gives a field generated by $O(k^2)$ points over which all points of any counterexample have degree at most two.

The README lists the exact reproduction commands. All three new PDFs were rebuilt byte for byte from the linked public revision. The exponent and finite-field tests are exact, the radial quadrature is numerical, and the mathematical arguments do not depend on these tests.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed and wrote the proofs, searched GitHub and the literature, ran exact and numerical checks and conducted adversarial reviews. Fahd Afwallah commissioned the work. No human peer review, formal verification or priority certification is claimed.

### Links submitted

* [bounds.pdf](https://github.com/srfahd/erdos-827/blob/3327e378eaacf2cf8d7289fcc4daf258567cedba/output/pdf/bounds.pdf)
* [sidon.pdf](https://github.com/srfahd/erdos-827/blob/3327e378eaacf2cf8d7289fcc4daf258567cedba/output/pdf/sidon.pdf)
* [fields.pdf](https://github.com/srfahd/erdos-827/blob/3327e378eaacf2cf8d7289fcc4daf258567cedba/output/pdf/fields.pdf)
* [paths.pdf](https://github.com/srfahd/erdos-827/blob/3327e378eaacf2cf8d7289fcc4daf258567cedba/output/pdf/paths.pdf)
* [README.md](https://github.com/srfahd/erdos-827/blob/3327e378eaacf2cf8d7289fcc4daf258567cedba/README.md)
* [experiments](https://github.com/srfahd/erdos-827/tree/3327e378eaacf2cf8d7289fcc4daf258567cedba/experiments)

## Projective images and exceptional degrees · vfmhq3

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**vfmhq3** on 21 December 2026 in the queue. This is a partial supplement
to 78fsg2. The indicated path if published is `/submission/vfmhq3`.
Signed Fahd Afwallah with permission to publish. The private email
field is omitted. All 71 files matched the public archive at
[the submitted revision](https://github.com/srfahd/erdos-827/tree/a3fbf275453c58d7549feec85f7878d059ec741d).
The three latest PDFs were rebuilt byte for byte from the public archive.

### Submitted text

**Erdős 827 — projective images and exceptional degrees**

Please include these two supplements with the affine-class note 78fsg2. They are partial results. The unrestricted Euclidean threshold is still open.

For any fixed set of $n\ge C k^2$ points in the real projective plane with no three collinear, at most $O(k^{20})$ projective transformations up to target similarities give a finite image in general position without a rainbow $k$-subset. A rainbow subset has all its unordered triangle circumradii distinct. The image under the identity has not been ruled out as an exception.

The first supplement uses the inverse circular points in a four-dimensional parameter space. It proves an avoidance lemma on curves with moving line at infinity, using poles of squared radii and residual intersections when a pole cancels. In degree three it uses the real cubic group law. Four proper cuts bound the exceptional parameter count and give an algebraic certificate of degree at most $39366$ over the coordinates of at most 24 input points. Section 6 includes related counts for problem 831.

The second supplement strengthens the affine metric restriction. For $n\ge C k^2$ the two ratios of an exceptional positive metric have joint degree at most six over the field of ALL the input point coordinates. The earlier bound over the field of at most twelve points is still nine. The proof uses the rank-two representation of comparison cubics as symmetric matrices and the geometry of the rank locus in a plane of such matrices.

The first link combines both supplements. The second is the affine lemma they use. From the linked revision, run `uv run --with sympy==1.14.0 python -B experiments/images.py` for exact checks of pullback, residual intersections on a cubic and the matrix identities. The proofs are in the manuscripts.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed and wrote the argument, searched the literature and GitHub, ran exact finite checks and performed adversarial reviews. Fahd Afwallah commissioned the work. No human peer review or formal verification is claimed.

### Links submitted

* [images.pdf](https://github.com/srfahd/erdos-827/blob/a3fbf275453c58d7549feec85f7878d059ec741d/output/pdf/images.pdf)
* [metrics.pdf](https://github.com/srfahd/erdos-827/blob/a3fbf275453c58d7549feec85f7878d059ec741d/output/pdf/metrics.pdf)
* [projective.md](https://github.com/srfahd/erdos-827/blob/a3fbf275453c58d7549feec85f7878d059ec741d/projective.md)
* [degrees.md](https://github.com/srfahd/erdos-827/blob/a3fbf275453c58d7549feec85f7878d059ec741d/degrees.md)
* [images.py](https://github.com/srfahd/erdos-827/blob/a3fbf275453c58d7549feec85f7878d059ec741d/experiments/images.py)

## Distinct circumradii in an affine class · 78fsg2

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**78fsg2** on 21 December 2026 as queued for review. The claim is
partial. The indicated path if published is `/submission/78fsg2`.
Signed Fahd Afwallah with permission to publish. The private email
field is omitted. All 67 files matched the public archive at
[the submitted revision](https://github.com/srfahd/erdos-827/tree/ed73cb5427608e957e97381e09d4bd3130ba6e6e).

### Submitted text

**Erdős 827 — distinct circumradii in an affine class**

This is a partial result with a different hypothesis from the unconditional bound in cdvk4f. It determines the optimal power for a variant allowing finitely many exceptional affine images.

Fix ANY set of $n$ points in the real plane with no three collinear, and vary its invertible affine image up to similarities. Equivalently, vary the positive definite metric $Ax^2+2Bxy+Cy^2$ up to scale, retaining metrics with no four concyclic points. For $n\ge C_0 k^2$ at most $O(k^{10})$ such metrics have no rainbow $k$-subset. Along any projective line of metrics there are at most $O(k^5)$ exceptions. For each exception, $B/A,C/A$ have joint degree at most nine over the field generated by the coordinates of at most twelve of the points. The constants are absolute. The given Euclidean metric might be one of the exceptions, so this does not settle the original problem.

The exponent two for the variant is optimal by Ranbaixin's prior parallelogram construction of order $k^2\log\log k/\log k$, which persists under all affine maps. We claim no novelty for that construction.

The proof selects a subset of order $\sqrt n$ with distinct absolute coordinate gaps while avoiding any prescribed $O(n^2)$ triples. Two independent circle homomorphisms and boxes on half a finite parabola give a uniform triple bound. We apply this separately on each component of the cubic comparison curves in the metric plane. Diagonal pencils use the inscribed angle criterion. On the other components the restriction to one direction line is squarefree. Bézout and deletion then count exceptional metrics. Section 5 also bounds the number of metrics with few distinct circumradii, relevant to #831.

The five-page proof is at the first link. Run `uv run --with sympy==1.14.0 python -B experiments/metrics.py` in the same revision for finite checks of the filter and examples of persistent and transverse equalities. These checks are illustrations, not a proof of the general estimates.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed and wrote the argument, searched the literature and GitHub, ran exact finite checks and performed adversarial reviews. Fahd Afwallah commissioned the work. No human peer review or formal verification is claimed.

### Links submitted

* [metrics.pdf](https://github.com/srfahd/erdos-827/blob/ed73cb5427608e957e97381e09d4bd3130ba6e6e/output/pdf/metrics.pdf)
* [metrics.md](https://github.com/srfahd/erdos-827/blob/ed73cb5427608e957e97381e09d4bd3130ba6e6e/metrics.md)
* [metrics.py](https://github.com/srfahd/erdos-827/blob/ed73cb5427608e957e97381e09d4bd3130ba6e6e/experiments/metrics.py)
* [construction.md](https://github.com/srfahd/erdos-827/blob/ed73cb5427608e957e97381e09d4bd3130ba6e6e/construction.md)

## A power saving for distinct circumradii · cdvk4f

On 21 December 2026 the [form](https://erdosproblemaday.com/submit)
acknowledged **cdvk4f** for problem 827 in the queue, submitted as
a partial revision of hw549x. The site indicated the future path
`/submission/cdvk4f` if published. No verdict is implied.
It was signed Fahd Afwallah, with permission to publish.
The private contact field is omitted. All 64 tracked files at
[the submitted revision](https://github.com/srfahd/erdos-827/tree/cb419e7b723428eaeeff2bb248fb705e72f6d8cc)
matched the public archive byte for byte before submission.

### Submitted text

**Erdős 827 — a power saving for distinct circumradii**

This is a partial update to hw549x. Please treat it as a revision of the upper bound. The sharp order and general extremal configurations remain open.

Let $n_k$ be the least size forcing a rainbow $k$-subset of any planar point set with no three collinear and no four concyclic. Rainbow means that all its unordered triples have distinct circumradii. Put $\gamma=28003/27200$, $A=9\kappa/34$ with $\kappa\ge1$ a fixed admissible exponent in Sharir–Zahl, Lemma 3.1 for degree six. We obtain
$$
n_k=O(K),\qquad K=k^{136000/28003}(\log(2k))^{(A-1)/\gamma}.
$$
The power drops from $34/7$ by $102/196021$. The minimum number of circumradii on $n$ points is $\gg n^\gamma(\log(2n))^{-A}$, also relevant to #831. The exact algorithm of hw549x now costs $\exp(O(K))$ bit operations.

The new step is a simultaneous path lemma. Within two fine planar cells we move the ordered base in one chamber of a seven-variable partition in positions and velocities. Each pivot can use a different instant on the same path. Uniform bands and Bézout handle approximate mean-value witnesses. A finite minimax argument, with polynomial projection of trimmed open chambers, controls the exceptional choices of two endpoint pairs. This saves a factor $S^{-1/18}$ in the near-base sextic comparison estimate for $S=n^{1/400}$.

The first link combines the application (pp. 1–4) and the geometric lemma (pp. 5–9). The application states the inputs from the earlier extension and incidence papers. Run `python3 -B experiments/tangent.py` from the linked revision to check the exponent calculations exactly. This does not certify the geometry.

Two independent supplements to y4dv9r are included for completeness. On nine points on the positive branch of $xy=1$, the maximum multiplicity of one radius is exactly nine. A configuration with no rainbow six-set would have at most 73 distinct radii. See nine.md, with `python3 -B experiments/cover10.py` and `python3 -B experiments/multiplicity.py` for the finite certificates. The file units.md rules out several families with integer powers of a common base as squared abscissae. These statements do not decide the unrestricted nine-point question.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed and wrote the proofs, searched for precedents, ran the rational checks and finite enumerations, and reviewed the drafts adversarially. Fahd Afwallah commissioned the work. No human peer review or Lean verification is claimed.

### Links submitted

* [paths.pdf](https://github.com/srfahd/erdos-827/blob/cb419e7b723428eaeeff2bb248fb705e72f6d8cc/output/pdf/paths.pdf)
* [tangent.md](https://github.com/srfahd/erdos-827/blob/cb419e7b723428eaeeff2bb248fb705e72f6d8cc/tangent.md)
* [paths.md](https://github.com/srfahd/erdos-827/blob/cb419e7b723428eaeeff2bb248fb705e72f6d8cc/paths.md)
* [filter.md](https://github.com/srfahd/erdos-827/blob/cb419e7b723428eaeeff2bb248fb705e72f6d8cc/filter.md)
* [incidences.md](https://github.com/srfahd/erdos-827/blob/cb419e7b723428eaeeff2bb248fb705e72f6d8cc/incidences.md)
* [nine.md](https://github.com/srfahd/erdos-827/blob/cb419e7b723428eaeeff2bb248fb705e72f6d8cc/nine.md)
* [units.md](https://github.com/srfahd/erdos-827/blob/cb419e7b723428eaeeff2bb248fb705e72f6d8cc/units.md)
* [experiments](https://github.com/srfahd/erdos-827/tree/cb419e7b723428eaeeff2bb248fb705e72f6d8cc/experiments)

## Repeated circumradii on a rectangular hyperbola · y4dv9r

On 21 December 2026 the [submission form](https://erdosproblemaday.com/submit)
acknowledged **y4dv9r** as a partial result on problem 827. It reported
that the submission was in the queue. The indicated address if
published is `/submission/y4dv9r`. The paper is separate from the
earlier upper bounds. It was signed Fahd Afwallah with permission
to publish. The private email field is omitted here.

[Submitted PDF](https://github.com/srfahd/erdos-827/blob/2edd21e324fb3ad08271537f555e2605fc0104cf/output/pdf/hyperbola.pdf) · [Submitted proof](https://github.com/srfahd/erdos-827/blob/2edd21e324fb3ad08271537f555e2605fc0104cf/hyperbola.md) · [Frozen experiments](https://github.com/srfahd/erdos-827/tree/2edd21e324fb3ad08271537f555e2605fc0104cf/experiments)

### Submitted text

**Erdős 827 — repeated circumradii on a rectangular hyperbola**

This is a separate lower-bound result from the upper estimates and reconstruction algorithm sent previously. We submit it as partial progress.

Let $n_k$ be the least size forcing a subset of $k$ points with all triangle circumradii distinct in planar general position (no three collinear and no four concyclic). Let $H_k$ be the same threshold restricted to $xy=1$. For every $k\ge5$ we obtain
$$
n_k\ge H_k\ge 1+2\max\left\{\left\lfloor\frac{12(k-1)}7\right\rfloor,\left\lfloor\frac{11(k-2)}6\right\rfloor\right\}.
$$
The bounds for $k=6,7,8,9,10,11$ are respectively $17,21,25,27,31,35$.

There is also a sharp restricted statement. **Eight** is the largest number of points in general position on the positive branch for which one fixed radius occurs at least twice in every six-set. Allowing different six-sets to use different repeated radii remains a separate problem.

The first construction realizes seven prescribed incidence patterns and combines blocks on the same curve. The second keeps ten triangle radii fixed while an auxiliary eleventh triangle varies. Every label moves, so arbitrarily many nearby copies fit in general position with exactly the same marked radius. On the positive branch alone this gives $\lfloor11(k-2)/6\rfloor$ points for $k\ge6$ with two triangles of that radius in every $k$-set. For the upper obstruction in the sharp restricted statement, transform each squared abscissa $x$ to $(1/x-x,x^2+x^{-2}-4R^2/x)$. Triangles of radius $R$ correspond exactly to collinear triples. The last section bounds what independent score equations of several classes can certify on nine labels.

Our starting points are [the earlier twelve-point pattern and sharp curve threshold for five](https://github.com/Atreides-coder/erdos827-hyperbola) and [Ye and Tao, §6](https://doi.org/10.5281/zenodo.25382661) for the hyperbolic cosine formula and implicit function method. The new claims concern the larger systems, the common-radius construction and the obstructions. [Ranbaixin](https://github.com/Ranbaixin/distinct-circumradii-lower-bound) has a stronger asymptotic lower bound in the unrestricted plane.

The six-page paper gives the complete lists and rational centres. From the repository root run python3 -B experiments/witnesses.py, python3 -B experiments/common.py and python3 -B experiments/nine.py with Python 3.10 or later. These require no external packages. The first checks 16,743 label selections. The second checks the derivatives needed for varying the auxiliary equation and the four-sums with unrestricted repetitions. The third checks the combinatorial barrier. The proofs use contraction and the analytic implicit function theorem. Numerical discovery and the earlier GPU scan are documented separately in experiments/SCAN.md.

### AI disclosure

OpenAI Codex (GPT-6) and its subagents derived and wrote the proofs, searched for precedents, ran the CPU and RunPod searches, verified the rational certificates independently and conducted adversarial reviews. Fahd Afwallah commissioned the work. No human peer review or Lean verification of these results is claimed.


## Consolidated update · hw549x

On 21 December 2026 the [form](https://erdosproblemaday.com/submit) acknowledged
**hw549x** for problem 827 in the partial-result category. It confirmed
that this update entered the queue. An external verdict is pending.
The indicated path if published is `/submission/hw549x`.
The signature was Fahd Afwallah. The private contact field is omitted.

[Counting possible extensions](https://github.com/srfahd/erdos-827/blob/2df4eb6e09469ee9b2a1fdc5843906999f32a333/output/pdf/filter.pdf) · [Single exchange](https://github.com/srfahd/erdos-827/blob/2df4eb6e09469ee9b2a1fdc5843906999f32a333/output/pdf/exchange.pdf) · [Frozen source and checks](https://github.com/srfahd/erdos-827/tree/2df4eb6e09469ee9b2a1fdc5843906999f32a333)

### Submitted text

**Erdős 827 — a mixed incidence bound, one-round reconstruction and exact evaluation**

Please treat this as one consolidated update to hu6tkr and e5sruy, with their supporting papers in the same repository. It supersedes the earlier quantitative estimates. The prior correction crediting Ranbaixin for the lower bound is unchanged. The two linked notes contain new arguments.

For planar general position (no three collinear, no four concyclic), let $n_k$ be the least size forcing a $k$-subset with all triangle circumradii distinct. Write $\kappa\ge1$ for any valid logarithmic exponent in Sharir–Zahl Lemma 3.1 for degree six. Put
$$
K=k^{34/7}(\log(2k))^{(9\kappa-34)/35}.
$$

1. We get $n_k=O(K)$, improving the arbitrary power loss in our earlier bound to a fixed logarithmic power. The main exponent is unchanged. For problem 831 the number of radii is at least a constant times $n^{35/34}(\log(2n))^{-9\kappa/34}$.
2. The main new estimate counts pairs of equal-radius triangles $xab,cde$ with five entries in an $n$-point anchor set and $x$ among $q$ candidate pivots. Each pivot separately preserves general position. The pivots need not be jointly in general position. For $n\le q\le n^{1.01}$ the count is $O(n^{169/34}(\log(2n))^{9\kappa/34}(q/n)^{53/68})$. The proof partitions the eight endpoint coordinates after thickening the incidence tests and matches two different radius-list estimates. The upper threshold also uses the known independence bound for linear hypergraphs.
3. Every counterexample can be generated in one round from at most $2(k-1)$ of its own points via intersections of distinct components of explicit curves of degree at most six. For a maximum rainbow set, one replacement per anchor suffices. The choice of a removed anchor when there is an opposite pair on a rectangular hyperbola matters.
4. The mixed estimate yields a recursive degree filter for the exact formula of e5sruy. All coefficients can be found in $\exp(O(K))$ bit operations. The filter uses the minimum six-edge count in smaller subsets computed by the same algorithm. No unknown constant is an algorithm input.

For review, filter.md uses §§1–5 of incidences.md and the line argument of exchange.md. The arithmetic stage uses reconstruction.md. The README lists exact checks, including the negative control for the exchange, agreement with exhaustive enumeration on the projected cube, a separate positive-cutoff test and rational exponent checks. The code uses the original circle tables with the new recursive filter. The full unrestricted tables have not been evaluated.

The estimates leave a large gap to the known lower bound. We claim neither sharp growth nor a new evaluated small threshold. The earlier arithmetic approach by asieke is cited in reconstruction.md. We submit the geometric and algorithmic improvements as partial results for external assessment.

### AI disclosure

OpenAI Codex (GPT-6) and its subagents derived and wrote the arguments, checked sources, conducted adversarial reviews, and ran exact arithmetic and symbolic tests. Fahd Afwallah commissioned the work. No human peer review or Lean verification of this note is claimed.


## Reconstruction paper · e5sruy

On 21 December 2026 the [form](https://erdosproblemaday.com/submit) acknowledged
**e5sruy** for problem 827 in the partial-result category. The site
confirmed the new paper entered the queue. An external verdict is pending.
The indicated address if published is `/submission/e5sruy`. This is a
distinct paper from hu6tkr. The contact address is omitted from this log.

[Reconstruction paper](https://github.com/srfahd/erdos-827/blob/10575dfd138e3586b8f943666eea4c91e7691c92/output/pdf/reconstruction.pdf) · [Frozen source and checks](https://github.com/srfahd/erdos-827/tree/10575dfd138e3586b8f943666eea4c91e7691c92)

### Submitted text

**Erdős #827 — reconstructing counterexamples from their own points**

This is a new structural result, independent of the incidence bounds in hu6tkr. Please link it to that submission if convenient. The priority correction in hu6tkr concerning Ranbaixin's lower bound still stands.

In the original general position (no three collinear, no four concyclic), call a set bad if it contains no $k$-subset whose triangles all have different circumradii. The attached note gives the following results for general $k$.

1. Every bad set is generated by $O(\log k)$ blocks of at most $3k$ of its own points, using one round of circle intersections within each block. This covers all real configurations, including those with incidental equalities. With successive constructions, $\lfloor3(k-1)/2\rfloor$ starting points suffice.
2. A witness base for $x$ is a pair $a,b$ with $R(xab)=R(cde)$ for a triple omitting $x$. For $k-1=4m+s$, $0\le s<4$, the exact maximum number of points with fewer than two witness bases in a bad set is $6m+c_s$ with $(c_0,c_1,c_2,c_3)=(0,1,2,4)$. This is an auxiliary maximum. The proof uses Chvátal–McDiarmid and an explicit sharp six-point example.
3. Sections 3–5 give an exact arithmetic formula for $n_k$ using a common finite list of tables generated from just $O(k\log k)$ real inputs before elimination. For each table $T$ form the hypergraph of geometric violations and rainbow $k$-sets, with independence polynomial $B_T$. Then $n_k=1+\deg(\sum_T B_T)$. The sign-list instructions use only integer or rational arithmetic, including Hermite trace signatures. A weighted enumeration gives bit complexity at most $\exp(n_k\log(Ck^{10}/n_k)+O(k\log^2 k))$, with $n_k$ an output, not an input.
4. For $6\le r=o(n)$ the number of labelled tables indicating which $r$-subsets are rainbow is $n^{(10+o(1))n}$. The construction encodes ten independent anchor choices at each new point. This limits full enumeration, not arbitrary algorithms for the threshold.

I am submitting this conservatively as partial. An earlier [proposal by asieke](https://github.com/lefttosolve2/open-math-agents/pull/261260) already gives a finite arithmetic approach, and computability also follows from general real quantifier elimination. The new claim is the geometric reconstruction, exact exceptional count and resulting reduced formula for the whole sequence. No new evaluated threshold or sharp asymptotic is claimed. I welcome an assessment of what this adds toward the requested determination.

The README gives reproducible exact checks. The code tests individual steps and restricted tables. The full unrestricted list is computationally prohibitive and has not been evaluated for $k\ge4$. Please check in particular the disjointness argument in Section 1, the copies in Section 2, the positive ball margin in Section 5 and the decoding argument in Section 6.

### AI disclosure for the reconstruction paper

OpenAI Codex (GPT-6) and its subagents derived and wrote the arguments, checked sources, conducted adversarial reviews, and ran exact arithmetic and symbolic tests. Fahd Afwallah commissioned the work. No human peer review or Lean verification of this note is claimed.

Submitted as Fahd Afwallah.

---

## Revised submission · hu6tkr

On 21 December 2026 the [form](https://erdosproblemaday.com/submit) acknowledged
**hu6tkr** for problem 827 in the partial-result category. The revision
requests that it replace the original qncgrv, preserved below. The site
confirmed that the revision entered the queue. Consolidation, publication
and the external verdict are pending. The indicated address if published
is `/submission/hu6tkr`. The contact address is omitted from this record.

[Main PDF](https://github.com/srfahd/erdos-827/blob/f94ca0df0fbba73876193ee9d93b56ba9c9ecb4d/output/pdf/circumradii.pdf) · [Curve supplement](https://github.com/srfahd/erdos-827/blob/f94ca0df0fbba73876193ee9d93b56ba9c9ecb4d/output/pdf/curves.pdf) · [Frozen source and checks](https://github.com/srfahd/erdos-827/tree/f94ca0df0fbba73876193ee9d93b56ba9c9ecb4d)

### Revised text

**Correction and stronger partial bounds for Erdős #827. Please supersede qncgrv and treat the two versions as one submission.**

**Priority correction.** The first version missed [Ranbaixin's paper of 16 December 2026](https://github.com/Ranbaixin/distinct-circumradii-lower-bound/blob/5fe4bea576d09f87afb7f7a8319f263b048c546f/PAPER.md). It already gives $n_k\gg k^2\log\log k/\log k$ by the same thin-shell and inward-shift argument. I withdraw any suggestion of novelty for the lower bound. Please credit Ranbaixin for it. The revised note reproduces that argument with different parameters for context. The repository includes a check of that prior paper in PRIOR-ART.md.

**General upper bound.** For planar sets with no three collinear and no four concyclic, let $n_k$ be the least size forcing a $k$-subset whose triangles have pairwise distinct circumradii. The revised note gives, for every $\varepsilon>0$,

$$n_k\ll_\varepsilon k^{34/7+\varepsilon}.$$

This replaces $200/41$ in the first version. The exact threshold and its order remain open. Martínez-Sandoval, Raggi and Roldán-Pensado obtained $O(k^5/\log k)$. The note credits Martínez and Roldán-Pensado for the comparison curves, the Math Not Slop transfer, the proximity literature and related work on #104.

If $T$ triangles among $n$ points have radius on a list of $L$ values, the main estimate is $T^2\ll_\varepsilon n^{169/34+\varepsilon}L$. Taking all radii gives $h(n)\gg_\varepsilon n^{35/34-\varepsilon}$ for #831. Sorting the multiplicities and using random deletion gives the threshold bound.

Please stress-test Sections 1–3. One explicit absolutely irreducible sextic confines proper divisors to a locus of dimension at most seven. A sextic irreducible component fixes the endpoints up to finitely many singular points. Stratifying the coefficient space by real fibre dimension gives families of dimensions at most $8,6,5$ with respective weights $O(1),O(r),O(r^2)$ for a component containing $r$ input points. Sections 4–5 use the same partition of perturbed copies for every pivot, keeping original radii and pivots throughout.

**Separate supplement, fixed degree only.** If the points all lie on an algebraic plane curve of degree at most $D$, the supplement gives a threshold $O_D(k^{10/3})$ and $\Omega_D(n^{3/2})$ radii. It applies the four-variable theorem of Raz, Sharir and de Zeeuw to the radius graph and to comparisons with a fixed pivot. Complex right angles rule out the local additive exception. The five-vertex conflicts need a separate bound. This supplement is independent of the general upper bound.

Both PDFs and the source are linked at the same frozen revision. The README lists six reproducible checks. These are supplementary to the proofs. The adversarial reviews were by AI agents. Neither human peer review nor Lean verification of these claims is implied.

### AI disclosure for the revision

OpenAI Codex (GPT-6) with a 20-agent research team and further independent AI reviewers searched sources, developed and wrote the arguments, checked the prior lower bound, ran exact Python and SymPy tests and challenged the proofs. Fahd Afwallah commissioned the work. No separate human mathematical verification is claimed.

Submitted as Fahd Afwallah.

---

## Original submission · qncgrv

On 21 December 2026 the [submission form](https://erdosproblemaday.com/submit)
acknowledged receipt **qncgrv** for problem 827 in the partial-result category.
The result was queued for review. The site indicated that the public page,
if published, would be at `/submission/qncgrv`. The receipt is not a verdict.
Permission was given to publish the submission, credit and verdict.

The submitted version is [the note](https://github.com/srfahd/erdos-827/blob/b6142a53941eacb659faaff18f3787082e4f748b/output/pdf/circumradii.pdf) and
[the full repository](https://github.com/srfahd/erdos-827/tree/b6142a53941eacb659faaff18f3787082e4f748b) at commit `b6142a5`.
The contact email is omitted here.

**Correction to the original submission.** [Ranbaixin, 16 December 2026](https://github.com/Ranbaixin/distinct-circumradii-lower-bound/blob/5fe4bea576d09f87afb7f7a8319f263b048c546f/PAPER.md) predates this submission
and gives the same lower bound by the same method. The text below is preserved
as sent. Only the upper-bound argument and its consequences are proposed as new.

### Submitted text

**Distinct circumradii in the plane — partial bounds for Erdős #827**

For general position in the original sense (no three collinear, no four concyclic), the attached note gives, for every $\varepsilon>0$ and all sufficiently large $k$,

$$c k^2\frac{\log\log k}{\log k}\le n_k\le C_\varepsilon k^{200/41+\varepsilon}.$$

The exact threshold and even its order remain open.

The key upper-bound claim is that if $T$ triangles among $n$ points have circumradius in an arbitrary list of $L$ radii, then $T^2\ll_\varepsilon n^{199/40+\varepsilon}L$. Taking the full list gives $h(n)\gg_\varepsilon n^{41/40-\varepsilon}$ for #831. Sorting the multiplicities and applying random deletion gives the upper bound for #827.

Please stress-test the multiplicity argument in Sections 1–3. The same irreducible curve can occur in many comparisons $R(abx)=R(cdx)$. Stratifying the coefficients by the dimension of the real fibre of quadruples gives families of dimensions at most 8, 7 and 6 with respective weights $O(1), O(r), O(r^2)$ for a component containing $r$ input points. Sections 4–5 use one partition of perturbed copies of the endpoints, with the original radii and pivots retained throughout.

The independent lower bound uses a thin lattice shell, short shifts and the inward half of the sum pairs in a Sidon energy estimate. The projection and parallelogram obstruction are from SamKorsky's forum post 7019. The note credits Martínez and Roldán-Pensado for the comparison curves, the sunflower bound of Martínez-Sandoval, Raggi and Roldán-Pensado, the Math Not Slop transfer and recent work on #104.

The README gives commands for four reproducible checks. These are supplementary. Neither proof requires computations. The internal reviews were by AI agents. No human peer review, Lean verification or claim of established priority is implied.

### AI disclosure

OpenAI Codex (GPT-6) with 20 subagents conducted the search, developed and wrote both proofs, and ran adversarial reviews, exact Python checks and SymPy tests. Fahd Afwallah commissioned the work. No separate human mathematical verification is claimed.

Submitted as Fahd Afwallah.
