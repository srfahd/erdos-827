# Comparing two quadratic forms algebraically

**Fahd Afwallah · 21 December 2026 · Research note for review**

Let $P$ consist of $n$ points in a real affine plane. Assume no three
are collinear and no four lie on a circle for a positive definite
quadratic form $Q$. Let $G$ be any real nonsingular quadratic form,
nonproportional to $Q$, nonzero on the nonzero differences in $P$.
Use the joint color $(U_Q,U_G)$ where

$$
 U_H(xab)=\frac{H(b-a)H(x-a)H(x-b)}{\det(b-a,x-a)^2}.
$$

Partition $P$ into cells of size $O(n/r)$ with $1\le r\le n$.
Fix any list of joint colors. Group the $T$ ordered triples $xab$
of distinct points on this list by $x$, color and the two ordered
cells of $a,b$. Then the sum of squares of the group sizes is

$$
 O(n^4/r^2+T). \qquad (1)
$$

The implied constant depends only on the constant in the cell size.
There is no incidence theorem in this proof.

## Reduction to two polynomials

For a fixed $xab$, comparisons with $xcd$ sharing either endpoint of the
base cost $O(1)$. Indeed a pivot and an endpoint determine at most
two circles of a prescribed $Q$-radius and each allows at most one
additional point. For four distinct anchors $a,b,c,d$, the number
of candidate ordered quadruples is at most $(\sum_C |C|^2)^2=O(n^4/r^2)$
since $a,c$ share a cell and $b,d$ share a cell.

We work in $Q$-Euclidean coordinates. Any translation, change of basis or
homothety applied to the whole quadruple and pivot, with both forms
expressed in the new basis, preserves comparisons. The determinant
change and the homothety contribute only fixed factors common to the
two triangles. Rescaling each form separately by a nonzero constant
also preserves its comparisons.

We may discard comparisons for which $ab$ and $cd$ are parallel to
the two different eigendirections of $G$ relative to $Q$. These two
directions are fixed and distinct by symmetry and nonproportionality.
Choose $a$ in $n$ ways, $b$ in $O(1)$ ways, $c$ in $O(n/r)$ ways,
$d$ in $O(1)$ ways, by no three collinear. All $n$ pivots together
cost $O(n^3/r)=O(n^4/r^2)$.

We use the following elementary observation about two leading forms.
In any basis consisting of two $Q$-unit vectors with first vector
in the direction of $ab$, write, after normalizing $G$ on that vector,

$$
 Q=s^2+2\ell st+t^2,\qquad
 G=s^2+2mst+\kappa t^2,\qquad |\ell|<1 .
$$

Consider

$$
 Q^j(s^2-t^2),\qquad G^j(s^2-\kappa t^2),\qquad j=1,2.
$$

Except when $\ell=m=0,\ \kappa=-1$, any real homogeneous common
divisor of degree at least two is proportional to $Q$ or $s^2-t^2$.
The latter requires $\kappa=1$ or $G=s^2-t^2$. The former requires
$\ell=0,\ \kappa=-1$.

Indeed $Q,G$ have no common complex projective root by the conjugate
roots of $Q$. A nonreal common root must be a root of $Q$, forcing
$s^2-\kappa t^2=Q$. This gives $\ell=0,\ \kappa=-1$. Both roots
are simple in the second product. In that case even one further
common real root would require $G(1,\pm1)=0$, hence $m=0$.
All common real roots are simple in the first product and are among
$s=\pm t$. Both are roots of the second product only if $\kappa=1$
or $G=s^2-t^2$, proving the observation.

A common affine factor must have leading form dividing both leading
forms. We count the real pivots on common real irreducible factors.
Each line or $Q$-circle costs $O(1)$ pivots. A quadratic with leading
form proportional to $Q$ defines a $Q$-circle, a single point or the
empty set. Real irreducible factors with nonreal conjugate components
have only $O(1)$ real points by Bézout. After common factors are
removed, all other pivots cost $O(1)$ by Bézout, since all degrees
are bounded. In particular it suffices to treat absolutely irreducible
real conics with leading form $s^2-t^2$ whenever the observation
applies.

## Nonparallel bases

Put the origin at the base-line intersection, and use $Q$-unit vectors
in the directions of the two bases. Write their endpoints as

$$
 (M\pm A,0),\qquad (0,N\pm B),\qquad
 AB(M^2-A^2)(N^2-B^2)\ne 0 .
$$

The last nonvanishing follows from no three collinear. For $H=Q,G$
the polynomial of comparison, after clearing denominators, is

$$
 F_H=s^2 H(s-M-A,t)H(s-M+A,t)
       -H(0,1)t^2 H(s,t-N-B)H(s,t-N+B).
$$

The leading forms are exactly those in the observation with $j=2$.
Its exceptional case has already been discarded, since there the two
unit basis vectors are orthogonal eigenvectors.

Suppose an absolutely irreducible conic with equation
$\Gamma=s^2-t^2+L(s,t)+C=0$, $L$ homogeneous linear, divides $F_Q$.
The identity

$$
 F_Q=s^2[Q(s-M,t)-A^2]^2-t^2[Q(s,t-N)-B^2]^2
      +4(1-\ell^2)(A^2-B^2)s^2t^2
$$

follows by expanding the two products. Its degree-five part is

$$
 -4Q\{ Ms^2(s+\ell t)-Nt^2(t+\ell s)\}.
$$

At $(1,\sigma)$ for $\sigma=\pm1$ this equals
$-2(M-\sigma N)Q(1,\sigma)^2$.
The quotient $F_Q/\Gamma$ has degree-four part $Q^2$. Evaluating
the degree-five part of the factorization at the same two vectors
gives $L(1,\sigma)=-2(M-\sigma N)$, so

$$
 \Gamma=(s-M)^2-(t-N)^2-\delta.
$$

On the first base line the restriction of $F_Q$ is
$s^2((s-M)^2-A^2)^2$, and the second has the analogous restriction
up to sign. Each restriction has exactly three distinct double roots.
The origin is singular on $F_Q$. If a restriction of the conic met
neither endpoint, it would have a double root at the origin. As the
conic is smooth, its cofactor must also vanish at the origin, forcing
a root of order at least three in that restriction of $F_Q$.
Thus the conic meets an endpoint on each line and by symmetry both
endpoints on each. Consequently

$$
 \delta=A^2-N^2=M^2-B^2 .
$$

On the conic, for $st\ne0$, one has

$$
 \frac{Q(s-M,t)-A^2}{t}=2(t-N)+2\ell(s-M),\qquad
 \frac{Q(s,t-N)-B^2}{s}=2(s-M)+2\ell(t-N).
$$

Substitution gives

$$
 \frac{F_Q}{s^2t^2}
 =4(1-\ell^2)(-\delta+A^2-B^2)
 =4(1-\ell^2)(N^2-B^2)\ne0,
$$

a contradiction. This proves an $O(1)$ bound for each remaining
nonparallel quadruple.

## Parallel bases

Let $e$ be the $Q$-unit direction of the bases and $f$ that of
the vector from the first midpoint to the second. They are independent
by no three collinear. Translate and rescale to put the bases at
$(\pm A,0)$ and $(\pm B,1)$ in this basis. Here $AB\ne0$.
The parameter $\ell=Q(e,f)$ of the polar form is nonzero.
If it vanished then the line joining the midpoints would be a common
perpendicular bisector. On that line the point with coordinate
$t=(1+B^2-A^2)/2$ would be equidistant from all four anchors.

Write $D=A^2-B^2$. For $H=s^2+2lst+kt^2$, the comparison at
a valid pivot $t\ne0,1$ is $\Delta_H=0$ where

$$
 \Delta_H=
 \left[\frac{s^2-A^2}{t}+2ls+kt\right]^2
 -
 \left[\frac{s^2-B^2}{t-1}+2ls+k(t-1)\right]^2
 +4(k-l^2)D .
$$

Indeed $H(s-A,t)H(s+A,t)=[H(s,t)-A^2]^2+4(k-l^2)A^2t^2$,
and similarly for the second base.
If $m=\ell$, then $\kappa\ne1$, and the common pivots lie on the line

$$
 0=\frac{\Delta_G-\Delta_Q}{\kappa-1}
  =4\ell s+(\kappa+1)(2t-1)+2D .
$$

Suppose now that $m\ne\ell$. Put $F_H=t^2(t-1)^2\Delta_H$. Explicitly

$$
\begin{aligned}
 F_H={}&[-s^2+kt(t-1)-Dt+A^2]\\
 &\quad\cdot[s^2(2t-1)-A^2(t-1)-B^2t+4lst(t-1)+kt(t-1)(2t-1)]\\
 &+4(k-l^2)Dt^2(t-1)^2 .
\end{aligned}
$$

This polynomial has degree five with leading form
$-2tH(s,t)(s^2-kt^2)$. No common component of the two homogenized
quintics passes through $p=[1:0:0]$. Indeed in the chart $s=1$
with homogenizing coordinate $z$, the expansion at $p$ is

$$
 -(2t-z)-4lt(t-z)+O((|t|+|z|)^3).
$$

A common factor through $p$ would have initial part proportional to
$2t-z$. It would divide the difference, whose initial part is a
nonzero multiple of $t(t-z)$, impossible. Thus the leading form
of a common factor cannot contain $t$. Apply the observation for
$j=1$. Since $\ell\ne0$, it remains only to consider an absolutely
irreducible common conic with leading form $s^2-t^2$ and with either
$\kappa=1$ or $G=s^2-t^2$.

On $t=0,1$ the restrictions of $F_Q$ are respectively
$(s^2-A^2)^2$ and $-(s^2-B^2)^2$. At each endpoint $F_Q$ is
singular, as follows also from the product expression before
expansion. An irreducible conic with that leading form has precisely
two finite intersections counted with multiplicity on each of these
lines. It cannot have a double intersection at an endpoint, since
its cofactor would have to vanish there, forcing order at least three
on the line. It therefore contains both endpoints on each line.
Its equation must be

$$
 s^2-t^2+(1+D)t-A^2=0.
$$

On this conic the two brackets in $\Delta_Q$ coincide, since their
difference multiplied by $t(t-1)$ is the negative of the last
display. It follows that $4(1-\ell^2)D=0$, hence $D=0$.

For a fixed first base there are only $O(1)$ possible second bases
with $D=0$ and $\kappa=\pm1$. In fact $G(f)=\pm G(e)$ for the
original, unnormalized form and $Q$-unit vectors. Thus the direction
of $f$ lies in one of the zero sets of the nonzero binary quadratics
$G\mp G(e)Q$. The bases have equal length and are parallel, so a
corresponding endpoint is on the line through $a$ in direction $f$.
It has at most one choice by no three collinear, determining the
translated base up to ordering. Charging these comparisons to the
first ordered triangle costs $O(T)$ even if a common conic carries
many pivots.

This proves (1).

## Consequence for the energy calculation

With $r$ the square of the partition degree, the bound holds over
the full relevant range. The product estimate of Sections 1–2 of
[the two-form note](https://github.com/srfahd/erdos-827/blob/70cdc82389d003f0ba2408f4f6f64032d4faaeca/two.md) gives, for any $L$ joint colors,

$$
 T(L)^2\ll nLr(n^4/r^2+T(L)).
$$

For $n$ sufficiently large and $1\le L\le n^{3/2}$ use partition degree
$\lfloor(n^3/L)^{1/6}\rfloor$, so $r\asymp nL^{-1/3}$ and
$T(L)\ll n^2L^{2/3}$. Thus the global energy is bounded by

$$
 n^4\sum_{i\le n^{3/2}} i^{-2/3}
 +n^6\sum_{i>n^{3/2}} i^{-2}\ll n^{9/2}
$$

up to an absolute factor, without an additional range for small lists.
The estimate of the energy at pivots still uses $r\asymp n^{1/2}$.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these arguments at Fahd Afwallah's request. They await external review.
