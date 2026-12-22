# Reading of triples.md sections 1-6 against the model analysis (after notes 01-03)

My a-priori suspicious list and how each item resolved.
P1 one separating R and linearisation across large separations -> OK.  R is any A-definable
   root separating the two 2-jet types (not necessarily a root of H); common first-jet type
   (section 1) + path lemma (section 4) give a ~ (R_y)_f, b ~ (R_s)_f; in section 6 mixed
   points (y, K intermediate) keep the type because |K| is in a gap over B.  Checked with
   R = sqrt(s - T(x,y)) by hand: path s = s1 + T(y) - T(y1) gives exactly a = -R_s T_y, b = R_s.
P2 period scale definable from each graph -> OK: lambda = |(R_y)_f|^{-1/2} with (R_y)_f ~ (R_y)_g.
P3 completeness of additive / common centre / distinct -> OK (enumerated: I both additive,
   II common, IIIa distinct + constant first-jet profiles, IIIb section 6).  Mixed
   additive/centred with varying K-profile is killed by "both K profiles must vary".
P4 borderline indicial cases -> OK: double root needs a lobe of log-length >= 1/(6 delta),
   then log t would be algebraic; complex roots: Q(p)>0 so the particular solution is
   positive; resonance cannot occur.  Checked on x^2 y'' + (1/4+delta^2) y = 0 against Theorem A.
P5 zeros lost in limits -> not an issue: Test 2, complex-root case use ONE zero; polynomial
   limit uses Rolle for coalescing zeros.
P6 "all orders" regime (d) -> OK via Test 2 (my Lemma D3): u and v are each positive and each
   slowly varying, so u+v is slowly varying, so the normalised h tends to
   c(1-cos t)+beta sin t (+ damping), not algebraic.  No H-definable comparison solution needed.
P7/P8 wall pieces, several components -> OK (labels = A-definable sets).

Consistency checks on concrete walls (by hand):
 * Scorer t + x y - c: in section 6 one gets r=0, p=1, k_i ~ C0 (x-c_i), and (5) with
   U = 1 - x y forces x0 z_i^2 = o(1): the interval is much shorter than the period. Agrees
   with Sturm.
 * t + y^3 = 0: U=y in B has a varying profile only with common centres; f ~ g ~ c/z,
   alpha = -3c^2, Q(r)=r^2-r+3c^2; u ~ (2c+c^3) z^{-3} > 0; P = particular solution > 0.
   Agrees with the phase-plane proof (notes-02).
 * Euler x^2 t + w^2 y = 0: label + forces f>0 on such intervals (Q(p)>0, no cancellation),
   label - forces g<0.  Agrees with Theorem A.
 * H = 2t + s^3 (parabolas x-c = (y-e)^2/4): section 6 model with p=-1/2, r=3; first-order
   comparison gives no triple with no cut at all.

Numerics: check_sec6_b.py (secant inequalities, all p tested, c_p>0), check_thmB.py (random
polynomial pairs, wall t+y-1: no surviving triple), demo_regime_d.py (explicit degree-33 pair
on wall x t + x y - 1 with opposite labels, three shared points, no zero of u_f,u_g, f-Y_N,
g-Y_N for N<=4 on the triple interval; separated by the Y_5 test, or by window cuts
Re rho + j with |j|>=3 from the zero of u_g at t=8.34).

Earlier referees (read only after the above): I agree with their verdict and with I1-I7,
N1-N3 being expository.  On I2 I side with the second referee (internal supremum suffices).
Additions from this lens: (i) the theorem proved is stronger than stated (equal 2-jet types
over A; H is used only to define labels); (ii) explicit standard proofs for M1-M3, autonomous
walls, walls independent of y, and Theorem D; (iii) no polynomial bound for C(D,k) follows.
