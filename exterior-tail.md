# A quadratic bound for the two-pivot excess on a curve

**Fahd Afwallah · 22 December 2026 · Research proof for review**

Let $P$ consist of $n$ real plane points with no three collinear and
no four concyclic. For $A\subseteq P$ and ordered distinct pivots
$x,y\in P$, let $k^A_{xy}(R,S)$ count the unordered bases
$\{a,b\}\subseteq A\setminus\{x,y\}$ with distinct endpoints and
circumradii $R(xab)=R$, $R(yab)=S$. Write
$$
      B_A(U)=\sum_{x\ne y}\sum_{R\ne S}(k^A_{xy}(R,S)-U)_+ .
$$
Only the endpoints are restricted to $A$. Both pivots range over
all of $P$.

**Theorem.** For every fixed degree bound $D\ge1$ there is an
integer $C_D\ge1$ such that if $A$ is covered by $m\ge1$ real
algebraic plane curves of degrees at most $D$, then
$$
              B_A(C_Dm^2)\ll_D n m |A|.                         \tag{1}
$$
In particular one curve gives $B_A(C_D)=O_D(n^2)$ even with
arbitrary pivots in $P$. For a cover of $P$ the bound is
$O_D(n^2m)$.

We use the classification of dependent pairs and the Jacobian
argument from [the dependence analysis](algebraic-tail.md).
The new step bounds the number of pivot pairs that can give a
one-dimensional family of bases at prescribed positive levels.
We specialize the first endpoint at a complex zero of its squared
distance to the first pivot. If the second endpoint escapes to
infinity, the first two terms of the other radius equation put
the second pivot on a circle or determine it outright.

## 1. A fixed pair of components

Call a plane curve *eligible* if it is absolutely irreducible,
has a real arc and is neither a line nor a circle. Fix two such
curves $C,E$ of degrees at most $D$, possibly equal. As in
[§1 of the dependence analysis](algebraic-tail.md#1-components-and-the-two-functions),
use ordered bases $(a,b)\in C\times E$ over $\mathbb C$. Write
$$
 Q(z)=z_1^2+z_2^2,\quad L_x(a,b)=\det(a-x,b-x),\quad
 G_x(a,b)=\frac{Q(a-x)Q(b-x)Q(a-b)}{L_x(a,b)^2}.
$$
Work on $L_x L_y\ne0$. At an actual base $G_x=4R(xab)^2$.

For $\rho,\sigma>0$ consider the fiber
$$
                 G_x(a,b)=\rho,\qquad G_y(a,b)=\sigma.          \tag{2}
$$
We call a curve in such a fiber *dominant on both factors* if
its two projections are dense in $C$ and $E$ in the Zariski
topology. Throughout, curves in a fiber are irreducible and are
counted by their closures. We require that they meet the indicated
open set.

**Lemma.** Outside a set of $O_D(1)$ possible first pivots $x$,
there are only $O_D(1)$ choices of $y\in P\setminus\{x\}$ for
which (2) contains a curve dominant on both factors, over all
positive $\rho,\sigma$ together. Consequently there are $O_D(n)$
such ordered pairs. This includes all pairs with at least one
pivot outside $C\cup E$, as well as those with both pivots on it.

The lemma allows equal levels. In counting the excess we will
use $R\ne S$ to handle pairs for which the two functions are
algebraically dependent.

### Choice of the specialization

Use the isotropic coordinates
$(Z,W)=(z_1+\mathrm i z_2,z_1-\mathrm i z_2)$, so $Q(z)=ZW$.
Write $x=(p,q)$ and $y=(r,s)$, where $q=\bar p$, $s=\bar r$
and $p\ne r$. For each of $C,E$ the two coordinate functions
are nonconstant of the same degree, since real conjugation
interchanges them. That degree is at least two. Otherwise the
equation would have degree at most one in each variable and its
real arc would lie on a line or circle.

Exclude the following first coordinates $p$.

* On $C$ exclude the zeros of the leading coefficient in $W$
  and of the discriminant in $W$.
* When $C\ne E$, exclude the first coordinates of $C\cap E$
  in the affine plane.
* On the smooth projective model of $E$, exclude every finite
  value of $Z$ at a pole of $W$.

These exclude $O_D(1)$ real pivots. Indeed the discriminant is
nonzero by separability, the second list is bounded by Bézout,
and the pole divisor of $W$ on $E$ has degree at most $D$.
The first isotropic coordinate determines a real point.

For any other $x$ choose a point $a_0=(p,w)\in C$ with $w\ne q$.
There are at least two distinct points above $p$, all smooth with
$Z$ a local parameter up to translation. The choice of $a_0$ is
made before choosing $y$ or the levels. Even if $x$ lies on $C$,
we can use another point of its fiber.

## 2. Following the second endpoint

Let $\Xi$ be a curve as in the lemma. On its smooth projective
model choose a point above $a_0$ under the first projection.
Such a point exists because the map to the smooth projective
model of $C$ is nonconstant and hence surjective. The second
projection likewise gives a map to the smooth projective model
of $E$. Use orders at the chosen point of $\Xi$ and denote them
by $\nu$. For local expressions we use $O(f)$ to denote a term
of order at least $\nu(f)$. The identities (2) hold in the
function field, including for the purpose of taking limits at
points outside their original domain.

Set
$$
 A_1=Z_a-p,\quad B_1=W_a-q,\quad U=Z_b-p,\quad V=W_b-q .
$$
Here $A_1$ tends to zero, $B_1=w-q+O(A_1)$ tends to a nonzero
constant, and
$$
       G_x=\frac{-4A_1B_1UV(A_1-U)(B_1-V)}
                        {(A_1 V-B_1 U)^2}.                    \tag{3}
$$
For $G_y$ replace $p,q$ by $r,s$ in the four coordinates.

### A finite limit for $b$

If $b$ has a finite limit $b_0$, the nonzero value of $G_x$
forces $U$ to tend to zero. If $b_0\ne a_0$, then
$Q(a_0-b_0)=0$ while $L_y(a_0,b_0)\ne0$, since the line through
the two points is $Z=p$ and $r\ne p$. This contradicts
$\sigma\ne0$.

If $b_0=a_0$, the second exclusion on $p$ forces $C=E$. Both
points are on the same smooth branch, with $W$ a regular analytic
function of $Z$. Thus $B_1-V=(A_1-U)K$ for a regular local
function $K$. Also
$$
               A_1 V-B_1 U=(A_1-U)(B_1-A_1K).
$$
The common factor $A_1-U$ is not identically zero, since
$L_x\ne0$ generically. After cancellation in (3) the denominator
has nonzero limit and the numerator tends to zero. This also
contradicts (2).

### A pole of $Z_b$

If $U$ has a pole and $V$ stays finite, divide numerator and
denominator of (3) by $U^2$. The denominator has limit
$(w-q)^2$ and the numerator tends to zero. If both $U,V$ have
poles, put $A'=Z_a-r$, $B'=W_a-s$, $U'=Z_b-r$, $V'=W_b-s$.
Then
$$
       G_y=-4A'B'\frac{(A'/U'-1)(B'/V'-1)}
                             {(A'/U'-B'/V')^2}.
$$
The denominator tends to zero and the numerator has nonzero
limit unless $w=s$. That exception determines at most one real
$y$.

### A pole of $W_b$ with $Z_b$ finite

Write $v=1/W_b$ and $Z_b=t+z$ with $z\to0$. By the last
exclusion on $p$, $t\ne p$. Both $z$ and $v$ have strictly
positive finite order by dominance on $E$. Set $h=\nu(A_1)$
and $j=\nu(v)$. Multiplying numerator and denominator of (3)
by $v^2$, the numerator has order $h$, because $vV\to1$ and
$U\to t-p\ne0$. Thus
$$
                 h=2\nu\big(A_1(1-qv)-B_1 Uv\big).
$$
For $h\le j$ the right side is at least $2h$, impossible.
Hence $h>j$ and the right side is exactly $2j$. In particular
$$
       Z_a=p+O(v^2),\qquad W_a=w+O(v^2).                       \tag{4}
$$
This step allows arbitrary ramification in either projection.

In the notation for $G_y$ above, $U'=t-r+z$ and $V'=1/v-s$.
Consequently
$$
 G_y=\frac{4A'B'U'(A'-U')(1-sv)(1-(s+B')v)}
                 {(A'(1-sv)-B'U'v)^2}.
$$
The denominator has nonzero limit. Its constant term and that
of the numerator give
$$
              \sigma=\frac{4(w-s)(t-r)(p-t)}{p-r}.             \tag{5}
$$
In particular $w\ne s$ and $t\ne r$. By (4) we may replace
$A',B'$ by $p-r,w-s$ when computing the linear terms in $z,v$.
After division by (5) these terms give
$$
 \begin{aligned}
 0=\frac{G_y}{\sigma}-1
   &=\left(\frac1{t-r}-\frac1{p-t}\right)z
     +(w-s)\left(\frac{2(t-r)}{p-r}-1\right)v
     +O\big((z,v)^2\big)\\
   &=(p+r-2t)
       \left(\frac{z}{(t-r)(p-t)}-\frac{(w-s)v}{p-r}\right)
     +O\big((z,v)^2\big).
 \end{aligned}                                                  \tag{6}
$$
The remainder has order at least $2\min(\nu(z),\nu(v))$.

The case $r=2t-p$ gives at most one real pivot for this value
of $t$. Otherwise both linear coefficients in (6) are nonzero.
The smaller order could not cancel if the orders were different.
Hence $\nu(z)=\nu(v)$ and
$$
      \ell=\lim z/v=\frac{(w-s)(t-r)(p-t)}{p-r}\ne0 .
$$
Crucially $\ell$ is the value of the rational function
$(Z-t)W$ at the corresponding point on the smooth projective
model of $E$. The order of any pullback is multiplied by the
ramification index, and a finite nonzero value is unchanged.
Thus there are only $O_D(1)$ possibilities for $(t,\ell)$,
independently of $\Xi$, the radii and $y$.

Rearranging gives
$$
             (r-t)(s-c)=\ell,\qquad c=w-\frac{\ell}{p-t}.
$$
Here $r=y_1+\mathrm i y_2$, $s=\bar r$. The real part of this
equation has quadratic part $y_1^2+y_2^2$. Its locus is a circle,
a point or the empty set, and contains at most three points of
$P$. Summing over the possible branches of $E$ proves the lemma.

## 3. Counting the bases

Fix endpoint lists of sizes $n_1,n_2$ on $C,E$, respectively.
We show that, after setting aside $O_D(1)$ ordered bases per
signature for these two lists, the remaining records with
$R\ne S$ number at most
$$
                  O_D\big(n_1 n_2+n\min(n_1,n_2)\big).        \tag{7}
$$
Here a signature specifies the ordered pivots and both radii.

First use [the dependence lemma](algebraic-tail.md#2-when-can-the-two-entries-be-dependent).
Among pairs for which $G_x,G_y$ are algebraically dependent on
$C\times E$, all but $O_D(1)$ have $C=E$ a rectangular hyperbola
with $x,y$ opposite points on it. Such pairs give $R=S$ and
are excluded. The boundedly many other pairs cost $O_D(n_1n_2)$
in full.

For each remaining pivot pair the functions are independent.
By [the Jacobian argument](algebraic-tail.md#3-exceptional-fibers),
there are only $O_D(1)$ curves in its fibers over all levels
together. Indeed on each factor with equation $f$ take the
tangent field $f_W\partial_Z-f_Z\partial_W$. The determinant of
the derivatives of $G_x,G_y$ in the two fields is nonzero in
the function field by independence in characteristic zero.
Its numerator vanishes on every fiber curve, since the two
differentials annihilate its tangent at a general smooth point.
If the curve lies in the singular locus of the surface, one of
the fields vanishes there. Thus all these curves are components
of one proper section of bounded degree. Each determines a single
pair of levels. The number of isolated solutions of (2) is
$O_D(1)$ per signature by Bézout.

One endpoint, the first pivot and the first radius allow at
most two circles, each with room for at most one further point
of $P$. Thus any fiber curve constant on either factor carries
at most two ordered bases. Set these bases and the isolated
solutions aside, using $O_D(1)$ bases per signature.

Every remaining curve is dominant on both factors. By the lemma
there are $O_D(n)$ possible pivot pairs, including those with an
exceptional first pivot. For each such pair there are $O_D(1)$
possible levels $(\rho,\sigma)$ supporting a curve, and for each
level at most $2\min(n_1,n_2)$ bases by the same two-circle rule.
This proves (7), in particular when we keep only pairs with at
least one pivot outside $C\cup E$.

## 4. A union of curves

Assign each point of $A$ to just one component of the cover.
The eligible components give disjoint lists of sizes $n_i$ with
$O_D(m)$ indices. Only $O_D(m)$ points remain, by general
position and Bézout on the noneligible components. For any fixed
signature the bases involving such a point cost $O_D(m)$ by
the two-circle rule.

Use the ordered pairs of eligible lists, allowing equal indices.
This counts every remaining unordered base at least once.
The $O_D(1)$ bases set aside per signature for each pair of
lists, together with the exceptional endpoints, are absorbed
in a cutoff $C_Dm^2$ for a sufficiently large integer $C_D$.
Summing (7) bounds the excess by a constant depending only on
$D$ times
$$
   \left(\sum_i n_i\right)^2+n\sum_{i,j}\min(n_i,n_j)
                  \ll_D |A|^2+nm|A|\ll nm|A|.
$$
This proves (1).

In particular, for $A=P$ and $m\le n$, the parameter
$\beta=1+B_P(C_Dm^2)/n^3$ of
[the two-pivot criterion](paired-pivots.md) is $O_D(1)$.
A cover with more than $n$ curves can be reduced to at most
$n$ by retaining one through each input point. Consequently
$$
          \sum_R m_R^2\ll_D n^{19/4}m,\qquad
          \alpha(P)\gg_D n^{1/4}m^{-1/5},
$$
where $m_R$ counts triangles of radius $R$ and $\alpha(P)$
is the largest size of a subset with all circumradii distinct.
These consequences use a cutoff growing quadratically in $m$.
For other selection bounds on a single curve see
[the curve estimates](curve-threshold.md).

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments under Fahd Afwallah's direction. They await
external review.
