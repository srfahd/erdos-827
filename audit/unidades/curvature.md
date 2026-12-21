# Unidad: curvature

## Primer árbitro

**Veredicto:** correct_modulo_minor_fixes (confianza 0.7)

**Teorema auditado:** curvature.md Theorem 1: for every n-point planar set P with no three collinear and no four concyclic, writing m_R for the number of triangles of circumradius R, sum_R m_R^2 <= n^{6-217/209+o(1)}, #{R : m_R>0} >= n^{217/209-o(1)}, and hence n_k <= k^{1045/217+o(1)}. It is derived from Theorem 2: r points and w distinct absolutely irreducible real comparison sextics F_abcd = Q_a Q_b l_cd^2 - Q_c Q_d l_ab^2 determine I <= n^{o(1)} r^{24/55} w^{52/55} incidences whenever n^{0.87} <= r <= n^{1.02} and n^{1.75} <= w <= n^{2.8} (r, w may be upper bounds). Theorem 2 is inserted into the grouping/motion scheme of nested.md with D = ceil(n^{67/209}), W = n^4/D^4, S = D^{1/3}, using the balance n^{24/55} W^{52/55} S^{-3/55} = n^3.

**Resumen:**

I found no error in curvature.md's own deductions, but its theorems are conditional on two unverified notes, so the verdict is "sound given its dependencies", not "established".

**Verified internally**
- The determinant and complex-sector argument gives rank three off O(1) cuts per curve.
- The triple version (3) of the coefficient-partition bound holds once the sketch is filled in.
- Curves on a wall form a family of dimension at most two, which gives (4).
- The jet-space tree accounting with Guth's Theorem 0.3 is correct; cut constants enter only as outside multipliers.
- The optimisation yields r^{24/55} w^{52/55}, with all side conditions holding on the stated window.
- Every exponent in section 4 checks in exact rationals (d = 67/209, balance exactly 3, γ = 217/209, 1045/217).
- The cited theorems (Sharir–Zahl 1.2 and 1.3, Guth 0.1 and 0.3, Barone–Basu 1.1) exist and are applied with their hypotheses met.
- The interface with nested.md is exact: same two insertion points, same ranges, same label structure.

**What the result hinges on**
- **triples.md Theorem 1.** The step that keeps each repeated triple in one leaf is this theorem and nothing else. It is unreviewed, has ineffective constants, and is at least as strong as the k=2 case of Zahl's open Conjecture 5. I read its proof without finding an error but did not certify it.
- **nested.md sections 2–5.** Applying Theorem 2 directly gives only k^{4.837}, worse than nested's own 1025/212; the stated exponent needs the full motion and label machinery.

The smaller-component estimate needs family dimension 7; with the 8 listed in visits.md it would fail (exponent 3.201).

My confidence that the unit is sound given its dependencies is about 0.7; that Theorem 1 is actually established, roughly 0.3.

### Pasos

- **Comparison sextics lie in a complex coefficient variety of dimension <= 8 (image of the 8 anchor coordinates after clearing squared base lengths); each absolutely irreducible sextic arises from O(1) quadruples.** — `verified` — Checked symbolically that all four anchors are singular points of F, so an irreducible sextic has at most 10^4 quadruples. The explicit witness sextic of incidences.md is irreducible over Q and mod 7 and has the smooth rational point (20,1).
- **Section 1, three evaluations: det of (1,p,q) at x1<x2<x3 equals the double integral of p'(u)p'(v) times the integral of b' from u to v; with arg p' and arg b' in sectors of width <= pi/6 the integrand stays in a sector of width <= pi/2, so the determinant is nonzero. O(1) cuts per curve by Bezout.** — `verified` — Identity verified with sympy. p and b are nonconstant by independence of F1,F2,F3 modulo F. The cut sets are real algebraic: zeros and poles, and Im(e^{-i theta} p')=0 for 6 fixed lines. If the image lies in a line, each piece between zeros lies in one ray.
- **Section 1, inequality (3): #arcs <~ w + U K^5 + w^{3/2} K^{-4}, by the visits.md coefficient-partition recursion with codimension-3 triple sections and Sharir-Zahl pseudo-segment cuts at leaves.** — `verified` — Filled in from the sketch. Rank 3 gives a transversal section of local dimension d-3. The projected components meet O(k^{8(d-3)/d}) <= k^5 chambers (Barone-Basu). The product of k over open steps is O(K). There are at most 8 dimension drops with bounded branching. Leaf cuts sum to w^{3/2}K^{-4}. The exceptional-set and projection machinery is that of visits.md section 1 (dependency), read but not audited line by line.
- **Section 2: irreducible curves with a graph interval on the wall H(x,f,f',f'')=0 form a semialgebraic coefficient family of dimension <= 2, uniformly in deg H <= k; hence (4): O_k(w_* + r_*^2) incidences.** — `verified` — Cylindrical cell argument: the first dependent coordinate gives a prescribed function or a first- or second-order ODE in normal form with Nash right-hand side. Uniqueness makes the contact map injective, so the relation has dimension <= 3 with fibres of dimension >= 1. The two-evaluation argument on the 2-dimensional Zariski closure gives O(1) curves per pair of consecutive marks.
- **Section 3: tree of degree-k partitions of second-jet space R^4 by Guth's Theorem 0.3, with half the degree for lifted curves and half for the 2-planes over marks. Child capacities C/k^3 (curves) and C/k^2 (points); O(k^4) chambers; sum of curve counts C^{2i} w k^i; sum of squared point counts C^{3i} r^2.** — `verified` — The lift equations F=0, F_x+sF_y=0, F_xx+2sF_xy+s^2F_yy+tF_y=0 are correct. Capacities are counted on distinct curves and points, so the cut constants C(6,k) and O_k(1) enter only as multipliers outside the product over levels. The loss is C_eps n^eps.
- **Section 3: after O_k(1) cuts per curve per node, two arcs sharing three marked points go to the same child at every node, hence lie in one leaf.** — `plausible_unverified` — This is precisely triples.md Theorem 1. The statement matches and the hypotheses are met (wall curves are discarded first via (4), so remaining pieces lie in open chambers). The proof is audited elsewhere. On reading it (sections 1-6) I found no error, but it is a long nonstandard-analysis argument.
- **Section 3: one planar partition of degree O(T); blocks of three consecutive marks; the sum over leaves of distinct triples is O(r^3/T^4); costs O(wT + rT).** — `verified` — Each uncut piece lies in one planar chamber; O(T^2) chambers with O(r/T^2) points each; each triple serves one leaf by the previous step.
- **Section 3: I <~ wT + r^2 + rT + (r^3/T^4)K^5 + w^{3/2}T^{-1/2}K^{-4}; K^8 = w/T^3 and T^55 = r^24/w^3 give I <~ r^{24/55} w^{52/55}; side conditions hold on the stated window.** — `verified` — Exact rational check. Both mixed terms equal wT. T>=1 iff w<=r^8; K>=1 iff w>=r^{9/8}; r^2<=wT iff 86a<=52b (87.72 <= 91 at the worst corner). The gain over Sharir-Zahl r^{4/9}w^{17/18} is 0.0042 to 0.0065 in the exponent on the window.
- **Section 4: parameters d=67/209 and balance (5).** — `verified` — 24/55 + (52/55)(4-4d) - (3/55)(d/3) = 3 exactly. Direct application without the S factor gives 3.00583.
- **Section 4: grouping by pivot, leaf pair, radius and orientation: <~ n L D^3 groups, <~ n^2 D^2 omitted triangles, shared anchors O(n^3), <~ W matched quadruples.** — `plausible_unverified` — Taken verbatim from nested.md section 2 with the new D. I checked that nothing there uses the old numerical value of D or t. The proof belongs to the nested unit.
- **Section 4: components below degree six via the rich-curve form of Sharir-Zahl Theorem 1.3 with (s,j)=(7,0),(6,1),(5,2) and cutoff u0=n^{59/209}.** — `verified` — The rich-curve form follows correctly from Theorem 1.3. W u0 = n^3. First-term exponents are 1215/418, 55/19 and 1205/418, all < 3; the other terms are <= n^2 and n^3. The classification and dimensions come from incidences.md section 2 (dependency; the dimension-7 claim was spot-checked).
- **Section 4: overlapping-interval quadruples (<~ W/D) handled by (2) directly.** — `verified` — W/D = n^{2.397} lies in the window; the cost exponent is 2.7027 < 3.
- **Section 4: labels from nested.md section 5 (at most C^J (H')^7 labels, C^J n/H' pivots each, total weight C^J W E with E = 2^{-u/2}(P'/S)^{1/6}); padding; Hoelder gives n^{24/55}W^{52/55}S^{-3/55} 2^{-23u/55}(P'/S)^{17/165} <= n^{3+o(1)}.** — `plausible_unverified` — Arithmetic verified: exponents -3/55, 23/55 and 17/165; padded weights >= W/S^7 = n^{1.9697} > n^{1.75}; pivot bound >= n^{0.893} > n^{0.87}. The insertion points and ranges are identical to those of nested.md's own bound (3). The label structure itself (motions, 7-dimensional pivot partition, failed-path bound) is nested.md sections 3-5, not audited here. The gain exists only because there are 7, not 8, partition parameters.
- **Section 4: Cauchy-Schwarz gives T_P(L) <~ n^2 D^{3/2} sqrt(L); energy <= n^{4+3d+o(1)} = n^{6-217/209+o(1)}; distinct radii; random deletion at rate n^{gamma/5-1-eps} gives n_k <= k^{1045/217+o(1)}.** — `verified` — gamma = 2-3d = 217/209. Conflicts on 4, 5 and 6 vertices have exponents below that of np. 5/gamma = 1045/217 = 4.81567.

### Incidencias

- **C1** [minor; fixable: unknown] curvature.md section 3, paragraph beginning 'If a curve lies on the node wall' (lines 246-256); also the statement of Theorem 2
  - cita: Crucially, any two surviving closed arcs sharing three marked points are in the same leaf. They cannot separate at a first node by the three-point theorem.
  - descripción: Dependency risk, not an internal defect. This sentence is the only source of the gain over Sharir-Zahl, and it is exactly triples.md Theorem 1. Nothing in curvature.md proves it independently. Theorem 2 is nevertheless stated unconditionally. That theorem is at least as strong as the k=2 case of Zahl's open Conjecture 5 (arXiv:1807.06580; that derivation is in cutting.md). Combined with the rest of the scheme it would improve Sharir-Zahl's incidence bound for every family dimension s>=7. Its constant C(6,k) comes from an ultraproduct/compactness argument, so the n^{o(1)} in (2) and in Theorem 1 is ineffective. I checked that the statement is used with its hypotheses met (regular graph branches of absolutely irreducible sextics, arbitrary H of degree <= k, cuts per curve per node, wall curves removed beforehand). I read its proof without finding an error but did not certify it.
  - arreglo sugerido: State Theorem 2 and Theorem 1 as conditional on triples.md Theorem 1 until that note is independently verified, and note that the implied constants are ineffective.
- **C2** [cosmetic; fixable: yes] curvature.md section 1, display (3) and 'Recursion and leaves'
  - cita: sends the triple to at most $O_D(k^{8(d-3)/d})=O_D(k^5)$ open children
  - descripción: Inequality (3) is stated without hypotheses (distinct absolutely irreducible curves of one bounded degree, coefficient variety of dimension <= 8, arcs with disjoint interiors, three distinct marks). Its proof is a sketch by reference to the recursion of visits.md section 1. I could fill it in: rank 3 gives a transversal triple hyperplane section of local dimension d-3; Barone-Basu on the generic projection gives O(E^{d-3}) chambers with E = k^{8/d}; dimension 2 falls back to pairs; Sharir-Zahl Theorem 1.2 at leaves. The '=' should be '<=' for d<8. Presentation only.
  - arreglo sugerido: State (3) as a lemma with explicit hypotheses and write out the modified recursion.
- **C3** [cosmetic; fixable: yes] curvature.md section 4, 'Components below degree six'
  - cita: with $(s,j)=(7,0),(6,1),(5,2)$. The bound seven in the first case uses that a proper component makes the sextic reducible.
  - descripción: The estimate is correct with dimension 7, which is justified by incidences.md section 2 (reducible sextics form a proper closed set; I re-verified the explicit irreducible witness). It has no slack against the table in visits.md section 3, which lists (8,0): with s=8 the first-term exponent is 669/209 = 3.201 > 3 and the paragraph would fail. This is a cross-note inconsistency that should be made explicit, not an error here.
  - arreglo sugerido: Cite incidences.md section 2 ('dimension of the relation for degrees 2 through 5 is at most seven') at this point and correct the table in visits.md.
- **C4** [cosmetic; fixable: yes] curvature.md Theorem 2, remark after display (2)
  - cita: The same proof works for a fixed degree and any fixed complex coefficient variety of dimension at most eight.
  - descripción: For families containing curves of lower exact degree, the Bezout steps ('constancy would give a linear relation ... modulo F') need tangent forms of degree at most deg F. This requires restricting the chart to the exact-degree stratum, as cutting.md section 3 does. It is irrelevant for the sextics actually used.
  - arreglo sugerido: Add the exact-degree restriction, or drop the remark.
- **C5** [cosmetic; fixable: yes] curvature.md line 9 (problem link) and experiments/curvature.py
  - cita: ([Erdős 827](https://erdosproblemaday.com/problem/827))
  - descripción: The link goes to a third-party site with user-submitted attempts, not erdosproblems.com/827, whose page records only n_k << k^9 and << k^5. Separately, experiments/curvature.py checks only exponent arithmetic and a toy determinant identity; it gives no evidence for (3), (4) or the separation property.
  - arreglo sugerido: Link erdosproblems.com/827 and describe the script as an arithmetic check only.

### Citas

- {"ref": "Sharir and Zahl, Cutting algebraic curves into pseudo-segments and applications, arXiv:1604.07877, Theorem 1.2", "exists": "yes", "matches": "yes", "note": "Fetched PDF text. n Jordan arcs, each in a curve of degree <= D, with pairwise finite intersections and X total intersections, can be cut into O_D(n + X^{1/2} n^{1/2} log^{O_D(1)} n) arcs pairwise meeting at most once. Used at leaves with X = O(w_j^2); hypotheses met."}
- {"ref": "Sharir and Zahl, arXiv:1604.07877, Theorem 1.3 and Definition 3.1 (rich-curve form)", "exists": "yes", "matches": "yes", "note": "I = O(m^{2s/(5s-4)} n^{(5s-6)/(5s-4)+eps}) + O_D(m^{2/3}n^{2/3}+m+n) for curves in an s-dimensional family (a variety in coefficient space) with no shared components. The rich-curve bound n^s u^{-(5s-4)/2} + n^2 u^{-3} + n/u follows correctly."}
- {"ref": "Guth, Polynomial partitioning for a set of varieties, arXiv:1410.8871, Theorem 0.3 (and Theorem 0.1)", "exists": "yes", "matches": "yes", "note": "Fetched. For k-dimensional varieties in R^n, each defined by <= m equations of degree <= d, there is a nonzero P of degree <= D with each component of the complement meeting <= C(d,m,n) D^{k-n}|Gamma| of them. This gives C/k^3 for lifted curves and C/k^2 for 2-planes in R^4, with the constant independent of the partition degree. Theorem 0.1 is the point version used for the planar partition."}
- {"ref": "Barone and Basu, Refined bounds on the number of connected components of sign conditions on a variety, arXiv:1104.0636, Theorem 1.1 (used through visits.md section 1)", "exists": "yes", "matches": "yes", "note": "Fetched. On a real variety of dimension k' defined in degree <= d0, the sign conditions of one polynomial of degree d have O(d^{k'}) components for fixed k and d0. This is the form needed for the O(k^{8(d-3)/d}) chamber count."}
- {"ref": "Erdos problem 827 link https://erdosproblemaday.com/problem/827", "exists": "yes", "matches": "partly", "note": "The page exists but is a third-party site listing user attempts. The authoritative erdosproblems.com/827 (fetched) records only n_k << k^9 (Martinez and Roldan-Pensado) and << k^5 by random deletion."}
- {"ref": "Coste, An Introduction to Semialgebraic Geometry, arXiv:2611.31550 (cited by the dependencies triples.md and incidences.md, not by curvature.md)", "exists": "yes", "matches": "unknown", "note": "The arXiv abstract page exists (math.AG, submitted 23 Nov 2026, author Michel Coste) and covers cylindrical decomposition and uniform bounds. I did not check the cited theorem numbers."}
- {"ref": "Zahl, Counting higher order tangencies for plane curves, arXiv:1807.06580, Conjecture 5 (cited by cutting.md; context for the dependency)", "exists": "yes", "matches": "yes", "note": "Conjecture 5: n irreducible algebraic curves can be cut into O(n^{(k+2)/(k+1)+eps}) arcs pairwise meeting at most k times. The k=2 case is what triples.md Theorem 1 is claimed to imply (via cutting.md); it is stated as open in the paper."}

### Depende de

["triples.md Theorem 1 (three-point comparison theorem J): the sole source of the separation property in section 3; not verified here", "nested.md sections 2-5: hierarchy, group count n L D^3, motion trees, labels (H')^7 with n/H' pivots and weight W E, overlap count W/D", "nested.md section 6 and incidences.md section 2: bounded multiplicity of irreducible sextics; component families of dimension 7/6/5 with multiplicity O(1), O(u), O(u^2)", "visits.md section 1 (Lemma 2): coefficient-partition recursion reused for inequality (3)", "Sharir-Zahl arXiv:1604.07877 Theorems 1.2 and 1.3", "Guth arXiv:1410.8871 Theorems 0.1 and 0.3", "Barone-Basu arXiv:1104.0636 Theorem 1.1"]

### Cálculos

- All scratch files are in scratch/audit-curvature/. The repository was left untouched (git status clean).

1. Repo script experiments/curvature.py, run from the repo root: exit 0, all assertions pass. It prints T and K exponents at the four corners, component exponents 1215/418, 55/19, 1205/418, gamma 217/209, exponent 1045/217, and 43680 toy determinant checks. It tests arithmetic only.

2. exponents.py (python fractions):
- General-s balance of wT = (r^3/T^4)(w/T^3)^{(s-3)/s} gives T = (r^s/w)^{3/(8s-9)}; for s=8 this is I = r^{24/55} w^{52/55}. For s=6 it coincides with Sharir-Zahl and for s>=7 it is better.
- At the four corners of [0.87,1.02] x [1.75,2.8]: T>=1, K>=1, w>=r, r^2<=wT (86*1.02 = 87.72 <= 52*1.75 = 91), and both mixed terms equal wT. Gain over r^{4/9}w^{17/18} is 0.0042 to 0.0065.
- Section 4: balance exponent exactly 3; direct use of (2) with r=n, w=W gives 3.00583; overlap cost 2.7027; W/S^7 = n^{1.9697}; n/S = n^{0.8931}; Hoelder exponents -3/55, 23/55, 17/165; W u0 = n^3.
- Component exponents: 2.9067, 2.8947, 2.8828 for (7,0), (6,1), (5,2); (8,0) would give 669/209 = 3.2010 > 3.
- gamma = 217/209, 5/gamma = 1045/217 = 4.81567; sampling exponents -0.173, 0.033, 0.2017 against 0.2067 for np (eps = 0.001).
- Without nested's S^{-3/55} saving: d = 67/208, exponent 208/43 = 4.8372, which is worse than 1025/212 = 4.8349.

3. checks.py: sympy confirms the determinant identity for complex polynomial p, q; a Monte-Carlo check of the pi/2-sector nonvanishing; the second-jet equations by differentiating F(x,f(x)).

4. witness.py: the witness of incidences.md, H = 25 Q_a Q_b (3x+2y-10)^2 - 13 Q_c Q_d (4y-3x-1)^2, has total degree 6, is irreducible over Q, H(x,0) is irreducible mod 7, H(20,1) = 0 and H_x(20,1) = 209382888. For generic anchors, F and both partials vanish at a, b, c, d.

5. Sources fetched: arXiv 1604.07877 (PDF text), 1410.8871 (PDF text), 1104.0636 (PDF text), 1807.06580 (PDF text), abstract page of 2611.31550, erdosproblems.com/827, erdosproblemaday.com/problem/827.

## Segundo árbitro

**Veredicto independiente:** correct_modulo_minor_fixes (confianza 0.75)

**Resumen:**

curvature.md's own deductions are correct, but Theorems 1–2 are conditional on unrefereed notes and are not established. Confidence 0.75 covers only the derivation given its dependencies; my credence that Theorem 1 is actually proved is about 0.3.

**Part A.** All five first-referee issues are confirmed, none refuted. Only C1 carries weight, and "minor" understates it: the separation sentence is exactly triples.md Theorem 1, and every gain over Sharir–Zahl comes from it.

**Part B.** I re-derived, and found no error in:
- the determinant/sector argument and the triple inequality (3);
- the wall-family dimension and (4);
- the jet-tree accounting against Guth's Theorem 0.3 as actually stated;
- the optimisation and window conditions;
- the nested.md §2 group count and the §5 label/Hölder interface;
- every exponent in exact rationals (balance exactly 3, γ = 217/209, 1045/217).

Only two cosmetic new issues. The cited sources exist and match: Sharir–Zahl 1.2, 1.3 and Definition 3.1; Guth 0.1 and 0.3; Barone–Basu 1.1; Zahl's Conjecture 5; erdosproblems.com/827. arXiv 2611.31550 exists and is Coste's notes; its theorem numbers were not checked.

**Not settled:**
- **triples.md Theorem 1.** I read §§1–6 and reconstructed the main computations without finding an error, but did not certify it. Per cutting.md it would prove the k=2 case of Zahl's open conjecture.
- **nested.md §§3–5.** Only the interface was checked, not the motion construction. Without it, Theorem 2 alone gives 208/43 ≈ 4.837.

Scripts are in scratch/audit-curvature-2/ (exps.py, checks.py).

### Veredictos sobre incidencias

- **C1** → confirmed: Re-read curvature.md section 3 (lines 246-256). The separation sentence follows from triples.md Theorem 1 by a one-line induction: two arcs sharing three marks sit in the same node; at the first node that would send them to different children, both lie inside pieces of that node's cut, wall curves having been discarded, so the theorem forces the same chamber. Nothing else in the note supports it. It is the only source of the gain: it gives sum_j U_j <= r^3/T^4 where leaf point counts alone give r^3/T^2. Statement and hypotheses match exactly (full regular branches of absolutely irreducible sextics, H the product of the two Guth polynomials of degree <= k, cuts chosen per graph). cutting.md derives from the same theorem the k=2 case of Zahl's Conjecture 5 (stated as open in arXiv:1807.06580, fetched) and Theorem 2 for every family dimension s. My exact comparison confirms the bound equals Sharir-Zahl at s=6 and beats it for every s>=7 on r^{9/8} <= w < r^s. C(D,k) comes from an ultraproduct, so constants are ineffective. I read triples.md sections 1-6 and reconstructed its main computations (type reduction, the two Sturm-type tests, the Euler cases, the final inequality of section 6) without finding an error; I did not certify the transfer arguments. 'Minor' understates this for the status of Theorems 1-2: they are conditional results stated unconditionally.
- **C2** → confirmed: Inequality (3) is stated without hypotheses and proved by reference to visits.md section 1. I rebuilt it: rank three of the three evaluations off O(1) cuts per curve (determinant identity re-verified symbolically, sector bound numerically); triple hyperplane section of local dimension d-3; O(E^{d-3}) chambers with E = k^{8/d}, at most k^5 for d<=8, by Barone-Basu Theorem 1.1 (checked at source); product of k over open steps at most CK; pairs at dimension two; Sharir-Zahl Theorem 1.2 at non-singleton leaves, where distinct uncut arcs have distinct outer pairs. No gap, presentation only. The referee's sub-point about '=' is not an error: O_D(k^{8(d-3)/d}) = O_D(k^5) is ordinary O-notation.
- **C3** → confirmed: Recomputed exactly with cutoff exponent 59/209: (7,0) gives 1215/418 = 2.9067, (6,1) gives 55/19, (5,2) gives 1205/418, all below 3; (8,0) would give 669/209 = 3.2010. Dimension 7 for components of degree 2-5 is what the text of incidences.md section 2 proves (reducible sextics form a proper closed set) and what nested.md section 6 uses. I re-verified the witness: total degree 6, irreducible over Q, H(x,0) irreducible mod 7, H(20,1)=0, H_x(20,1)=209382888. visits.md line 269 and the table in incidences.md list 8 for the finite-fibre class. This is a cross-note inconsistency, not an error in curvature.md.
- **C4** → confirmed: If F has exact degree e below the family degree D, vanishing of F_2 - cF_1 on the curve only gives F | F_2 - cF_1 with a cofactor of degree D-e, so independence modulo F does not yield a nonconstant ratio. cutting.md section 3 restricts to exact-degree strata for this reason. Irrelevant for the exact-degree-six sextics used here.
- **C5** → confirmed: Fetched both pages. erdosproblemaday.com/problem/827 is a third-party board listing submitted attempts. erdosproblems.com/827 records n_k << k^9 (Martinez and Roldan-Pensado) and << k^5 (probabilistic argument in the comments). experiments/curvature.py runs with exit 0 but checks only exponent arithmetic at the four window corners and a toy determinant identity for p = x+ix^2, q = x^2+ix^3; it gives no evidence for (3), (4) or the separation property.

### Incidencias nuevas

- **S1** [cosmetic] curvature.md section 3, paragraph after the three lift equations
  - Guth's Theorem 0.3 (fetched) requires each variety to be k-dimensional and defined by at most m equations of degree at most d, with the constant depending on (d,m,n). At a point of multiplicity >= 3 of F all three displayed equations hold for every (s,t), so their zero set contains a 2-plane and is not a 1-dimensional variety. The note rightly passes to the dominating component but does not say that this component is cut out by boundedly many equations of bounded degree. That is true by standard degree bounds, and the capacity C/k^3 also follows from a direct Bezout count of chamber crossings. Presentation only.
  - arreglo: State that the dominating component has bounded degree and is defined by O(1) equations of O(1) degree before invoking Theorem 0.3.
- **S2** [cosmetic] curvature.md Theorem 2, display (2), and end of section 3
  - The window is inherited from nested.md and n is not quantified in the statement. The proof uses only T>=1 (w <= r^8), K>=1 (w >= r^{9/8}), w >= r and r^2 <= wT (r^86 <= w^52); the window implies all four (tightest corner 87.72 <= 91). Stating the true conditions would make the theorem self-contained and show its scope, which is the general bound of cutting.md section 3.
  - arreglo: State Theorem 2 under r^{9/8} <= w <= r^8 and r^{86} <= w^{52}, with losses (r+w)^{o(1)}.
