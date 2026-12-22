# Theorem D (explicit standard proof in the obstruction regime (d)) and comparison

## Theorem D.  Walls H = q(x)(t + w^2 y) - p(x), p,q polynomials of degree <= k, w>0.
(L y = y'' + w^2 y, forcing c = p/q; lam = 1/w; no algebraic solution of L y = c is assumed.)
RULE(M): cut the branch f at
 (a) real zeros of q and of u_f = f'' + w^2 f - c;
 (b) the points Re(rho) + j*lam, j = -M..M, for every complex root rho of every coefficient
     polynomial c_i(x) of one fixed polynomial relation sum_i c_i(x) U^i = 0 for U = u_f.
Number of cuts: poly(D,k) * (2M+1).  Claim: for M >= M0(D,k) the rule satisfies (i),(ii).

Lemma D1 (Sturm).  If h(a)=h(b)=0, h>0 on (a,b), h''+w^2 h>0 on [a,b], then b-a > pi/w.
  (Wronskian of h with sin(w(x-a)) if b-a <= pi/w.)
Lemma D2 (uniform slow variation; compactness only).  For every eps there is M(eps,n): if U
  is continuous and nowhere zero on a window W of length lam, satisfies a relation of degree
  <= n in (x,U), and every root rho of the coefficient polynomials has |Re rho - x| >= M lam
  on W, then sup_W |U/U(x0) - 1| <= eps.
  Proof: c_i(x)/c_i(x0) = prod(1 + (x-x0)/(x0-rho)) lies in [(1-1/M)^n,(1+1/M)^n]; then the
  "first fact" of triples.md section 2, run on a sequence M_n -> infinity (normalise the
  relation for U/U(x0), pass to a limit polynomial pi with pi(1)=0, choose a radius avoiding
  the other roots of pi, intermediate value theorem).
Lemma D3 (quantitative Test 2; compactness only).  There is eps0(m)>0: if h is algebraic of
  degree <= m on W=[x0,x0+lam], h(x0)=0, h''+w^2 h = W1+W2 with W1,W2 >= 0 not both zero and
  each nonzero W_i has sup_W |W_i/W_i(x0)-1| <= eps, then eps >= eps0(m).
  Proof: rescale t=w(x-x0), divide by max(|h'(0)|, (W1+W2)(0)); a sequence with eps_n -> 0
  converges in C^1[0,1] (Gronwall) to P with P''+P = c*, P(0)=0, (|P'(0)|, c*) of max 1;
  P is algebraic of degree <= m and equals c* + A cos t + B sin t, so A=B=0, P=c*, c*=0. Contradiction.
Proof of Theorem D.  Take pieces J_f, J_g with different labels sharing x1<x2<x3; wlog
  u=u_f >= 0, v=-u_g >= 0, not both zero (wall pieces allowed), h=f-g, h''+w^2 h = u+v > 0.
  By (S3) of notes-01 there is a positive lobe [a,b] in [x1,x3]; by D1 b-a > pi*lam > lam, so
  W=[a,a+lam] lies in J_f and J_g.  A piece longer than lam cannot meet any
  (Re rho - M lam, Re rho + M lam) (the cut points there are lam-dense), hence D2 applies to
  u on W and to v on W with eps < eps0/1; D3 gives the contradiction.  QED.
Everything here is standard analysis; the only non-effective inputs are D2, D3, and both can be
made effective (Remez/Cartan estimates; approximation of cos, sin by degree-m algebraic functions).
The same proof works for Scorer-type walls t + x y - c(x) (zones |x - Re rho| <= M x^{-1/2},
plus a fixed grid on 0 < x < 4 M^{2/3}); I checked the bookkeeping but did not write it out.

## What the explicit analysis needs, regime by regime, versus triples.md
 * M1/M2/M3-Euler/homogeneous: zeros of u_f and of f - Y, Y the (unique) algebraic wall
   solution.  triples.md: f - Y is in A_f(x), so its zeros are A_f-points; covered.
 * regime (d): cuts Re rho + j lam.  triples.md: "additive" = no A_f-point within O(L) of I
   (stronger than the O(lam) I need) + Test 2; the centred case with a_* infinite is the same
   Test 2 with lam = o(z).  Covered.  My worry "one needs a comparison solution Y definable
   from H alone, with -v < L Y - c < u" is NOT needed: positivity of u and v separately plus
   slow variation of each already kills the triple.
 * Euler zones (z^2 |R_y| of order 1): cuts Re rho +- kappa^j sigma for the finitely many
   f-definable scales sigma (|Im rho|, |rho - rho'|, transition scales).  triples.md: z in a
   multiplicative gap over A_f.  Covered (complex/real/double indicial roots all treated).
 * nonlinear M4: a = secant of R_y depends on both graphs; explicit control needs
   U(x,f) ~ U(x,g) for finitely many H-definable position functions U; triples.md gets it
   from monomial profiles + three equalities (section 3).  No non-definable cut appears.
 * section 6 regime (wall ~ first-order equation K' = C0 |K|^r, two different blow-up
   centres): explicit model walls t = C0 s^r are handled by first-order comparison with NO cut.
CONCLUSION: in no regime did the explicit analysis require a cut that is not definable from
one graph and H.  Polynomial dependence of C(D,k): yes for M1-M3 (O(k D^2) by Bezout);
for Theorem D the factor M0(D,k) comes from eps0(m), and eps0(m) <= 1/(2*floor(m/2))!
(Taylor polynomial of 1 - cos t), so the natural quantification is super-exponential;
no evidence for or against a polynomial bound in general.
