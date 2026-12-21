# Erdős Problem a Day submission log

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
