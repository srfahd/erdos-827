# Fase 3 · Demostración estándar de casos modelo (sin ultraproductos)

- **Lente:** Independent standard (no ultraproduct) proofs of model cases M1-M4, then comparison with triples.md sections 1-6
- **Veredicto:** `no_flaw_found`
- **Credencia de que el enunciado es cierto:** 0.82
- **Credencia de que la demostración escrita es completa:** 0.7

## Resumen

I first proved the comparison statement by ordinary analysis in the model classes, then read triples.md line by line. I found no fatal or major gap, and no regime where a triple with different labels survives unless one cuts at points not definable from one graph and H.

**Explicit proofs (complete, standard)**
- M1/M2 (constant coefficients) and M3-Euler: cut at zeros of H(jet f) and of f - Y, with Y the unique algebraic wall solution; a Sturm argument does the rest. Valid for all C^2 functions; O(kD^2) cuts.
- All linear homogeneous walls, all autonomous walls and all walls independent of y: complete, by Sturm, phase-plane and first-order comparison.
- Walls t + w^2 y = c(x) with no algebraic solution (Theorem D), and Scorer-type t + x y = c(x): cuts at Re(rho) + j*(local period), |j| <= M0, for critical points rho of u_f. The only non-effective inputs are two compactness lemmas.

**Not completed**
- General polynomial coefficients (M3) and non-autonomous nonlinear M4: I have the scheme but not a written proof. The obstruction is bookkeeping of Euler-type transition zones and the pair-dependent secant coefficient; all cut points that arise are single-graph definable.

**Comparison**
- My one real worry, needing a comparison solution definable from H alone in the "approximate solution to all orders" regime, is unnecessary: positivity plus slow variation of u and v separately (the note's Test 2) kills it.
- The note's trichotomy, Euler cases and section 6 agree with every model I checked.

I agree with the earlier referees that the remaining issues are expository. Polynomial C(D,k) is supported only in M1-M3.

## Hallazgos

### F1 · cosmetic · triples.md section 1, lines 100-112

> The different labels force different second jet types. Thus there is an algebraic root R∈F

The proof uses H only to define labels. R is any A-definable root separating the two 2-jet types, not necessarily a root of H. What is actually proved is stronger than Theorem 1: after bounded single-graph cutting, two pieces sharing three points have 2-jets of the same type over A. Not a flaw; it should be stated, since it is the form a hostile test should attack and the form cutting.md may want.

*Evidencia.* Every later step (sections 3-6) refers only to R, R_y, R_s, E, never to H.

### F2 · minor · triples.md lines 19-21 (statement) and section 5

> There is no estimate here on the dependence on k.

No rule is exhibited and there is also no estimate in D. My explicit rules are polynomial, O(kD^2) cuts, only for M1-M3, autonomous walls and walls independent of y. For walls t + w^2 y = c(x) with no algebraic solution my explicit rule (Theorem D) needs cuts Re(rho) + j/w, |j| <= M0(D,k), and the threshold in the quantitative Test 2 is super-exponentially small. So nothing here supports a polynomial C(D,k); it is not excluded either.

*Evidencia.* Taylor polynomial h of 1-cos t of even degree m has h(0)=0 and h''+h = 1 -/+ t^m/m!, so eps0(m) <= 1/m!. demo_regime_d.py: an explicit degree-33 pair on wall x t + x y - 1 with opposite labels and three shared points survives the u-zero tests and the tests f-Y_N, g-Y_N for N<=4.

### F3 · cosmetic · triples.md section 4, Test 2, lines 289-293; section 2 line 170

> allows (2) to hold on $x=x_0+\lambda t$, $|t|\le1$

Test 2 uses a two-sided window that can leave I, so it relies on the enlargement remarks for the pair (common position type on vertical segments outside I). That is correct (cut convexity plus single-graph type persistence) but unstated. A one-sided window inside the positive lobe would avoid enlargements, using the Sturm bound (lobe longer than pi*lambda), which the note never states. Also 'additive' is defined at scale L while the mechanism only needs slow variation at the period scale lambda; the gap is covered by the centred formalism.

*Evidencia.* My Theorem D proof (notes-03) runs the same argument on [a, a+lambda] inside the lobe with no enlargement.

## Pasos verificados

- **Section 1: ultraproduct reduction, common first-jet type over A, algebraic independence, separating root R, positive lobe, zeros of Q_f - Q_g** — Re-derived; the sign bookkeeping at transverse and tangential crossings is correct.
- **Section 2: first fact (slow variation of roots), formula (1) in a multiplicative gap, additive/centred dichotomy** — Proved independently, including the gap property of z on all of I and the impossibility of centres on both sides.
- **Section 3: common centres or two additive scales give Q_f ~ Q_g; distinct scales give constant leading values for all U in B** — Recomputed the second-derivative formula and the p=q endpoint-ratio argument, including infinite L/d.
- **Section 4: path lemma and linearisation (2); Riccati Test 1; Test 2** — Path checked by hand on R = sqrt(s - T(x,y)). Test 2 re-proved in standard form as Lemma D3 of my notes.
- **Section 5 constant profiles: enumeration of (a*, b*) cases for two additive scales and for distinct scales** — Exhaustive. Polynomial limit of degree <= 2; Riccati functions w=0, w=b/2, w=-(x-x1)/(2L^2) recomputed.
- **Section 5 common centres: Euler form, distinct real roots, complex roots, double root** — Bracket -Q(r)/z^2 recomputed; double-root argument (lobe of log-length >= 1/(6 delta), then log t algebraic) checked, also against x^2 y'' + (1/4+delta^2) y = 0.
- **Section 6: choice of K, E ~ C|K|^r, both K-profiles vary, p = 1/(1-r), estimate (5), E_y = o(1/z^2), system (6), secant bounds, final Riccati brackets** — All re-derived. The o(1/T^2) bound, not o(1/t^2), is what the p<0 case needs, and the note has it.
- **Consistency of the note with explicit model proofs** — Checked on t+w^2y-c, Euler x^2t+w^2y, t+y^3, Scorer t+xy-c, 2t+s^3 and the wall x t + x y - 1.
- **Explicit standard proofs: Theorems A, B, C, autonomous walls, Theorem D** — Written in notes-01 to notes-03; elementary Sturm and phase-plane arguments plus two compactness lemmas for D.

## Cálculos ejecutados

All scratch work is in scratch/fase3-modelos/. The repository was only read; `git status --porcelain` is empty.

1. check_sec6_b.py (mpmath, 40 digits): the secant inequalities at the end of section 6. For p>0, t(b+1/t) - min(1,p) >= 0 for all eleven p tested from 0.01 to 40, with tau = t/T from 1e-12 to 1-1e-12. For p<0, sup of t(b+1/T) equals p for |p|<=1 and -1.405, -1.829, -2.714, -6.958, -39.16 for p = -1.5, -2, -3, -7.5, -40, so c_p>0. Both final Riccati brackets are positive.

2. check_thmB.py: 24,000 random polynomial pairs of degree 3 to 6, wall t+y-1. Among 2,307 consecutive zero-triples of f-g, none has opposite labels on a cut-free interval, even cutting only at zeros of u. This is consistent with Theorem B but weak evidence: random pairs do not reach the hard regime.

3. demo_regime_d.py (80 digits): wall x t + x y - 1 at x0=1000, f = Y_5 + p, g = f - h with h a degree-21 Taylor polynomial. Shared points at t = 0, 5.88805, 6.28461; u_f >= 1.4e-30 > 0 and u_g <= -9.96e-26 < 0 on the interval; no zero of f-Y_N or g-Y_N for N<=4. The pair is separated by the g-Y_5 test (zeros at t = 9.6e-5 and 5.88795), or by window cuts from the zero of u_g at t = 8.34.

4. experiments/triples.py from the repo root: passes (control only).

5. By hand: Sturm lemmas, phase-plane proof, Lemmas D1-D3, the bound eps0(m) <= 1/m!, and the impossibility of a cubic Latin grid with constant leading coefficients.

