# Erdős Problem a Day submission log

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
