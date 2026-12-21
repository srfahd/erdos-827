# Unidad: cutting

## Primer árbitro

**Veredicto:** correct (confianza 0.88)

**Teorema auditado:** cutting.md, Theorem: Fix D and eps>0. For N distinct absolutely irreducible real plane algebraic curves of degree <= D (real-irreducible curves that split over C have O_D(1) real points and are included trivially), one can remove O_{D,eps}(N^{4/3+eps}) points in total (counted per curve) so that what remains is O_{D,eps}(N^{4/3+eps}) open Jordan arcs, any two distinct ones having at most two common points (distinct points, no multiplicity). Claimed to be the k=2 case of Zahl's Conjecture 5 (arXiv:1807.06580). The proof takes as input triples.md Theorem 1 ("comparison theorem"): for every D,k there is C(D,k) such that for every real H(x,y,s,t) of degree <= k each regular graph branch of a degree-<=D curve can be cut, independently of the other graphs, at <= C(D,k) points so that every piece has its second jet in one connected component of {H != 0} or inside {H=0}, and two pieces with three distinct common points have the same component or both lie in the wall. Section 3 additionally claims, for r points and w curves from an s-dimensional coefficient family (s>=3), I <~ r + w + r^{3/5}w^{4/5} + r^{3s/(8s-9)}w^{(8s-12)/(8s-9)}, which for s=8 is r^{24/55}w^{52/55}.

**Resumen:**

Taking triples.md Theorem 1 as a black box, the deduction in cutting.md is valid; I found no gap in it. The verdict is conditional: the theorem, and hence the claim to prove a case of Zahl's conjecture, is exactly as reliable as triples.md Theorem 1, which I did not audit.

- **Conjecture match.** Zahl's Conjecture 5 reads as the note says, with constants allowed to depend on k and the degree. For k=2 it is this theorem. I found no published proof or counterexample.
- **Wall case (§1).** The quadratic perturbation argument is correct, including even-order contacts. It needs the black box in its strongest form: one piece on the wall and one in an open chamber, at degree 2D, uniformly in H, with cuts chosen per graph.
- **Recursion (§2).** The partition in R^4 matches the cited theorem: O(b^4) chambers, each meeting at most A_D·m/b^3 lifts. The exponent is b^{4-3α}, so α > 4/3, and total cuts are O(N^{4/3+ε}). Vertical tangents, singular points and finite real loci are handled.
- **Consistency.** The first-jet analogue gives N^{3/2+ε}, not N^{1+ε}. That is the known Sharir–Zahl / Agarwal–Aronov–Ezra–Zahl result and sits above the Ω(N^{4/3}) lower bound. At r=w, §3 gives n^{7/5}, as Zahl predicted. I found no conflict with known lower bounds.
- **§3.** The exponent arithmetic is right. The arc-count inequality is proved only by reference to curvature.md and visits.md.

By hand, the comparison statement holds in two model cases (H = t+y with polynomial graphs; linear walls with algebraic solutions). This is plausibility only.

### Pasos

- **S0. Identification with Zahl's Conjecture 5 (k=2), open-arc convention** — `verified` — Fetched arXiv:1807.06580. Conjecture 5: n irreducible algebraic curves in R^2 can be cut into O(n^{(k+2)/(k+1)+eps}) Jordan arcs, each pair meeting at most k times; the paper states that all implicit constants may depend on k and the maximum degree. For k=2 this is the note's theorem. Sharir-Zahl footnote 1 defines Jordan arcs as images of open intervals and a cutting as arcs plus finitely many removed points.
- **S1. Real-irreducible but not absolutely irreducible curves have O_D(1) real points** — `verified` — F = G * conj(G); real zeros lie in Z(G) and Z(conj G), at most (D/2)^2 points by Bezout.
- **S2. Rotation; removal of discriminant and leading-coefficient fibres gives O_D(1) regular open graph branches per curve** — `verified` — O(D^2) exceptional abscissae, at most D points each. Singular points, isolated real points and vertical tangents all lie on removed fibres. Branches of one curve are pairwise disjoint.
- **S3. Second-jet lift is a 1-dimensional semialgebraic set of complexity O_D(1); distinct curves give distinct lifts** — `verified` — Implicit differentiation formulas rechecked. The real variety without the condition F_y != 0 can have extra components over singular points, but the semialgebraic version of the partition theorem applies to the lift itself.
- **S4. Partition in R^4: O(b^4) chambers, each meeting at most A_D*m/b^3 lifts, A_D independent of b** — `verified` — AAEZ Theorem 3.6 (d=4, g=1) and Proposition 2.5 checked at source; the hidden constant depends only on set complexity and dimension. When A_D*m/b^3 < 1 no chamber meets a lift, so all graphs at the node are wall graphs and the node is closed by Section 1.
- **S5. At each node: apply the comparison theorem to the full regular graphs with H the partition polynomial, restrict cuts to incoming pieces, cost O_{D,b}(m)** — `verified` — Correct use of triples.md Theorem 1 as stated: per-graph cuts, uniform in the coefficients of H, conclusion inherited by sub-pieces. Wall pieces force the whole branch onto the wall by analyticity.
- **S6. Section 1 wall lemma: O_{D,b}(1) cuts per wall graph so that pieces from distinct curves share at most two points** — `verified` — Checked each sub-step. (i) A positive definite quadratic q exists with H(j^2(f+q)(x_f)) != 0 for all graphs (open cone minus finitely many proper algebraic sets). (ii) H(j^2(f+eq)(x_f)) is a nonzero polynomial in e, so f+eq and f-eq are off the wall for small e. (iii) y -> y+eq(x) is a triangular automorphism: degree at most 2D, same y-discriminant and leading coefficient, irreducibility kept. (iv) Limits of the at most 3C(2D,b) cut abscissae are removed. (v) A compact hull of three isolated zeros of f-g contains no cut of f+eq, f-eq or g for late e. (vi) Sign-change zeros give one zero for each sign, even-order zeros give two for one sign: at least 6 in total, so at least 3 distinct for one sign. (vii) An off-wall piece and a wall piece then share three points, contradicting the black box. Conditional on the mixed wall/open case of the black box at degree 2D.
- **S7. Tree correctness: no two final pieces from distinct curves share three points** — `verified` — Induction along the tree. Ancestors sharing three points are in the same chamber or both on the wall at every node. They cannot both reach a one-curve node. Finishing together on a wall is excluded by S6. Counts decrease strictly since A_D/b^3 < 1.
- **S8. Counting: sum m_i^alpha <= C*b^4*(A_D*m/b^3)^alpha <= m^alpha/2 for alpha = 4/3+eps and b large; total cuts O_{D,eps}(N^alpha)** — `verified` — Exponent of b is 4-3*alpha = -3*eps (exact rationals). The recursion T(m) <= K*m + sum T(m_i) gives T(N) <= 2K*N^alpha by induction; also checked numerically. Arcs <= initial O_D(N) + cuts.
- **S9. Consistency: does the scheme prove too much?** — `verified` — j-jet scheme lives in R^{j+2} and gives critical exponent (j+2)/(j+1). First jets: 3/2+eps, which is AAEZ Theorem 5.4 and Sharir-Zahl up to N^eps, above the Omega(N^{4/3}) lower bound for circles; N^{1+eps} is impossible since d/(d-1) > 1. Second jets: 4/3, the exponent of Zahl's O(n^{4/3}) bound on second-order tangencies. A second-jet scheme for pseudo-segments would need a two-point comparison in second-jet space, which is false (a convex and a concave arc can meet twice) and is not claimed. Section 3 at r=w gives n^{7/5}, matching Zahl's stated consequence and weaker there than Sharir-Zahl Theorem 1.3. Checked against grid lower-bound constructions for incidences and triple contacts (order N^{5/4} or less): no contradiction.
- **S10. Input: triples.md Theorem 1 (comparison theorem)** — `plausible_unverified` — Not audited here. By hand: (a) for H = t+y and polynomial graphs, positive lobes of f-g have length > pi by Sturm comparison, zeros of f-g lie in O(d) windows of bounded width around real parts of roots of f''+f and g''+g, so O(d^2) per-graph cuts suffice; (b) for linear walls with an algebraic solution basis the statement reduces to convexity of [phi:psi:f] in RP^2. These support plausibility of the statement only, not the proof in triples.md.
- **S11. Section 3 arc-count inequality: #arcs <~ w + U*K^{s-3} + w^{4/3}*K^{-s/3}** — `plausible_unverified` — Proved by reference to curvature.md Section 1 and visits.md Lemma 2 with s in place of 8. The use of the cutting theorem at leaves is correct: an uncut triple occurs at most once per leaf, a cut hits at most 2 selected arcs, leaves partition the curves so the sum of w_j^{4/3} is at most w^{4/3}*K^{-s/3}. Child count k^{s(d-3)/d} <= k^{s-3} since d <= s. The coefficient-partition machinery itself belongs to other units.
- **S12. Section 3 optimisation: T = max{1,(r^3/w)^{1/5},(r^s/w)^{3/(8s-9)}}, K = max{1,(w/T^3)^{1/s}} gives (1); s=8 gives r^{24/55}w^{52/55}; improvement on Sharir-Zahl exactly for s>6 and (5s-12)/(5s-14) < a < s** — `verified` — Recomputed with fractions. The note's choice attains the claimed exponent and no admissible grid point beats it (3718 cases). T <= w follows from r <= w^2 and s >= 3. The comparison with Sharir-Zahl reduces to the sign of (s-6)(s-a) and of a-(5s-12)/(5s-14). The first-jet analogue of the same bookkeeping reproduces Sharir-Zahl's exponents.
- **S13. experiments/cutting.py** — `verified` — Runs and passes. It checks only sign patterns for hand-picked polynomials and exponent identities; it does not test the theorem, and says so.

### Incidencias

- **C1** [minor; fixable: yes] cutting.md, Theorem (lines 5-10) and Section 1, last paragraph
  - cita: One graph has its jet on the wall and the other off it, contradicting the comparison theorem.
  - descripción: The theorem is stated unconditionally but is a corollary of triples.md Theorem 1, used in its strongest form: the mixed case of one piece on the wall and one in an open chamber, for perturbed curves of degree 2D, uniformly in the coefficients of an arbitrary H of degree b(D,eps), with cut sets chosen graph by graph. That input is a non-effective compactness statement, unpublished and not verified in this unit. This is not a gap in the deduction, but the headline claim about Zahl's conjecture is only conditional.
  - arreglo sugerido: State the theorem as conditional on triples.md Theorem 1 and list the features of it that are used (mixed wall/open case, degree 2D, uniformity in H, per-graph cuts).
- **C2** [minor; fixable: probably] cutting.md Section 3, lines 145-165
  - cita: Indeed the rank-three test there is independent of the ambient parameter dimension.
  - descripción: The inequality #arcs <~ w + U K^{s-3} + w^{4/3} K^{-s/3} is justified only by reference to curvature.md Section 1, which in turn refers to visits.md Lemma 2, with 's in place of eight' and 'lower dimensions and exceptions are unchanged'. Bound (1) and the claimed second derivation of r^{24/55} w^{52/55} therefore depend on those notes. The exponent bookkeeping and the use of the cutting theorem at the leaves check out.
  - arreglo sugerido: Give a self-contained statement of the coefficient-partition lemma for triples and general s, or cite it as a numbered lemma with hypotheses.
- **C3** [cosmetic; fixable: yes] cutting.md lines 12-15
  - cita: This is the bounded-degree, $k=2$ case of
  - descripción: Zahl's Conjecture 5 is itself stated with constants depending on k and the maximum degree and with the same n^{(k+2)/(k+1)+eps}, so 'bounded-degree' is no restriction relative to the conjecture. Common points are counted as distinct points, as in the conjecture; final arcs may still be tangent or osculating at a common point. Forcing proper crossings by cutting at tangencies would cost up to O(N^{3/2}), above the stated bound.
  - arreglo sugerido: Say 'the k=2 case' and note that intersections are counted without multiplicity.
- **C4** [cosmetic; fixable: yes] cutting.md Section 2, lines 88-102
  - cita: each meeting at most $A_D m/b^3$ of the lifts
  - descripción: For m < b^3/A_D the partition theorem forces every lift into Z(H), so the node has no children and is closed entirely by the Section 1 cuts. The argument covers this, but the text does not say so, and 'a node with one curve needs no further cuts' is not the only terminal case.
  - arreglo sugerido: Add one sentence on nodes where all graphs lie on the wall.

### Citas

- {"ref": "J. Zahl, Counting higher order tangencies for plane curves, arXiv:1807.06580, Conjecture 5", "exists": "yes", "matches": "yes", "note": "Fetched PDF text. Conjecture 5 is as quoted in the theorem field; constants may depend on k and the maximum degree. The paper adds that the k=2 case would give O(n^{7/5+eps}) incidences for n points and n curves, which agrees with Section 3 at r=w. Theorem 3 there bounds k-th order tangencies by O(n^{(k+2)/(k+1)})."}
- {"ref": "M. Sharir, J. Zahl, Cutting algebraic curves into pseudo-segments and applications, arXiv:1604.07877 (open-arc convention; Theorem 1.3)", "exists": "yes", "matches": "yes", "note": "Footnote 1: Jordan arc is the image of an open interval; a cutting is arcs plus finitely many points. Theorem 1.3 has the exponents m^{2s/(5s-4)} n^{(5s-6)/(5s-4)+eps} as used in Section 3. Appendix A (Lemma A.2) is the first-jet comparison with explicit O_D(E^2) cuts per curve, which the note's scheme parallels."}
- {"ref": "P. Agarwal, B. Aronov, E. Ezra, J. Zahl, An efficient algorithm for generalized polynomial partitioning and its applications, arXiv:1812.10269, Theorem 3.6 and Proposition 2.5", "exists": "yes", "matches": "yes", "note": "Theorem 3.6: for n semialgebraic sets of dimension <= g and bounded complexity in R^d and any D >= 1 there is a nonzero P of degree <= D with each cell of R^d minus Z(P) crossing O(n/D^{d-g}) sets; constant depends only on complexity and d. Proposition 2.5 is Guth's partitioning-tuple form. Their Theorem 5.4 is the first-jet analogue with n^{3/2+eps}."}
- {"ref": "L. Guth, Polynomial partitioning for a set of varieties, arXiv:1410.8871 (cited for point partitioning)", "exists": "yes", "matches": "yes", "note": "Theorem 0.1 on page 1 is the Guth-Katz point partition with at most C_n D^{-n}|X| points per cell; Theorem 0.3 is the variety version. Only the first 4 of 11 pages were fetched."}
- {"ref": "triples.md Theorem 1 (repository, commit f91f038), the comparison theorem", "exists": "yes", "matches": "yes", "note": "Internal, unpublished. The statement used in cutting.md matches the text of triples.md, which is unchanged since the cited commit. Its proof was not audited in this unit."}
- {"ref": "curvature.md Section 1 and Theorem 2; visits.md Lemma 2 (repository)", "exists": "yes", "matches": "partly", "note": "Section 3 of cutting.md invokes the coefficient partition for triples with general s. visits.md Lemma 2 is stated for general s but for endpoint pairs; curvature.md Section 1 treats triples only for s=8. The generalisation is asserted, not written out. The range of curvature.md Theorem 2 lies inside r^{9/8} <= w <= r^8."}
- {"ref": "T. Chan, D. W. Zheng, Cutting circles and parabolas into fewer pseudosegments, arXiv:2612.08300 (context, not cited by the note)", "exists": "yes", "matches": "unknown", "note": "Abstract page fetched: O(n^{13/9+eps}) pseudo-segments for circles or parabolas, submitted 4 Dec 2026. Only k=1 for special families; consistent with the first-jet scheme giving 3/2 and the n^{4/3} lower bound. It does not address Zahl's conjecture for k=2."}
- {"ref": "M. Coste, An Introduction to Semialgebraic Geometry, arXiv:2611.31550 (cited inside triples.md)", "exists": "yes", "matches": "unknown", "note": "Abstract page fetched; the identifier exists (submitted 23 Nov 2026). I did not check that sections 2-4 contain what triples.md uses."}

### Depende de

["triples.md Theorem 1 (comparison theorem): mixed wall/open-chamber case, degree 2D, uniformity in the coefficients of H, per-graph cuts, no effective constant", "curvature.md Section 1 (three evaluations, coefficient recursion for triples) - only for cutting.md Section 3", "visits.md Lemma 2 (coefficient partition for general s) - only for cutting.md Section 3", "Agarwal-Aronov-Ezra-Zahl Theorem 3.6 / Guth Theorem 0.3 (polynomial partitioning for curves in R^4)", "Guth-Katz point partitioning (Guth arXiv:1410.8871 Theorem 0.1) - only for Section 3"]

### Cálculos

- All scratch files are in scratch/audit-cutting/ ; the repository was not modified.

1. Repository script, run from the repo root: experiments/cutting.py exits 0 with "IVT witnesses by number of odd orders [162, 486, 486, 162] total 1296" and "exponent cases 15136 strict comparison tests 14040".

2. scratch/audit-cutting/exponents_check.py (python fractions):
- Critical exponents d/(d-1) for the j-jet scheme: {1: 3/2, 2: 4/3, 3: 5/4, 4: 6/5, 5: 7/6, 6: 8/7}; the exponent of b is exactly -(d-1)*eps.
- Recursion T(N) <= 2K*N^alpha confirmed numerically in the worst case allowed by the partition bounds (A=5, C=7, eps=0.05, b about 1.2e14).
- Section 3: the note's (T,K) attains max(1, a, (3+4a)/5, (3s+(8s-12)a)/(8s-9)) and no admissible point of a 1/48 grid does better, for 3718 pairs (s,a).
- s=8 gives 24/55 and 52/55 on 9/8 <= a <= 8.
- At r=w the exponent is 7/5 for every s, and Sharir-Zahl's (7s-6)/(5s-4) is smaller there.
- The improvement over Sharir-Zahl holds exactly for s>6 and (5s-12)/(5s-14) < a < s.
- The first-jet analogue of the bookkeeping reproduces 2s/(5s-4) and (5s-6)/(5s-4).

3. scratch/audit-cutting/wall_checks.py (sympy, exact):
- 300 random polynomials h with three isolated zeros of multiplicities 1 to 4, random positive definite q, e = 1e-12: Sturm root counts confirm at least 6 zeros of h+eq and h-eq together near the three zeros, at least 3 for one sign.
- Triangular automorphism on four sample curves: degree at most 2D, identical y-discriminant and leading coefficient, irreducibility kept. (One of my own samples, x^3+y^3+1-3xy, was reducible; I replaced it.)
- Explicit wall: all translates of y = x^4-6x^2 have second jets on H = 108 s^2 - (t+12)(t-24)^2, with a node at (s,t) = (0,24), i.e. x-a = +-sqrt(3). Brute force over a in [-4,4] step 0.005 and b in [-30,30] step 0.025: cutting every translate at x-a in {+-1, +-sqrt 3}, or only at +-sqrt 3, leaves no pair of pieces with three common points. Cutting only at the inflection points +-1 fails (a = -3.46, b = 0, roots about -1.814, -1.730, -1.646). This tests the conclusion of Section 1 on one nonlinear wall; it is not a proof.

4. Source checks: fetched and read the papers listed under citations. Extracted texts are in scratch/audit-cutting/src/ . Two literature searches for a proof or refutation of Zahl's Conjecture 5 returned nothing.

5. Read-only git: commit f91f038 cited by cutting.md exists locally; triples.md and curvature.md are unchanged since it.

## Segundo árbitro

**Veredicto independiente:** correct (confianza 0.9)

**Resumen:**

I agree with the first referee: cutting.md is a valid deduction of the N^{4/3+eps} cutting theorem from triples.md Theorem 1 and Guth/AAEZ partitioning. All four reported issues are real and correctly graded for this unit; I found no fatal or major issue.

"Correct" and the confidence of 0.9 refer to the deduction only. The headline, the k=2 case of Zahl's Conjecture 5, stands or falls with triples.md Theorem 1, which this unit takes as input.

Checked from scratch:
- **Section 1 (wall lemma).** The quadratic perturbation, the limit cuts, the six-zero pigeonhole and the use of the mixed wall/open clause at degree 2D all hold.
- **Section 2.** Tree induction, restriction of cuts, termination and the exponent b^{4-3α} are right.
- **Sources.** Zahl's Conjecture 5, Sharir–Zahl footnote 1 and Theorem 1.3, AAEZ Theorem 3.6 and Proposition 2.5, and Guth Theorems 0.1 and 0.3 were fetched and match. arXiv:2611.31550 and 2612.08300 exist.
- **Section 3.** I reconstructed the arc-count inequality from visits.md and curvature.md, and recomputed all exponents exactly.

On triples.md Theorem 1: a full read-through found no error, and the statement covers the features used here. That is not a certification of a long non-effective ultraproduct proof.

Two independent consistency checks:
- For walls depending only on (s,t), I proved the Section 1 conclusion directly and confirmed it on 6000 translates of a quintic.
- For the Euler wall x²t+100xs+10⁴y, explicit cubics on opposite sides share three points at every scale, so the comparison theorem is not vacuous.

Scratch files: scratch/audit-cutting-2/

### Veredictos sobre incidencias

- **C1** → confirmed: Re-read cutting.md lines 16-20 and Section 1. The note itself calls triples.md Theorem 1 'its main input', and the last paragraph of Section 1 needs exactly the mixed clause (a piece of f+-eq in an open chamber and a piece of g on the wall cannot share three points). It is applied to the curves F(x, y-+eq(x)) of degree up to 2D, and in Section 2 to a partition polynomial H of degree b(D,eps) with arbitrary coefficients, with a per-graph cut bound that must not depend on the number of graphs. I checked that the statement of triples.md Theorem 1 and its compactness set-up (H varies with the test list; tests use only the graph's own polynomial and the wall coefficients; 'different labels' includes the wall, giving E_f >= 0 >= E_g with one strict) do cover all of this, so the theorem is used correctly. One nuance: independence of the cut choice across graphs is not actually needed by cutting.md, only the uniform per-graph bound. 'Minor' is the right grade for the deduction; for the headline claim about Zahl's conjecture it is the decisive caveat.
- **C2** → confirmed: The inequality #arcs <~ w + U K^{s-3} + w^{4/3} K^{-s/3} is indeed argued only by reference (cutting.md lines 145-165). I reconstructed it from visits.md Section 1 and curvature.md Section 1: the three-evaluation determinant identity is correct and gives rank three on the tangent space, so a fixed triple lives on components of local dimension d-3; a partition of degree O(k^{s/d}) in the projected R^d sends it to O(k^{s(d-3)/d}) <= O(k^{s-3}) open children because d <= s; dimension-2 nodes terminate via the outer endpoint pair; leaves partition the curves, so the sum of w_j^{4/3} is at most w^{4/3} K^{-s/3}; an uncut triple occurs once per leaf by the Theorem. The bookkeeping is right and the generalisation from s=8 looks routine, but it is not written out, and visits.md Lemma 2 is stated for endpoint pairs only. Bound (1) and the exponents 24/55, 52/55 recomputed exactly.
- **C3** → confirmed: Fetched arXiv:1807.06580. Conjecture 5 reads: n irreducible algebraic curves in R^2 can be cut into O(n^{(k+2)/(k+1)+eps}) Jordan arcs so that each pair of arcs intersect at most k times, and the paper states that all implicit constants may depend on k and on the maximum degree. So 'bounded-degree' is no restriction and the note's theorem is the k=2 case as conjectured, with intersections counted as points. The referee's side remark about N^{3/2} tangency cuts is not needed and I did not verify it. Cosmetic.
- **C4** → confirmed: If A_D m/b^3 < 1, Guth's bound says no chamber meets any lift, so every lift lies in Z(H), every graph at the node is a wall graph, and Section 1 closes the node with O_{D,b}(1) cuts per graph. The argument therefore covers the case; the text only mentions one-curve nodes as terminal. Presentation only, no gap.

### Incidencias nuevas

- **N1** [cosmetic] cutting.md Section 2, lines 88-95
  - AAEZ Theorem 3.6 is worded with 'crosses', which their footnote 3 defines as: A crosses B if A and B intersect and B is not contained in A. Read literally, a lift lying entirely inside one chamber is not counted, so the theorem as cited does not bound the number of lifts meeting a chamber. The bound actually needed is Guth's Theorem 0.3 ('intersects'), or AAEZ Proposition 2.5 with the product of the partitioning tuple. The note's next sentence ('Equivalently use their Proposition 2.5 ...') supplies exactly this, and I checked that route: degree O(2^{k/4}), each strict sign condition meets O(m/b^3) lifts, constant depending only on the complexity. No gap, only an imprecise primary citation.
  - arreglo: Cite Guth, Theorem 0.3 (or AAEZ Proposition 2.5) as the primary source for 'each chamber meets at most A_D m/b^3 lifts'.
- **N2** [cosmetic] experiments/cutting.py, function zeros(); cutting.md Section 1
  - The script tests only the elementary intermediate-value step of Section 1 (products of linear factors, q=1+x^2) and the exponent identities. Nothing tests the conclusion of the wall lemma. A provable special case exists: for walls depending only on (s,t), cutting each wall graph where its jet passes a singular point or an s-critical point of the wall curve gives, by a first-order comparison of p'=tau_i(p), at most two common points per pair of pieces. My script translates.py confirms this on 6000 random translates of x^5-5x^3+4x (maximum 2 with cuts at inflections and nodes; 4 without cuts; 4 with cuts only at critical points).
  - arreglo: Add the translation-family case as a worked example or test, and state that it is the only case of Section 1 verified independently of triples.md.
