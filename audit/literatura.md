# Comprobación de literatura (fuentes consultadas en vivo el 21-12-2026)

Informe del agente de literatura: estado público de los problemas 827/831 y verificación en la fuente de cada teorema externo y de cada identificador arXiv citado en el repositorio. Marcas: ok / mismatch / not-found.

## Resumen

All sources were fetched live on 2026-12-21 (erdosproblems.com needs Firecrawl; WebFetch gets 403).

State of the art, #827: the main page (last edited 11 May 2026) still records n_k << k^5. The forum thread and the 2015 arXiv manuscript 1505.05170 (Corollary 1(1), d=2: |X| >= c n^5/log n suffices; proof only sketched, apparently never published) give O(k^5/log k); the fully written bound is n_k <= (3k)^5, which I re-verified. Lower bound: k^{2-o(1)} (SamKorsky, forum, 16 Jun 2026), improved to c k^2 loglog k/log k by Ranbaixin (GitHub, single commit 16 Dec 2026); I checked that proof line by line and found no error. n_4 = 7 (computer-assisted and Lean); the published n_5 <= 37 has a real proof gap (rigorous: 64/63/58). #831: (n-2)/2 <= h(n) <= n^2 exp(O(sqrt(log n))); superlinearity only via unreviewed Dec 2026 Lean claims for #104. No 2025-26 arXiv paper on either problem.

External theorems: Sharir–Zahl (Thms 1.1-1.3, Def. 3.1, Lemma 3.1), Zahl (Thm 3, Conjecture 5), Guth (0.1-0.3, 1.2), Barone–Basu 1.1, AAEZ (Prop. 2.5, Thm 3.6) and Pach–Sharir exist and say what the repository attributes to them; spot checks found no misquotation. Zahl's Conjecture 5 has no proven case with k >= 2. New Dec 2026 preprints: Chan–Zheng (circles/parabolas cut into n^{13/9+eps} pseudo-segments; n^{61/45} balanced circle incidences) and Suk–Zhou (pseudo-circles, O(n + sqrt(nX))).

Existence: all 32 arXiv ids cited exist and match, including every 2611/2612 one (Coste's lecture notes were posted in Nov 2026). Exception: 2612.02192 is a Hexagon identifier (AI-generated, unreviewed preprint) colliding with an unrelated arXiv paper. Ten Advances exists with the cited statements.

Main risk: the repository's own headline claims (k=2 case of Zahl's conjecture, N^{15/11} incidences for any fixed degree, k^{375/79}) have no external support and rest on its unreviewed comparison theorem.

## Resultados

### 1. [1.1 | ok] erdosproblems.com/827 main page: problem open; page records only n_k << k^5.

- **Estado:** `verified_fact` · **confianza:** 0.97

URL https://www.erdosproblems.com/827 (WebFetch gets HTTP 403; fetched with Firecrawl, maxAge 0). Page text: n_k minimal such that n_k points in general position contain k points whose C(k,3) triples determine circles of different radii; 'Determine n_k'. Remarks on the page: Erdős [Er75h] asked whether n_k exists; his [Er78c] argument for n_k <= k + 2*C(k-1,2)*C(k-1,3) is incorrect (Martínez & Roldán-Pensado [MaRo15]); their corrected argument gives n_k << k^9; a probabilistic argument by FlaredRain (comments) gives n_k << k^5. Thanks: FlaredRain, Mark Sellke. Page last edited 11 May 2026. 7 archived comments, 0 proof claims; posting of new comments is suspended. The main page does NOT mention k^5/log k nor any lower bound.

### 2. [1.2 | ok] Forum thread 827 (7 comments): n_k <= (3k)^5; O(k^5/log k) pointed out from arXiv 1505.05170; lower bound n_k >= k^2 exp(-4 sqrt(log 2 * log k) - O(log log k)); n_4 = 7.

- **Estado:** `verified_fact` · **confianza:** 0.97

URL https://www.erdosproblems.com/forum/thread/827 (same content at /forum/discuss/827). Posts: msellke 14 Oct 2025 (Er78c wrong, MaRo15 gives O(k^9)); FlaredRain 10 May 2026 (conflict counts M4 < n^3, M5 < n^4, M6 < n^5/36, deletion with p = n^{-4/5}, n_k <= (3k)^5; AI-discovered core); T. Bloom 11 May 2026 ('circle-Sidon' viewpoint; suggests >> n^{1/3}, i.e. n_k << k^3, is likely true, maybe via Komlós–Sulyok–Szemerédi ideas); SamKorsky 16 Jun 2026 (paraboloid lift of {0..r-1}^m, generic projection, parallelogram obstruction, |X-X| count; lower bound k^{2-o(1)} as stated); leomtz 26 Aug 2026 (O(k^5) already in arXiv 1505.05170 Cor. 1(1), d=2; sharper version gives O(k^5/log k)); sallerk 22 Sep 2026 (n_4 = 7 computer-assisted under Erdős's convention; n_5>=9, n_6>=11, n_7>=13, n_8>=17; only 7<=n_4<=9 under the weaker M–RP convention); Kiichi 24 Sep 2026 (independent Lean 4 proof of n_4 = 7).

### 3. [1.3 | ok] Erdős 831: main page has no bounds; forum gives (n-2)/2 <= h(n) <= n^2 exp(O(sqrt(log n))).

- **Estado:** `verified_fact` · **confianza:** 0.93

URLs https://www.erdosproblems.com/831 and https://www.erdosproblems.com/forum/thread/831. Page: h(n) maximal such that any n points (no three collinear, no four concyclic) determine at least h(n) circles of different radii through three points; 'Estimate h(n)'; see also #104, #506; no remarks/bounds; 2 comments. SamKorsky 16 Jun 2026: lower bound (n-2)/2 by double counting with the unit-circle bound n(n-1)/3 of #104; upper bound n^2 exp(O(sqrt(log n))) via translation classes of triples in a paraboloid-lifted lattice ball, generic projection (sketch; I checked the outline: tau(S) <= N^2 M^m R^4 e^{o(m)} with m ~ sqrt(log n) is consistent). sallerk 17 Sep 2026: h(4)=1, h(5) in {3,4}, h(n)>=4 for n>=8, small upper bounds. Related: erdosproblems.com/104 (last edited 20 Dec 2026) lists under 'Recent developments' an unendorsed Lean formalisation (epoch-research/LeanOpenProblems-results, theorem erdos_104: maxUnitCircleCount n = o(n^2)); isitsolved.com receipt 9973b85029fb (19 Dec 2026, AI agent, 'not reviewed by a person') claims U(n) <= n^2 exp(-c loglog n/logloglog n). If accepted these give h(n) >= C(n,3)/U(n) = omega(n), still sub-power. No arXiv paper on 827/831 in 2025-26 (arXiv API searches for circumradii/circumradius + distinct/Erdős return only 1402.6276).

### 4. [1.4 | ok] arXiv 1402.6276 (Martínez, Roldán-Pensado, Points defining triangles with distinct circumradii; Acta Math. Hungar. 145 (2015), doi 10.1007/s10474-014-0443-z): Thm 1.1 n_k = O(k^9); Thm 1.2 n_4 <= 9, n_5 <= 37; Lemma 4.1 O(k^5) on an irreducible curve of degree <= 6.

- **Estado:** `verified_fact` · **confianza:** 0.97

URL https://arxiv.org/pdf/1402.6276 (v1, 25 Feb 2014). Thm 1.1 uses a WEAKER general position (no four points on a line or on a circle). Lemma 4.1: for an irreducible algebraic curve D of degree at most 6 there is m_k = O(k^5) such that any m_k points of D in general position contain k points with all triangle circumradii distinct. The comparison locus C(AB,CD) = {X : R(ABX)=R(CDX)} is the zero set of |AX|^2|BX|^2|AB|^2|CDX|^2 - |CX|^2|DX|^2|CD|^2|ABX|^2 (|ABX| = area), degree <= 6. Proof of Thm 1.1: n - l <= 2C(l,2)C(l,3) + C(C(l,2),2) m_l. The repository's descriptions (PRIOR-ART.md 'Scope of the supplement'; curves.md:13) match.

### 5. [1.5 | mismatch in the published literature, not in the repo] The published proof of n_5 <= 37 (1402.6276, Thm 1.2, second part) has a genuine gap.

- **Estado:** `mismatch_found` · **confianza:** 0.9

My own reading: the count assumes that 36 distinct 5-sets G with {B,C} in g(G) give 36 distinct partner pairs {D_G,E_G}; this fails when the two equal-radius triangles share an edge (ABC, ABD), because then the fifth point is free and many 5-sets give the same partner pair. Independently flagged publicly: google-deepmind/formal-conjectures issue #8736 (DavidZag, 30 Nov 2026, open; proposes n_5 <= 63 by a first-moment count), chambersmason/erdos827-n5-le-64 (Lean 4, n_5 <= 64 via 2C(N,5) <= C(N,3)(3(N-4)+3(N-3))), yeezy888/erdos827-lean (Ye–Tao: Lean proof for 58 points, computer-assisted 57; Zenodo 10.5281/zenodo.25382661). n_4 <= 9 and Thm 1.1 are unaffected (only finiteness of n_5 is needed). MathWorld 'Circumradius' still lists n_5 <= 37. The repository says it does not use the disputed bound (RESEARCH.md ~l.2590) — consistent.

### 6. [1.6 | ok] arXiv 1505.05170 (Martínez-Sandoval, Raggi, Roldán-Pensado, A sunflower anti-Ramsey theorem and its applications), Corollary 1: if X in R^d has |X| >= c_d n^{2d+1}/log n and no d+2 points of X lie on a (d-1)-sphere, then some n-subset has all d-simplex circumradii distinct; d=2 gives n_k = O(k^5/log k).

- **Estado:** `verified_fact` · **confianza:** 0.9

URLs https://arxiv.org/pdf/1505.05170 and https://ar5iv.labs.arxiv.org/html/1505.05170 (v1, 19 May 2015). Theorem 1: colouring of K_k(V) in which every monochromatic h-sunflower (edges sharing >= h vertices) has at most lambda petals; if |V| >= c_k * lambda * n^{(2k-1)/(k-h)} * (log n)^{-1/(k-h)} then there is a rainbow n-subset. Corollary 1 uses h = k-1, k = d+1, lambda = 2 (at most 2 spheres of a given radius through d points); parts (2),(3) concern volumes and similarity types. Hypothesis of part (1) is only 'no d+2 on a (d-1)-sphere' (no collinearity condition). Caveats: the proof of Theorem 1 is only SKETCHED ('very similar' to Lefmann–Rödl–Wysocka 1996, uncrowded hypergraphs of Ajtai et al.); arXiv metadata has no journal-ref/DOI and Crossref has no record, so it appears unpublished. Sanity check (mine): in the 6-uniform conflict hypergraph the j-codegrees are O(n^3), O(n^2), O(n), O(1) for j=2,3,4,5, so 2-cycle counts are n^8, n^7, n^6, n^5, below the thresholds n^{8.2}, n^{7.4}, n^{6.6}, n^{5.8} needed for the uncrowded-hypergraph bound; the log gain is therefore credible.

### 7. [1.7 | ok] n_k <= (3k)^5 (FlaredRain's forum argument) is correct.

- **Estado:** `proved_rigorously` · **confianza:** 0.97

Re-derived: M4 <= C(n,2)(n-2)/2 (for a pair ab and a third point c, the only other candidate d lies on the mirror image of circle abc in line ab, which holds at most one more point); M5 <= sum_a sum_rho C(s_rho(a),2) with s_rho(a) <= n-1 and sum_rho s_rho(a) = C(n-1,2), so M5 < n^4/4; t_rho <= n(n-1)/3 (each circle of radius rho has exactly 3 points, each pair lies on <= 2 such circles) so M6 <= (1/2)(n(n-1)/3)C(n,3) < n^5/36. With p = n^{-4/5}: E[X - Y] >= (35/36)n^{1/5} - 1 - n^{-1/5}; at n = (3k)^5 this is (35/12)k - 1 - 1/(3k) >= k. Subsets of rainbow sets are rainbow and general position is hereditary.

### 8. [1.8 | ok] Ranbaixin's GitHub repository exists and proves n_k >= c k^2 loglog k/log k (explicitly n_k > 10^{-4} k^2/(320004 d), d ~ 2 log k/loglog k); I checked the proof line by line and found no error.

- **Estado:** `proved_rigorously` · **confianza:** 0.93

URLs https://github.com/Ranbaixin/distinct-circumradii-lower-bound , PAPER.md at commit 5fe4bea576d09f87afb7f7a8319f263b048c546f (GitHub API: single commit, 2026-12-16T06:08:31Z). Companion Lean repo https://github.com/Ranbaixin/palomar-sidon-shell (single commit 8b8bcde7..., 2026-12-16T16:54:09Z; statement n_k > k^2 loglog k/(640000000000000 log k) for k >= 64^32); Palomar registry entry PALOMAR-2026-12-20-000038 (registered 2026-12-20, Lean build verified 2026-12-17). Paper is AI-assisted (OpenAI Codex), no peer review. Steps verified by me: (i) rainbow + general position => Sidon (half-turn about the common midpoint); (ii) energy lemma: Sidon B of size k in L∩D_R, symmetric S in Lambda∩D_t with |S|=m>=k gives |L∩D_{sqrt(R^2+t^2)}| >= k^2/8 (at least m/2 shifts with b.s<=0; sum r(y)^2 <= km+m(m-1); Cauchy–Schwarz); (iii) parameters d^d<=k^2<(d+1)^{d+1}, X=k^{2/d} in [d,2d), prime 100^d<p<2*100^d, v_d R^d = c_0 p k^2 gives 10 sqrt(d) X <= R <= 100 sqrt(d) X and dh/R <= 1/20; annulus count >= (0.95 - e^{-0.95}) v_d R^d; pigeonhole on squared norms loses 80001 d; (iv) random affine hyperplane mod p: pairwise independence (vectors (z,-1) independent mod p since 2R<p), Chebyshev, separation failure <= 7.5^d/p, Markov for |L∩D_U| with failure 8 c_0 e^5 < 0.12; (v) pigeonhole on Z^d∩D_{t/2} gives >= c_0 (1.4)^d k >= k shifts; (vi) no three collinear by the convexity identity (1-l)|x|^2 + l|z|^2 - |y|^2 = |x-y||y-z| > d; (vii) generic linear projection to the plane keeps injectivity, non-collinearity and non-concyclicity (nonzero determinant polynomials in both the independent and dependent cases). All inequalities check for large d.

### 9. [1.9 | ok] Other public 2025-26 material on 827 does not change the general bounds: resulting state of the art is c k^2 loglog k/log k <= n_k <= O(k^5/log k) (fully written: (3k)^5).

- **Estado:** `verified_fact` · **confianza:** 0.85

Zenodo 10.5281/zenodo.24699879 (Yi Yu, 30 Nov 2026, AI-generated pipeline, no human review): n_k >= c k^{5/3}/(log k)^{1/3} — weaker than the June 2026 forum bound. erdosproblems.ai wiki page E0827 (Plasma AI) summarises: refereed O(k^9); claimed O(k^5/log k), n_4=7, lower bound k^{2-o(1)}. MathWorld Circumradius page (updated 21 Dec 2026) lists O(k^9), n_5<=37, n_4=7, hyperbola five-point threshold 13. erdosproblemaday.com/problem/827 (run by an individual with an AI assistant): status OPEN; 14 partial submissions, 12 of them from the repository's author, verdicts mostly PARTIAL/UNVERIFIED (one VERIFIED for the hyperbola constructions y4dv9r). Web/arXiv/Zenodo searches found no other claim of an upper bound below k^5/log k.

### 10. [2.1 | ok] Sharir–Zahl, arXiv 1604.07877 (JCTA 150 (2017) 1-35): Theorems 1.1, 1.2, 1.3, Definition 3.1, Lemma 3.1 exist and say what the repository attributes to them.

- **Estado:** `verified_fact` · **confianza:** 0.96

URL https://arxiv.org/pdf/1604.07877 (v1; local copy data/1604.07877.md, lines 153-156, 173-180, 271-286, 1878-1884, 1910-1932, 2045-2052, 2112-2125). Thm 1.1: n algebraic plane curves of degree <= D, no two sharing a component, can be cut into O_D(n^{3/2} log^{O_D(1)} n) Jordan arcs (open arcs), each pair meeting in at most one point. Thm 1.2: n Jordan arcs, each inside a curve of degree <= D, pairwise finite intersections, X = total number of pairwise intersections: cut into O_D(n + X^{1/2} n^{1/2} log^{O_D(1)} n) pseudo-segments. Def 3.1: an s-dimensional family of plane curves of degree <= D is an algebraic variety F of dimension s in the projective space PR^{C(D+2,2)} of coefficient vectors; its degree is called the complexity K (F may be reducible; Section 3.4 treats components separately). Thm 1.3 (precise form): n curves from such a family, no two sharing an irreducible component, m points: I = O_{s,D,K,eps}(m^{2s/(5s-4)} n^{(5s-6)/(5s-4)+eps}) + O_D(m^{2/3} n^{2/3} + m + n). Lemma 3.1: I = O_D(m^{2/3} n^{2/3} + n^{3/2} log^{O_D(1)} n + m) (log exponent unspecified, matching the repo's 'kappa'); Remark 3.3: I = O_D(m^{2/3}X^{1/3} + m + n + n^{1/2}X^{1/2} log^{O_D(1)} n). Repo restatement in incidences.md (q=(5s-4)/2: n^{s/q} M^{1-1/q+zeta} + n^{2/3}M^{2/3} + n + M) is algebraically identical. No erratum found by search.

### 11. [2.2 | ok for the citation; conjecture open] Zahl, arXiv 1807.06580 = Counting higher order tangencies for plane curves (CPC 29 (2020) 310-317). Theorem 3: n irreducible plane curves in C^2 determine O(n^{(k+2)/(k+1)}) k-th order tangencies. Conjecture 5: n irreducible algebraic curves in R^2 can be cut into O(n^{(k+2)/(k+1)+eps}) Jordan arcs with each pair of arcs meeting at most k times. No proven case with k >= 2 was found.

- **Estado:** `open` · **confianza:** 0.8

URL https://arxiv.org/pdf/1807.06580 (v2, 3 Dec 2019; local data/1807.06580.md lines 29, 37, 41, 43). Theorem 3 counts sum_p m_{k,C}(p) (curves tangent to order >= k to another curve at p, smooth points), constants depending on k and the maximum degree. Conjecture 6: n points and n irreducible plane curves have O(n^{4/3}) incidences; Zahl remarks that the k=2 case of Conjecture 5 would give O(n^{7/5+eps}) via the crossing lemma, and that Theorem 3 is sharp over finite fields (Conjecture 14). Status check: k=1 is Sharir–Zahl Thm 1.1 (2017, with polylog instead of n^eps); arXiv API searches (higher-order tangencies; cutting + pseudo-segments/pseudo-circles; 'at most twice') and web searches return no paper proving any k >= 2 case; the only new cutting result is Chan–Zheng (Dec 2026) for circles/parabolas with k=1. Note: for fixed degree, Sharir–Zahl Thm 1.3 already gives balanced exponent (7s-6)/(5s-4) < 7/5, so the 7/5 consequence would be new only as a degree-uniform exponent. The repository's wording of the conjecture (README l.114-118, cutting.md, SUBMISSION.md:78) is accurate; its claim to PROVE the k=2 case has no external support.

### 12. [2.3 | ok] Guth, arXiv 1410.8871 (Polynomial partitioning for a set of varieties; Math. Proc. Camb. Phil. Soc. 159 (2015) 459-469): Theorems 0.1, 0.2, 0.3 and 1.2 as cited.

- **Estado:** `verified_fact` · **confianza:** 0.96

URL https://arxiv.org/pdf/1410.8871 (v2; local data/1410.8871.md lines 28-30, 144-146, 205-208, 531-608). Thm 0.1 (= Guth–Katz Thm 4.1): finite X in R^n, D >= 1: nonzero P of degree <= D with each component of R^n \ Z(P) containing <= C_n D^{-n}|X| points. Thm 0.2 (= Solymosi–Tao Thm A2): a k-dimensional variety in R^n defined by m equations of degree <= d meets at most C(d,m,n) D^k components of R^n \ Z(P), deg P <= D. Thm 0.3 (main): Gamma a set of k-dimensional varieties in R^n, each defined by <= m equations of degree <= d; for every D >= 1 there is nonzero P of degree <= D with each component meeting <= C(d,m,n) D^{k-n}|Gamma| members. Thm 1.2 (Borsuk–Ulam variant): on X_s = product of spheres S^{2^{j-1}}, j=1..s (dimension 2^s - 1), continuous functions f_v (v in Z_2^s \ {0}) with f_v(Fl_j x) = (-1)^{v_j} f_v(x) have a common zero. Repo uses (incidences.md, nested.md, paths.md, cutting.md) are consistent with these statements (constants depend on d,m,n; repo re-derives explicit degree dependence itself via Barone–Basu).

### 13. [2.4 | ok] Barone–Basu, arXiv 1104.0636 (Refined bounds on the number of connected components of sign conditions on a variety; DCG), Theorem 1.1.

- **Estado:** `verified_fact` · **confianza:** 0.95

URL https://arxiv.org/pdf/1104.0636 (v4; local data/1104.0636.md lines 324-402). R real closed; Q, P finite sets of polynomials in k variables; deg Q <= d_0 on Q; Zer(Q) of real dimension k' <= k; |P| = s, degrees d_P. The number of semi-algebraically connected components of all realizable sign conditions of P on Zer(Q) is at most sum over subsets I of P with |I| <= k' of 4^{|I|} ( C(k+1, k-k'+|I|+1) (2d_0)^{k-k'} d_I max_{P in I}{2d_0, d_P}^{k'-|I|} + 2(k-|I|+1) ), d_I = product of d_P; if all d_P <= d this is at most sum_{j=0}^{k'} 4^j C(s+1,j) ( C(k+1,k-k'+j+1) (2d_0)^{k-k'} d^j max{2d_0,d}^{k'-j} + 2(k-j+1) ), i.e. (sd)^{k'} d_0^{k-k'} O(1)^k when 2d_0 <= d. The repo's applications (O(D^3) components for a 3-dimensional degree-6 variety in R^4 cut by one polynomial of degree 2D; O_m(d^{m-e}K^e) chambers met by a degree-d zero set of dimension e) follow from this formula with s=1.

### 14. [2.5 | ok] Agarwal–Aronov–Ezra–Zahl, arXiv 1812.10269 (SIAM J. Comput. 50 (2021) 760-787): Proposition 2.5 and Theorem 3.6 as cited.

- **Estado:** `verified_fact` · **confianza:** 0.95

URL https://arxiv.org/pdf/1812.10269 (v2; local data/1812.10269.md lines 413-427, 1136-1160, 2507-2509). Prop 2.5 (attributed to Guth): for a family S of semi-algebraic sets in R^d of dimension <= g and complexity <= b and each k >= 1 there is a (k,alpha)-partitioning tuple (P_1..P_k, deg P_j <= d 2^{j/d}; each realised sign condition meets <= |S|/alpha sets) with alpha = Omega(2^{k(1-g/d)}), the implied constant hiding 1/b^{O(d)}; remark: Guth's version is for varieties and extends to semi-algebraic sets. Thm 3.6: for any D >= 1 there is a nonzero P of degree <= D such that each cell of R^d \ Z(P) is crossed by O(n/D^{d-g}) sets of S (computable in O(n Poly(D) + e^{Poly(D)}) expected time). Also Thm 5.4: n curves of degree <= b cut into O(n^{3/2+eps}) pseudo-segments algorithmically. Repo usage (cutting.md: d=4, g=1 gives O(b^4) cells each meeting A_D m/b^3 lifted curves; neighbors.md: d=3, g=1) matches.

### 15. [2.6 | ok, original not fetched] Pach–Sharir incidence theorem for curves with k degrees of freedom: I = O(m^{k/(2k-1)} n^{(2k-2)/(2k-1)} + m + n).

- **Estado:** `verified_fact` · **confianza:** 0.9

Original (Combin. Probab. Comput. 7 (1998) 121-127) is not on arXiv and publisher pages were not retrievable; statement confirmed from two papers that quote it: Sharir–Zahl 1604.07877 Sec. 1.1 and Appendix B (m points, n curves, any two curves meet <= t times, any s points lie on <= t curves: O_{s,t}(m^{s/(2s-1)} n^{(2s-2)/(2s-1)} + m + n); purely topological hypotheses) and Suk–Zhou 2612.07619 Thm 1.5 (t-intersecting curves: O_t(m^{(t+1)/(2t+1)} n^{2t/(2t+1)} + m + n), same theorem with k = t+1). Suk–Zhou also state that for t >= 2 tightness is open and the best lower bound is still Omega(m^{2/3}n^{2/3} + m + n).

### 16. [2.7 | ok] Best known bounds for circles/pseudo-circles as of 21 Dec 2026, and lower bounds for cutting numbers.

- **Estado:** `verified_fact` · **confianza:** 0.88

From Chan–Zheng arXiv 2612.08300 (Table 1 and Sec. 6; local data/2612.08300.md lines 46-60, 162, 184-192, 998-1005), Suk–Zhou arXiv 2612.07619 (Thm 1.6, Cor. 1.7), Sharir–Zahl Remark 3.2, and Crossref for JLMS 112(4) e70324. Cutting into pseudo-segments: pseudo-parabolas O(n^{5/3}) with lower bound Omega(n^{4/3}) (Tamaki–Tokuyama 1998); O(n^{8/5}) (Pinchasi–Radoičić / Agarwal et al. 2004); O(n^{3/2} log n) (Marcus–Tardos 2006); O(n^{3/2}) (Janzer–Janzer–Methuku–Tardos 2025); pairwise-intersecting pseudo-circles O(n^{4/3}); circles O(n^{3/2+eps}) (Aronov–Sharir 2002); 3-parameter algebraic pseudo-circles O(n^{3/2}(log n)^{O(alpha(n)^s)}); bounded-degree algebraic curves O(n^{3/2} polylog) (Sharir–Zahl). New: Suk–Zhou (4 Dec 2026): n pseudo-circles/pseudo-parabolas with X crossings cut into O(n + sqrt(nX)) pseudo-segments; incidences O(m^{2/3}X^{1/3} + m + n + sqrt(nX)), and for circles O(m^{2/3}X^{1/3} + m^{6/11}n^{1/11}X^{4/11} + m + n). Chan–Zheng (4 Dec 2026, 17 pp., AI-originated per its disclosure): n circles or n vertical parabolas cut into O(n^{13/9+eps}) pseudo-segments; incidences improve from O(m^{6/11}n^{9/11} + m^{2/3}n^{2/3} + m + n) to O*(m^{8/15}n^{37/45} + m^{2/3}n^{2/3} + m + n), balanced case n^{15/11} -> n^{61/45} (general formula m^{(6rho-6)/(9rho-8)} n^{(7rho-6)/(9rho-8)} for cutting exponent rho). Earlier circle bound with log^{2/11} factor (Agarwal et al./Marcus–Tardos) confirmed only through Sharir–Zahl's remark; original papers not fetched. Only general lower bound for cuts: Omega(n^{4/3}).

### 17. [3.1 | ok] arXiv 2611.31550 exists: Michel Coste, An Introduction to Semialgebraic Geometry (v1, 23 Nov 2026, math.AG, 78 pp.; the Oct 2002 lecture notes). Theorems 3.18, 3.20, 4.1 and Corollary 4.2 are as the repository uses them.

- **Estado:** `verified_fact` · **confianza:** 0.96

URL https://arxiv.org/abs/2611.31550 (metadata via arXiv OAI and abs page; PDF scraped, local data/2611.31550.md lines 3390, 3473, 3623-3626, 3645-3652). Thm 3.18: dim f(S) <= dim S for a semialgebraic map (equality if injective). Thm 3.20: semialgebraic dimension equals dimension of the Zariski closure. Thm 4.1 (Hardt): a continuous semialgebraic map p: A -> R^k is semialgebraically trivial over the pieces of a finite semialgebraic partition of R^k, compatibly with finitely many prescribed subsets. Cor. 4.2: {b : dim p^{-1}(b) = d} is semialgebraic of dimension <= dim A - d. Repo citations: incidences.md:179, RESEARCH.md:248, 2602, two.md:114, triples.md:46 — accurate. (#page anchors not checked exactly.)

### 18. [3.2 | ok] arXiv 2611.32426 exists: Michel Coste, An Introduction to O-minimal Geometry (v1, 24 Nov 2026, math.AG/math.GT, 82 pp.). Theorems 2.9, 2.10, 6.6 and the mention of Wilkie's theorem are as cited.

- **Estado:** `verified_fact` · **confianza:** 0.96

URL https://arxiv.org/abs/2611.32426 (local data/2611.32426.md lines 139, 784-794, 3852, 4050-4058). Thm 2.9 (uniform finiteness): definable A in R^n with all fibres A_x finite has a uniform bound on fibre cardinality. Thm 2.10: cell decomposition adapted to finitely many definable sets. Thm 6.6: C^k cell decomposition adapted to finitely many definable sets. Wilkie's o-minimality of R_exp is mentioned in Sec. 1.1 and Sec. 5.8. Repo citations: definable.md:100, chords.md:314, 336, RESEARCH.md:1566 — accurate.

### 19. [3.3 | mismatch] '2612.02192' is not an arXiv reference: the repository links hexagonmath.org/pdf/2612.02192v4 (Qiyuan Gu, lattice sphere packings of density d^{3-o(1)} 2^{-d}); arXiv:2612.02192 is an unrelated eess.IV paper.

- **Estado:** `mismatch_found` · **confianza:** 0.95

https://arxiv.org/abs/2612.02192 = Xiang et al., Beyond perceptual quality: estimating the fidelity of surgical video restoration from imperfect re-observations (1 Dec 2026). https://hexagonmath.org/abs/2612.02192 and /pdf/2612.02192v4 exist (26 pp., v4 15/20 Dec 2026): Theorem 1.1 there asserts Delta_d >= Delta_d^L >= 2^{-d} d^3 exp(-C_* (log d)^{2/3}(loglog d)^{1/3}), C_* = 3(169 pi/336)^{1/3}, claimed to disprove a conjectured upper bound of Venkatesh. So the repo's attribution of p_d >= d^{3-o(1)} to 'Gu, Theorem 1.1' (packing.md:64, RESEARCH.md:1049) matches the document, and the repo explicitly treats it as conditional. But Hexagon states it performs no peer review, and the record is labelled primarily AI-generated with the tag "Human understanding: no parts" (Hexagon record); the author comment says it was deliberately not posted on arXiv; tools listed: GPT-6.3 Astra, Claude Opus 5.5, Lean 4. The unconditional input used instead is Klartag, Invent. Math. 244 (2026) 1251-1279 (doi 10.1007/s00222-026-01412-w, confirmed in Crossref).

### 20. [3.4 | ok] arXiv 2612.07619 exists: Andrew Suk, Su Zhou, Planar r-divisions with boundary control and applications (4 Dec 2026). Theorem 1.6 concerns pseudo-circles/pseudo-parabolas, as the repository says.

- **Estado:** `verified_fact` · **confianza:** 0.96

URL https://arxiv.org/abs/2612.07619 (local data/2612.07619.md lines 377-433). Thm 1.6: n pseudo-circles or pseudo-parabolas with X crossings can be cut into O(n + sqrt(nX)) pseudo-segments (answers a question of Marcus–Tardos). PRIOR-ART.md:202 states it concerns pseudo-circles/pseudo-parabolas and that its two-intersection hypothesis is not available for comparison sextics — accurate.

### 21. [3.5 | ok] arXiv 2612.08300 exists: Timothy M. Chan, Da Wei Zheng, Cutting Circles and Parabolas into Fewer Pseudosegments (4 Dec 2026).

- **Estado:** `verified_fact` · **confianza:** 0.96

URL https://arxiv.org/abs/2612.08300 . Thm 1.1: any n circles or parabolas can be cut into O*(n^{13/9}) pseudo-segments. RESEARCH.md:255 ('concerns circles and parabolas; hypotheses do not cover the sextics') and :537 are accurate. Unrefereed; the paper discloses that the first sub-3/2 bound was produced by an AI system on 9 Nov 2026 and then rewritten by the authors.

### 22. [3.6 | ok] arXiv 2612.31315 exists: Paige Bright, Kevin Ren, Hong Wang, Sharp Higher Dimensional Radial and Bourgain-type Projection Estimates (18 Dec 2026, math.CA, 54 pp.).

- **Estado:** `verified_fact` · **confianza:** 0.95

URL https://arxiv.org/abs/2612.31315 (arXiv OAI metadata). Abstract: sharp radial projection estimates in R^n from the resolved planar Furstenberg problem, and Bourgain-type projection estimates with dimension/non-concentration hypotheses. RESEARCH.md:830 only says it uses dimension hypotheses and is not used as an input — consistent.

### 23. [3.7 | ok, unrefereed source] The Ten Advances PDF exists (OpenAI, Ten Advances in Mathematics and Theoretical Computer Science, 253 pp., 'Updated August 6, 2026') and contains the statements the repository cites with the cited numbering.

- **Estado:** `verified_fact` · **confianza:** 0.9

URL https://cdn.openai.com/pdf/ten-proofs-oai.pdf (first 80 of 253 pages parsed; local data/ten-advances-p1-80.md). Chapter 1 (sphere packing): Thm 1.1 LP_d^{1/d} -> sqrt(e/(2 pi)), hence Delta_d <= 2^{-(0.6044...+o(1))d}; Prop 3.1 (line 558): for 0<c<1/pi and d large, every radial Schwartz g with g-hat = ±g and g(0)=0 has L^1 mass on |x| < c sqrt(d) at most C_c e^{-gamma_c d} ||g||_1 — matches projection.md:292. Chapter 2 (binary and spherical codes): residual Gram decomposition (53) (line 6030-6044: <Theta_x,Theta_y>_HS = (t(x,y) - Lambda) K(x,y), K = tr(P_x P_y)); Thm 4.2 (line 6189: A(n,s) <= (1-s)/(d(Lambda-s)) * sum D_lambda); interlacing condition (82); Lemma 7.2 / (86) (liminf lambda_max >= 2 Gamma_r); (87),(88) dimension rates; (93),(95); Thm 8.3 (line 8568: hierarchy limit = (1/2) log_2(2 pi/e)). All match the uses in projection.md lines 53-100. Caveat: company-released, AI-generated proofs (OpenAI states Lean formalisations exist, github.com/openai/ten-proofs); I found no independent expert review; the repo itself says it did not reprove these chapters. Only the repo's lower-bound CONSTANT (0.3089...) depends on it, not the order k^2 loglog k/log k.

### 24. [3.8 | ok] arXiv 1607.03600 (Raz, Sharir, de Zeeuw, The Elekes–Szabó Theorem in four dimensions), Theorem 1.1 as cited (curves.md:107, arithmetic.md:227, PRIOR-ART.md:154).

- **Estado:** `verified_fact` · **confianza:** 0.95

URL https://arxiv.org/pdf/1607.03600 (v2; local data/1607.03600.md line 66 ff.). F in C[x,y,s,t] irreducible of degree delta with none of F_x,F_y,F_s,F_t identically zero. Either (i) for all finite A,B,C,D in C: |Z(F) ∩ (A×B×C×D)| = O(|A|^{2/3}|B|^{2/3}|C|^{2/3}|D|^{2/3} + |A||B| + |A||C| + |A||D| + |B||C| + |B||D| + |C||D|), constant polynomial in delta (O(n^{8/3}) balanced); or (ii) outside a 2-dimensional subvariety, Z(F) is locally of the form phi_1(x)+phi_2(y)+phi_3(s)+phi_4(t)=0 with analytic invertible phi_i. A real analogue is asserted with proof omitted. Applications include four-point circles on plane curves of degree >= 5.

### 25. [3.9 | ok] arXiv 1212.5966 (Cohn, Zhao, Sphere packing bounds via spherical codes; Duke Math. J. 163 (2014)), Theorem 3.4 and its proof are as cited.

- **Estado:** `verified_fact` · **confianza:** 0.96

URL https://arxiv.org/pdf/1212.5966 (local data/1212.5966.md lines 670-770). Thm 3.4: for pi/3 <= theta <= pi, Delta^{LP}_{R^n} <= sin^n(theta/2) A^{LP}(n,theta). The proof builds, from a positive-definite spherical function g, the Euclidean radial kernel f(x-y) = integral over B_R(x)∩B_R(y) of g(cos angle xzy) dz with R = 1/sin(theta/2), shows f is positive definite, f(0) = vol(B_R) g(1), f-hat(0) = vol(B_R)^2 * mean(g). This is exactly the 'transform from a spherical weight to a Euclidean kernel' attributed in PRIOR-ART.md:308, projection.md:31, angular.md:34.

### 26. [3.10 | ok] arXiv 2510.12191, 2605.03181, 2409.03128, 2409.01343, 2501.09470 exist and match the repository's attributions.

- **Estado:** `verified_fact` · **confianza:** 0.94

2510.12191: Orit E. Raz, Expansion of trivariate polynomials using proximity (14 Oct 2025; also SoCG 2026, LIPIcs 367, art. 86, doi 10.4230/LIPIcs.SoCG.2026.86): |f(A,B,C)| = Omega(n^{5/3-eps}) for f = (x-y)^2 + (phi(x)-z)^2, deg phi >= 3, extending Solymosi–Zahl proximity — matches 'three-coordinate proximity method' (close.md:29, definable.md:36). 2605.03181: Bailleul, Riblet, On the largest Sidon subset in a finite subset of R^N (4 May 2026): Thm 2.1 F_N(n) >= (1/(3 sqrt 3)+o(1)) sqrt n for every N; Thm 2.2 the same for H(n) in Z — matches. 2409.03128: Pach, Zakharov, Ruzsa's problem on Bi-Sidon sets (Combinatorica 45(2), art. 26, 2025, doi 10.1007/s00493-025-00151-5): |S_bi(A)| >= |A|^{1/3+7/78+o(1)}; pp. 4-6 contain the Freiman embedding into F_p^d and a uniformly random affine image of the parabola with 3- and 4-point probability estimates — matches PRIOR-ART.md:251-255. 2409.01343: Tao, Planar point sets with forbidden 4-point patterns and few distinct distances: Lemma 1.7 (four prescribed distinct grid points lie in the random truncated parabola with probability O(1/p^4)) — matches. 2501.09470: Bloom, Control and its applications in additive combinatorics: Theorem 7 (every finite real A has a bi-Sidon subset of size >> |A|^{122/285-eps}) — exists; relevance to 'four-point estimates' is loose but not wrong.

### 27. [3.11 | ok with one minor mismatch] All remaining arXiv identifiers in the repository (32 distinct ids in total) exist with the expected papers.

- **Estado:** `verified_fact` · **confianza:** 0.9

Checked via arXiv OAI metadata: 1503.02173 Guth–Zahl (Algebraic curves, rich points, and doubly-ruled surfaces), 2309.04097 Ren (Discretized Radial Projections in R^d), 1612.00908 Chernikov–Galvin–Starchenko (Cutting lemma and Zarankiewicz's problem in distal structures), 2509.06935 Ghosal–Goenka–Keevash, 1407.5705 Fox–Pach–Sheffer–Suk–Zahl, 1906.05843 Walsh, 1908.11575 Sauermann, 1208.4714 Green–Tao, 1005.1881 Breuillard–Green–Tao, 1611.07880 Hidalgo–Reyes-Carocca–Vega, 1112.4078 D'Aquino–Kuhlmann, plus all ids above. Minor mismatch: 1401.4851 is Henning–Löwenstein (characterisation of equality in the Chvátal–McDiarmid theorem), cited in reconstruction.md:97 and RESEARCH.md:2774 as if it were the Chvátal–McDiarmid theorem itself (it only quotes the 1992 Combinatorica result tau(H) <= (n + floor(k/2) m)/floor(3k/2)). Internal statements/numbering of these extra papers were not checked.

### 28. [4 | ok] Spot checks: the repository's restatements and applications of the verified external theorems are formally consistent with the sources.

- **Estado:** `verified_fact` · **confianza:** 0.8

Checked passages: incidences.md §3 (Sharir–Zahl Thm 1.3 with q=(5s-4)/2, family complexity independent of P, reducible parameter varieties allowed), filter.md:164-171 (rich-curve inequality derived correctly from Thm 1.3), visits.md:185-196 and curvature.md:136-140 (Thm 1.2 with X = O(w^2) gives O(w^{3/2} polylog)), incidences.md:304-336 and paths.md:64-82 (Guth 0.1/1.2 and Barone–Basu 1.1 with one cutting polynomial), nested.md:264-268 (Guth 0.3 for hypersurfaces), cutting.md:88-98 (AAEZ Thm 3.6 with d=4, g=1). No misquotation found. This does NOT validate the repository's own new arguments built on top of them.

### 29. [5] Most consequential discrepancies / risks for the repository's claims.

- **Estado:** `mismatch_found` · **confianza:** 0.85

(a) No fabricated references: every arXiv id, including all 2611.*/2612.* ones, exists and matches; the only identifier problem is the Hexagon id 2612.02192 (item 3.3). (b) The repository's headline upper-bound claims have NO external support: cutting.md claims the bounded-degree k=2 case of Zahl's Conjecture 5 (open in the literature for every k >= 2); README l.101-104 (neighbors.md Thm 1) claims N^{15/11+o(1)} incidences for N points and N curves of any fixed degree, i.e. the 2002 circle exponent that was only beaten in Dec 2026, for all bounded-degree curves — stronger than Sharir–Zahl's (7s-6)/(5s-4) for every s >= 4 and stronger than the n^{7/5+eps} Zahl says would follow from his conjecture; n_k <= k^{375/79+o(1)}, h(n) >= n^{79/75-o(1)} (and the earlier 1045/217) all depend on the repository's own unreviewed 'comparison theorem' (triples.md Thm 1). Earlier exponents (34/7, 136000/28003, 2725/562, 1025/212) rest on Sharir–Zahl + Guth + Barone–Basu plus the repo's own arguments. I could neither confirm nor refute the comparison theorem; simple test families (convex/concave, sinusoid approximants) do not contradict it, and the claimed N^{4/3+eps} cutting bound does not violate any known lower bound. (c) Public upper bound O(k^5/log k) rests on an unpublished 2015 manuscript with a sketched proof; erdosproblems.com itself still shows k^5. (d) Several inputs are non-peer-reviewed and largely AI-generated: Ranbaixin's lower bound (which I verified), OpenAI's Ten Advances (affects only the lower-bound constant), Gu's Hexagon preprint (conditional), the #104 Lean claims, tracker verdicts on erdosproblemaday.com. (e) Published n_5 <= 37 has a proof gap (not used by the repo). (f) Minor: 1401.4851 cited as the Chvátal–McDiarmid theorem; overview.md still advertises 34/7 while README advertises 375/79.

## Puntos débiles declarados por el agente

- Theorem statements are faithful mathematical restatements, not verbatim quotations (copyright constraint); verbatim text is in the scratch files with the line numbers given.
- URL #page anchors used by the repository were not verified page-by-page (the PDF-to-text conversion does not preserve page breaks reliably); only statement numbers and contents were checked.
- Original papers of Pach–Sharir (1998), Aronov–Sharir (2002), Agarwal et al. (2004), Marcus–Tardos (2006) and Tamaki–Tokuyama (1998) could not be fetched (paywalled / abstracts elided); their bounds are reported as quoted in Sharir–Zahl 2017, Chan–Zheng 2026 and Suk–Zhou 2026.
- Several secondary pages (GitHub READMEs/issues, MathWorld, Zenodo, erdosproblems.ai wiki, erdosproblemaday.com, isitsolved.com, Palomar JSON, Crossref) were read through WebFetch's summarising model rather than raw text; details such as dates and verdict labels come from those summaries.
- Absence of progress on Zahl's Conjecture 5 for k >= 2 and absence of other upper-bound claims for #827 are based on keyword searches (arXiv API, web); a search cannot prove non-existence, and I had no citation-graph tool.
- Only the first 80 of 253 pages of Ten Advances were parsed (covers chapters 1-2, which are the ones cited).
- I did not assess the correctness of the AI-generated external sources (Ten Advances, Gu's Hexagon preprint, Chan–Zheng, the #104 formalisations) nor of the repository's own proofs; in particular the comparison theorem in triples.md was neither confirmed nor refuted.
- My verification of Ranbaixin's proof and of the (3k)^5 argument is a careful reading, not a formal check; the O(k^5/log k) claim was only sanity-checked at the level of codegree conditions.
- Only the internal statements of the papers named in the task were checked in detail; for the other cited arXiv ids (Guth–Zahl, Ren, Chernikov–Galvin–Starchenko, Ghosal–Goenka–Keevash, Fox et al., Walsh, Sauermann, Green–Tao, BGT, Hidalgo et al.) only existence, title and authors were verified.
