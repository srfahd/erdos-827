# Unidad: triples

## Primer árbitro

**Veredicto:** correct_modulo_minor_fixes (confianza 0.7)

**Teorema auditado:** Theorem 1 of triples.md (comparison theorem). For all D, k there is a finite C(D,k) such that for every real polynomial H(x,y,s,w) of degree <= k there is a rule assigning to every full regular graph branch y=f(x) (real-analytic, no vertical tangent) of a plane curve {P=0}, P absolutely irreducible of degree <= D, a set of at most C(D,k) abscissae depending only on (f,H), with: (i) on each open piece between consecutive cut points the 2-jet (x,f,f',f'') stays in one connected component of R^4 minus {H=0}, or stays inside {H=0}; (ii) if a piece of f and a piece of g (each cut by its own rule, same H) share three distinct points, the two pieces have the same label (same component, or both in the wall). C is uniform in the coefficients of H, non-effective, with no control of the dependence on k. Proof strategy: compactness/ultraproduct reduction to a pair of graphs on an interval I=[x1,x3] on which every semialgebraic test over the graph's own field is constant; then f''>=R(x,f,f'), g''<=R(x,g,g') for one algebraic R, and a case analysis by scale (additive / common centre / distinct scales) shows h=f-g cannot have a positive lobe, using Riccati-type tests and the fact that rescaled limits of bounded-degree algebraic functions are algebraic while solutions of the limiting constant-coefficient / Euler equations are not.

**Resumen:**

I went through triples.md line by line, reconstructed every compressed step, and found no gap that needs a new idea. I also failed to build a counterexample. This is not a certificate: the note is a dense nonstandard-analysis sketch.

**What holds up**
- The compactness reduction is sound: tests depend only on (graph, H), H varies in the ultraproduct, and a finite test list gives boundedly many cuts by uniform finiteness.
- The key lemmas check out: common first-jet type, the separating function R, monomial profiles in a multiplicative gap, the linearisation h''=ah+bh'+u+v, and the two tests.
- All terminal cases close: constant profiles, Euler equation with real, complex and double roots, and the distinct-scales section 6.
- Every identity and inequality was recomputed symbolically, numerically or in exact rationals.

**Attempts to break it**
- H=y''+y: featureless pairs cannot cross at all, as the note predicts.
- Symmetry constructions fail: algebraic orbits of two one-parameter subgroups meet at most once.
- Cubic graphs with linear walls: a 2x2 Latin grid of triples is impossible, and the forcing always varies by a factor of at least 5 across a window.
- Two exactly solvable section 6 models (p=-1/2 and p=+1/2) reproduce the note's secant inequalities.

**Residual risk**
- The path lemma (section 4) and section 6 are the most intricate parts; I filled in details the note omits.
- The remaining issues are expository; the constant is non-effective, as the note says.

**Citations**: arXiv:2611.31550 exists (Coste's lecture notes, posted 23 Nov 2026) but covers only R, not real closed fields. The Stanford Encyclopedia entry exists.

This theorem is the sole new input to cutting.md's claimed k=2 case of Zahl's Conjecture 5, so it warrants independent expert or formal verification.

### Pasos

- **S1. Compactness set-up (section 1): negate, take an ultraproduct over finite test lists; obtain H, f, g, I=[x1,x3] with all abscissae of I of one type over A_f and over A_g, three common points, different labels.** — `verified` — Tests depend only on (own polynomial, branch index, H, real constants); H varies with the list; a finite list gives O_{D,k}(1) cuts by uniform finiteness. Quantifier order is right; cuts are independent of the partner graph.
- **S2. Labels are determined by the 2-jet type over A (uniformly definable components of {H!=0}); different labels imply different 2-jet types.** — `verified` — Standard (CAD with parameters / Hardt). Cells of an adapted CAD lie in one component.
- **S3. Common position type (one shared point), common first-jet type (else h' has one strict sign at all common points), algebraic independence of (x,y,s) over A.** — `verified` — Uses convexity of 1-types and ODE uniqueness on the real representatives; absolute irreducibility is used to exclude f=g.
- **S4. Existence of algebraic R in F with f''>=R(x,f,f'), g''<=R(x,g,g'), one strict; h''>0 at non-simple zeros; existence of a positive lobe.** — `verified` — None
- **S5. For Q in F, Q_f-Q_g has at least two zeros in I (three if Q_s=0); on a positive lobe there is a point with Q_f=Q_g and Q_f'<=Q_g'.** — `verified` — Sign bookkeeping at transverse and non-simple zeros checked.
- **S6. Section 2, first fact: if the coefficients of an algebraic equation vary by factors 1+o(1), a continuous non-zero root does too.** — `verified` — Normalise, take standard parts, apply the intermediate value theorem internally.
- **S7. Section 2, formula (1): in a multiplicative gap over B_0, U ~ c z^p with c in B_0 and p rational, zU'/U = p+o(1), (log|U|)'' = (-p+o(1))/z^2.** — `verified` — Two largest terms have different U-degree; mean value theorem in log z; 2z has the same cut.
- **S8. Additive / multiplicative dichotomy for each graph; the centre is outside I; the distance is in a gap; types persist on enlargements; centres are unique up to o(z).** — `verified` — Real parts of complex roots lie in A_f, which gives relative constancy in the additive case.
- **S9. Section 3: common centres or two additive scales imply Q_f ~ Q_g for all Q in F; distinct scales imply every U in B has one constant leading value on both graphs.** — `verified` — Critical-point formula ((1/q-1/p)p^2+o(1))/(x-c_f)^2 = p(p-q)/q confirmed symbolically; the endpoint-ratio argument for p=q gives d_f ~ d_g.
- **S10. Section 4, linearisation (2): h''=ah+bh'+u+v with a ~ (R_y)_f, b ~ (R_s)_f via a path in (y,s) with y monotone and s-variation <= 5|s1-s2|.** — `verified` — The path need not stay in the type; only the listed polynomials must keep their leading values. This is the most compressed argument; I filled in details.
- **S11. Test 1 (Riccati: a+bw-w'-w^2>=0 excludes a positive lobe) and Test 2 (rescale by lambda=|R_y|^{-1/2} at a zero; the limit solves P''=-P+b*P'+c*, must be algebraic hence polynomial hence constant; contradiction).** — `verified` — Limits of bounded-degree algebraic functions are algebraic (normalise polynomial relations); entire and algebraic implies polynomial.
- **S12. Section 5, constant profiles: (a) two additive scales with bounded a*, b*: h/sup|h| tends to a non-zero polynomial of degree <= 2 with three zeros; (b) distinct scales with a*, b* infinitesimal: w=-(x-x1)/(2L^2); (c) unbounded cases: w=0, w=b/2, or Test 2 with lambda=o(L) and o(z).** — `verified` — The trichotomy is exhaustive. For polynomial graphs I also proved (a) directly by inverting the constant-coefficient operator.
- **S13. Section 5, common centres: Euler form D^2h=(1+beta)Dh+alpha h+z^2(u+v); distinct real indicial roots: w=r/z; complex roots: algebraic limit on [z0/2,2z0] contradicts P(1)=0 and the normalisation; unbounded cases as in S12.** — `verified` — Bracket = -Q(r)/z^2 confirmed symbolically; non-algebraicity of t^mu cos(nu log t) is correct.
- **S14. Section 5, double root: G=z^{-r}h, D^2G>=-eps(G+|DG|); slow variation of m=DG/G gives G(z0 t)/G(z0)=1+m log t+O(delta^2); so t^r algebraic (r rational) and then log t algebraic; contradiction.** — `verified` — Identity checked symbolically. Needs a uniform eps (overspill or a standard-eps reformulation); both work.
- **S15. Section 6 set-up: choice of A_0, K=s-A_0 in a multiplicative gap over B, E ~ C|K|^r (3), k_i' ~ E_i, both K-profiles vary, both centres exist on the same side, p=1/(1-r), common d (4).** — `verified` — r=1 is implicitly excluded (p-1=rp unsolvable). Mixed points keep the first-jet type.
- **S16. Section 6, estimate (5) |k_i| z_i |U_y| = o(|U|), displacement by Delta=|k_i|z_i, and |E_y(x,y,k_i)| = o(1/z_i^2).** — `verified` — The 2x2 linear system at z and 2z has determinant 2^p-1+o(1), non-zero.
- **S17. Section 6, system (6): h'=B_1 h+l, l'>ah+bl with a=o(1/T^2); B_1 dichotomy; secant estimates b+1/t>=(min(1,p)+o(1))/t for p>0 and b+1/T<=-c_p/t for p<0; final Riccati test with w=eta/t, -eta/T, or -sign(B_1)eta/t.** — `verified` — Inequalities confirmed numerically and in exact rationals; exactly solvable models (wall y''=-kappa y'^3, p=-1/2; wall y'y''=C, p=1/2) reproduce b and the constants 1/2.
- **S18. Conclusion: every case is contradictory, so some finite test list works; the number of cuts is bounded by a constant depending only on (D,k).** — `verified` — Non-effective; no bound on C(D,k).

### Incidencias

- **I1** [cosmetic; fixable: yes] triples.md section 1, lines 34-48
  - cita: We use quantifier elimination and cylindrical decomposition over real closed fields, including smooth semialgebraic cell decomposition. ... See [Coste, §§2–4](https://arxiv.org/abs/2611.31550).
  - descripción: The cited notes (which exist) work over R only. The real-closed-field versions and the transfer to the ultraproduct are not in the cited sections. The facts used are standard and true.
  - arreglo sugerido: Cite Bochnak-Coste-Roy, Real Algebraic Geometry (ch. 2, 5, 9), or van den Dries; or state that only an ultrapower of R is used, so Los's theorem transfers the real statements.
- **I2** [minor; fixable: yes] triples.md section 1 lines 60-66; section 5 'A double root' line 423; section 4 line 245
  - cita: for some positive infinitesimal $\epsilon$
  - descripción: A single infinitesimal bounding all pointwise o(1) errors on the lobe needs either overspill (the ultrafilter is countably incomplete, so this holds) or a reformulation with standard eps and delta=eps^{1/3} on real representatives. The coefficients a(x), b(x) of (2) must also be fixed by an internal rule. The note only gestures at this. I checked that both routes work.
  - arreglo sugerido: State the internal definition of a, b (path integral), and run the double-root and Gronwall arguments for each standard eps on U-most representatives, then let eps tend to 0 along a sequence.
- **I3** [minor; fixable: yes] triples.md section 4, lines 247-277 (path construction)
  - cita: We construct a path joining the jets along which each nonzero polynomial keeps its leading value, with $y$ monotone and total variation in $s$ at most $5|s_1-s_2|$.
  - descripción: Very compressed. Not said: the path need not stay in the common first-jet type; R, R_y, R_s are continued along it as fixed root branches because the listed discriminant and coefficient polynomials do not vanish; imaginary parts of roots must be tracked; the first fact of section 2 is applied along a path. All of this can be supplied (I did), but as written it is the least checkable step and everything in sections 4-5 rests on it.
  - arreglo sugerido: Write the path lemma as a separate statement with full proof, including the two alternatives for |T(y2)-T(y1)| versus 2|s2-s1|.
- **I4** [minor; fixable: yes] triples.md section 6 lines 594-599; experiments/triples.py line 45
  - cita: For $p<0$ we have $b+1/T\le-c_p/t$ with standard $c_p>0$.
  - descripción: The script only asserts T*b+1<=p, i.e. t(b+1/T)<=p*t/T, which degenerates as T/t grows. The uniform constant c_p relies on the one-line limit remark in the text. The claim is true: my check gives sup over rho of (phi_p(rho)+1/rho) equal to p for |p|<=1, and -1.829, -4.568, -19.247 for p=-2, -5, -20.
  - arreglo sugerido: Prove the bound analytically (limits p at rho=1 and rho=infinity plus compactness) or add an exact check of t(b+1/T).
- **I5** [cosmetic; fixable: yes] triples.md section 6 lines 506-522
  - cita: the two expressions for $k_i'$ force $p_i-1=r p_i$
  - descripción: The case r=1 (no solution, hence immediate contradiction) is not mentioned. It is also not said that the centres, though 'distinct' in the sense of section 3 (not common at the near endpoint), satisfy z_1 ~ z_2 at the crossing point, which is why both regimes t/T<1 and t/T~1 occur on one lobe. (4) is written as an equality where only ~ holds.
  - arreglo sugerido: Add one sentence for r=1 and for the geometry of the two centres; write (4) with ~.
- **I6** [cosmetic; fixable: yes] triples.md Theorem 1 statement, lines 10-21
  - cita: cut each graph into at most $C(D,k)$ open pieces by removing at most $C(D,k)$ points
  - descripción: The statement does not say that cuts are computed on the full regular branch and then restricted, which is what the proof gives and what cutting.md needs. C(D,k) is purely existential (compactness); the note acknowledges the lack of control in k.
  - arreglo sugerido: State the theorem as existence of a finite list of semialgebraic tests in (x; coefficients of P_f, branch index, coefficients of H).
- **I7** [cosmetic; fixable: yes] triples.md section 4 line 245 and lines 274-277
  - cita: The coefficients in (2) may be measurable.
  - descripción: Irrelevant remark: only the pointwise decomposition and continuity of h'' are used in Tests 1-2 and in the Gronwall arguments. Harmless.
  - arreglo sugerido: Delete, or replace by the pointwise formulation |P''-(alpha P+beta P'+gamma)| <= eps(|P|+|P'|+1).

### Citas

- {"ref": "M. Coste, An Introduction to Semialgebraic Geometry, sections 2-4, cited as arXiv:2611.31550", "exists": "yes", "matches": "partly", "note": "Fetched arxiv.org/abs/2611.31550 and the HTML version: submitted 23 Nov 2026, 78 pages, math.AG. It contains CAD (2.3), decomposition into Nash cells (2.3.2), connected components (Thm 2.23), Hardt triviality (Thm 4.1) and uniform bounds (ch. 4). It works over R only; real closed fields and the ultraproduct transfer are not treated there. The facts used are standard."}
- {"ref": "Stanford Encyclopedia of Philosophy, 'First-order Model Theory' (plato.stanford.edu/entries/modeltheory-fo/), cited for ultraproducts", "exists": "yes", "matches": "yes", "note": "Fetched. The entry (revised Jan 2024) defines ultraproducts and states Los's theorem. Used only as an overview; nothing technical depends on it."}
- {"ref": "Uncited standard facts used implicitly: Los's theorem, Tarski-Seidenberg / uniform finiteness, Gronwall, 'entire and algebraic implies polynomial', transcendence of log and of t^mu cos(nu log t)", "exists": "yes", "matches": "yes", "note": "Not source-checked individually; classical, and used with correct hypotheses."}
- {"ref": "J. Zahl, Counting higher order tangencies for plane curves, arXiv:1807.06580, Conjecture 5 (context only; cited in cutting.md, not in triples.md)", "exists": "yes", "matches": "yes", "note": "Fetched the PDF. Conjecture 5: n irreducible curves can be cut into O(n^{(k+2)/(k+1)+eps}) arcs meeting pairwise at most k times. Zahl remarks that the k=2 case would give n^{7/5+eps} point-curve incidences, where nothing beyond n^{3/2} was known. This is why the comparison theorem carries so much weight."}

### Depende de

["none inside the repo: triples.md is self-contained (it uses only standard semialgebraic geometry and model theory)", "downstream dependents (not audited here): cutting.md, curvature.md, neighbors.md, thresholds.md"]

### Cálculos

- All scratch files are in scratch/audit-triples/.

1. Ran the repo's experiments/triples.py from the repo root: passes ('uncut oscillator, six crossings, certified lower bound 1'; 'signed secant tests 8352'). It checks a control example and the secant inequality; it does not verify the theorem.

2. check1.py (sympy), all residuals 0:
- second derivative of log|U_f/U_g| at a critical point equals p(p-q)/q = (1/q-1/p)p^2;
- (log c z^p)'' z^2 = -p;
- D^2h = Dh + z^2 h'' for D = z d/dz;
- double-root substitution h = z^r G;
- Euler bracket with w=r/z equals -Q(r)/z^2;
- the two section 6 brackets for w=eta/t and w=-eta/T;
- p=1/(1-r) satisfies p-1=rp for sample rationals.

3. check2.py (mpmath, 40 digits, plus exact Fractions):
- p>0: t*b+1-min(1,p) >= 0 on a grid p in (0,20], T/t-1 in [1e-4,1e8]; minimum 0, attained at p=1.
- p<0: sup over T/t of t(b+1/T) is -0.01, -0.1, -0.5, -1, -1.829, -4.568, -19.247 for p = -0.01, -0.1, -0.5, -1, -2, -5, -20. So c_p>0.
- 2520 exact rational instances pass.

4. check3.py: cubic graphs, wall y''+g y'+b y, normalised triple T = +-x(x-r)(x-1), w = T''+gT'+bT > 0 on [0,1]. Over about 2.1 million feasible grid points the largest min(w)/max(w) is 0.190. The forcing u+v therefore cannot be nearly constant, consistent with the two-additive-scales case.

5. By hand:
- direct proof of the two-additive-scales case for polynomial graphs;
- cubic/linear-wall analysis: the sign of the leading coefficient of f-g equals the sign of g, the root ratio must exceed sqrt(3)-1 or its mirror, and b > g^2/4;
- a 2x2 Latin grid of triples is impossible under a linear wall; a 2x2 product-order grid with equal leading coefficients is impossible;
- two exactly solvable section 6 models reproduce the note's b and the constants min(1,p)=1/2 and c_p=1/2.

6. Sources fetched: arxiv.org/abs/2611.31550 and its HTML, the SEP entry, arxiv.org/pdf/1807.06580.

## Segundo árbitro

**Veredicto independiente:** correct_modulo_minor_fixes (confianza 0.7)

**Resumen:**

I found no gap in Theorem 1 of triples.md that needs a new idea, and I could not break it. This is a second line-by-line reconstruction, not a certificate.

**Rechecked from scratch (the riskiest blocks)**
- The ultrapower reduction: definability of labels and of the separating root R, and the common first-jet type.
- The path lemma behind linearisation (2), including why the path stays in R's cell.
- The whole of section 6: mixed first-jet types, (3)–(5), the E_y bound, system (6) and the three Riccati brackets.
- The algebraic-rigidity steps: Test 2, the constant-coefficient limit, Euler complex and double roots.

**First referee's issues**: all seven are real but expository. I2 is cosmetic: the note's allocation rule already makes a, b internal, so an internal supremum suffices.

**Computations**
- All identities verified symbolically.
- 50,560 exact rational instances of the secant inequalities, no violation; 50-digit suprema for p<0 reproduce −1.829, −4.568, −19.247.

**Citations**: arXiv:2611.31550 (Coste; real field only) and the SEP entry exist and match. Zahl's Conjecture 5 is as quoted.

**Attempts to break it**
- Linear homogeneous walls: cuts at zeros of the graph suffice, by a Sturm argument.
- In the homogeneous models I examined, curves with different labels meet at most twice, so no symmetric grid arises.
- Wall w+y³, quartic against parabola, four common points: an exact example showing the statement is not vacuous.

**Residual risk**: the proof is a dense, non-effective nonstandard sketch. Via cutting.md it would give n^{7/5+ε} point–curve incidences, where Zahl records nothing beyond n^{3/2}. Expert or formal verification is still needed.

Scratch files are in scratch/audit-triples-2/

### Veredictos sobre incidencias

- **I1** → confirmed: I fetched arxiv.org/abs/2611.31550 and its HTML: it exists (M. Coste, An Introduction to Semialgebraic Geometry, 23 Nov 2026, 78 pp). The phrase 'real closed' occurs only in a bibliography title; all results are stated over R. It does contain CAD (2.3), Thm 2.23 (components), Thm 3.6 (generalised Thom lemma, Nash cells) and Thm 4.1 (Hardt). Since the ultraproduct is an ultrapower of R, Los's theorem transfers everything needed. Cosmetic only.
- **I2** → confirmed: Real, but cosmetic rather than minor. The note does give an internal rule for a and b (proportional allocation of the error, lines 274-277). With a, b internal, the error function on the lobe is internal and infinitesimal-valued, so its internal supremum is infinitesimal; neither overspill nor a reformulation is needed. Only the one-line justification is missing. The delta = eps^(1/3) choice and the constants in the double-root argument check out.
- **I3** → confirmed: I rebuilt the path lemma independently and it holds. With T the nearest real part, s - T_j(y) = (s1 - T_j(y1))(1+o(1)) along s = s1 + T(y) - T(y1), because T - T_j lies in B and |T - T_j| <= 2|s1 - T_j|. The final correction is o(rho) by Q_f ~ Q_g for Q = s - T. The variation bound 5|s1 - s2| and the alternative case (both displacements o(rho), straight segment) are correct. The omitted details are as the first referee lists; I add that staying in R's cell needs only the one-variable Thom lemma in s for a list closed under d/ds, plus type-invariance of the base point on the vertical segment. Expository, not a gap.
- **I4** → confirmed: experiments/triples.py line 45 asserts only T*b+1 <= p, i.e. t(b+1/T) <= p*t/T, which degenerates as T/t grows. The text's two remarks (weighted average of (p-1)/z, and t*b -> p as T/t -> infinity) do give a uniform c_p by compactness in rho = T/t. My check: 50,560 exact rational instances with no violation; 50-digit sup over rho of phi_p(rho)+1/rho equals p for |p| <= 1 and -1.404, -1.828, -2.714, -4.568, -19.247, -99.07 for p = -1.5, -2, -3, -5, -20, -100. The first referee's numbers are reproduced; the claim is true.
- **I5** → confirmed: Accurate and cosmetic. For r = 1 the relation p-1 = rp has no solution, so that case is contradictory at once (C_0 ~ p/z_i cannot hold across I). At the point x* with k1 = k2 one gets z_1 ~ z_2, although the centres are not common at the near endpoint. (4) holds only up to ~.
- **I6** → confirmed: The statement (lines 10-21) does not say the cuts come from a rule on the full regular branch restricted to sub-arcs. The proof (lines 53-55) does exactly that, and cutting.md section 2 relies on it. The constant is purely existential. Cosmetic.
- **I7** → confirmed: Measurability is never used. Tests 1-2 and the Gronwall steps need only the pointwise identity for the C^2 function h with pointwise bounds on the coefficients. Harmless remark.

### Incidencias nuevas

- **N1** [cosmetic] triples.md section 1 lines 37-46 and section 4 lines 248-250
  - The cited source's sign-condition cell theorem (Coste, Thm 3.6 with Prop 3.7) needs quasi-monic families obtained after a linear change of variables. Such a change would destroy the fibration x | y | s on which the path construction depends. What is actually needed is weaker and true: for a list closed under d/ds, the one-variable Thom lemma at fixed (x,y) identifies the s-interval of the cell, and the base point (x,y) stays in the base cell because every point of the vertical segment has the common position type. I checked that this suffices.
  - arreglo: State the fibrewise version explicitly, or cite Bochnak-Coste-Roy (Thom's lemma and adapted CAD) instead of Theorem 3.6.
- **N2** [cosmetic] triples.md lines 7-8 and 92-98
  - The note does not say why coincidence is excluded. The reason is that coinciding germs have equal second jets and hence equal labels, contradicting the hypothesis. Absolute irreducibility is not used anywhere in triples.md, contrary to what the header and the first referee's step S3 suggest.
  - arreglo: Add the one-line reason and drop, or justify, the irreducibility hypothesis in this note.
- **N3** [cosmetic] triples.md section 2 lines 177-185 and section 3 lines 198-200
  - The trichotomy common centres / distinct scales depends on the chosen centre, and well-definedness is not shown. It does hold: two admissible centres c, c' in A_f lie on the same side of I and satisfy |c - c'| = o(min_I z_f), since |c - c'| is in A_f, is incomparable to every z in [d, d+L], and the intermediate value theorem excludes the middle case.
  - arreglo: Add this remark after the definition of z_f.
