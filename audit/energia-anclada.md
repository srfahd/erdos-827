# Energía anclada y conflictos de cinco puntos: informe del agente

Nota: la cota (A) PE ≪ n^{135/34+ε} ya está contenida en `pivots.md`, Teorema 1 (tomando u = n^{5/17}); la identidad 4R² = Σ|p_i|² en xy=1 está en `units.md` y la independencia de signos en `hyperbola.md` §1. Lo que añade este informe es una demostración más directa del lema de celdas, el recuento exacto en la configuración antipodal diádica y experimentos. La demostración de (A) fue comprobada paso a paso por el orquestador, y el recuento de (B) por fuerza bruta exacta para n ≤ 16 (`scripts/mio/hiperbola_bruta.py`).

## Resumen

The conjectured corollary is correct, conditional on the weighted incidence estimate of incidences.md Section 3 (which I audited by reading but did not fully re-derive): the pinned energy PE = sum over pivots and radii of m_rho(x)^2 is << n^{4-1/34+eps}, so E5 << n^{4-1/34+eps}.

- **Proof.** I give a complete proof that is simpler than the sketch. With one universal partition, every single radius class at every pivot meets only O(D^3) product cells, apart from O(D^2) exceptional points. This removes the log factor and the top-i device. The sketch itself also works after two small repairs.
- **Q remark.** Q <= (n/9) PE and T^2 <= (nL/9) PE hold, and conversely PE <= 2Q + binom(n,3). The theorem of incidences.md is exactly the pinned bound times n.
- **New consequence (conditional).** At least half the points have >> n^{35/34-eps} distinct circumradii through them.
- **Lower bound (unconditional).** The set {±(2^k, 2^-k)} on xy=1 is in general position and has exactly n(n-2)(n-4)/4 unordered 5-point conflicts.
- **Barrier (modulo the S-unit theorem).** Parameters from a finite-rank multiplicative group on a rectangular hyperbola give at most C(r) n^3 conflicts.
- **Numerics.** Exact computations up to n=400 show order-n^3 conflicts only for the antipodal rectangular hyperbola. Lattice-shell projections, other conics, cubics, spirals and random sets give 0 or O(1).
- **Single pivot.** Local searches found only Theta(N^2) energy. No general-position configuration with two full radius classes was found for N <= 8.

I found no rigorous improvement of the exponent 4-1/34 and no construction beyond n^3. With these tools the method cannot go below n^{15/4} even with ideal incidence bounds.

Everything is in scratch/pinned-e5/.

## Resultados

### 1. VERDICT ON THE COROLLARY (Theorem 1, conditional). Let m_rho(x) = #{unordered {a,b} in P\{x}: R(xab)=rho} and PE = sum_x sum_rho m_rho(x)^2. If the 'weighted estimate' of incidences.md Section 3 holds (any <= C n^{46/17} ordered quadruples have O(n^{3+eps}) incidences of P with their comparison curves), then PE <<_eps n^{135/34+eps} = n^{4-1/34+eps}. Hence ordered E5 = #{(x;a,b,c,d) distinct: R(xab)=R(xcd)} <= 4 PE << n^{4-1/34+eps}. The sketch in the task is correct after two repairs: (i) the copies/partition must respect separators of ALL pivots' radius sets at once (one universal partition; possible because only finitely many strict sign conditions are involved); (ii) wall pairs cost O(t^2 n) per pivot (harmless). Also m_i(x) <= n-1, not n/2 (harmless). A simpler argument below gives the same bound with no log factor and no 'top-i lists'.

- **Estado:** `proved_modulo_cited_theorems` · **confianza:** 0.85

Notation: R_x = set of radii at x; H_{x,s}(A,B)=|A-B|^2|A-x|^2|B-x|^2-4s^2 det(A-x,B-x)^2 (sign = sign of R(x,A,B)-s).
Step 0 (universal copies). For each x fix a finite set Sig_x of positive reals, disjoint from R_x, containing a number strictly between any two consecutive elements of R_x. Choose copies a' of the points with algebraically independent coordinates such that sign H_{x,s}(a',b') = sign H_{x,s}(a,b) (nonzero) for all x, all ordered pairs a!=b in P\{x}, all s in Sig_x: finitely many open conditions. Let D>=6, f the Guth-Katz partition polynomial of degree <=D for the copies: <= C1 D^2 cells Om_s, each with <= C0 n/D^2 copies; W = points whose copy lies on Z(f), |W| < binom(D+2,2) <= 3D^2 by algebraic independence. P_s = non-wall points with copy in Om_s. Call a cell small if |P_s|<=4 and put W+ = W u (points of small cells), |W+| <= C3 D^2.
Step 1. For every x and s>0, Z(H_{x,s}) meets at most C2 D^3 products Om_s x Om_t: these products are exactly the components of {f(A)f(B) != 0} in R^4, and Barone-Basu (k=4, k'<=3, d0=6, one polynomial of degree 2D >= 2 d0) bounds the components of Z(H_{x,s}) minus Z(f(A)f(B)) by O(D^3).
Step 2 (key lemma). For every x and rho in R_x, the ordered pairs (a,b), a != b in P\(W+ u {x}), with R(xab)=rho lie in at most 2 C2 D^3 products. Proof: let such (a,b) have cells (s,t). |P_t|>=5, so P_t\{x,a} has >=3 points, and at most 2 points d satisfy R(x,a,d)=rho (two circles of radius rho through x,a, each with at most one further point). Take d in P_t with R(x,a,d)=rho' != rho. If rho'>rho let s0 in Sig_x lie between rho and its successor in R_x: H_{x,s0}(a',b') < 0 < H_{x,s0}(a',d'), both points lie in the connected set Om_s x Om_t, so it meets Z(H_{x,s0}). If rho'<rho use the separator just below rho. Only two separators occur; apply Step 1.
Step 3. Let s_{s,t,rho}(x) be the number of such pairs in Om_s x Om_t and S_x = sum s_{s,t,rho}(x)^2. Cauchy-Schwarz over the <= 2C2 D^3 occupied products: m'_rho(x)^2 <= 2 C2 D^3 sum_{s,t} s_{s,t,rho}(x)^2. Pairs with an endpoint in W+: m''_rho(x) <= 4|W+| and sum_rho m''_rho(x) <= 2|W+| n, so sum_rho m''^2 <= 8|W+|^2 n. Since 2 m_rho = m'+m'': sum_rho m_rho(x)^2 <= C2 D^3 S_x + 4|W+|^2 n.
Step 4. sum_x S_x counts (x;(a,b),(c,d)) with equal radius, a,c in one cell and b,d in one cell. Those with a common endpoint: O(n^3). Otherwise x lies on the comparison curve of one of at most (sum_s |P_s|^2)^2 <= C0^2 n^4/D^4 quadruples (independent of x). With D = ceil(n^{11/34}) this is <= C n^{46/17}, so the weighted estimate gives sum_x S_x << n^{3+eps}.
Conclusion: PE <= C2 D^3 sum_x S_x + 4 C3^2 D^4 n^2 << n^{33/34+3+eps}. General form: PE << D^3 (n^3 + I(n; n^4/D^4)) + D^4 n^2.
Checks made: read incidences.md Sections 1-6; the three multiplicity arguments of Section 2 and both exponent tables are consistent; the explicit witness verified with sympy (H irreducible over Q, H(20,1)=0, H_x(20,1)=209382888, H(x,0) irreducible mod 7, restriction identity of Section 1); Barone-Basu abstract fetched (bound (sd)^{k'} d0^{k-k'} O(1)^k needs 2 d0 <= d).

### 2. Q <= (n/9) PE, T^2 <= (nL/9) PE for any list of L radii, and PE <= 2Q + binom(n,3). So the Q-bound and the main theorem of incidences.md are exactly the pinned bound times n: the proof never uses interaction between pivots beyond summing incidences.

- **Estado:** `proved_rigorously` · **confianza:** 0.97

T_rho = (1/3) sum_x m_rho(x), so T_rho^2 <= (n/9) sum_x m_rho(x)^2; sum over rho. For a list: T = (1/3) sum over at most nL pairs (x,rho), Cauchy-Schwarz. Reverse: PE = 3 binom(n,3) + 2 sum_{x,rho} binom(m_rho(x),2); each unordered pair of distinct equal-radius triangles shares at most 2 vertices, so the last sum is <= 2 sum_rho binom(T_rho,2) = Q - binom(n,3). Section 5 of incidences.md is literally Cauchy-Schwarz over (pivot, cell, cell, radius) groups, i.e. U_x^2 <= G_x S_x summed over x. With Theorem 1: Q << n^{169/34+eps} (no log), T^2 << n^{169/34+eps} L. Numerical consistency (n=400 hyperbola set): PE=126484400, Q=84216800.

### 3. Pinned distinct radii (conditional, same hypothesis as Theorem 1): at least n/2 points x of P have >> n^{35/34-eps} distinct circumradii among triangles through x (trivial bound: (n-2)/2).

- **Estado:** `proved_modulo_cited_theorems` · **confianza:** 0.85

binom(n-1,2)^2 = (sum_rho m_rho(x))^2 <= |R_x| E(x) with E(x)=sum_rho m_rho(x)^2; at least n/2 pivots have E(x) <= 2 PE/n << n^{101/34+eps}.

### 4. Theorem 2 (construction, unconditional). For every even n>=6, P = {eps(2^k, 2^{-k}): eps=+-1, 1<=k<=n/2} is in general position and has exactly n(n-2)(n-4)/4 unordered 5-point conflicts {x;{a,b},{c,d}} (ordered count 2n(n-2)(n-4)), and PE = n(n/2-1)(4n-11) ~ 2n^3. So max E5 >= n^3/4 - O(n^2) (unordered); every radius class at every pivot has size <= 4.

- **Estado:** `proved_rigorously` · **confianza:** 0.98

Points (t,1/t) on xy=1. A circle x^2+y^2+Dx+Ey+F=0 meets it where t^4+Dt^3+Ft^2+Et+1=0, so four points are concyclic iff t1t2t3t4=1; here |prod| >= 2^6, and a line meets the conic in <=2 points: general position. With e_i the symmetric functions of the 4 roots (e4=1): R^2=(D^2+E^2)/4-F=(e1^2+e3^2)/4-e2 and sum(t_i^2+t_i^{-2})=e1^2+e3^2-4e2, so 4R^2 = sum over the four intersection points of |p_i|^2 (fourth parameter 1/(t1t2t3)). For t_i=eps_i 2^{k_i}: 4R^2 = sum_{j in M}(4^j+4^{-j}), M={k1,k2,k3,k1+k2+k3} with multiplicities <=2; the fractional part is <=2/3<1 and the integer part has base-4 digits <=2, so 4R^2 determines M. Pinned at x: R(xab)=R(xcd) iff {k_a,k_b,k_x+k_a+k_b}={k_c,k_d,k_x+k_c+k_d}; the largest elements must agree, hence iff {k_a,k_b}={k_c,k_d}. Classes at x: binom(n/2-1,2) classes of 4 pairs (the sign choices; exactly 2 of the 6 pairs of pairs are disjoint), n/2-1 classes of size 2 ({-x,b},{-x,-b}) and n/2-1 singletons. Engine check: n=120,200,300,400 give 410640, 1940400, 6615600, 15760800 = n(n-2)(n-4)/4, identical for t=+-(3/2)^k, +-k, +-2^i3^j and for the model x^2-y^2=1.

### 5. Proposition 3 (barrier for group constructions on the rectangular hyperbola). Let G be a multiplicative subgroup of R_{>0} of finite rank r. There is C(r) such that any general-position set P={(t,1/t): t in T} with t^2 in G for all t has at most C(r)|T|^3 ordered 5-point conflicts. So geometric progressions, 2^i3^j-type parameters, powers of units etc. cannot beat n^3.

- **Estado:** `proved_modulo_cited_theorems` · **confianza:** 0.85

With u=t^2, h(u)=u+1/u: 4R(t1,t2,t3)^2=h(u1)+h(u2)+h(u3)+h(u1u2u3). A conflict at pivot w gives a solution in A^5, A={t^2}, of u+v+wuv+1/u+1/v+1/(wuv) = u'+v'+wu'v'+1/u'+1/v'+1/(wu'v') (at most 32 conflicts per solution). This is a 12-term unit equation with positive terms. Split a solution into minimal vanishing subsums; each block has terms of both sides and, by Evertse-Schlickewei-Schmidt, its ratio vector takes boundedly many values (depending on r). For fixed partition and ratios the solutions satisfy monomial equations z^d=const, d in the lattice L spanned by exponent differences inside blocks, so there are at most |A|^{5-rank L} of them (affine subspace in log coordinates). rank L>=2: the term u (exponent e1) shares a block with a right-hand term g, and v (e2) with some g'; right-hand exponents vanish in the u,v coordinates, so e1-g has u-coordinate 1 and e2-g' has u-coordinate 0, v-coordinate 1: independent. Sum over the finitely many partitions. Numerics (hyp_formula.py, m=50): zero non-sign coincidences for u=k, k^2, 2^k, phi^{2k}, (1+sqrt2)^{2k}, sqrt2^k, 2^i3^j; 45 of 63700 chance coincidences for small-height rationals.

### 6. Numerical findings on families (exact via two independent random 61-bit prime fingerprints, engine validated against Fraction brute force): among all families tested only the antipodal rectangular hyperbola has E5 of order n^3; everything else has E5u = 0 or O(1).

- **Estado:** `numerical_evidence` · **confianza:** 0.9

E5u/n^3 (PE/n^3, max E(x)/n^2): antipodal rect. hyperbola n=400: 0.2463 (1.976, 1.98), classes <=4. Random integer points n=300: 0 (0.495). One-branch hyperbola n=120: 0. Parabola (k,k^2) n=300: E5u=17. Cubic (k,k^3) n=300: 0. Ellipse, plain and antipodal, n=300: 0 (antipodal: E4u=44700 only). Generic rational projections of lattice shells Z^4 (|v|^2=15,21,33; n=192,256,384) and Z^3 (|v|^2=594; n=384): E5u=0, E4u about 4n^2, Qconf about 0.14-0.18 n^3 (6-point conflicts from central symmetry). Log-polar spirals rank 1 and 2 with their centre (n=300, 290): 0. Two antipodal hyperbolas (n=160): 237120 = sum of the two parts, no cross conflicts. Orthocentric-closed single-sign hyperbola set (n=120): E5u=0, 33676 classes of size 3 (4-point conflicts only). Mirror-symmetric sets are never in general position (isosceles trapezoids). Outputs: out_small.txt, out_large.txt, out_extra.txt, out_hyp_formula.txt.

### 7. Single-pivot problem (reformulations 1-3). The trivial bound E(x) <= N^3/2 (N=n-1) is attained as soon as either general-position condition is dropped, so no argument blind to those conditions (e.g. the Elekes-Sharir rotation framework, which only sees richness) can improve it. In general position all constructions found give Theta(N^2).

- **Estado:** `proved_rigorously` · **confianza:** 0.9

Regular N-gon (N odd) centred at x: R(x,a_i,a_j) depends only on |i-j|, giving (N-1)/2 classes of size N, E(x)=N^2(N-1)/2; only 'no four concyclic' fails. Points on a line at distance h from x with |a_i|=q^i: R(x,a_i,a_j)=q^{i+j}/(2h), E(x) about N^3/6; only 'no three collinear' fails. Inversion about x turns R(xab) into 1/(2 dist(x, line a*b*)), so E(x) counts pairs of spanned lines tangent to a common circle centred at x; in the rotation framework the N^2 curves have only 4-rich intersection points and the Guth-Katz count N^3 equals the trivial bound. General position examples: antipodal hyperbola gives E(x) about 2N^2 at every pivot (Theorem 2).

### 8. Local searches at one pivot found nothing super-quadratic. (a) Exact annealing over lattice points in the inverted picture (N=8..40): best E/N^2 between 0.78 and 1.59, decreasing with N, one large class plus small ones. (b) Newton/Levenberg-Marquardt search for two full radius classes (two 'necklaces') at one pivot, N=5..8: only degenerate or concyclic-about-pivot solutions, no general-position one. (c) Classes of sizes N and N-2 do exist numerically in general position (N=7..13), giving E(x)/N^2 = 1.69, 1.85, 1.96, 2.04, tending to 2.5; sizes N and N-1 were found only in mirror-symmetric (non-general-position) form.

- **Estado:** `numerical_evidence` · **confianza:** 0.75

(a) anneal_pivot.c, sets re-verified exactly after inversion by verify_anneal.py (general position checked exactly for N<=24): e.g. N=8 E=102, N=24 E=624 (classes 13 and 11), N=40 E=1240. (b) two_necklace4.py: N tangent lines of the unit circle with free angles, second Hamiltonian cycle of chords at common distance c2; N=6: 3 cycle types x 400 starts, N=7: 40 types x 60, N=8: 40 types x 40; solution types found: coincident points, concyclic about pivot, three collinear, pair collinear with pivot, three on a circle through pivot; zero in general position. For N=5 this is a theorem modulo the Poncelet-Darboux theorem: sides tangent to K1 and diagonals tangent to a concentric K2 force the circumscribing conic into the pencil of K1,K2, i.e. a concentric circle. (c) near_two_necklace.py, tolerance 1e-7.

### 9. Four-point conflicts are rigid: for x,a,b,b' with no three collinear and not concyclic, R(xab)=R(xab') iff b' lies on the mirror image of circle(xab) in line xa iff the conic centred at the midpoint of bb' through x,a,b is a rectangular hyperbola. Hence at each pivot the graph on pairs given by 4-point conflicts has maximum degree 2; on the antipodal hyperbola its components are 4-cycles, which is where the n^3 five-point conflicts come from; orthocentric quadruples give 3-cycles and no 5-point conflict.

- **Estado:** `verified_fact` · **confianza:** 0.9

First equivalence: the two circles of radius R through x,a are mirror images in line xa. Second: classical (the mirror circle passes through the orthocentre; a rectangular hyperbola through three points passes through their orthocentre and meets the circumcircle again at the antipode of the orthocentre; in parameters on xy=1: orthocentre -1/(t1t2t3), fourth concyclic point 1/(t1t2t3)). Exact rational test in run_extra.py: 297/297 mirror-circle points give a rectangular hyperbola centred at the midpoint, 295/295 non-conflict points do not.

### 10. Limits of the method (answer to (a)). The cell argument only detects radius classes with more than about D^3 = n^{33/34} pairs at a pivot. Even with an ideal Szemeredi-Trotter-type incidence bound the scheme PE << D^3(n^3 + I(n, n^4/D^4)) gives at best n^{15/4}. Asymmetric cells, cells in R^4, partitioning the pivots, and third moments with Bezout do not improve the exponent.

- **Estado:** `heuristic` · **confianza:** 0.6

A 3-dimensional level set meets about G^{3/4} of G cells in R^4 for any partition shape, and product cells with t,t' points per factor meet sqrt(tt')(sqrt t+sqrt t') products, minimised at t=t'. With I << n^{2/3}N^{2/3}+n+N and N=n^4/D^4 the terms are D^3 n^3, n^{10/3}D^{1/3}, n^4/D, balanced at D=n^{1/4}. Pivot cells with s parts cost s^{5/9} in Sharir-Zahl and gain only s^{17/36}. Third moment: sum m^3 <= K^2 * 36 n^6/t^4 never beats the trivial n^5. On a rectangular hyperbola the pinned function F_w(u,v)=h(u)+h(v)+h(wuv) is never of Elekes-Ronyai special form (sympy: numerator of d_u d_v log(F_u/F_v) is 2w(u-v)(u^3v^3w^2-1)), which suggests E5 << n^{11/3} for every set on such a hyperbola, but the hypotheses of the relevant theorems were not checked.

### 11. Whether E5 = n^{3+o(1)} is the truth in general position.

- **Estado:** `open` · **confianza:** 0.5

Known after this work: n^3/4 - O(n^2) <= max E5 (unordered) and, conditionally, E5 << n^{4-1/34+eps}. No rigorous improvement of the exponent 4-1/34 and no construction beyond order n^3 was found. All evidence (families, S-unit barrier, single-pivot rigidity experiments) is consistent with n^{3+o(1)}, but none of it excludes n^{3+c}.

## Puntos débiles declarados por el agente

- Theorem 1 and its corollaries are conditional on the weighted estimate of incidences.md (Sections 1-3). I checked the logic of the multiplicity arguments, the exponent tables and the explicit witness, but did not independently re-derive the semialgebraic dimension table (families of dimension 8/6/5 with uniform complexity).
- Sharir-Zahl Theorem 1.3 and the Guth-Katz partition theorem were used from memory (only the Sharir-Zahl abstract was fetched); Barone-Basu was checked against its abstract only, and needs D >= 6.
- Proposition 3 relies on the Evertse-Schlickewei-Schmidt theorem quoted from memory; its constant is astronomically large and it covers only finite-rank parameter groups on a rectangular hyperbola.
- The N=5 rigidity argument uses the Poncelet-Darboux theorem (diagonals of a Poncelet polygon envelop a conic of the pencil of the two conics) from memory.
- Coincidences are detected by fingerprints modulo two random 61-bit primes: true coincidences are never missed, false ones are excluded only by agreement of the two primes (probability of error negligible, not zero). A first run with the Mersenne prime 2^61-1 gave false coincidences for powers of 2 and was discarded.
- The families tested are a small hand-picked sample; absence of an n^{3+c} example is not evidence of impossibility.
- The two-necklace searches use pure-float Levenberg-Marquardt with tolerance-based classification (1e-6 to 1e-7) and finitely many random starts; 'no general-position solution for N<=8' and 'classes N and N-2 exist' are numerical statements only. An earlier guess that two full classes exist generically was not confirmed.
- The lattice annealing is limited to N<=40 and probably does not reach global optima for the larger N.
- The n^{11/3} remark for arbitrary sets on a rectangular hyperbola is a heuristic: the hypotheses of the Elekes-Ronyai-type theorems were not verified.
- No rigorous improvement of the exponent 4-1/34 and no construction beyond n^3/4 was obtained.
