# Unidad: finite

## Primer árbitro

**Veredicto:** correct (confianza 0.96)

**Teorema auditado:** (a) cubes67.md: Let f(d) be the largest Sidon subset of {0,1}^d (pair sums in Z^d, doubles included). Then f(6)=15 and f(7)=24. Under the explicit 2x7 integer matrix of cubes67.md the images of {0,1}^6 (64 points) and {0,1}^7 (128 points) are in general position (no three collinear, no four concyclic) and their largest rainbow subsets (all triangles with distinct circumradii) have exactly 15 and 24 points. Hence n_16 >= 65 and n_25 >= 129; moreover n_{1+floor((81m+144)/10)} >= 64m+1 for m >= 1.
(b) moreno.py: the 56 planar points sum_k w_k c_k, w in {+-(4e_i+4e_j-1): 0<=i<j<=7}, with Moreno Ruiz's eight columns c_k, are in general position, contain no parallelogram-free 16-subset and contain a rainbow 15-subset; hence n_16 >= 57.
(c) hyperbola.md: for every k >= 5 there are m = floor(12(k-1)/7) points on a short arc of xy=1 near (1,1) which, together with their negatives, are in general position and have no rainbow k-subset; for k >= 6 the same holds with m = floor(11(k-2)/6), all prescribed triangles having one common radius. Hence n_k >= H_k >= 1 + 2 max(floor(12(k-1)/7), floor(11(k-2)/6)), e.g. n_5 >= 13, n_6 >= 17.
(d) side results in hyperbola.md sections 5-6 and nine.md: on nine points of the positive branch in general position, some six-set contains at most one triangle of any fixed radius (so eight is extremal); the maximum number of triangles with one common radius is nine (attained); any family of disjoint equal-radius classes covering every six-set twice has cost sum(b-1) >= 11.

**Resumen:**

All finite claims of this unit check out; I found no mathematical error.

I reproduced every repo script (both C++ enumerations exit 0 with the published counts) and then re-derived each certificate with independent code.

- **f(6)=15, f(7)<=24:** my own enumerator (ternary-code arithmetic, genuine canonical forms, orbit-stabiliser consistency) reproduces the emitted counts 579,900 / 24,938,160 / 195,927,276, finds 479 / 20,943 / 179,658 orbits and no compatible second slice. For first-slice sizes 15 and 14 I also searched every slice with no symmetry reduction; for size 13 I dropped the weight cap. The note's symmetry filter is provably complete and has an accepted representative in every orbit.
- **Planar sets:** the Q6/Q7 projections and the 56-point Moreno Ruiz set are in general position in exact integer arithmetic. The 56-point set has no parallelogram-free 16-subset even with no symmetry used.
- **Hyperbola:** the seven Newton certificates and the 11-label certificate hold in exact rationals as printed. The block arithmetic gives the stated floors for all k. I built interval-certified explicit configurations (12 points, all 792 five-subsets non-rainbow) and end-to-end unions of blocks.
- **nine.md:** both theorems were re-verified by an independent labelled enumeration plus a hand check of the analytic part.

All external citations exist and say what the notes claim. Remaining remarks are cosmetic: attribution (the k=6..10 hyperbola values also appear in Moreno Ruiz's same-day note; projected cubes go back to sallerk), and f(7)<=24 remains a computer proof with no archived certificate. These lower bounds are independent of the upper-bound tower.

### Pasos

- **C1. Parallelogram obstruction: x+w=y+z with four distinct cube vertices projects to a nondegenerate parallelogram whose two triangles on a diagonal are congruent by a half-turn; the cube has no three collinear points, so a rainbow subset of a general-position projection is Sidon upstairs.** — `verified` — Proved by hand; checked exactly on all 4,816 (Q6) and 30,912 (Q7) parallelograms. Every radius coincidence in both projections is explained by a translation or half-turn upstairs.
- **C2. f(6)=15.** — `verified` — Own exhaustive search with nearest-pair normalisation for every minimum distance r=1..6 (no reliance on the ball-packing/parity lemma) finds no Sidon 16-set; the 15-set witness is Sidon. Agrees with OEIS A309370 and the UNSAT at 16 reported in Wilder's README.
- **C3. Slice reduction: S in Q7 is Sidon iff both slices are Sidon in Q6 with disjoint nonzero difference sets.** — `verified` — Proved by hand (necessary and sufficient). Sanity check: the principle reproduces f(2..5)=3,5,7,12 from Q_{d-1}.
- **C4. Normalisation: a Sidon set with at least 9 points has two points at distance <=2 (7t<=64 plus parity for t=9); move a nearest pair to (0, 2^r-1).** — `verified` — Argument checked; my run also covers r>=3 and emits nothing for t>=9.
- **C5. First-slice DFS (increasing order, completion deletion, weight W=3B1+B2) enumerates every normalised Sidon t-set exactly once.** — `verified` — Logic of cubes67.cpp audited line by line. My independent DFS reproduces emitted = 579,900 (t=15), 24,938,160 (t=14), 195,927,276 (t=13, W<=35) and 0 for t=16 and for t=9..12 under the caps. Every leaf re-checked Sidon directly. Orbit-stabiliser count matches for every orbit.
- **C6. The filter `normalized` keeps at least one representative of every orbit under the 46,080 cube symmetries.** — `verified` — Proof filled in (minimise an invariant key over ordered nearest pairs, sort columns by an invariant). Empirically: my verbatim port accepts 1,019 / 38,405 / 281,220 sets (the note's numbers) and every one of the 479 / 20,943 / 179,658 true orbits has an accepted member.
- **C7. No Sidon slice pair of sizes (15,10), (14,11), (13,12) with disjoint differences, hence f(7)<=24.** — `verified` — Repo programs: check67 (89 s) and check67_alt (7 min) both exit 0. My program: one second-slice search per true orbit, 0 successes; t=15 and t=14 repeated with no symmetry reduction at all (579,900 and 24,938,160 searches), 0 successes; t=13 repeated without the W<=35 cap (216,326,280 sets, 194,832 orbits), 0 successes. Positive control passes (the 14-slice of the witness extends by 10, not by 11). A pure-Python cross-check on three real instances agrees.
- **C8. f(7)>=24 and the planar witnesses.** — `verified` — 24-set has 300 distinct pair sums; projected witnesses have 455 and 2,024 distinct squared radii (Fractions).
- **C9. General position of the projected Q6 and Q7.** — `verified` — Direct exact determinants: 41,664 / 341,376 triples non-collinear and 635,376 / 10,668,000 quadruples non-concyclic. Distinct radii 9,622 / 68,082, as in the note.
- **C10. Statement 2 (3W >= 10t-81 for Sidon t-sets in Q6), sum of W over slices <= 48, hence the family n_{1+floor((81m+144)/10)} >= 64m+1; generic projection exists.** — `verified` — Minimum W found: 3, 7, 10 for t=9,10,11; none <=12 for t=12; 18 (t=13, uncapped), 24 (t=14), 33 (t=15). The properness argument for collisions, collinearities and concyclicities in cubes67.md section 4 is correct. Arithmetic of the examples n_47>=257, n_55>=321, n_64>=385 confirmed.
- **M1. Moreno Ruiz 56-point set: general position; planar pair-sum coincidences lift to R^8.** — `verified` — Own exact C++ and Python: 27,720 triples, 367,290 quadruples, 883 pair sums, 2,268 parallelograms. Columns identical to finite.tex at the pinned commit.
- **M2. No parallelogram-free 16-subset; a rainbow 15-subset exists; hence n_16>=57.** — `verified` — Own exhaustive search: 1.55e8 nodes using only transitivity, and 2.96e9 nodes with no symmetry at all; none found. The note's 15-set and two of mine are rainbow (455 distinct radii).
- **H1. On xy=1: R^2 = prod(1+a^2b^2)/(4a^2b^2c^2), sign independence, R^2/2 = prod cosh(t(Z_i+Z_j)), second-order limit Q_T; four concyclic points have abscissa product 1.** — `verified` — sympy identities; also checked directly with ball arithmetic on explicit configurations.
- **H2. Implicit function step: a zero of the limit system with invertible square Jacobian minor continues to exact equal radii for small t>0; strict conditions persist.** — `verified` — Standard; (C_T-1)/t^2 is analytic at t=0.
- **H3. Combinatorics of the seven lists (every r+1 labels contain two listed triples).** — `verified` — Own exhaustive check of 16,743 selections, with triples and centres parsed from hyperbola.md itself; the hand arguments in section 2 also checked.
- **H4. Seven Newton-Kantorovich certificates of section 3.** — `verified` — Exact rationals: max |F(y)| = 1.59e-10 < 5e-10, max |A| = 59.73 < 80, min gap 1.047e-4 > 1e-4; contraction on radius 1e-7 holds (L <= 1.43e-4).
- **H5. Combining rows: k-1=7q+r, 4<=r<=10; scales avoid finitely many proper hyperplanes; label count floor(12(k-1)/7).** — `verified` — Hyperplane argument checked case by case (3+1, 2+2, 2+1+1, 1+1+1+1). Arithmetic verified for 5<=k<=20000. End-to-end ball-arithmetic tests for k=12, 13, 15 (36, 40, 48 points in general position; all label k-subsets covered).
- **H6. Section 4: 11-label system with one prescribed radius, two-parameter implicit function theorem, monotonicity in s, counting bounds 1,2,4,5,6, floor(11(k-2)/6).** — `verified` — |G(y)| = 1.18e-12, |B| = 7.09, min |B_{i,10}| = 0.0278, separations 2.27e-4. Block bounds re-derived exhaustively. End-to-end tests for k=6..11 and 14 with copies at s=0 and +-1e-5: general position by ball arithmetic and all marked triangles have R^2 = 2(1+t^2).
- **H7. Explicit witness for n_5>=13 (and n_6>=17, n_7>=21).** — `verified` — Krawczyk-certified solution at t=1/1000: Z = (-67.0413772..., -75.0564192..., 33.0945701..., 5, 53, -3). 12 points, 220 triangles, 495 quadruples in general position by ball arithmetic; all 792 five-subsets contain two exactly equal radii. Plain 60-digit numerics: 47 distinct radii, coincidences agree to 3.5e-57, next gap 1.7e-6. Same for 8,008 six-subsets and 77,520 seven-subsets.
- **H8. hyperbola.md section 5: equal-radius triples form a linear system with an ordinary pair; nine labels cannot have every six-set containing two triples of one radius; fourteen-label count >= 16.** — `verified` — Collinearity model re-derived. Exhaustive search: the only linear systems on 9 labels covering every six-set twice are the 840 copies of AG(2,3), which violate Sylvester-Gallai. Fourteen-label counting checked by hand.
- **H9. hyperbola.md section 6 / nine.py: coverage maxima and the budget-8 bound 81<84.** — `verified` — Own full labelled enumeration (21.3 million linear systems) gives maxima 4,12,24,31,43,56,67,81,83,82 for sizes 2..11.
- **N1. nine.md Theorem 2: at most nine triangles of one radius; nine attained.** — `verified` — Independent: all 146,160 labelled linear 10-systems tested as 2-SAT; exactly the displayed order and its reversal survive; forced signs and all eight positive-combination certificates re-checked with my own code. Lower bound: certificate (|A| = 13.43, |G| = 1.51e-12) and an explicit interval-certified configuration.
- **N2. nine.md Theorem 1: cost of covering all six-sets is at least 11.** — `verified` — Independent labelled enumeration of classes passing the first sign test (2,730 / 33,052 / 143,367 / 238,124 / 165,105 / 49,200 / 5,918 / 236 / 2 for sizes 2..10), then all covers for the eight size lists: only the displayed (9,3) order and its reversal pass both tests. The analytic exclusion in section 3 was checked line by line by hand.

### Incidencias

- **F1** [cosmetic; fixable: yes] hyperbola.md, 'Context' paragraph and header table
  - cita: Our contribution is a collection of larger systems of equalities, their rigorous realization and the construction for general $k$.
  - descripción: Attribution only. The values n_6>=17, n_7>=21, n_8>=25, n_9>=27, n_10>=31 are also stated, with a closely related construction (cyclic triples {i,i+1,i+3} mod m plus interval certificates), in Fernando Moreno Ruiz's finite.tex (Theorem 2 there, dated 21 December 2026, fetched at the pinned commit). hyperbola.md does not cite it; only PRIOR-ART.md mentions that the bounds are 'consistent'. The general-k formula and the common-radius construction of section 4 are not in that source.
  - arreglo sugerido: Cite Moreno Ruiz's finite supplement in the Context paragraph and state which values overlap.
- **F2** [cosmetic; fixable: yes] cubes67.md, section 4 last paragraph and introduction
  - cita: following
[SamKorsky](https://www.erdosproblems.com/forum/thread/827#post-7019).
  - descripción: Attribution only. Projecting a binary cube and bounding rainbow sets by the maximum Sidon subset was already used by sallerk (erdosproblems.com forum post 9156, 22 September 2026: n_8>=17 from {0,1}^4 with largest Sidon subset 7). cubes67.md credits only SamKorsky for the projection idea.
  - arreglo sugerido: Add a reference to forum post 9156 for the projected-cube/Sidon method; the new content is d=6,7 and f(7)=24.
- **F3** [cosmetic; fixable: yes] hyperbola.md, sections 1 and 3
  - cita: There are analytic $Z(t)$ with $Z(0)=z$ making all the listed radii
exactly equal for sufficiently small $t>0$.
  - descripción: The hyperbola bounds are pure existence statements 'for sufficiently small t'; no concrete configuration or admissible t is exhibited, so a reader cannot check n_5>=13 etc. on explicit points. This is not a gap (the contraction plus implicit-function argument is rigorous), but an explicit certified instance is cheap to give.
  - arreglo sugerido: Add one interval-certified instance per row, e.g. row r=4 at t=1/1000 with Z_0=-67.0413772241..., Z_1=-75.0564192534..., Z_2=33.0945701413..., Z_3=5, Z_4=53, Z_5=-3 (all 792 five-subsets verified non-rainbow).
- **F4** [cosmetic; fixable: yes] claim summary versus hyperbola.md section 4
  - cita: **Second theorem.** For $k\ge6$ there are $\lfloor11(k-2)/6\rfloor$
  - descripción: The combined formula n_k >= 1+2max(floor(12(k-1)/7), floor(11(k-2)/6)) is quoted for k>=5, but the second bound is proved only for k>=6 (d=k-2>=4). At k=5 the maximum is the first term (6>5), so the formula is still true as stated.
  - arreglo sugerido: State the range k>=6 for the second term when quoting the combined bound.
- **F5** [cosmetic; fixable: yes] cubes67.md line 25
  - cita: [Erdős 827](https://erdosproblemaday.com/problem/827)
  - descripción: The link for 'Erdős 827' points to a third-party tracker (erdosproblemaday.com) rather than the canonical problem page erdosproblems.com/827. The page exists.
  - arreglo sugerido: Link erdosproblems.com/827 as hyperbola.md does.
- **F6** [cosmetic; fixable: yes] experiments/moreno.py, function positive_seeds
  - cita: used = sum(pair[i][j] for i, j in combinations(star, 2))
  - descripción: Bit masks of pair sums are combined with integer addition instead of bitwise OR. This is correct only because the pair sums inside a star are pairwise distinct (true here; the conclusion was confirmed by my search using no symmetry at all).
  - arreglo sugerido: Use a bitwise OR, or assert that the masks are distinct.

### Citas

- {"ref": "OEIS A309370 (Maximum size of a Sidon subset of {0,1}^n)", "exists": "yes", "matches": "yes", "note": "Fetched. Terms for n=0..6 are 1,2,3,5,7,12,15, so f(6)=15; comment 'a(7) >= 24. - Christian Sievers, Sep 17 2025'. a(7) is not listed as known."}
- {"ref": "Jared Wilder, binary-sidon-f7 README at commit 3cc86365", "exists": "yes", "matches": "yes", "note": "Fetched. '24 <= f(7) <= 30' via the coordinate split; 24-element witness; cube-and-conquer left '2,442 cubes still open' at 25; no UNSAT at 25 claimed."}
- {"ref": "SamKorsky, erdosproblems.com forum thread 827, post 7019 (16 June 2026)", "exists": "yes", "matches": "yes", "note": "Fetched. Parallelogram/repeated-difference obstruction with a generic planar projection; lower bound k^2 exp(-4 sqrt(log 2 log k) - O(log log k))."}
- {"ref": "erdosproblems.com/827", "exists": "yes", "matches": "yes", "note": "Fetched. Problem statement; n_k << k^9 (Martinez, Roldan-Pensado), improved to k^5 in the comments; published n_4<=9, n_5<=37 mentioned in the thread. No conflict with the claimed lower bounds."}
- {"ref": "erdosproblemaday.com/problem/827 (link used in cubes67.md)", "exists": "yes", "matches": "partly", "note": "Fetched. A third-party tracker page for problem 827, not the canonical problem page."}
- {"ref": "Atreides-coder/erdos827-hyperbola (GitHub)", "exists": "yes", "matches": "yes", "note": "Fetched. Sharp threshold 13 on xy=1 for k=5 (Lean), twelve-point example giving n_5>=13, chronology recording evstki's announcement."}
- {"ref": "Ye and Tao, 'Five points with distinct triangle circumradii', Zenodo record 25382661, section 6", "exists": "yes", "matches": "yes", "note": "Fetched record and PDF text. Section 6 gives R^2 = prod cosh(t_i+t_j) (after a similarity) and an implicit-function construction of the twelve-point example; abstract states 13 <= n_5 <= 57."}
- {"ref": "Ranbaixin, distinct-circumradii-lower-bound PAPER.md at commit 5fe4bea", "exists": "yes", "matches": "yes", "note": "Fetched. Theorem n_k >= c k^2 loglog k / log k via a lattice shell; used only as context."}
- {"ref": "Fernando Moreno Ruiz, erdos-827-distinct-circumradii finite.tex at commit 1cb87c4", "exists": "yes", "matches": "yes", "note": "Fetched. 56 vectors +-(4e_i+4e_j-1), the same eight columns as moreno.py, n_16>=57. The same note also lists n_k >= 17,21,25,27,31 for k=6..10 on xy=1."}
- {"ref": "MathWorld, Sylvester's Line Problem (Sylvester-Gallai theorem)", "exists": "yes", "matches": "yes", "note": "Fetched. Standard statement, used correctly (the model points are real, distinct, and not all collinear)."}
- {"ref": "sallerk, erdosproblems.com forum post 9156 (22 Sept 2026) — not cited by the notes", "exists": "yes", "matches": "unknown", "note": "Found while checking the thread: n_4=7 and n_8>=17 from a generic projection of {0,1}^4. Relevant prior art for the projected-cube method."}
- {"ref": "The repository's own GitHub permalinks (projection.md section 3, witnesses.py, nine.py)", "exists": "unknown", "matches": "unknown", "note": "Not fetched: the URLs contain the repository owner's handle, which I do not send to outside services. The local copies were used instead."}

### Depende de

["projection.md section 3 (generic planar projection; cited only for the m>=1 family of cubes67.md Theorem 2 — the properness argument given in cubes67.md itself was checked here)", "experiments/cubes67_alt.cpp (second enumeration; run successfully but not audited line by line)", "experiments/cover10.py and experiments/multiplicity.py (finite parts of nine.md; run, and their conclusions re-derived with independent code)", "No dependence on the upper-bound tower (incidences.md, nested.md, triples.md, cutting.md, curvature.md, neighbors.md, thresholds.md)"]

### Cálculos

- All scratch code and logs are in scratch/audit-finite/ ; the repository was left untouched (git status clean).

Repo scripts replicated (provided interpreter; clang++ -O2):
- witnesses.py, common.py, nine.py, cubes67.py, moreno.py, cover10.py, multiplicity.py: all pass with the published numbers.
- cubes67.cpp: sizes 9,10,11,12,16 emitted 0; size 15 emitted 579900 checked 1019; size 14 emitted 24938160 checked 38405; size 13 (cap 35) emitted 195927276 checked 281220; exit 0, 89 s CPU.
- cubes67_alt.cpp: leaves 200994 / 7846306 / 54172166, trials 21763 / 908336 / 6906929; exit 0, 7 min.

Own code:
- audit_sidon.cpp (ternary-code arithmetic, canonical forms, explicit pair-sum bitset): identical emitted counts; orbits 479 / 20,943 / 179,658; 0 orbit-stabiliser mismatches; 0 orbits without a representative accepted by the note's filter; 0 compatible second slices. No-symmetry mode: t=15 (579,900 searches) and t=14 (24,938,160 searches, 1.08e11 nodes), 0 successes. t=13 without weight cap: 216,326,280 sets, 194,832 orbits, 0 successes. t=16: 0 sets.
- small_sidon.py: f(1..5)=2,3,5,7,12 and the slice principle reproduces them. slice_crosscheck.py: best partner sizes 10, 14, 7 for the 14-slice, the 10-slice and the 15-set.
- planar_cubes.py: Q6 and Q7 projections in general position by direct determinants (635,376 and 10,668,000 quadruples); witnesses Sidon and rainbow (455, 2,024 radii).
- moreno_audit.cpp / moreno_audit_nosym.cpp / moreno_rainbow.py: general position; no parallelogram-free 16-subset (1.55e8 and 2.96e9 nodes); rainbow 15-sets confirmed.
- hyperbola_audit.py: symbolic identities; all seven section-3 certificates and the section-4 certificate re-verified from the markdown data; 16,743 selections; block arithmetic for k up to 20000.
- explicit_witness.py: Krawczyk-certified configurations for every row; exhaustive point-subset checks for k=5 (792), k=6 (8,008), k=7 (77,520); mutation tests are detected.
- explicit_union.py: end-to-end unions for section 3 (k=12,13,15) and section 4 (k=6..11,14) with direct ball-arithmetic general position.
- nine_cover.py, nine_audit.py, nine_thm2.py, nine_thm1_feasible.py, nine_thm1_covers.py: AG(2,3) is the only double cover on nine labels; coverage table confirmed; 146,160 labelled ten-systems leave exactly 2 survivors, all eight certificates valid; Theorem 1 covers: (9,3) 2 covers surviving both tests (the displayed order and its reversal), (6,6) 10 covers with 2 passing the first test and 0 the second, none for the other six size lists.

## Segundo árbitro

**Veredicto independiente:** correct (confianza 0.97)

**Resumen:**

The unit's finite claims are correct: I found no mathematical error, and all six first-referee remarks are confirmed as cosmetic.

Checks from scratch, with my own code in scratch/audit-finite-2/ :

- **f(6)=15, f(7)<=24:** my C++ enumerator reproduces 579,900 / 24,938,160 / 195,927,276 first slices (216,326,280 uncapped). It finds no compatible second slice using only a trivially valid symmetry filter, and none for t=15 with no filter at all. Completion table validated on all 635,376 four-subsets; brute-force cross-check for sizes 4–6; 4,494 planted positive controls pass. I also proved the note's own filter complete and re-ran check67 (exit 0, published counts).
- **Projected Q6/Q7:** general position by direct exact determinants; witnesses are Sidon and rainbow (455 and 2,024 radii).
- **56-point set:** general position; an exhaustive search with no symmetry (2.96e9 nodes) finds no parallelogram-free 16-subset.
- **Hyperbola:** all eight Newton certificates re-verified exactly from the markdown, plus the 16,743 selections and the block arithmetic. Explicit 70-digit instances for every row, a 64-point union (k=20) and multi-copy common-radius configurations behave as claimed.
- **nine.md:** both theorems re-derived with independent 2-SAT/DPLL code (146,160 ten-systems leave 2 survivors; 12 labelled covers leave only the displayed (9,3) order). Section 3 and the eight certificates checked by hand and by my own parser.
- **Citations:** OEIS A309370, Wilder README, forum posts 7019 and 9156, Moreno Ruiz finite.tex, Atreides-coder, Ye–Tao section 6 and Ranbaixin all exist and match. The repository's own GitHub links were not fetched.

The repository was left untouched. The fetch tool reported that its daily credits are running low.

### Veredictos sobre incidencias

- **F1** → confirmed: I fetched Moreno Ruiz's finite.tex at commit 1cb87c4. Its second theorem tabulates n_k >= 17, 21, 25, 27, 31 for k=6..10 on xy=1 (and 57 for k=16), dated 21 December 2026. The construction prescribes a common radius for the m triples {i,i+1,i+3} mod m for m=10,12,13,15, and seven such triples plus {023,046} for m=8. hyperbola.md rows m=13 and m=15 use the identical cyclic system ('013 with all shifts'). A grep shows hyperbola.md never mentions this source; only PRIOR-ART.md says the bounds 'are consistent with our earlier ... hyperbola notes'. That source's general-k statement is only n_k >= 2k+11, so the note's floor(12(k-1)/7) formula and section 4 are not in it. Attribution only; the mathematics is unaffected. Cosmetic severity is right.
- **F2** → confirmed: I fetched the erdosproblems.com forum thread. Post 9156 (sallerk, 22 Sep 2026) states n_8 >= 17 from a generic projection of {0,1}^4 'whose largest Sidon subset has seven points, so every 8-subset contains a parallelogram'. That is the same projected-cube plus Sidon-bound method. cubes67.md cites only post 7019 (SamKorsky) for the projection, plus OEIS and Wilder for the Sidon values; the repo's README cites sallerk elsewhere, but cubes67.md does not. Attribution only, cosmetic.
- **F3** → confirmed: Accurate and not a gap. Sections 1 and 3 prove existence for sufficiently small t by a contraction argument followed by the implicit function theorem, with no explicit t. I re-verified the argument by hand and all seven certificates in exact rationals from the markdown data (max |F| = 1.59e-10, max |A| = 59.73, L <= 1.43e-4). I also built explicit instances for every row at t=1/20 (t=1/2000 for r=4) with 70-digit Newton solves. Radii computed from coordinates agree on all listed triples to 1e-65, and none of the 792, 8,008 and 77,520 point subsets for r=4,5,6 is rainbow. Publishing one such instance would be a cheap improvement.
- **F4** → confirmed: The second theorem of hyperbola.md is stated and proved only for k >= 6 (d = k-2 >= 4; the block table starts at d=4). At k=5, floor(11*3/6) = 5 < 6 = floor(12*4/7), so the combined max-formula quoted in the claim summary is still true for all k >= 5. I checked the block arithmetic exactly for 4 <= d < 3000 and 5 <= k < 5000.
- **F5** → confirmed: I fetched erdosproblemaday.com/problem/827. It exists and is a third-party tracker page that itself says the authoritative wording is on erdosproblems.com/827. cubes67.md line 25 links there under the label 'Erdős 827', whereas hyperbola.md links the canonical page. Cosmetic.
- **F6** → confirmed: moreno.py line 125 reads `used = sum(pair[i][j] for i, j in combinations(star, 2))`. The star consists of the edges (0,1)..(0,d), whose pair sums 8e_0+4e_a+4e_b-2 are distinct for distinct {a,b}, and planar sums coincide exactly when the R^8 sums do (883 sums and 2,268 parallelograms in both; I checked). So the integer sum equals the bitwise OR here: fragile but correct. I also checked the script's symmetry reduction by hand (maximum-degree vertex, sorted degrees, C4-free positive graphs) and it is sound. My own search with no symmetry at all (2,960,495,678 nodes) finds no parallelogram-free 16-subset, so n_16 >= 57 holds regardless.

### Incidencias nuevas

- **S1** [cosmetic] cubes67.md, section 2, paragraph on discarding redundant first slices
  - The completeness of the symmetry filter `normalized` is asserted in one sentence without proof, although f(7) <= 24 as written depends on it. The gap is fillable and I filled it. The key (ones on the differing coordinates, total ones) of an ordered nearest pair, computed after translating its first endpoint to 0, is invariant under all cube symmetries. Moving a key-minimal pair to (0, 2^r-1) and sorting columns inside the two blocks by (count, score) therefore yields an emitted set that passes every test in the function. Independently, my own program reaches the same conclusion using only a trivially valid filter (column counts sorted within blocks, endpoint swap 2d <= rt): 26,158 / 1,077,043 / 6,058,548 second-slice searches for t = 15 / 14 / 13 (uncapped), none successful.
  - arreglo: Add the short invariance argument, or state that the result also holds with the simpler column-sorting filter (about 7 CPU minutes).
- **S2** [cosmetic] hyperbola.md, section 6, last paragraph
  - The link to the enumeration script nine.py points to a moving branch (blob/feat/circumradii/...) rather than a pinned commit, unlike the other code links in the notes, so the cited file can change after publication. I checked the local copy only: it reproduces the bound 81 < 84. My own labelled enumeration of all 21,286,939 linear triple systems on nine labels gives the same maxima 4, 12, 24, 31, 43, 56, 67, 81, 83, 82 for sizes 2..11, and only the 840 copies of AG(2,3) cover all 84 six-sets.
  - arreglo: Pin the link to a commit hash.
