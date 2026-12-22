# M3 (general linear walls) and M4, before reading triples.md

## M3-general: t = a(x) y + b(x) s + c(x), i.e. L y = c, L = d^2 - b d - a.
Labels differ => L(f-g) > 0 (wlog).  By (S1)-(S3) a triple forces a positive lobe [u,v] of
h=f-g, and the lobe is not contained in a disconjugacy interval of L.

(a) c == 0: Theorem A, explicit, any functions.
(b) There is an ALGEBRAIC solution Y of L Y = c (e.g. constant coefficients + polynomial c in
    the oscillatory case, Euler + monomial c): F=f-Y reduces to Theorem A.  Explicit rule:
    zeros of f-Y, zeros of u_f, singular points.  Cut number O(D deg Y + D^2).
(c) L disconjugate on the whole domain (e.g. a>=0): only zeros of u_f.
(d) OBSTRUCTION REGIME: oscillatory L and no algebraic particular solution.
    Examples: y''+y = 1/x (H = x t + x y - 1, degree 2);  Scorer y''+x y = 1 (H = t + x y - 1).
    Any exact solution Y* gives a valid rule "cut at zeros of f - Y*", but Y* is transcendental
    and "number of zeros of f - Y*" is not bounded by Bezout.  Truncations Y_N of the divergent
    formal solution (1/x - 2/x^3 + 24/x^5 ..., resp. 1/x - 2/x^4 + 40/x^7 ...) are rational,
    H-definable, with L Y_N - c = (-1)^N eps_N, eps_N>0.
    Test with Y_N:  N even: label - and f>Y_N  => short piece (S2);
                    N odd : label + and f<Y_N  => short piece.
    So long + pieces lie above Y_1<Y_3<..., long - pieces lie below Y_0>Y_2>...; they can still
    meet inside the window Y_{2m+1} < y < Y_{2m} of width ~eps_{2m}.
    More precisely, with u=u_f>0, v=-u_g>0: a test function Y that is definable from H alone,
    with  -v < L Y - c < u  on the interval, kills the triple.  Survivors of all Y_N, N<=Nmax,
    must have u,v < eps_Nmax, i.e. f AND g are approximate solutions of very high order on an
    interval at least half a period long.
    => I cannot produce an EXPLICIT bounded rule here; what closes the case is a
    compactness statement: "a degree-D algebraic function cannot satisfy the equation to
    arbitrarily high order on a half period", or (cleaner, see notes-03) the limit argument
    h''+h = u+v with u,v slowly varying => limit of h/|h| is c(1-cos)+b sin, not algebraic.
    This is exactly the place where the proof under review must be non-effective.

## M4: H = t - phi(x,y), phi nonlinear in y.
h=f-g: h'' - A(x) h = u+v > 0, A = int_0^1 phi_y(x, g+tau h) dtau depends on the PAIR.
 * phi_y >= 0 on the relevant region: A>=0, disconjugate, no cuts beyond zeros of u_f.
 * AUTONOMOUS t = phi(y,s) (any phi, any C^2 functions): rule = zeros of f' and of u_f.
   Proof (phase plane).  On a piece f is strictly monotone; if f increasing and g decreasing
   they share <= 1 point.  Both increasing: use y as variable, p_f(y)=f'(f^{-1}(y))>0,
   dp_f/dy = f''/f' > phi(y,p_f)/p_f, dp_g/dy < phi(y,p_g)/p_g.  At a zero of p_f-p_g the
   derivative of p_f-p_g is >0, so p_f-p_g has at most one zero.  Shared points are zeros of
   X_f - X_g (inverse functions), whose derivative 1/p_f - 1/p_g has at most one zero => at
   most two shared points.  Both decreasing: reflect x.  Wall pieces (one inequality weak, the
   other strict) work the same.  QED.  Example phi=-y^3 (all wall solutions elliptic).
 * NON-AUTONOMOUS, phi_y<0 somewhere (e.g. y'' = -y^3 + x, y'' = -x y^3): no explicit rule found.
   Precise obstruction: (1) the comparison operator d^2 - A depends on both graphs, so neither
   "sign of f - Y" nor Sturm shortness of one graph controls it; (2) there is no first
   integral; adiabatic invariants are divergent series (same phenomenon as (d)).
   Expected mechanism of a non-effective proof: on a counter-interval I all K_f-definable
   functions are slowly varying at the scale of the local period (I is far from K_f points
   compared with the period) or regularly varying about one centre; then the normalised limit
   of h solves a constant-coefficient or Euler equation with constant / power right-hand side.
