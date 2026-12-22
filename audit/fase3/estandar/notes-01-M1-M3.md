# Lens: independent standard proofs of model cases (written BEFORE reading triples.md)

Notation. Wall H=0. For a graph f write u_f = H(x,f,f',f''). Label + / - / 0 = sign of u_f
(in the model classes R^4\{H=0} has the two components H>0, H<0; x=0 slices checked below).
A "triple" = pieces of f (label A) and g (label B != A) sharing x1<x2<x3.

## Lemma S (Sturm, elementary). 
L h = h'' - b(x) h' - a(x) h with a,b continuous on an open interval J.
(S1) If L is disconjugate on J (no nontrivial solution of L phi=0 has two zeros in J) and
     L h > 0 on J, then h has at most two zeros in J, and never a positive lobe
     (h(u)=h(v)=0, h>0 between).  Proof: on any compact [u,v] in J there is a solution phi>0 of
     L phi=0 on [u,v]; h=phi w gives w''+p w'>0 with p=(2phi'-b phi)/phi, i.e. (E w')'>0 with
     E=exp(int p)>0, so E w' is strictly increasing, w' has <=1 zero, w has <=2 zeros; a positive
     lobe would need an interior max of w with w'=0, w''<=0, contradicting w''+p w'>0.
(S2) If F>0 on J and L F<0 on J, then L is disconjugate on J.
     Proof: put F=phi... directly: let phi solve L phi=0 with two zeros al<be in J, phi>0 between.
     With E0=exp(-int b): (E0(F' phi - F phi'))' = E0 (LF) phi <0 on (al,be), while the bracket
     at be minus at al equals E0(be)(-F phi')(be) - E0(al)(-F phi')(al) >= 0 + >0 . Contradiction.
(S3) At a tangency (h=h'=0) with L h>0 one has h''>0: both adjacent lobes are positive.
     Hence three zeros of h with L h>0 on [x1,x3] always produce a positive lobe.

## Theorem A (all linear HOMOGENEOUS walls, arbitrary C^2 functions).
H = P(x) t - B(x) s - A(x) y (any continuous P,A,B).  Rule: cut f at zeros of P, zeros of f,
zeros of u_f.  Then (i),(ii) hold.
Proof. Between zeros of P put L = d^2 - (B/P) d - (A/P); label = sign(P) sign(L f).
Pair f (L f>0... after multiplying by sign P) and g (L g<0), or one of them = 0 identically.
 * f<0 on its piece: -f>0, L(-f)<0, so by (S2) L is disconjugate on the piece; h=f-g has
   L h>0, so by (S1) at most two shared points.
 * g>0 on its piece: same with F=g.
 * f>0 and g<0: no shared point.   * wall piece: L f=0; a wall piece and a +/- piece: 
   same three cases with L h>0 or <0 (if f is the wall piece then f has constant sign too;
   f>0, L f=0 is covered by: g label -, g>0 -> (S2); g<0 -> no shared point; g label +:
   apply the above to (-f,-g)).  QED.
No algebraicity used; number of cuts for degree-D branches: O(D^2 + D deg H) by Bezout.

## Theorem B (M1, M2: H = t - a y - b s - c, real constants).
Let Delta = a + b^2/4.
 * Delta >= 0 (non-oscillatory, includes a=0): L=d^2-b d-a has the positive solution e^{lambda x},
   so it is disconjugate on R.  L(f-g)>0 whenever labels differ => at most two shared points.
   Rule: cut only at zeros of u_f.  (Wall pieces included.)
 * Delta < 0: then a != 0; F=f+c/a satisfies L F = u_f.  Apply Theorem A to F:
   rule = zeros of f+c/a and zeros of u_f.  If f == -c/a (the line) it is a wall piece and
   every other graph is cut where it meets that line.
Valid for all C^2 functions; for branches of irreducible curves of degree <= D the number of
cuts is <= D + (number of zeros of u_f) = O(D^2).  No distortion lemma is needed for M2.

## Theorem C (M3 Euler walls H = x^2 t - beta x s - alpha y - gamma x^2).
Cut at x=0.  On x>0 (x<0 symmetric) L = x^2 d^2 - beta x d - alpha; in tau=log x it is
d_tau^2 - (1+beta) d_tau - alpha.  Indicial polynomial r(r-1) - beta r - alpha.
 * real exponents: x^r>0 solves L phi=0, L disconjugate on (0,inf): rule = {0} + zeros of u_f.
 * complex exponents: then 2 is not an exponent, c0 = gamma/(2-2beta-alpha) is defined and
   F = f - c0 x^2 has L F = u_f.  Rule = {0}, zeros of f - c0 x^2 (<= 2D by Bezout unless f is
   that parabola), zeros of u_f; conclude by Theorem A.
{H>0} is connected when alpha != 0 (slice x=0 is {alpha y<0}); if alpha=0, H = x(x t - beta s
- gamma x) and the cut x=0 separates the components anyway.
