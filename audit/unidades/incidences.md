# Unidad: incidences

## Primer árbitro

**Veredicto:** correct (confianza 0.85)

**Teorema auditado:** Let P be n points in the real plane, no three collinear and no four concyclic. For any list of L >= 1 distinct positive numbers let T be the number of unordered triples of P whose circumradius is on the list. Then for every eps > 0, T^2 <<_eps n^{169/34+eps} L, with the constant independent of the list. Consequences: (i) the number h_P of distinct circumradii satisfies h_P >>_eps n^{35/34-eps}; (ii) if m_1 >= m_2 >= ... are the multiplicities of the radii, sum m_i^2 <<_eps n^{169/34+eps} log n; (iii) by random deletion, n_k <<_eta k^{34/7+eta} for every eta > 0. Key intermediate claim (Section 3, 'weighted estimate'): for any C n^{46/17} ordered quadruples (a,b,c,d) of distinct points of P, the total number of pairs (x, quadruple) with x in P on the comparison sextic F_{abcd} = Q_a Q_b l_cd^2 - Q_c Q_d l_ab^2 is O_{C,eps}(n^{3+eps}).

**Resumen:**

I could not break this unit. Every step of incidences.md checks out, and all five external citations exist and say what the note uses. The proofs of the cited theorems (Sharir–Zahl, Barone–Basu, Guth–Katz, Hardt) were not re-derived; only their statements and hypotheses were checked at source.

- **Section 2:** the dimension and multiplicity table (family dimension 8/6/5 against multiplicity O(1)/O(r)/O(r^2)) is correctly derived. The step that loses a parameter needs the generic sextic to be absolutely irreducible; I recomputed the witness independently and it holds. Without it the estimate fails (exponents 103/34 and 52/17 exceed 3).
- **Consistency of the table:** two explicit families sit exactly on its boundary. Rectangular hyperbolas form a 4-dimensional family with 2-dimensional fibres and about r^2 quadruples. Isoptic cubics (which occur when |ab| = |cd|) form a 6-dimensional family with 1-dimensional fibres; numerically they carry exactly 2r quadruples.
- **Section 3:** Sharir–Zahl Theorem 1.3 and Definition 3.1 are quoted accurately, including that reducible parameter varieties are allowed. The 3x3 exponent table reproduces exactly.
- **Sections 4–5:** the perturbed-copies trick is legitimate, because only open sign conditions and cell membership use the copies. The group count O(t^2 + L t^{3/2}) follows from Barone–Basu, and the Cauchy–Schwarz step is sound.
- **Section 6:** the deletion arithmetic is right.
- **arXiv:2611.31550:** it exists (Coste's notes, posted 23 Nov 2026) and the theorem numbers match.

The theorem beats the trivial bounds only for n^{33/34} < L < n^{35/34}, and no known construction comes near contradicting it. The only issues are cosmetic. This unit does not depend on any other note in the repository.

Scratch scripts are in scratch/audit-incidences/work/ and the fetched sources in scratch/audit-incidences/sources/.

### Pasos

- **S1 (Sec. 1) Radius formula 4R(abX)^2 = Q_a Q_b / l_ab^2 and comparison sextic F; restriction F|_ab = |a-b|^4 s^2 t^2 (s l_cd(a)+t l_cd(b))^2 with three distinct double roots a, b, p** — `verified` — Proved by hand (X - aT = t(b-a) on the line) and checked exactly on 200 random integer quadruples, including the degree-drop case where the degree-6 form is T times the homogenization.
- **S2 (Sec. 2) 'An endpoint on each line': an absolutely irreducible component of degree 2..6 contains at least one of a,b and at least one of c,d** — `verified` — If G(a), G(b) are nonzero then G^h|_ab is a power of the linear form at p, so deg G = 2 and the conic is tangent to ab at p. mult_p F = 2 exactly, the conic is smooth at p, so the cofactor vanishes at p and F|_ab would have order >= 3 at p, a contradiction. Works at infinity too. p differs from a, b by no-three-collinear.
- **S3 (Sec. 2) Isotropic coordinates: F(c,w) = C (w-abar)(w-bbar)(w-cbar)^2 with C nonzero; bidegree m >= 2 for non-circles; exceptional set E; a fixed base has O(1) partners** — `verified` — Hand proof (Q_c(c,w) = 0; l_cd(c,w) is a nonzero constant times (w-cbar)) plus exact check on 200 random quadruples at z=c and z=d for both bases. For c outside E, G(c,w) has m >= 2 distinct roots among {abar,bbar,cbar}. G(z,abar) is not identically zero since G has no line factor. |E| is bounded by degrees only.
- **S4 (Sec. 2) Quadruples with an endpoint off Gamma contribute O(r); all quadruples O(r^2)** — `verified` — Case c in E: O(1) x r x O(1). Case c not in E: m = 2 and G(c,abar) = G(c,bbar) = 0, giving r x m x m x O(1). Symmetric in the two bases.
- **S5 (Sec. 2) Relation {([G], quadruple): G | F} is semialgebraic of dimension <= 8; for absolutely irreducible G of degree 6 the fibre B_G is finite** — `verified` — Finite fibres over quadruples by unique factorization. Endpoints are singular points of F (checked symbolically) and an irreducible sextic has at most 10 singular points.
- **S6 (Sec. 2) Reducible sextic forms are Zariski closed; real quadruples with reducible F^h lie in a proper real algebraic subset, so the relation has dimension <= 7 for degrees 2..5** — `verified` — Valid given the witness, reading 'of the given degree' as exact degree d. My experiment shows the reducible locus really is a hypersurface with at least three components: parallel bases, |ab| = |cd| (F splits into two cubics), and concyclic endpoints (circle times quartic).
- **S7 (Sec. 2) Explicit witness (a,b,c,d) = ((1,1),(5,4),(0,5),(2,2)): H absolutely irreducible of degree 6** — `verified` — Recomputed independently: areas 19, 1, -5, 13; H equals the displayed expression; H(x,0) has leading coefficient 108 = 3 mod 7 and reduces to the stated h; remainders of x^49 - x and x^343 - x agree with the note; both gcds are 1; H(20,1) = 0 (both terms equal 5710442400); H_x(20,1) = 209382888. The argument (mod-7 irreducibility, Gauss, degree-preserving specialization, smooth rational point) is correct.
- **S8 (Sec. 2) Semialgebraic facts: fibre-dimension bound, uniform bound on finite fibres, dimension of Zariski closure** — `verified` — Coste Thm 3.18, Thm 3.20, Thm 4.1 (Hardt) and Cor. 4.2 read at source (arXiv:2611.31550); the statements are exactly what is used.
- **S9 (Sec. 2) Table: dim B_G = 0 gives s <= 8 and multiplicity O(1); dim B_G = 1 gives s <= 6 and O(r); dim B_G >= 2 gives s <= 5 and O(r^2)** — `verified` — s <= 7 - j from Cor. 4.2 applied to the relation of dimension <= 7. The middle row uses finitely many (uniformly bounded) exceptional first points plus uniform finiteness. Stress-tested on rectangular hyperbolas (4-dim family, 2-dim fibres, about r^2 quadruples) and isoptic cubics Im(p(z) conj q(z)) = 0 (6-dim family, 1-dim fibres; numerically 2r quadruples for r = 12 and 16, at most 2 partners per base). Both rows are tight but not violated.
- **S10 (Sec. 3) Sharir–Zahl Theorem 1.3 with q = (5s-4)/2 applied to M distinct rich absolutely irreducible components in one class** — `verified` — Statement, Definition 3.1 (real variety in PR^{C(D+2,2)} of dimension s, complexity = degree) and Sec. 3.4 ('F need not be irreducible') read at source. Hypotheses hold: the classes are fixed semialgebraic sets whose Zariski closures have the stated dimension; rich components have a 1-dimensional real locus and pairwise finite intersection (Bezout, u > 36). The proof of Sharir–Zahl itself was not re-derived.
- **S11 (Sec. 3) Weighted estimate: poor components contribute O(n^3); dyadic argument M << n^{s+(46/17)q zeta} u^{-q} + n^2 u^{-3} + n/u; 3x3 exponent table** — `verified` — Recomputed with exact fractions: rows (3, 24/17, 1), (47/17, 29/17, 2), (95/34, 2, 3), all <= 3. Each exponent is linear in log u, so endpoints suffice. Non-absolutely-irreducible factors, lines and circles carry O(1) points.
- **S12 (Sec. 4) Perturbed copies with algebraically independent coordinates; Guth–Katz partition of the copies; fewer than C(D+2,2) copies on the wall** — `verified` — Only open strict sign conditions and cell membership use the copies, so the trick is legitimate. The evaluation-determinant argument for the wall is correct. Cells have O(n/t) copies and there are O(t) cells.
- **S13 (Sec. 4) For fixed pivot x the number of occupied groups (cell(a), cell(b), R) is O(t^2 + L t^{3/2})** — `verified` — j realized list values in a connected product force zeros of at least j-1 separator polynomials H_{x,s}. Each zero set (dimension <= 3, degree 6) meets O(D^3) products by Barone–Basu Thm 1.1 with k=4, k'<=3, s=1, d_0=6, d=2D; the explicit bound is 16320 D^3 + 170 for D >= 6.
- **S14 (Sec. 5) Cauchy–Schwarz over groups; shared-endpoint pairs O(n^3); disjoint pairs bounded by incidences of P with at most (sum n_i^2)^2 << n^{46/17} comparison curves; U^2 << n^{4+eps}(t^2 + L t^{3/2})** — `verified` — The candidate set of quadruples is independent of the pivot. The diagonal contributes U <= n^3, matching the energy bound.
- **S15 (Sec. 5) From U to T: 6T = U + O(t n^2); case L >= sqrt(t) gives 169/34; case L < sqrt(t) uses T <= L n^2 and gives 147/34** — `verified` — (t n^2)^2 = n^{90/17} <= n^{169/34} L exactly when L >= n^{11/34} = sqrt(t). tau = 11/17 is optimal for this scheme (grid search plus the convex-combination certificate in exponents.py).
- **S16 (Sec. 6) h_P >> n^{35/34-eps}; sum m_i^2 << n^{169/34+eps} log n; conflict counts O(n^3), O(n^4); deletion with p = n^{beta-1-eps}, beta = 7/34; n_k << k^{34/7+eta}** — `verified` — i m_i <= T(first i radii) gives the harmonic sum. The three exponents -3/17 - 4 eps, 1/34 - 5 eps, 7/34 - 5 eps were recomputed exactly.
- **S17 Repository check scripts experiments/exponents.py, sextic.py, factors.py** — `verified` — All three run without assertion failures under the provided interpreter and test what they claim (arithmetic, the witness, example identities and the hyperbola sweep).

### Incidencias

- **I1** [cosmetic; fixable: yes] incidences.md, Section 2, 'The parameter count'
  - cita: Here one can allow all real polynomial divisors of the given degree, imposing irreducibility only when counting incidences.
  - descripción: The bound 'dimension at most seven for degrees 2 through 5' needs G of exact degree d (at least non-constant). Section 3 then speaks of 'the coefficient space of polynomials of degree at most six'. If 'degree at most d' were allowed in the relation, constants would give an 8-dimensional piece. The intended reading (exact degree, a Zariski-open condition) is correct; it should be said explicitly.
  - arreglo sugerido: State that the relation for degree d uses polynomials of exact degree d, embedded afterwards in the degree <= 6 coefficient space.
- **I2** [cosmetic; fixable: yes] incidences.md, Section 3, weighted estimate
  - cita: Group the rest by the three families above and by dyadic ranges
  - descripción: There are up to fifteen classes (degree 2..6 times fibre dimension 0, 1, >=2), not three. This is harmless because a finite union of varieties of dimension <= s is a variety of dimension <= s, or Sharir–Zahl can be applied per degree. The note also leaves implicit that a rich absolutely irreducible component has a 1-dimensional real locus (a finite real locus has at most 10 points) and is therefore a curve in the Sharir–Zahl sense.
  - arreglo sugerido: Say 'for each degree and each of the three classes' and add one sentence on the real locus being 1-dimensional.
- **I3** [cosmetic; fixable: yes] incidences.md, Section 4, 'Partition'
  - cita: Apply the polynomial partition theorem of Guth and Katz ([Guth, Theorems 0.1–0.2]
  - descripción: Guth's Theorem 0.1 is the Guth–Katz partition statement that is used. Theorem 0.2 is the Solymosi–Tao bound on the number of cells a variety meets, not the O(D^2) count of cells, which is Milnor–Thom (mentioned in Guth's text after Theorem 0.1). The mathematics is unaffected; Theorem 0.2 would in fact also give the O(D^3) count later taken from Barone–Basu.
  - arreglo sugerido: Cite Theorem 0.1 for the partition and Milnor–Thom for the number of cells.

### Citas

- {"ref": "Sharir–Zahl, 'Cutting algebraic curves into pseudo-segments and applications', arXiv:1604.07877 (J. Combin. Theory Ser. A 150 (2017)), Theorem 1.3, Definition 3.1, Section 3.4", "exists": "yes", "matches": "yes", "note": "Full text fetched. Thm 1.3 (precise form in Sec. 3.2): n curves from an s-dimensional family of complexity K, no two sharing a common irreducible component, m points: I = O_{s,D,K,eps}(m^{2s/(5s-4)} n^{(5s-6)/(5s-4)+eps}) + O_D(m^{2/3}n^{2/3}+m+n). Def. 3.1: a real algebraic variety F in PR^{C(D+2,2)} of dimension s. Sec. 3.4 states F need not be irreducible. A web search found no erratum. Proof not re-derived."}
- {"ref": "Barone–Basu, 'Refined bounds on the number of connected components of sign conditions on a variety', arXiv:1104.0636, Theorem 1.1", "exists": "yes", "matches": "yes", "note": "Full text fetched. The bound is sum_{j<=k'} 4^j C(s+1,j) [ C(k+1,k-k'+j+1) (2d_0)^{k-k'} d^j max{2d_0,d}^{k'-j} + 2(k-j+1) ]. With k=4, k'<=3, s=1, d_0=6, d=2D it is O(D^3), as used."}
- {"ref": "Guth, 'Polynomial partitioning for a set of varieties', arXiv:1410.8871, Theorems 0.1–0.2", "exists": "yes", "matches": "partly", "note": "Theorem 0.1 is the Guth–Katz partition theorem (each cell has at most C_n D^{-n}|X| points), which is what is used. Theorem 0.2 is the Solymosi–Tao bound on cells met by a variety, not the cell count; the O(D^2) cell count is Milnor–Thom, quoted in the surrounding text. Citation imprecise but harmless."}
- {"ref": "Coste, 'An Introduction to Semialgebraic Geometry', arXiv:2611.31550, Theorems 3.18, 3.20, 4.1 and Corollary 4.2", "exists": "yes", "matches": "yes", "note": "The identifier exists: submitted 23 Nov 2026, math.AG, 78 pages; the PDF is the October 2002 Rennes notes. Thm 3.18: dim f(S) <= dim S. Thm 3.20: dimension equals that of the Zariski closure. Thm 4.1: Hardt triviality. Cor. 4.2: the set of b with fibre dimension d is semialgebraic of dimension <= dim A - d. All as used."}
- {"ref": "Martínez and Roldán-Pensado, 'Points defining triangles with distinct circumradii', arXiv:1402.6276, Section 4", "exists": "yes", "matches": "yes", "note": "Section 4 defines the locus C(AB,CD) of X with R(ABX) = R(CDX) as a curve of degree at most 6 with the same equation up to normalisation; the paper proves n_k = O(k^9)."}

### Depende de

[]

### Cálculos

- All scripts are in scratch/audit-incidences/work/.

1. Repo scripts (run from the repo root): experiments/exponents.py, sextic.py and factors.py all pass with no assertion failures.

2. witness.py (independent code, own F_7 polynomial arithmetic):
- areas [19, 1, -5, 13]; H equals the note's expression; total degree 6
- H(x,0) = 108x^6 - 3810x^5 + 31113x^4 - 138272x^3 + 312921x^2 - 392300x + 202400, which reduces mod 7 to the note's h
- remainders of x^49 - x and x^343 - x mod h equal the note's; all gcds are 1
- H(20,1) = 0, H_x(20,1) = 209382888, H_y(20,1) = 1239266184
- H is irreducible over Q and over Q(i), Q(sqrt 2), Q(sqrt 3), Q(sqrt 5), Q(sqrt 13)

3. exps.py (exact fractions):
- W = 46/17 and W + 5/17 = 3; Sharir–Zahl with s = 8 gives n^{4/9} M^{17/18}, hence n^3
- table rows (3, 24/17, 1), (47/17, 29/17, 2), (95/34, 2, 3)
- counterfactuals: s = 7 with cost u^2 gives 103/34 > 3; s = 6 with cost u^3 gives 52/17 > 3
- 169/34, crossover 11/34, 147/34, 35/34, conflict exponents -3/17, 1/34, 7/34, and 34/7 all reproduced
- grid search confirms tau = 11/17 is optimal

4. identities2.py: on 200 random integer quadruples, exact checks of F|_ab, of F(c,w) and F(d,w) for both bases, and of double points at all four endpoints. All pass. A fully symbolic 8-parameter version was too slow and was stopped.

5. structure.py and structure2.py (factorization over Q):
- |ab| = |cd| gives F = const x K1 x K2 with K = Im[(z-a)(z-d) conj((z-b)(z-c))]
- parallel bases give affine degree 5
- point-reflected bases give T x rectangular hyperbola x cubic
- of 1252 random general quadruples in [-3,3]^2, 1094 are irreducible; every reducible one is parallel, equal-length or concyclic; a circle factor occurs exactly in the concyclic cases

6. cubic_fibre.py (floating point): for three random isoptic cubics with r = 16, 16, 12 points closed under the pencil involution, the ordered quadruples with K | F number 32, 32, 24 (that is 2r, against r^2 = 256, 256, 144). All have the predicted pencil form, with at most 2 partners per base.

7. energy2.py (exact): sanity data only.
- projected cubes {0,1}^d, n = 8..64: log_n h from 1.49 to 2.21, log_n energy from 2.44 to 3.02
- symmetric points on xy = 1: max multiplicity 8
- parabola: almost all radii distinct
None of these is near the bounds 35/34 or 169/34.

8. Barone–Basu bound evaluated by hand for k=4, k'=3, s=1, d_0=6, d=2D >= 12: 16320 D^3 + 170.

## Segundo árbitro

**Veredicto independiente:** correct (confianza 0.87)

**Resumen:**

I agree with the first referee: I could not break this unit, and I found no new issues. The result rests on the published Sharir–Zahl incidence theorem, whose statement and hypotheses I checked but whose proof I did not re-derive.

Checked from scratch:
- **Sections 1–2 lemmas:** re-derived by hand (endpoint on each line, O(1) partners per base, O(r) quadruples with an endpoint off the curve). The restriction identity holds symbolically in all 8 parameters; the F(c,w) factorisation holds exactly on 59 random quadruples.
- **Witness:** recomputed with my own F_7 arithmetic and FLINT/sympy. H is irreducible over Q with smooth rational point (20,1). Its affine singular points are exactly a, b, c, d, p, and exactly 8 quadruples give the same sextic.
- **Reducible locus:** of 20,000 random integer quadruples, F is reducible only for parallel bases, equal base lengths or concyclic endpoints.
- **Dimension/multiplicity table:** follows from the Hardt fibre bounds. The tight case (equal-length cubics, 6-dimensional family, 1-dimensional fibres) behaves as predicted numerically.
- **Sharir–Zahl:** Theorem 1.3, Definition 3.1 and Lemma 3.2 match in my own fetch; Section 3.4 was read in the first referee's saved copy. All exponents were recomputed with fractions (46/17, table rows, 169/34, 147/34, 35/34, 34/7).
- **Sections 4–5:** the copies trick, the group count O(t^2 + L t^{3/2}) (Barone–Basu gives 16320 D^3 + 170) and the Cauchy–Schwarz step were re-derived.
- **Citations:** arXiv:2611.31550 exists (live fetch: Coste, 23 Nov 2026) and Theorems 3.18, 3.20, 4.1 and Corollary 4.2 are numbered as cited. The other four references are confirmed.

The first referee's three issues are all cosmetic; on re-reading, I1 and I3 are not defects.

Scripts are in scratch/audit-incidences-2/work/.

### Veredictos sobre incidencias

- **I1** → refuted: Not a defect. The note defines the relation 'for each degree' and says 'all real polynomial divisors of the given degree', which is exact degree d, so constants are never admitted and the bound dim <= 7 for degrees 2..5 stands. The Section 3 phrase 'degree at most six, padding missing coefficients with zeros' concerns only the ambient coefficient space into which the per-degree classes are embedded for Sharir-Zahl. I re-derived the count: for exact degree d in 2..5, G | F forces the degree-six form to be reducible (including the affine degree drop), the reducible locus is a proper real algebraic subset of R^8 by the witness (which I recomputed independently), and fibres over quadruples are finite. No mathematical consequence either way.
- **I2** → confirmed: Confirmed as purely expository. The relation and fibre classes are defined per degree, so there are up to 13 (degree, fibre-dimension) classes, while Section 3 says 'the three families above'. This is harmless and already implied by the zero-padding sentence: each table row is the finite union over degrees of varieties of dimension <= s inside the degree <= 6 coefficient space, which is again a variety of dimension <= s, and Sharir-Zahl Section 3.4 allows reducible families (checked in my own fetch). The second half of the issue is unnecessary: Sharir-Zahl Section 2.1 defines an algebraic curve as a non-empty real algebraic set of dimension <= 1, so no 1-dimensional real locus is required; uniqueness of [G] for rich curves is covered by the note's Bezout sentence (u > 36).
- **I3** → refuted: The citation is adequate. Guth's Theorem 0.1 is the Guth-Katz partition statement (each component of the complement contains at most C_n D^{-n}|X| points). Immediately after it Guth writes that Milnor and Thom proved the complement has at most C_n D^n components and adds '(see also Theorem 0.2 below)'; Theorem 0.2 (Solymosi-Tao) applied to gamma = R^2 (k = n = 2) gives exactly the O(D^2) cell count. So 'Guth, Theorems 0.1-0.2' covers both facts used. At most a stylistic preference; the mathematics is unaffected, as the first referee also says.

### Incidencias nuevas

