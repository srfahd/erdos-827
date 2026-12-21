# Unidad: nested

## Primer árbitro

**Veredicto:** correct_modulo_minor_fixes (confianza 0.65)

**Teorema auditado:** For every set P of n points in the plane with no three collinear and no four concyclic, writing m_R for the number of (unordered) triangles of P with circumradius R: (i) sum_R m_R^2 <= C log^C(2n) * n^{6-212/205} = n^{1018/205} polylog; (ii) the number of distinct circumradii is h(n) >= n^{212/205}/polylog; (iii) n_k <= k^{1025/212} polylog(k). All three follow from the list estimate (1): for any list of L radii and pivot set X (X=P suffices), the number T_X(L) of ordered triangles x,a,b (x in X, a,b in P) with radius on the list is <~ q n t^{3/4} sqrt(L), t = n^{192/205} q^{-60/205}, q=|X|. (1) in turn rests on: (3) I <~ r^{4/9} w^{17/18} for r pivots and w distinct absolutely irreducible comparison sextics F_abcd (polylog loss); a bound <~ q n^2 for comparisons carried by lower-degree components; and the new 'nested motion' argument (Sections 2-5) which restricts, for each matched quadruple, the admissible pivots to lists of size q/H' (H' up to S=D^{1/3}, D=sqrt t) at the price of (H')^7 labels, giving the extra factor S^{-1/18}=D^{-1/54} over the baseline of incidences.md.

**Resumen:**

I rebuilt the whole argument step by step and found no fatal or major gap. The theorem follows from the note, conditional on the factor classification in incidences.md §2, which I did not audit internally.

- **Exponents.** Every exponent and balance recomputes exactly with fractions, including t = n^{192/205} q^{-60/205}, the saving S^{-1/18} = D^{-1/54}, γ = 212/205 and 5/γ = 1025/212. Within the method S = D^{1/3} is forced by the failed-mass bound (6), so the stated optimum is the method's optimum.
- **Geometric lemmas.** The derivative formula and the quintic G check symbolically and numerically. I re-derived the remaining lemmas by hand, filling in terse steps, and each holds.
- **Genericity.** I found no hidden transversality assumption. Only openness, connectedness, Bézout and compactness are used; generic copies and perturbed parameters serve only to assign cells.
- **Polylog loss.** This is justified. (3) is a one-level partition of perturbed parameter points in R^8 plus Sharir–Zahl Lemma 3.1, the round constants are C^J with J = O(log log n), and the one n^ε (Theorem 1.3) is used with polynomial slack.
- **Citations.** All external statements exist and match, including arXiv:2611.31550 cited by the dependency.

The main weakness is that the smaller-components estimate has zero slack. If any multiplicity in incidences.md §2 were one power of u worse, or the fibre-dimension-0 family had dimension 8 instead of 7, the exponent would exceed 3 and the estimate would fail.

My confidence is moderate because the proof is long and sketch-like in §§4–5.

### Pasos

- **§7 Energy and selection: (1) ⇒ i-th largest multiplicity <~ J/√i ⇒ Σ m_R^2 <~ n^{1018/205}; Cauchy–Schwarz ⇒ h(n) >~ n^{212/205}; random deletion with 4/5/6-vertex conflicts ⇒ n_k <~ k^{1025/212}** — `verified` — J_n = n^{509/205}; conflicts: 3+4p = -177/1025, 4+5p = 7/205, both < 1+p = 212/1025; needs γ/5 < 1/4 and 5B > C. Division by 36 for ordered triples is right.
- **§1 Choice of t, identity (2), small lists L < D by the two-circle rule** — `verified` — Exponent of t is -17/9 - 1/108 = -205/108, giving t = n^{192/205} q^{-60/205}. qnL <= qn t^{3/4} sqrt L for L < D.
- **§2 Hierarchy k_i = 2^{floor(log2(S/P_{i-1})/6)}, J = O(log log D), tree of planar partitions on algebraically independent copies, <~D^2 lost points and <~D^2 leaves of size <~n/D^2** — `verified` — S/64 < Q <= S, R_0 ≍ S^2. Wall loss by the evaluation-determinant argument. C^J is polylog, with a very large exponent.
- **§2 Group count <~ q L D^3 per (pivot, leaf pair, radius, sign): a crossed separator wall meets the product of local chambers at every level, O(d^3) child pairs per level** — `verified` — Uses only connectedness of each local chamber product; intersections of successive chambers need not be connected. Barone–Basu in R^4 with wall degree 6.
- **§2 Cauchy–Schwarz reduction: shared-anchor comparisons O(qn^2), <~N matched pairs, <~W = N^2 quadruples; T <~ qnD^2 + sqrt(qLD^3 · qn^2)** — `verified` — L >= D makes the second term dominate.
- **§6 Incidence bound (3): I <~ r^{4/9} w^{17/18} with polylog loss, via degree-b_0 partition of perturbed parameter points in R^8, open bands |F| < δ, at most 36 full bands per cell, Sharir–Zahl Lemma 3.1 in each cell** — `verified` — Three sums recomputed: r^{2/3}w^{2/3}b_0^2, r b_0^7, w^{3/2}b_0^{-4}. Lower-order terms need 8a > b and 5a > b, true in the stated ranges. The perturbation legitimately removes the n^ε of Sharir–Zahl Thm 1.3 because the family is parametrised by all of R^8.
- **§6 Smaller components cost <~ qn^2: richness cutoff n^{0.287}, families of dimension 7/6/5 with multiplicities O(1)/O(u)/O(u^2), rich-curve form of Sharir–Zahl Thm 1.3, special case s=5, u > n^{0.95}** — `plausible_unverified` — Arithmetic verified (2.9085, 2.903, 2.8975, 2.91, 2.18; gap (85θ-26)/205 >= 59/205 > 0.287). Usage matches incidences.md §2, but that note's internal proof belongs to another audit. Zero slack on the multiplicities and on dimension 7. For X=P lines and circles are trivial by general position.
- **§3 Derivative formula f' = -G/(2(Q_aQ_b)^{3/2}), deg_x G <= 5, G ≠ 0 for nonzero velocity, G_0 = |a-b|^3 G polynomial** — `verified` — Checked numerically against finite differences (relative error 9e-10) and symbolically: degree 5 in x, linear in velocity, velocity-to-coefficient map of rank 4 with minors ±16 s^12 after normalising a=(0,0), b=(s,0). Band wall (4) has degree <= 18 in the 7 variables.
- **§3 Choice of ε: at most 30 pivots on one irreducible sextic lie in the ε-band of any nonzero quintic** — `verified` — Bézout 5·6 = 30 plus compactness over finitely many 31-subsets. ε is configuration-dependent but enters no bound.
- **§3 Orientations; exclusion of quadruples with overlapping horizontal intervals (<~W/D), charged directly by (3)** — `verified` — A vertical line meets <= d+1 chambers per level, so <~D leaves and <~N/D straddling pairs. D^{-17/18} <= D^{-1/54}.
- **§3 Accuracy: mean value theorem along the simultaneous path gives each signed-equality pivot a witness in the closed band; if the wall of x misses the chamber, x is in the band throughout it** — `verified` — Order of choices (ε, c_0, δ_1, copies, tree, tolerance) is non-circular. The case of the path passing through the pivot gives G(x)=0 directly.
- **§3 and last paragraph of §4: cutting a pivot list in R^7 so each chamber meets O(r/h) walls** — `verified` — Guth Thm 0.3, or the note's own sign argument (Guth Thm 1.2 plus Barone–Basu).
- **§4 Projection and shooting: planar obstruction of degree O(k^10) such that two copies in the same strip are joined by a C^1 graph whose lift (u, y, y', clock) stays in one chamber of B, c_1 > 0, duration one, arbitrarily small endpoint error** — `verified` — Degrees: A is O(k^2), projections O(d^2) and O(d^4), vertical cuts O(d^5). I filled in the barrier argument for the clamped field. The cuts at sign changes of (slope root − boundary slope) are necessary and sufficient.
- **§4 Balancing: product of spheres, soft weights, Guth Thm 1.2 gives equal sign-region masses <= a_0/2^s; limit η → 0 gives the failure certificate** — `verified` — Events are open, weights continuous and equivariant, Fourier inversion gives equal masses. Chambers and masses are taken at a late actual choice; only the obstruction comes from the limit.
- **§5 (5): compatible (position node, motion node) pairs at depth i number <= C^i P_i^4** — `verified` — The initial point of an assigned lift lies in one chamber of c_1 A_0 B ≠ 0 in R^4, which determines both children.
- **§5 (6): failed mass at step i is <= C^J N (P'/S)^{1/3}** — `verified` — (P')^4 (Q/P')^2 incidences × k^10 R_0 chambers × n^2/D^4 pairs = N (P')^2 Q k^10/D. Needs k_i^10 = O(R_0) and Q <= S = D^{1/3}. Any exponent below 1/5 in k_i would do.
- **§5 Products of assignments: 8-dim product chambers versus the pulled-back wall, ladder h_i = k_i 2^{-s_i}, mass O(ab 2^{-s_i}), 30 exceptions per round** — `verified` — Barone–Basu in R^8 gives O(h k^7) crossed products for h <= k. Motions at different rounds need not be related, since the conclusion concerns the pivot set of the quadruple. Terminal weights sum to one.
- **§5 Summation: <= C^J (H')^7 labels with <= C^J q/H' pivots, weight <= C^J W E; Hölder gives q^{4/9}W^{17/18}S^{-1/18}2^{-5u/12}(P'/S)^{11/108}; padded weights keep (3) in range** — `verified` — -4/9 + 7/18 = -1/18; 1/18 - 17/36 = -5/12; -1/18 + 17/108 = 11/108. Ranges: W/S^7 >= n^{1.96}, q/S >= n^{0.89}. Concavity makes balanced labels the worst case, so no balance of labels is needed.

### Incidencias

- **I1** [minor; fixable: yes] nested.md §6 'Smaller components' (and §1 item 2)
  - cita: the factor analysis gives finitely many bounded-complexity families of dimensions at most $s=7,6,5$, with respective multiplicities $O(1),O(u),O(u^2)$ at richness in $[u,2u)$
  - descripción: Load-bearing dependency with zero slack, stated differently from its source. The table in incidences.md §2 lists family dimensions 8, 6, 5; the dimension 7 used here for fibre-dimension-0 components of degree <= 5 comes only from a sentence there ('bounds the dimension of the entire relation for degrees 2 through 5 by seven'). Recomputation shows the estimate fails if any input weakens: s=7 with cost u^2 gives 3.1255 (q=n) or 3.1955 (q=n^{1.01}); s=6 with u^3 gives 3.13 or 3.19; s=8 with u gives 3.121 or 3.201; all exceed log_n(qn^2). The usage is consistent with what incidences.md §2 asserts, and its explicit absolutely irreducible witness checks out, but the theorem is only as good as that note.
  - arreglo sugerido: State the exact lemma imported (as filter.md §1 does), noting that dimension 7 is essential, and make the theorem explicitly conditional on it.
- **I2** [minor; fixable: yes] nested.md §6 'Smaller components', first two sentences
  - cita: A line gives no valid comparisons by [the reflection argument] §1. No positive-radius circle occurs by [the circle argument] §1.
  - descripción: For auxiliary pivot sets X ≠ P the proof also depends on exchange.md §1 (lines) and filter.md §1 (circles), which are not among the declared dependencies. For the stated Theorem (X = P) neither is needed: a line carries at most 2 and a circle at most 3 points of P, costing O(W). Later notes that reuse (1) with X ≠ P inherit these dependencies.
  - arreglo sugerido: Say that for X = P these follow from general position, and list exchange.md §1 and filter.md §1 as dependencies of the X ≠ P version only.
- **I3** [cosmetic; fixable: yes] nested.md §4 'Projection and shooting' (shooting paragraph) and §3 'Accuracy'
  - cita: Any solution reaching an interior height at the other end stays strictly inside the smaller strip. At each boundary its velocity relative to the boundary has constant sign for fixed $r$.
  - descripción: Terse rather than wrong. The invariance of the smaller strip is asserted in three sentences; it needs the barrier argument for the height-clamped field (positive relative sign: no first touching; negative: no re-entry; zero: uniqueness), plus the remark that constant index of the boundary slope among the knots gives constant sign for each fixed r. I supplied these and the claim holds. Separately, the constructed motion ends only near the second copy and may be truncated on the right, so 'horizontal length at least Δ/2' should be Δ/2 minus the endpoint tolerance; this is harmless.
  - arreglo sugerido: Write out the barrier argument and replace Δ/2 by Δ/4 after fixing the tolerance below Δ/4.
- **I4** [cosmetic; fixable: yes] nested.md §3 'Cutting the list'
  - cita: This is the partition theorem for hypersurfaces [Guth, Theorem 0.3]
  - descripción: Guth's Theorem 0.3 is stated for k-dimensional varieties in the sense of Solymosi–Tao. The band walls G_0(x)^2 - ε^2||G_0||^2 = 0 are real zero sets of one polynomial of degree <= 18 and may be reducible or of lower real dimension. This does not affect the conclusion, and the note's alternative sign argument at the end of §4 is self-contained, but the hypothesis should be addressed.
  - arreglo sugerido: Rely on the sign argument of §4, or note that each wall is a complex hypersurface so Guth's Theorem 0.2 bound O(h^6) applies.
- **I5** [cosmetic; fixable: yes] nested.md §6, links '#page=14' for Lemma 3.1 and Theorem 1.3
  - cita: The rich-curve form of [Theorem 1.3](https://arxiv.org/pdf/1604.07877#page=14)
  - descripción: Lemma 3.1 of Sharir–Zahl is in §3.3; Theorem 1.3 is stated in §1.1 and precisely in §3.2. The 'rich-curve form' is the note's own corollary, not a statement in the paper. The derivation is correct.
  - arreglo sugerido: Cite by section number and label the rich-curve count as a corollary.

### Citas

- {"ref": "L. Guth, Polynomial partitioning for a set of varieties, arXiv:1410.8871 — Theorem 0.1 (Guth–Katz point partitioning)", "exists": "yes", "matches": "yes", "note": "Full text fetched. Each component of R^n minus Z(P) contains at most C_n D^{-n}|X| points; used as stated."}
- {"ref": "Guth, arXiv:1410.8871 — Theorem 0.3 (partitioning for varieties)", "exists": "yes", "matches": "yes", "note": "Each component meets at most C(d,m,n) D^{k-n}|Γ| varieties. Stated for k-dimensional varieties in the Solymosi–Tao sense; see issue I4. The note also gives its own derivation."}
- {"ref": "Guth, arXiv:1410.8871 — Theorem 1.2 (Borsuk–Ulam variant on a product of spheres S^{2^{j-1}})", "exists": "yes", "matches": "yes", "note": "Continuous f_v with f_v(Fl_j x) = (-1)^{v_j} f_v(x) for all nonzero v have a common zero. The note's Fourier coefficients satisfy exactly this condition."}
- {"ref": "S. Barone, S. Basu, Refined bounds on the number of connected components of sign conditions on a variety, arXiv:1104.0636 — Theorem 1.1", "exists": "yes", "matches": "yes", "note": "Full text fetched. The bound contains max{2d_0, d}^{k'-j}, so the form O(b d^{m-1}) needs b = O(d). The note states this, and it holds at every use (b=6; b=1; b=O(k^10)=O(R_0); b=O(h) with h <= k_i; bounded band degree)."}
- {"ref": "M. Sharir, J. Zahl, Cutting algebraic curves into pseudo-segments and applications, arXiv:1604.07877 — Lemma 3.1 (weak incidence bound)", "exists": "yes", "matches": "yes", "note": "I(P,C) = O_D(m^{2/3}n^{2/3} + n^{3/2} log^{O_D(1)} n + m) for curves of degree <= D with no common components. Applied to distinct absolutely irreducible sextics; the polylog loss is as claimed."}
- {"ref": "Sharir–Zahl, arXiv:1604.07877 — Theorem 1.3, Definition 3.1, §3.4", "exists": "yes", "matches": "yes", "note": "m^{2s/(5s-4)} n^{(5s-6)/(5s-4)+ε} + m^{2/3}n^{2/3} + m + n for an s-dimensional family (variety in coefficient space, reducible allowed). Used only for lower-degree components, with polynomial slack absorbing n^ε."}
- {"ref": "M. Coste, An Introduction to Semialgebraic Geometry, arXiv:2611.31550 — Theorems 3.18, 3.20, 4.1, Corollary 4.2 (cited by the dependency incidences.md §2, not by nested.md)", "exists": "yes", "matches": "yes", "note": "The identifier exists (submitted 23 Nov 2026, 78 pages). Thm 3.18 dimension of images, Thm 3.20 dimension equals that of the Zariski closure, Thm 4.1 Hardt triviality, Cor 4.2 fibre-dimension locus; all as used."}
- {"ref": "L. Martínez, E. Roldán-Pensado, Points defining triangles with distinct circumradii, arXiv:1402.6276", "exists": "yes", "matches": "unknown", "note": "Abstract page only. nested.md does not rely on any statement from it; the comparison polynomial is derived directly."}
- {"ref": "erdosproblems.com/827, erdosproblems.com/831, erdosproblemaday.com/problem/827", "exists": "yes", "matches": "yes", "note": "Definitions of n_k and h(n) agree with the note. Public state on #827: n_k << k^9, improved to k^5."}
- {"ref": "incidences.md §2 (repo, pinned commit 5aa3fe6; identical to HEAD)", "exists": "yes", "matches": "partly", "note": "Internal dependency. The statements used are asserted there, with dimension 7 in the text rather than the table. Its explicit witness sextic checks out. Internal proof not audited here."}
- {"ref": "exchange.md §1 and filter.md §1 (repo)", "exists": "yes", "matches": "yes", "note": "Line and circle components for X ≠ P. Read; arguments are as cited. Not needed for X = P."}

### Depende de

["incidences.md §2: components of degree <= 5 lie in families of dimension <= 7/6/5 by fibre dimension 0/1/>=2, with multiplicities O(1)/O(r)/O(r^2); boundedly many partner bases per base on a component; bounded multiplicity of absolutely irreducible sextics", "Sharir–Zahl arXiv:1604.07877, Lemma 3.1 and Theorem 1.3", "Guth arXiv:1410.8871, Theorems 0.1, 0.3, 1.2", "Barone–Basu arXiv:1104.0636, Theorem 1.1", "exchange.md §1 and filter.md §1, only for auxiliary pivot sets X ≠ P (not needed for the stated Theorem)", "Downstream: SUBMISSION.md and README.md state that triples/cutting/curvature/thresholds and other notes reuse nested.md §§2–5"]

### Cálculos

- All scratch files are under scratch/audit-nested/ (repository untouched; only read-only git log/diff/cat-file were run).

1. Repo check experiments/nested.py, run from the repo root: 'All exponent checks passed. Maximum depth: 1941'. It checks exponent arithmetic only.

2. exponents.py (fractions and sympy): exponent of t in (2) is -205/108; t = n^{192/205} q^{-12/41}; for q=n, log_n t = 132/205, D = 66/205, S = 22/205, W = 556/205; J_n = 509/205; γ = 212/205; 5/γ = 1025/212 = 4.8349; deletion exponents -177/1025 and 7/205 against 212/1025; (3) terms equal v = 4a/9 + 17b/18 with v-(a+7e) = (8a-b)/36 and v-(8e+a/2) = (5a-b)/6; label sum exponents -1/18, -5/12, 11/108; range checks W/S^7 = n^{1.961}, q/S = n^{0.893}, W/D = n^{2.39}; smaller-component exponents 2.9085, 2.903, 2.8975, 2.91; baseline without saving gives 35/34.

3. scripts/check_G.py: G_0 = |a-b|^3 G is a polynomial of degree 5 in x (21 monomials), total degree 8, homogeneous of degree 1 in the velocity; |f| = 1/(2R) to 7.5e-13; f' = -G/(2(Q_aQ_b)^{3/2}) against central differences to 9.4e-10 over 2000 random samples; velocity-to-coefficient map has rank 4 at six random rational bases; minors 16s^12, -16s^13, 16s^14, 32s^13 after normalising; band wall degree <= 18 in the seven lift variables. A first version using sympy.simplify on radicals timed out and was replaced by this polynomial version.

4. scripts/check_dependency.py: the witness of incidences.md §2, H = 25Q_aQ_b(3x+2y-10)^2 - 13Q_cQ_d(4y-3x-1)^2, is irreducible over Q of degree 6; H(20,1) = 0 and H_x(20,1) = 209382888; H and its gradient vanish at a, b, c, d; restriction to line ab is 15625 t^2 (t-1)^2 (18t-5)^2.

5. scripts/extra_checks.py: sensitivity of the smaller-components estimate (figures in issue I1); general S = D^σ gives γ = (70+2σ)/(68+σ), i.e. 35/34 at σ=0, 212/205 at σ=1/3, 24/23 at σ=1; hierarchy gives J = 6, 13, 19, 32, 70 for log2 S = 12, 36, 100, 1000, 10^6 with (6) and k^10 <= S^2 holding at every level.

6. Sources fetched and read: arXiv 1410.8871, 1604.07877, 1104.0636, 2611.31550 (full text), 1402.6276 (abstract), erdosproblems.com/827 and /831, erdosproblemaday.com/problem/827. Git: pinned commit 5aa3fe6 exists and incidences.md, exchange.md, filter.md are unchanged since.

## Segundo árbitro

**Veredicto independiente:** correct_modulo_minor_fixes (confianza 0.7)

**Resumen:**

**Part A.** All five issues raised by the first referee are real, and none is worse than minor. One sub-remark in I3 is wrong: the note's "horizontal length at least Δ/2" is correct, because the copies keep every gap at least 3Δ/4.

**Part B.** I found no fatal or major gap, only two further cosmetic points. The theorem stands, conditional on incidences.md §2.

I re-derived the four riskiest steps from scratch, and all hold:
- **§4:** the projection-and-shooting lemma (barrier argument, obstruction of degree O(k^10)) and the Borsuk–Ulam balancing with its limit certificate.
- **§5:** the compatibility count (5), the failed mass (6), the scale ladder, the label count and the Hölder sum.
- **§3:** the derivative formula (checked symbolically: G_0 has degree 5 in x, is linear in velocity, and the band wall has degree 18), the mean-value witness and the 30-exception rule.
- **§6:** the polylog incidence bound (3) and the smaller-components estimate.

Every exponent recomputes exactly with fractions: t = n^{192/205} q^{-60/205}, γ = 212/205, 5/γ = 1025/212.

Citations fetched and matched:
- Guth, Theorems 0.1, 0.3, 1.2.
- Barone–Basu, Theorem 1.1.
- Sharir–Zahl, Lemma 3.1, Theorem 1.3, Definition 3.1.
- Solymosi–Tao §4.
- arXiv:2611.31550 exists (Coste, submitted 23 Nov 2026); Theorems 3.18, 3.20, 4.1 and Corollary 4.2 are as the dependency cites them.

For incidences.md §2 I spot-checked the statements used (dimension at most 7/6/5, multiplicities O(1)/O(r)/O(r²)), including the explicit witness and the fixed-base and off-curve arguments. I did not audit its proof in full.

Confidence is limited by the length and terseness of §§4–5 and by that dependency. Scratch scripts are in scratch/audit-nested-2/scripts/.

### Veredictos sobre incidencias

- **I1** → confirmed: Real, but presentational rather than an error. I re-read incidences.md §2: its table lists s = 8, 6, 5. The bound 7 for divisors of degree 2 to 5 with finite fibres comes only from the prose ('Finiteness of the divisor choices then bounds the dimension of the entire relation for degrees 2 through 5 by seven', then 'the dimension bound is 7-j'). nested.md uses exactly that (7, 6, 5 with multiplicities O(1), O(u), O(u^2)). Recomputed with fractions: the first-term exponents are 2.8385 / 2.843 / 2.8475 at q = n and 2.9085 / 2.903 / 2.8975 at q = n^1.01, all below log_n(q n^2). With s = 8 and cost u they become 3.121 / 3.201. No other cutoff rescues that case: low richness needs u0 <= n^(59/205), while s = 8 needs u0 >= n^(5/17). So dimension 7 is essential and the theorem is conditional on that note. I also re-derived the multiplicity bounds (fixed-base, off-curve endpoint, projection argument) and re-checked the explicit witness sextic (irreducible over Q, smooth rational point (20,1)).
- **I2** → confirmed: §6 'Smaller components' opens by citing exchange.md §1 (lines) and filter.md §1 (circles); the introduction declares only incidences.md §2. For the stated Theorem (X = P) neither is needed: by general position a line carries at most 2 and a circle at most 3 points of P, so these components cost O(W), which is below q n^2. I read exchange.md §1 and the reflection argument is there as cited. Presentational only; it matters for later notes that reuse (1) with X different from P.
- **I3** → confirmed: The terseness is real and cosmetic. I rebuilt the barrier argument: for fixed r the sign of (field minus boundary slope) is constant along each boundary, because the index of the boundary slope among the knots is constant after the cuts and the field is monotone in r. The clamped field makes an exit irreversible, and sign zero makes the boundary itself a solution, excluded by uniqueness. With the intermediate value theorem in r this proves the lemma. The second half of the issue is a misreading: 'preserving all gaps to within Δ/4' gives copies with gaps at least 3Δ/4, so 'horizontal length at least Δ/2' is correct as written once each endpoint error is below Δ/8. No change to the note is needed there.
- **I4** → confirmed: I fetched Solymosi–Tao (arXiv:1103.2926) §4, the definition Guth's Theorem 0.3 points to: a variety is an irreducible complex algebraic set, and a real variety is its set of real points with the complex dimension. A band wall (4) is the real zero set of one real polynomial of degree at most 18, so it is a union of at most 18 such 6-dimensional varieties; applying the theorem to the components changes only the constant. The note's alternative sign argument at the end of §4 is also valid: I checked the equivariance, the O(h^6) crossing bound from Barone–Basu and the limit step. Cosmetic.
- **I5** → confirmed: From the fetched paper (arXiv:1604.07877): Lemma 3.1 is in §3.3, and Theorem 1.3 is stated in §1.1 and precisely in §3.2. Both statements match what the note uses, including 'no two share a common component' and the log^{O_D(1)} n factor. The rich-curve count is not a statement of the paper. I re-derived it from u·M <= I; the q/u term keeps the bound valid when the other two terms are below one. Cosmetic. I could not confirm or refute the '#page=14' anchor itself because the scrape did not preserve every page break.

### Incidencias nuevas

- **N1** [cosmetic] nested.md §3, display (4) and 'Cutting the list'; §5 'Products of assignments'
  - G_0 = |a-b|^3 G vanishes identically in x on the codimension-two locus a = b of the seven-variable space (checked symbolically), so every band wall (4) contains that locus. Any H with the O(r/h) property must therefore vanish there once h is large, and a product of motion chambers whose positions can coincide is never assigned at a scale h >= 2. The note does not mention this. It is harmless: the O(h k_i^7) bound on products meeting the pulled-back wall is unconditional, so the mass estimate O(ab 2^{-s_i}) is unaffected, and the lifts of relevant quadruples keep |a-b| >= Δ/2.
  - arreglo: Add one sentence noting that all walls share the locus a = b, that Guth's theorem still applies, and that such products are covered by the crossing bound.
- **N2** [cosmetic] nested.md §6 'Smaller components'
  - Sharir–Zahl Definition 3.1 asks for an algebraic variety of dimension exactly s, and the Theorem 1.3 bound is not monotone in s over all ranges. The note applies the rich-curve count to families of dimension 'at most' s. The Zariski closure is in incidences.md §2, but the enlargement to dimension exactly s (union with a fixed projective linear space, allowed by Sharir–Zahl §3.4) is stated only in incidences.md §3, outside the declared dependency. With that padding the count used is valid.
  - arreglo: State that each family is enlarged to dimension exactly s by a union with a fixed linear space before Theorem 1.3 is applied, or cite incidences.md §3 for it.
