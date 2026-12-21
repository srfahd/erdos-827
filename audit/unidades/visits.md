# Unidad: visits

## Primer árbitro

**Veredicto:** correct (confianza 0.85)

**Teorema auditado:** (A) Lemma 2 (endpoint pairs). Fix a degree e, an integer s>=2 and a complex projective variety of bounded degree and dimension <=s in the space of degree-e ternary forms. Let C_1..C_w be distinct real plane curves whose defining forms are real, absolutely irreducible and lie in that variety. Each curve minus O(1) points is a disjoint union of O(1) smooth open x-graphs. Take closed non-degenerate subarcs of these graphs, pairwise interior-disjoint on each curve, whose endpoint sets realise at most U distinct unordered pairs of plane points (over the whole family). Then for every eps>0, every 1<=K<=n^{O(1)} and w<=n^{O(1)}, the number L of arcs satisfies L <= C_eps n^eps (w + U K^{s-2} + w^{3/2} K^{-s/2}).
(B) Estimate (3). If w<=n^{O(1)} distinct curves of such a family each carry >=u marked points of an n-point set P that is partitioned into groups of size <=m, the marks of each curve lying in <=H groups and forming <=A runs along the graphs, and u>=n^{2 delta}A, then w << n/u + u^2 + n^{3 s delta} (n m H^2)^{s/2} u^{-(5s-4)/2}.
(C) Theorem 1 (conditional selection). P = n points, no three collinear, no four concyclic, partitioned into groups of size <=m. If on every real absolutely irreducible non-circular component (degree 2..6) of every comparison curve Q_aQ_b l_cd^2 - Q_cQ_d l_ab^2 = 0 the points of P lie in <=H groups and form <=A runs, with 1<=H<=A<=n and mH^2<=n, then with Z=nmH^2 and v=max{A,(Z^4/n^3)^{1/17}}: sum_R m_R^2 << n^{19/4+eps} v^{3/4}, sum_{x,R} m_{x,R}^2 << n^{15/4+eps} v^{3/4}, #radii >> n^{5/4-eps} v^{-3/4}, alpha(P) >> n^{1/4-eps} v^{-3/20}. Corollary: if sum_R m_R^2 >= n^{1018/205-o(1)} then for every partition with m<=n^{21/50} at least n^{556/205-o(1)} absolutely irreducible comparison sextics have the property that any n^{59/205-c/10} of their points use >n^{567/2050-c} groups or >n^{59/205-c} runs.

**Resumen:**

I found no mathematical gap in this unit. Lemma 2 holds as stated; every step of its compressed proof can be filled in. Theorem 1 follows from it, but only given two results from other notes that I checked for correct use, not for correctness.

- **Tangent-ratio step:** for a smooth parameter point of an irreducible coefficient variety of dimension d≥2 and independent tangent forms F1, F2, absolute irreducibility and equal degree make F1/F2 non-constant on the curve. Bézout then gives O(1) monotone pieces, so all but O(1) interior-disjoint arcs per curve impose two independent conditions.
- **Singular parameters:** the sets ∂P_i/∂z_i=0 do contain every singular point, and the complement is smooth.
- **Recursion:** the Guth–Katz partition, the Barone–Basu crossing bound k^{s(d−2)/d} ≤ k^{s−2}, the bounded-branching descent in dimension and Sharir–Zahl Theorem 1.2 at the leaves combine to give n^ε(w+UK^{s−2}+w^{3/2}K^{−s/2}).
- **Citations:** all three external theorems exist and are quoted with the right hypotheses.
- **Exponents:** all recomputed exactly, including (3), v, 567/2050, 59/205 and 556/205−5.96c.

The bound is not implausibly strong. K=1 is the non-overlapping-lens bound, the one-group case reproduces the Sharir–Zahl exponent (5s−4)/2 and the repository's 169/34, and for lines (3) is tight on grids.

Theorem 1 additionally needs pivots.md Theorem 1 and the incidences.md §2 classification. It is conditional on a hypothesis about every component of every comparison curve, so by itself it improves no unconditional exponent.

The advertised disk example does not need Lemma 2: for H < (n/m)^{3/10} a group-by-group use of Sharir–Zahl Theorem 1.3 gives a smaller cutoff.

### Pasos

- **Setup: each absolutely irreducible component minus O(1) points is a union of O(1) smooth open x-graphs** — `verified` — Cut at real roots of the leading coefficient and the y-discriminant; both are non-zero by irreducibility.
- **Lemma 2(i): for independent tangent forms F1,F2 at a chart point q=[F], F1/F2 is non-constant on F=0** — `verified` — If F1-cF2 vanished on the curve, then F | F1-cF2 with equal degrees, so F1-cF2=mu F; applying the chart functional gives mu=0, contradicting independence.
- **Lemma 2(ii): Re or Im of F1/F2 is strictly monotone on O(1) pieces of the graphs; at most O(1) interior-disjoint arcs touch a cut** — `verified` — The derivative numerator has degree <=5e-2 and is not divisible by F, so Bézout applies. Numerical sanity run on random comparison sextics: 15–25 sign changes over all branches, non-zero determinant on every arc inside a piece.
- **Lemma 2(iii): for every other arc the evaluations at its endpoints have rank 2 on T_qV, so q lies in the (d-2)-dimensional components W_xy of V∩h_x∩h_y, of total degree <=deg V** — `verified` — Implicit function theorem at a smooth point; Bézout inequality for the degree.
- **Separation of singular parameter points via P_i(t,z_i) and the sets where dP_i/dz_i=0** — `verified` — dP_i/dz_i is not identically zero by dominance, and not divisible by the irreducible P_i. Off these sets the P_i have independent differentials, so V is smooth of dimension d there.
- **Partition of the projected real parameter points (Guth–Katz), same V over open cells, wall and exceptional points sent to boundedly many lower-dimensional irreducible children of bounded degree** — `verified` — Degree O(k^{s/d}), at most w_j/k^s points per cell; the wall is proper on V by dominance.
- **Crossing bound: a pair is present in O_D(k^{s(d-2)/d}) <= O_D(k^{s-2}) open children** — `verified` — Barone–Basu Theorem 1.1 applied to the real points of the closure of pi(W_xy): real dimension <=d-2, cut out by real and imaginary parts of equations of degree <=D.
- **Nodes of dimension 0 or 1 and singleton nodes** — `verified` — In dimension 1 there are O(1) base points (Bézout on two curves); every other point lies on <=deg V' curves of the node.
- **Cost bookkeeping: k_d chosen from dimension s downwards, polylogarithmically many schedules, z<=C_delta K, total pair presence <= n^eps U K^{s-2}** — `verified` — No depth-dependent constant: each open step costs k_d^{s-2+delta} against a population drop of k_d^s; at most s drops with bounded branching.
- **Terminal nodes: Sharir–Zahl Theorem 1.2 cuts the O(w_j) graphs into O(w_j^{3/2} polylog) pseudo-segments; each present pair pays once; summed cut cost <= w^{3/2}K^{-s/2} polylog** — `verified` — Two unspoiled arcs with the same endpoints on different curves would give two pseudo-segments meeting twice.
- **Estimate (3): per-group planar partitions of degree b=floor(u/(H n^delta)), at least wu-O(n+w(A+Hb)) arcs, U << n^{2delta} nmH^2/u^2, K=(n^delta sqrt(w)/u)^{2/s}** — `verified` — Algebra recomputed exactly for s=2..12: w^{2/s} << n^{(5/2+2(s-2)/s)delta} Z u^{-3-2(s-2)/s}, hence the exponent (5s-4)/2 with delta-loss (9s/4-2)delta <= 3s delta.
- **§3: w << n/u for u>n^{11/20}; dyadic costs for (s,j)=(8,0),(6,1),(5,2); 1+n^{-3} sum_Q (r_Q-6u_0)_+ << n^{24 delta} log n** — `verified` — Arithmetic verified (47/17 and 95/34 are below 3; u^{3+j} <= n^{11/4}). The classes and multiplicities O(r^j) are quoted correctly from incidences.md §2, which was not audited here.
- **Theorem 1 conclusion via pivots.md Theorem 1 with cutoff 6u_0, V=O(v^{3/4} n^{30 delta/4} log^{1/4})** — `plausible_unverified` — The use matches the statement of pivots.md Theorem 1 (1<=u<=n, B=1+n^{-3} sum (r_Q-u)_+, V=(u^3B)^{1/4}). Its proof belongs to another unit; a quick read of its energy part showed nothing suspicious.
- **Remarks after Theorem 1: A=O(H) for disjoint disks or rectangles; 28 generic centres; thresholds m<=n^{21/50}, H<=n^{567/2050-c}, A<=n^{59/205-c} give v<=n^{59/205-8c/17}** — `verified` — (4(1+21/50+2·567/2050)-3)/17 = 59/205 exactly; 19/4+(3/4)(59/205)=1018/205; 1/4-(3/20)(59/205)=212/1025.
- **Corollary 'What must happen near the general bound'** — `plausible_unverified` — Exponent 556/205-5.96c and the hypotheses of (3) (u>=n^{2delta}A, eta=c/100<=1e-4) verified. It relies on pivots.md Theorem 2, which rests on nested.md and was not audited here.

### Incidencias

- **V1** [cosmetic; fixable: yes] visits.md §1, paragraph 'Recursion'
  - cita: Each surviving pair is present in at most $O_D(k^{s(d-2)/d})=O_D(k^{s-2})$ open children.
  - descripción: The '=' is an inequality (valid because d<=s). The notions 'surviving pair' and 'present' that carry the whole cost count are never defined. Filled in: a pair is present at a node if some curve of the node has a not-yet-charged arc with that endpoint pair; presence is inherited from parent to child, multiplies by at most C_D k^{s(d-2)/d} over open children (all such curves lie in the (d-2)-dimensional part W_xy of V∩h_x∩h_y) and by a bounded constant over wall/exceptional children.
  - arreglo sugerido: Write '<=' and define the set of pairs present at a node explicitly, stating the inductive inequality.
- **V2** [cosmetic; fixable: yes] visits.md §1, 'Recursion' and 'Costs'
  - cita: Apply the two-evaluation argument to the remaining curves, charging $O(1)$ arcs per curve.
  - descripción: The charge is incurred once per node variety (tangent vectors must be re-chosen in T_qV' after every dimension drop, because rank 2 on T_qV does not give rank 2 on T_qV'). The total is O(s) arcs per curve, or O(log w) if the vectors are re-chosen at every open step. Either way it is absorbed in n^eps w, but the text does not say so.
  - arreglo sugerido: State that the tangent pair is kept along open steps (same V) and re-chosen after each of the <=s drops.
- **V3** [cosmetic; fixable: yes] visits.md, paragraph after Theorem 1
  - cita: This covers the small generic disks in §5 of the [chord note]
  - descripción: True, but this showcased case is not an application of Lemma 2. Each curve has >=u/H points in one group, so summing Sharir–Zahl Theorem 1.3 over groups gives w_u << n m^{s-1+eps}(H/u)^{(5s-4)/2}+nm(H/u)^3+nH/u, i.e. cutoff max{O(H),(m^7H^18/n^2)^{1/17}}. That is smaller than the note's (n m^4 H^8)^{1/17} whenever H<(n/m)^{3/10}; for m=n^{0.42}, H<=27 it is n^{0.055} versus n^{0.158}. Lemma 2 adds content only for (n/m)^{3/10}<H<(n/m)^{1/2}. In that example all radii may be distinct anyway.
  - arreglo sugerido: Mention the trivial per-group bound and state the range of H in which Theorem 1 is actually stronger.
- **V4** [cosmetic; fixable: yes] experiments/visits.py
  - cita: None
  - descripción: The script checks only exponent arithmetic, a 2-parameter parabola toy example of rank loss, and a 28x28 determinant test on 30 points. It gives no evidence for Lemma 2 or (3) in the relevant dimensions; the proof rests entirely on the written argument.
  - arreglo sugerido: Describe the script as arithmetic and illustration only.

### Citas

- {"ref": "Sharir–Zahl, Cutting algebraic curves into pseudo-segments and applications, arXiv:1604.07877, Theorem 1.2", "exists": "yes", "matches": "yes", "note": "Read at the source. Theorem 1.2: n Jordan arcs (homeomorphic images of open intervals, possibly unbounded) in curves of degree <=D with pairwise finite intersections can be cut into O_D(n+X^{1/2}n^{1/2}log^{O_D(1)}n) arcs meeting pairwise at most once. A cutting removes finitely many points per arc (§2.2). This is exactly how the note uses it, with X=O(w_j^2)."}
- {"ref": "Guth, Polynomial partitioning for a set of varieties, arXiv:1410.8871, Theorem 0.1", "exists": "yes", "matches": "yes", "note": "Theorem 0.1 there is the Guth–Katz point-partitioning theorem, restated and attributed to [GK, Thm 4.1]: a polynomial of degree <=D with <=C_n D^{-n}|X| points per component of the complement. Hypotheses are met (finite point set in R^d)."}
- {"ref": "Barone–Basu, Refined bounds on the number of connected components of sign conditions on a variety, arXiv:1104.0636, Theorem 1.1", "exists": "yes", "matches": "yes", "note": "The bound sum_{j<=k'} 4^j C(s+1,j)(C(k+1,k-k'+j+1)(2d_0)^{k-k'} d^j max{2d_0,d}^{k'-j}+2(k-j+1)) for a real variety of real dimension k' defined in degree <=d_0. Used with one polynomial of degree O(k^{s/d}) and k'<=d-2; no condition 2d_0<=d is needed."}
- {"ref": "erdosproblemaday.com/problem/827 (link given in the note) and erdosproblems.com/827", "exists": "yes", "matches": "yes", "note": "Both pages exist. The official page records n_k << k^9 (Martínez–Roldán-Pensado) and n_k << k^5 (comment by FlaredRain). The note makes no unconditional claim that conflicts with this."}
- {"ref": "pivots.md Theorem 1 and Theorem 2 (repository)", "exists": "yes", "matches": "yes", "note": "Statements used exactly as written. The commit linked from visits.md (ddc9afd) is identical to the working tree for pivots.md, incidences.md, nested.md and chords.md. Proofs not audited here."}
- {"ref": "incidences.md §2, table of classes (s, multiplicity) = (8,O(1)), (6,O(r)), (5,O(r^2)) (repository)", "exists": "yes", "matches": "yes", "note": "Quoted correctly as (s,j)=(8,0),(6,1),(5,2). Proof not audited here."}
- {"ref": "Coste, arXiv:2611.31550 and arXiv:2611.32426 (cited by incidences.md and chords.md, not by visits.md)", "exists": "yes", "matches": "unknown", "note": "Both abstract pages load: 'An Introduction to Semialgebraic Geometry' (23 Nov 2026) and 'An Introduction to O-minimal Geometry' (24 Nov 2026), by Michel Coste. The theorem numbers used by the other notes were not checked in this unit."}

### Depende de

["pivots.md Theorem 1 (excess above a cutoff: E << n^{19/4}V, alpha(P) >> n^{1/4}(log n/V)^{1/5}) — needed for Theorem 1", "incidences.md §1–§2 (comparison polynomial non-zero; coefficient classes of dimension 8/6/5 with multiplicities O(1)/O(r)/O(r^2), which in turn cite Coste arXiv:2611.31550) — needed for Theorem 1", "pivots.md Theorem 2 (necessary configuration, itself built on nested.md §§2–6) — needed only for the corollary 'What must happen near the general bound'", "nested.md main theorem (exponents 1018/205, 212/1025, rho=59/205) — used only as the benchmark Theorem 1 is compared with", "chords.md §5 (clustered example with n^{0.58} disks of n^{0.42} points) — used only in an illustrative remark"]

### Cálculos

- 1. Ran the repository script read-only from the repo root with `python -B experiments/visits.py`. All assertions pass. Output: 'critical H exponent 567/2050 for m exponent 21/50'; 'parabolas 2064 discarded arcs 2064 surviving pairs 41280'; '30 disk centers, 435 nonsingular minors modulo 1000000007'. `git status` afterwards is clean and no __pycache__ was created.
2. scratch/audit-visits/exponents.py: independent exact (fractions) re-derivation, all checks OK.
   - (2) to (3) for s=2..12: w^{3/2}K^{-s/2} = w u n^{-delta}; w-exponent 2/s; delta-coefficient 5/2+2(s-2)/s; final u-exponent -(5s-4)/2; delta-loss (9s/4-2) <= 3s.
   - §3 inequalities for (8,0), (6,1), (5,2): values 3, 47/17, 95/34 at Z=n^2; closed forms n^{33/17}Z^{7/17} and n^{45/34}Z^{25/34}.
   - 1018/205, 813/205, 212/205, 212/1025; (4(1+21/50+2·567/2050)-3)/17 = 59/205; mH^2 exponent 399/410 < 1.
   - One-group case gives v=n^{5/17} and 169/34, matching incidences.md.
   - Corollary exponent 556/205 - (149/25)c.
3. scratch/audit-visits/tangent_ratio.py (sympy exact plus mpmath): at 5 random rational quadruples the matrix [F | dF/d(a,b,c,d)] has exact rank 9, so the comparison-sextic family has projective dimension 8 there. For two random tangent forms the ratio F1/F2 along the real branches has 15–25 monotonicity changes (Bézout bound 168). Of roughly 300–400 test arcs per curve, 9–14 touch a cut; every other arc has non-zero 2x2 evaluation determinant.
4. Hand checks of the bound against known results. K=1 gives L << U + w^{3/2} polylog, the non-overlapping-lens bound. For circles with U=m^2 it is weaker than the m^{6/11}w^{9/11} incidence bound. For circles through triples of points in general position it is tight up to constants. For lines (s=2), (3) reads w << n/u+u^2+nmH^2/u^3 and is attained by rich lines in a grid cut into blocks.
5. Fetched and read the abstract pages and HTML full texts of arXiv:1604.07877, 1410.8871 and 1104.0636; the abstract pages of arXiv:2611.31550 and 2611.32426; erdosproblems.com/827; and erdosproblemaday.com/problem/827.

## Segundo árbitro

**Veredicto independiente:** correct (confianza 0.87)

**Resumen:**

I agree with the first referee: I found no mathematical gap in this unit. All four of their issues are real and cosmetic, and I have no new ones.

- **Lemma 2:** re-derived from scratch. A rank-deficient endpoint pair forces a critical point or pole of F1/F2 inside the arc. So each curve loses O(1) arcs, and every surviving pair confines the curve to the (d−2)-dimensional part of V∩h_x∩h_y. The recursion closes once "pair present at a node" is defined; constants do not grow with depth.
- **Estimate (3):** follows from (2). It is tight for lines on block grids and gives the Sharir–Zahl exponent for a single group.
- **Theorem 1:** follows from (3), pivots.md Theorem 1 and the incidences.md §2 table. I re-derived the energy part of pivots Theorem 1 and confirmed the irreducibility witness behind the table. The table's multiplicities and pivots Theorem 2 (corollary only) belong to other units.
- **Citations:** Sharir–Zahl 1.2 and Guth 0.1 match at the source; Barone–Basu 1.1 matches its abstract and a paraphrased reading. arXiv 2611.31550 and 2611.32426 exist (Coste lecture notes) but are not cited by visits.md.
- **Computation:** all exponents recomputed exactly. On two random comparison sextics the tangent rank is 9, cuts are finite, and the ratio is monotone on every piece once graphs are cut at node abscissae, as the note prescribes.

Theorem 1 is conditional on its H and A hypothesis and yields no unconditional exponent.

Scripts: scratch/audit-visits-2/exponents2.py and scratch/audit-visits-2/tangent2.py

### Veredictos sobre incidencias

- **V1** → confirmed: Real, and cosmetic. In visits.md §1 'Recursion' (lines 156-157) the terms 'surviving pair' and 'present' are used but never defined; the only other use is in the terminal-node paragraph. The '=' is the usual one-way O-notation and is true because d<=s gives s(d-2)/d <= s-2. I rebuilt the invariant independently. Let Pi(nu) be the endpoint pairs of not-yet-discarded arcs of curves at node nu. Then Pi(child) is contained in Pi(parent). Every curve in an open child has had the two-evaluation discard applied with respect to the same V, so for a pair {x,y} it lies in the (d-2)-dimensional part of V∩h_x∩h_y. The projected real points of that part meet at most C_D k^{s(d-2)/d} cells, with C_D independent of k (Barone-Basu Theorem 1.1). Wall and exceptional children multiply the count by a bounded factor, at most s times per path. With this definition the cost paragraph is correct. No mathematical defect.
- **V2** → confirmed: Real, and cosmetic. The sentence (lines 143-144) sits inside the per-node procedure and does not say how often a curve is charged. Rank two on T_qV does not restrict to rank two on T_qV' for a wall or exceptional child V' inside V, so the discard has to be repeated after each dimension drop. It need not be repeated along open steps, where V is unchanged. That is at most s+1 charges of O(1) per curve, or O(log w) if repeated at every node. Either is absorbed in n^eps w.
- **V3** → confirmed: Real, and cosmetic. Recomputed independently. A curve with u points in at most H groups has at least u/H in one group, and Sharir-Zahl Theorem 1.3 per group gives w_u << n m^{s-1+eps}(H/u)^{(5s-4)/2} + nm(H/u)^3 + nH/u. For s=8 the cutoff is (m^7 H^18/n^2)^{1/17}. Its ratio to the note's (n m^4 H^8)^{1/17} is (m^3 H^10/n^3)^{1/17}, which is below one exactly when H < (n/m)^{3/10}. I checked that the classes (6,1) and (5,2) also cost at most n^3 at that cutoff in this regime. For m = n^{0.42} and H = O(1) the exponents are 47/850 (about 0.055) against 67/425 (about 0.158). The run hypothesis is not needed there. The note's sentence about the disk example is true, so only the framing is affected.
- **V4** → confirmed: Real, and cosmetic. I read and ran experiments/visits.py with python -B from the repo root; all assertions pass and git status is clean afterwards. It checks fraction identities, a two-parameter parabola family with one rank-deficient arc per curve, and non-singularity mod p of 435 28x28 evaluation minors for 30 random centres. Nothing in it tests Lemma 2 or (3) in parameter dimension above two.

### Incidencias nuevas

