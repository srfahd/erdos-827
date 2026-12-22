# Below the cubic threshold on algebraic curves

**Fahd Afwallah · 22 December 2026 · Research proof for review**

Let $P$ consist of $n$ points in general position in the real plane
(no three collinear, no four concyclic). Put $\alpha(P)$ equal to the
largest size of a subset whose unordered triples have distinct
circumradii. Let $m_R$ count unordered triangles of radius $R$, and
$m_{x,R}$ those containing $x$. Write $\lesssim_D$ for a bound allowing
a factor $n^\epsilon$ for each fixed $\epsilon>0$, with constants
depending on $D,\epsilon$.

**Theorem.** If $P$ lies on a real algebraic curve of degree at most
$D$ for fixed $D$, then
$$
       \alpha(P)\ge n^{47/140-o(1)},\qquad
       |\{R:m_R>0\}|\ge n^{47/28-o(1)}.                         \tag{1}
$$
In particular the threshold on this class in
[Erdős 827](https://www.erdosproblems.com/827) is at most
$k^{140/47+o(1)}$, with $140/47=2.97872\ldots$.
For absolutely irreducible support we obtain
$$
 \sum_R m_R^2\lesssim_D n^{121/28},\qquad
 \sum_{x,R}m_{x,R}^2\ll_D n^{7/2}.                              \tag{2}
$$

The previous [close-triples estimate](close.md), referred to as C,
gave $k^{3+o(1)}$ on this class. Its sharper estimate
$k^{50/17+o(1)}$ specifically on a rectangular hyperbola still
stands. We use C §§1–4 and the [harmonic incidence bound](harmonic-incidence.md),
referred to as H. The change to the incidence bound alone would
leave a cubic obstruction from conflicts on four points. We give
separate geometric arguments for both types of overlapping triangles.

## 1. Comparisons in one variable

Work on an absolutely irreducible supporting curve $\Gamma$ with a
real arc, other than a line or circle. For a base $\{a,b\}$ put
$$
 f_{ab}(X)=\frac{Q(a-b)Q(X-a)Q(X-b)}{\det(X-a,X-b)^2},
 \qquad Q(v)=v_1^2+v_2^2.
$$
This is $4R(Xab)^2$ at eligible points. On $\Gamma$ each
$f_{ab}$ is nonconstant and admits only $O_D(1)$ representations
by bases from $P$ by C §2. To recall why, a nonzero constant
level would place $\Gamma$ on a union of two circles. A zero
level would force an isotropic line. In the complex coordinates
$(z,w)=(X_1+iX_2,X_1-iX_2)$ each projection has degree at least
two since $\Gamma$ is real and is neither a line nor a circle.
Outside $O_D(1)$ exceptional $z$-values there is a second affine
point above $z_a$. It misses the nonisotropic line $ab$ and is a
zero of $f_{ab}$. The zeros on the curve are bounded in number,
and $z$ is injective on real points. The same applies to $b$.

Cut $\Gamma$ into intervals of size $O_D(n/t)$ as in C §1,
with $O_D(t)$ parts in total, putting exceptional points in
singletons. For each fixed $x,R$ the bases giving this radius
at $x$ use $O_D(t)$ products of parts. Indeed the level equation
on $\Gamma^2$ off the determinant zero set has dimension at most
one by the two-circle rule and Bézout. Cutting by the interval
boundaries gives the claim, as in C §1. Cauchy–Schwarz bounds
the second sum of (2) by $O_D(t)$ times the number of ordered
comparisons
$$
        f_{ab}(x)=f_{cd}(x),\qquad a\sim c,\quad b\sim d,
$$
where $\sim$ means common part. We permit equal endpoints across
the two bases. There are $O_D(n^4/t^2)$ choices of the four
entries. If the functions differ on $\Gamma$, Bézout allows
$O_D(1)$ choices for $x$. If they agree identically there are
$O_D(n^2)$ choices of bases by the representation bound, hence
$O_D(n^3)$ comparisons. Taking $t=\lceil\sqrt n\rceil$ proves
the second estimate in (2).

## 2. Comparisons in two variables

For the first sum of (2), use a finer partition with
$$
         t=\lceil n^{37/56}\rceil,\qquad M=n^2/t\asymp n^{75/56}.
$$
Remove the $O_D(1)$ exceptional points of C §1 if necessary.
Restoring them costs $O_D(n^4)$ comparisons since a fixed radius
allows $O(n^2)$ triangles. The full energy of the remaining set
is at most $O_D(t^2)$ times the number of comparisons
$$
 f_{ab}(X)=f_{cd}(Y),\qquad X\sim Y,\quad a\sim c,\quad b\sim d.
$$
This is exactly C §1. We show that this number is $\lesssim_D n^3$.

Here are the inputs from C §§2–4 before its choice of scale.
There are $O_D(M)$ matched pairs $(X,Y)$ and $O_D(M^2)$ parameter
tuples $(a,b,c,d)$. On $\Gamma^2$ retain the irreducible curve
components $C_0$ of the displayed equality meeting the eligible
open set. Their weights count contributing tuples, and their
incidence counts $r(C_0)$ count matched pairs on them. Work with
a generic planar projection as in C §4, grouping projected curves
by exact degree before applying H. Nonreal projected curves
cost $O_D(M^2)$ by Bézout. The stratum index $j$ is the complex
dimension of the family of tuples giving $C_0$ before restricting
to matched input pairs. The following uses of C are independent
of $t$.

* For $j=0$ the weights are bounded and the projected coefficient
  family has dimension at most four.
* For $j=2$ only $O_D(1)$ components occur, with total contribution
  $O_D(n^3)$ by the partner and fiber bounds of C §2. Larger $j$
  cannot occur.
* For $j=1$ the projected coefficient family has dimension at most
  three and individual weights are $O_D(n)$. Tuples exceptional
  for the construction of C §3 have total weight $O_D(nM)$ by the
  proper-locus count in C §4. For the other tuples the weight
  $w(C_0)$ is $O_D(r^*(C_0))$, where $r^*$ counts incidences
  of matched pairs with the inverse image of the isotropic
  projection of $C_0$, as constructed in C §3. These second curves
  have bounded repetition, boundedly many components per $C_0$
  and coefficient dimension at most three by C §4. Both $r$ and
  $r^*$ are $O_D(n)$ by bounded fibers.

For $j=0$ use H with at most $O_D(M)$ points and $O_D(M^2)$
distinct curves. With $H_l=\sum_{i=1}^l 1/i$ this costs
$$
 \lesssim_D M^2+\sum_{l=1}^4 M^{2+(1-2/l)/H_l}
 \ll M^{56/25}\ll n^3.
$$
The last power is the term $l=4$. For the exceptional weight
at $j=1$, split into dyadic weights $v\le O_D(n)$ and use H
with $O_D(nM/v)$ curves, multiplying by $O(v)$. Every term
after multiplication is nondecreasing in $v$, and hence the
total is
$$
 \lesssim_D n(M+M^{4/3}+M^{15/11})\ll n^3.
$$

For the other weights set $u_0=M^{2/9}$. The contribution from
$r<u_0$ is $O_D(M^2u_0)$. For either incidence count, the number
of curves with count at least $u\ge c_D u_0$ satisfies
$$
 \lesssim_D M^3u^{-11/2}+M^2u^{-3}+M/u.
$$
Indeed rearrange H for the three possible orders. The linear
curve term is absorbed since $u$ grows as a fixed power of $n$,
choosing the initial loss small enough. Bounded repetition
and a bounded number of components give the same estimate for
$r^*$. Summing squares in dyadic ranges to $O_D(n)$ costs
$$
 \lesssim_D M^3u_0^{-7/2}+M^2/u_0+Mn\ll M^{20/9}.
$$
If $r\ge u_0$ and $w<u_0$ use $wr\le r^2$. Otherwise, for
$r\ge u_0$ and $w\ge u_0$, use $2wr\le w^2+r^2$ and the estimate
for $r^*$ with sufficiently small $c_D>0$. This gives
$\lesssim_D M^{20/9}\ll n^3$.
Thus the total is $\lesssim_D n^3$ as required. Multiplication
by $t^2$ proves (2). The distinct-radius estimate follows
by Cauchy–Schwarz.

## 3. Excluding four-point conflicts and sampling

There is a subset of size $\gg_D n$ on a single strictly convex
or strictly concave graph arc on which the tangent angles lie
in an interval of width at most $\pi/4$. Indeed take regular
graph arcs over a generic axis, cutting at the vertical
tangencies, singularities and inflections. The number of cuts
and arcs is bounded by implicit differentiation, Bézout and the
bounded number of real components. No graph interval has
identically zero second derivative, as $\Gamma$ is not a line.
The tangent angle is monotone on each remaining arc, so a
bounded further subdivision suffices.

On this subset there is no equality $R(xab)=R(yab)$ with four
distinct points. For a fixed $x$, let $\theta_x(z)$ be the angle
of the chord $xz$ oriented toward increasing first coordinate.
It lies in the same angle interval by the mean value theorem.
It varies strictly monotonically with the first coordinate of
$z$, in the same sense for every $x$, by strict convexity or
concavity of the graph. This also holds across $x$ since the
one-sided secant slopes are separated by the tangent slope.
Consequently the two directed differences
$\theta_x(b)-\theta_x(a)$ and $\theta_y(b)-\theta_y(a)$
have the same sign and absolute values at most $\pi/4$. Equal radii
imply equal absolute sines by the sine rule, hence equality of
the directed differences. These are equal directed angles
modulo $\pi$ subtended by $ab$, forcing concyclicity, excluded
by general position.

Choose points of the subset independently with probability
$p=n^{47/140-1-\delta}$ for a fixed sufficiently small
$\delta>0$. The expected number chosen is $\gg_D np$.
The expected numbers of conflicts on five and six points are
at most $O_D(p^5 n^{7/2})$ and $O_{D,\epsilon}(p^6 n^{121/28+\epsilon})$
by (2). Both are $o(np)$ for $\epsilon<5\delta$ since
$4(47/140)<3/2$ and $5(47/140)=47/28$.
Delete a point from each conflict. This proves (1).

For reducible support choose a component with $\gg_D n$ points.
Lines and circles have bounded population. Components not fixed
by conjugation or lacking a real arc have bounded real population
by Bézout with the conjugate or a partial derivative. Thus for
large $n$ the preceding argument applies on a single component,
giving both conclusions of (1). The constant-degree hypothesis
is essential to this deduction.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments under Fahd Afwallah's direction. They await
external review. The unrestricted problem remains open.
