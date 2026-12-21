# Distinct circumradii from projection estimates

**Fahd Afwallah · 21 December 2026 · Research note for review**

Let $P$ consist of $n$ points in the Euclidean plane, no three collinear
and no four concyclic. Write $\alpha(P)$ for the largest size of a
subset with all triangle circumradii different. The general threshold
in [Erdős 827](https://erdosproblemaday.com/problem/827) remains open.
We give a power improvement on a class of configurations.

Write S for [shared groups](https://github.com/srfahd/erdos-827/blob/d6ef4c67df6b475561dcd47036c6519060d015ab/shared.md), D for
[displacement grids](https://github.com/srfahd/erdos-827/blob/d6ef4c67df6b475561dcd47036c6519060d015ab/displacement.md), and R for
[rich comparisons](https://github.com/srfahd/erdos-827/blob/d6ef4c67df6b475561dcd47036c6519060d015ab/pivots.md). Use $\gamma=212/205$ and $e=6-\gamma$.
Throughout $\ll$ allows a constant depending on fixed parameters.

## 1. Statement

A chart applies one invertible real matrix $H$ to all column vectors
$(1,x,y,x^2+y^2)^T$, then divides by the first coordinate, required
to be nonzero. Denote the outputs by $(1,z)^T$ with $z$ in the unit
ball of $\mathbb R^3$. The matrix may depend on the input. All radii
are still computed in the original plane. Let $\mu$ be the uniform
probability on the $n$ images and write $L(r)$ for the $r$-neighborhood
of a flat $L$.

**Theorem.** Fix $\tau,C,A>0$ and $0<\theta<1$. Suppose a chart
satisfies

$$
 \mu(B(u,r))\le C r^\tau
 \quad(n^{-43/100}\le r\le 1) \qquad (1)
$$

for every ball, and one of the following holds in that chart.

* For every affine line $L$ and the same range of $r$,
  $\mu(L(r))\le C r^\tau$.
* Every subset of size at least $n^{1-\theta}$ contains four
  homogeneous vectors $(1,z)^T$ with absolute determinant at least
  $n^{-A}$.

Then for some $\epsilon>0$ depending only on the fixed parameters,

$$
 \alpha(P)\gg n^{(\gamma+\epsilon)/5}.
$$

**Corollary.** For points in the planar unit disk it suffices to
have the planar ball bound $Cr^\tau$ on the indicated range, for
**any** fixed $\tau>0$. In particular no separation of individual
points and no quantitative distance from circles is required.

Indeed use $z=(x,y,x^2+y^2)/2$. The part of this surface in an
$r$-tube is covered by a bounded number of balls of radius
$O(\sqrt r)$. To see this, write the tube axis as $z_0+tv$ with
$z_0$ nearest the origin and $|v|=1$. Only $|t|\le2$ and $|z_0|\le2$
matter. At the relevant parameters the polynomial
$z_3-2z_1^2-2z_2^2$ on the axis has magnitude $O(r)$.
If $|(v_1,v_2)|\ge1/100$ its quadratic coefficient is bounded away
from zero, giving at most two intervals of length $O(\sqrt r)$.
Otherwise the derivative has magnitude bounded away from zero.
Projection to the original plane proves the two bounds with
exponent $\tau/2$, enlarging radii if necessary.

## 2. Selecting a scale

Argue by contradiction along a sequence $n\to\infty$ with fixed
parameters and $\alpha(P)\le n^{\gamma/5+o(1)}$. Call a subset large
if its size is $n^{1-o(1)}$ along the sequence in use. Every large
subset $P'$ has

$$
 E(P')=\sum_R m_R(P')^2\ge n^{e-o(1)}, \qquad (2)
$$

where $m_R$ counts unordered triangles of radius $R$. Indeed apply
R §1 with arbitrarily small fixed positive loss to $P'$, using
$\alpha(P')\le\alpha(P)$. We may take subsequences throughout.

**Case I.** First suppose we can obtain a large subset and a chart
on it satisfying (1) with an extra factor $n^{o(1)}$ and such that for every fixed $a>0$
there is $c(a)>0$ with

$$
 \sup_\Pi\mu(\Pi(n^{-a}))\le n^{-c(a)}. \qquad (3)
$$

Here $\Pi$ ranges over affine planes. Below we renormalize the measure on restriction. The second
alternative of the theorem always gives this case. Indeed let
$V(U)$ be the largest absolute determinant on $U$ in the given chart.
Take the supremum of all subsequential limits of $-\log_n V(U)$
over large subsets. This is finite by hypothesis and is attained
along a subsequence by diagonal choice, taking sizes at least
$n^{1-1/j}$ and errors at most $2/j$ at step $j$.

On those $U$, map a maximizing tetrahedron affinely to a fixed
nondegenerate tetrahedron sufficiently small about the origin. Each
barycentric coordinate has magnitude at most one by maximality, so
the image lies in the unit ball. The inverse linear part has bounded
norm since the original tetrahedron lies in the unit ball. Thus (1)
persists up to the stated loss. This affine change composes with the
chart. Failure of (3) would give a further subsequence and a large
subset in a slab of width $2n^{-a}$. Its maximum determinant back in
the given chart is $O(n^{-a} V(U))$ by the affine volume formula,
contradicting the supremum.

**Case II.** Otherwise the line hypothesis holds. We may assume
that, on a large subset, writing the chart as $(u,z)$ with
$u\in\mathbb R^2$ and $z$ scalar after rotation and translation,
the planar base $u$ satisfies (1) up to $n^{o(1)}$ and (3) with
lines in place of planes. Indeed some slab of width $2n^{-100}$
contains a large subset along a subsequence. If this fails, all
such slabs have mass at most $n^{-\theta_0}$ for some fixed
$\theta_0>0$. Every subset of size at least $n^{1-\theta_0/2}$
then has a tetrahedron of determinant at least $n^{-300}$ by
successively avoiding the neighborhood of a plane containing the
previous affine span. This would give Case I. So project along
the thin direction of the slab. The line hypothesis passes to
the base by enlarging widths by $O(n^{-100})$ and using
monotonicity. We may take the base in the unit disk.

**Common regularization.** Work in the three-dimensional chart
in Case I and the planar base in Case II, called the base in
either case. For each rational $0<t\le43/100$ use dyadic cubes of side between
$n^{-t}/2$ and $n^{-t}$. We can pass to a large subset $P'$ and
a subsequence so that for each such fixed $t$ all occupied cubes
have population $n^{1-F(t)+o(1)}$, uniformly, and their number is
$n^{F(t)+o(1)}$. Indeed take the first $J$ rationals of an enumeration,
$J\to\infty$ so slowly that $(C_1\log n)^J=n^{o(1)}$ for a large
constant $C_1$. Visit levels from fine to coarse, each time keeping
the dyadic population class carrying most points. A finer surviving
cube loses no further points. Take diagonal subsequences of the
class exponents. Both mass bounds persist. Put

$$
 d=\inf_t F(t)/t\ge\tau.
$$

If $d\ge31/20$, use D Theorem 1 with its parameter $10^{-5}$.
Its exponents are $b_0=4(22/205)+63.55\cdot10^{-5}<43/100$ and
$\lambda_0=6(22/205)+203.1\cdot10^{-5}<(31/20)b_0$.
Take rational $t<b_0$ with $(31/20)t>\lambda_0$. With $N=|P'|$,
pairs at sup distance at most $N^{-b_0}$ in the base
coordinates rescaled to $[0,1]$ meet only boundedly many neighboring
cubes per cube. Their number is $\le n^{2-F(t)+o(1)}\le N^{2-\lambda_0}$
for large $n$. These coordinates are allowed rational measurements.
D contradicts the assumed upper bound for $\alpha(P)$.

Otherwise fix a rational $t$ with

$$
 d'=F(t)/t<31/20,\qquad (122/205)d'<\min(d,1).
$$

Such a choice exists by the infimum. Put $\delta=n^{-t}$. Use the
$m=\delta^{-d'+o(1)}$ occupied cubes as groups. Then $m\le n^{0.6665+o(1)}$ and each group has base
diameter $\le2\delta$. The uniform measure $\rho$ on **points**
of $P'$ in the base, counting labels,
satisfies

$$
 \rho(B(u,r))\le\delta^{-o(1)}r^d\quad(r\ge\delta),\qquad
 \sup_\Pi\rho(\Pi(\delta^a))\le\delta^{c_1(a)} \qquad (4)
$$

for each fixed $a>0$ with some $c_1(a)>0$. Here $\Pi$ ranges over
base hyperplanes. Use (3) for the second bound. For balls use a fixed
arbitrarily fine rational mesh from $0$ to $t$, rounding each
radius up to a mesh scale, meeting boundedly many cubes at that
level. At exponent zero use total mass. A mesh gap $h$ costs
$n^{dh+o(1)}$, proving the uniform assertion as $h$ is arbitrary.

Fix

$$
 (122/205)d'<b<\min(d,1).
$$

We count pairs of base groups at a fixed pivot and radius. This
requires controlling directions in two successive projections.

## 3. A finite projection lemma

Work in dimension two or three on a fixed bounded ball. Take
$0<\sigma<s\le1$ and $w>0$. Suppose a subprobability $\nu$ on
a finite list of labels, allowing coincident positions, satisfies

$$
 \nu(B(x,r))\le\delta^{-w'} r^s\quad(r\ge\delta),\qquad
 \sup_L\nu(L(\delta^a))\le\delta^{q(a)}
$$

for lines $L$ and each fixed $a>0$, with $q(a)>0$. For sufficiently
small fixed $w'>0$ depending on these data and sufficiently small
$\delta$, one can discard ordered pairs of product mass $O(\delta^c)$,
$c>0$, so that for every first label $x$, every line through it and
every $r\ge\delta$, the surviving second labels in $L(r)$ have mass
at most $\delta^{-w} r^\sigma$. All constants are uniform given the
bounds. Only one fixed $a$ will actually be used. We allow a specified
set of eligible ordered pairs. In that case the tube hypothesis
is needed only for tubes containing both members of some eligible
pair and the conclusion counts only eligible pairs.

We apply [Kevin Ren, Discretized Radial Projections in
$\mathbb R^d$, Theorem 1.13, Remark 1.14(a)](https://arxiv.org/pdf/2309.04097v1#page=5),
with $k=1$ and $\varepsilon=1$. For two separated subprobabilities
in the unit ball with bounded $s$-dimensional constants at all
scales, assume every $r_0$-neighborhood of a line has mass less
than $K^{-1}$ even for their sum. Then Ren's concentrated pairs are
absent. For $K$ sufficiently large, after removing pairs of product
mass $O(K^{-1})$, every radius-$r$ tube through any first point has
remaining second mass

$$
 \ll r^\sigma r_0^{-\sigma-J} K^J
$$

for a fixed $J\ge1$. Here the support separation must be comparable
to one, and one exceptional set works for all tubes.

Choose $0<a<1/4$ with $2a(\sigma+J)<w/5$, then $0<k<q(a)/2$
with $kJ<w/5$, and

$$
 0<u<\min(a/4,k/40,w/30,1/10),\qquad 0<w'<us/2.
$$

Drop pairs at distance below $\delta^u$ at cost $\le\delta^{us-w'}$.
Use dyadic distance scales $D\le |x-y|<2D$ for the others, so
$D\ge\delta^u/2$. For cubes of side $D/100$, each first cube
has $O(1)$ possible second cubes per scale, and there are at most
$O(\delta^{-6u}\log(2/\delta))$ cube pairs overall.

For a cube pair, smooth both restrictions by independent uniform
displacements in the ball of radius $\delta$, multiply both masses
by $\delta^{3u}$, translate the first cube center to zero and
divide coordinates by $4D$. The supports are separated as required.
Before multiplication and rescaling, balls of radius $r$ have
mass $O(\delta^{-w'} r^s)$ also below $\delta$, by taking markers
within $2\delta$ and charging at most $O((r/\delta)^2)$ of each.
Thus after rescaling the dimensional constants are bounded.
Use $r_0=\delta^{2a}$ and $K=\delta^{-k}$. Pullback of a tube of
radius $r_0$, allowing for the perturbations, has width at most
$4D r_0+\delta\le\delta^a$, so Ren's
concentrated-pair exception cannot contain perturbations of
eligible pairs. Apply the bound with both of his exceptions,
charging only the second exception in the discard below.
Indeed, if a concentrated tube contained a perturbed eligible
pair, the pullback tube just described would contain both
original labels and have combined rescaled mass at most
$2\delta^{3u+q(a)}<1/K$.

Discard an eligible pair of labels if more than half of the independent
perturbations fall in Ren's exceptional set. This costs
$O(\delta^{k-6u})$ per cube pair in original product mass, hence
$O(\delta^{k-12u}\log(2/\delta))$ in total. For a fixed $x$ and tube
of radius $r\ge\delta$ through $x$, perturbed seconds from the tube
are in the parallel tube of radius $O(r/D)$ through the perturbed
first point after rescaling. At least half the perturbations of each
remaining pair survive. Integrate over second labels and their
perturbations, then over perturbations of $x$, and undo the second
mass factor. This bounds the surviving mass per target cube by

$$
 \ll \delta^{-3u-u\sigma-2a(\sigma+J)-kJ}r^\sigma.
$$

The trivial mass bound suffices if $r/D$ is large. Summing over
$O(\log(2/\delta))$ target cubes for $x$ proves the lemma.

## 4. Flattening the anchors in Case II

In Case I there will be just one class of points with no change of
coordinates. In Case II fix $h>0$ arbitrarily small, to be specified
after the projection estimates. Put $K=\lceil n^{1-h}\rceil$.
Among all affine functions $p(u)$ choose one minimizing $w$ such
that at least $K$ remaining points satisfy $|z-p(u)|\le w$. Remove
$K$ of them as one class and repeat, stopping with fewer than $K$.
The minimum exists by finite choice and closedness of the space
of affine evaluations on each fixed list. Widths $w_j$ are
nondecreasing and positive by general position of the lifts.
Write $p_j$ for the functions. The number of classes is at most
$n^h$.

At each step $j$, the enlarged slab
$|z-p_j(u)|\le n^{100}w_j$ contains at most $n^{1-h'}$ points
still present for some fixed $h'>0$ uniform in $j$, for large $n$.
Indeed, otherwise choose a subsequence and steps with large such
sets. Replace height by $(z-p_j(u))/(n^{100}w_j)$ on them, scaling
all coordinates down by a fixed constant into the unit ball.
The planar base gives (1) on this chart with subpolynomial
loss even below $\delta$, down to the original cutoff. No plane slab of
half-width $n^{-104}$ there can contain $K$ points. For a unit
normal with height component of magnitude at least $n^{-1}$ this
would give a vertical error $O(n^{-3}w_j)$, violating minimality.
Otherwise the slab restricts the base to an $O(n^{-1})$ strip,
impossible by (4) since we take $h<t c_1(1)$ and the width is
at most $\delta$. As before we get a
polynomial lower bound on a determinant in every large subset.
The maximizing tetrahedron argument of §2 works unchanged with
the subpolynomial loss and a bound on every large subset. This
would give Case I, excluded in Case II.

Discard triples touching the remainder or repeating a class, at
cost $O(K n^2)$. In each remaining triangle designate as pivot
$A$ the last removed point. Let $B,C$ be the anchors in classes
$i<j$, respectively. Exclude triples with
$|z_A-p_j(u_A)|\le n^{100}w_j$. Charging each pair $B,C$ at
most $n^{1-h'}$ choices of $A$ costs $O(n^{3-h'})$. For fixed
$A,i,j$ put

$$
 D_*=\max(|z_A-p_j(u_A)|,\|p_i-p_j\|),
$$

using Euclidean coefficient norm. Subtract $p_j$ and divide height
by $D_*$. Now the pivot and both classes are bounded. The two
anchor classes lie within vertical error $n^{-100}$ of the graphs
of $g=(p_i-p_j)/D_*$ and zero. Either the pivot has absolute height
one or $\|g\|=1$. The transformation is common to the pivot and
both entire classes.

## 5. Two projections

All mass estimates use weight $1/N$ per point with $N=|P'|$.
A loss of a fixed power of $\delta$ in a fraction of triples is
harmless by S (1). We give the choices of parameters in detail
to separate these losses from the possibly tiny $h'$.

Choose

$$
 b<\sigma<s_1<\min(d,1),\qquad 0<w_2<(\sigma-b)/4.
$$

Plan to use §3 in dimension two with $s=s_1$, output exponent
$\sigma$, loss $w_2$. This fixes the single tube scale exponent
$a$ there, before the tube mass exponent. Put $\eta=\delta^v$,
where $0<v<a/10$ and $\sigma(1-4v)-w_2>b$.
Require the base triangle to have area at least $\eta$, using
ordinary Euclidean area also for a triangle in three dimensions.
This costs $O(\delta^{c})$ in triple mass for some $c>0$: pairs
closer than $\sqrt\eta$ are sparse by (4), and otherwise the
third point must be within $2\sqrt\eta$ of their line for this
test to fail. In Case II, when $\|g\|\ge1/5$, also require

$$
 |g(u_B)|,\ |g(u_C)|\ge 10\eta .
$$

For each pair $i,j$ the normalized function $g/\|g\|$ is fixed
when defined. The small values of a unit affine form on the unit
disk lie in an $O(\eta)$ strip for a threshold $50\eta$, or the
set is empty. This costs $O(n^{2h}\delta^c)$ for some $c>0$ by (4).

Use spatial coordinates after the indicated change, keeping the
same point names. The length of $(B-A)\times(C-A)$ is $\gg\eta$
in both cases. In Case II the plane through the three points is
separated from both graph planes in the following precise sense.
Restrict a unit-normal equation of this triangle plane to each
graph. The resulting affine form in $u$ has norm $\gg\eta$.
Indeed a plane equation is the sum of that affine form and its
height coefficient times the graph equation. If the norm is small,
the height coefficient is bounded away from zero since graph
slopes are bounded. For $\|g\|\ge1/5$ evaluate at the point on
the opposite graph up to error $n^{-100}$. For $\|g\|<1/5$ evaluate
at $A$, which is a constant distance from both graphs. These
tests give the assertion.

Project from $A$ to directions. For a fixed unit vector $f$ use

$$
 x=\frac{B-A}{f\cdot(B-A)},\qquad
 y=\frac{C-A}{f\cdot(C-A)}
$$

in the affine plane $f\cdot x=1$, identifying it isometrically
with $\mathbb R^2$. Use a fixed finite net of $f$ so that for
any two directions a common choice gives both denominators at
least half the corresponding lengths in absolute value. Bisect
after a possible sign flip. In estimates admit denominators down
to one quarter of those lengths.

A $\delta^a$-strip in this projection containing the two eligible
directions pulls back on our bounded region into an $O(\delta^a)$
slab through $A$. Its mass on the two classes is at most
$\delta^{q}$ for some fixed $q>0$ independent of $h$. This is
(4) in Case I. In Case II the slab's central plane has unit-normal
equation within $O(\delta^a/\eta)$ of that of $ABC$, up to sign.
Indeed the two displacement vectors have bounded norms, cross
product of length $\gg\eta$, and scalar products with this normal
of size $O(\delta^a)$. Thus both graph restrictions still have norm
$\gg\eta$. The slab meets either class only over a base strip of
width $O((\delta^a+n^{-100})/\eta)$, by the unit affine form
observation. Use (4) again. This verifies the needed tube condition
for eligible pairs, fixing the allowed input loss $w'_2$ in §3.

For the projected ball condition first apply §3 to all base points
with $s=\min(d,1)$, output exponent $s_1$ and loss $0<w_1<w'_2$.
Both hypotheses follow from (4). Exclude triples with an exceptional
pair from pivot to either anchor, at cost $O(\delta^c)$ in mass.
For each fixed $A$, choice of classes and $f$, use as second-stage
measure the projection of the surviving partners of $A$ in the
union of the two classes within the admitted chart. A projected
ball of radius $r$ pulls back to an $O(r)$-tube about a line through
$A$ since these points are bounded. In Case II its base projection
lies in such a planar strip even if the line projects to a point.
Hence for $r\ge\delta$ the ball mass is
$\ll\delta^{-w_1} r^{s_1}\le\delta^{-w'_2} r^{s_1}$ for small
$\delta$. Apply §3 as planned, taking as eligible only pairs meeting
the geometric tests above in the prescribed classes, in either
order. Discard its exceptions in both orders for every admitted
chart. Summing over the bounded net, pivots with weight $1/N$ and
class pairs costs $O(n^{2h}\delta^c)$ in triple mass for some
$c>0$ independent of $h$. Now at each pivot, class pair and
chart, through each first projected label, remaining second
labels in any strip of radius $\delta^{1-4v}$ have mass

$$
 \le\delta^{\sigma(1-4v)-w_2}\le\delta^b. \qquad (5)
$$

In Case I use one class throughout, allowing both anchors and
the pivot to be in it, without the distinct-class restrictions.
All exclusions can be made on ordered triples. Assign one ordering
per triangle, for instance by index in Case I. Require the tests
and estimates for both anchor orders.

## 6. A uniform quadratic test

Fix $A$, the two classes, a chart for directions and $R$. In the
coordinates in use a plane through $A$ is represented by a
homogeneous equation $W$. Write $H$ for the current matrix from
the original lift, including the affine changes. In original
coordinates the equation is $T=H^T W$. For the plane of a triangle
of circumradius $R$ this gives

$$
 T_1^2+T_2^2-4T_0T_3-4R^2 T_3^2=0, \qquad (6)
$$

by completing the square, with $T_3\ne0$ by noncollinearity.
This nondegenerate quadratic cannot vanish identically on the
three-dimensional vector space of planes through $A$ since by
polarization the space would lie in its one-dimensional orthogonal
complement for that form. These planes identify linearly with
homogeneous equations of lines in the projection chart, by
restricting the normal applied to a direction to $f\cdot x=1$.
Thus with $X=(1,x)$ and $Y=(1,y)$ in planar chart coordinates
and $L=X\times Y$ the witness obeys

$$
 L^T M L=0
$$

for a real symmetric matrix $M$ normalized to operator norm one.

Consider a surviving witness with the stronger half-length chart
cutoff. We have $|L|\gg\eta$ by the cross product bound and
bounded lengths. Move each anchor to any member of its base cube
in its class. Spatial changes are $O(\delta)$, so the relaxed
chart cutoff persists, and projected changes are
$O(\delta/\eta)$, since both edge lengths are $\gg\eta$.
We claim that one of two fixed tests, with one of two anchor
orders, confines **all** such moved pairs to at most two strips
of radius $\delta^{1-4v}$ through the first projected point for
each fixed first point. The strips for each test depend only on
that point and the fixed data.

Indeed write $G=ML$ at the witness. If
$|G|\ge C_2\delta/\eta^2$ for a sufficiently large absolute
constant, use $F=L^T M L$. We have $G\cdot L=0$, so $G$ is in
the span of $X,Y$. Order the anchors so the coefficient of $Y$
has magnitude $\gg |G|$. By alternation the gradient in $Y$
is up to sign twice this coefficient times $L$. Its spatial
part has comparable norm as $L\cdot X=0$ and $x$ is bounded.
At moved pairs the gradient changes by $O(\delta/\eta)$, so

$$
 |\nabla_y F|\gg\eta |G|,\qquad
 |F|\ll (\delta/\eta)|G|+(\delta/\eta)^2 .
$$

If $|G|<C_2\delta/\eta^2$ instead take $F=V\cdot L$ with $V$
a normalized largest row of $M$, breaking ties once. This row
before normalization has norm at least $1/\sqrt3$. At the
witness $|F|\ll\delta/\eta^2$, so $V$ is within
$O(\delta/\eta^3)$ of the span of $X,Y$. Expand its orthogonal
projection and choose the order so the coefficient of $Y$ has
magnitude $\gg1$. The same gradient computation now incurs an
error $O(\delta/\eta^3)=o(\eta)$. At moved pairs

$$
 |\nabla_y F|\gg\eta,\qquad |F|\ll\delta/\eta^2 .
$$

Thus in either case $|F|/|\nabla_y F|\ll\delta/\eta^3$.

For fixed $x$, the test is a homogeneous binary form in $y-x$
of degree one or two, since $X\times Y=X\times(0,y-x)$.
Factor over the complex numbers. At a nonzero value, the
logarithmic derivative inequality

$$
 |\nabla_y F|/|F|\le\sum_i\|L_i\|/|L_i(y-x)|
$$

for its linear factors gives one factor of magnitude
$O(\delta/\eta^3)\|L_i\|$. At a zero this holds directly.
Use the real or imaginary part of each factor with larger
coefficient norm. This gives the claimed strips since
$\delta/\eta^3=o(\delta^{1-4v})$.

## 7. Counting and conclusion

Intersect the $m$ base cubes with classes, giving at most $mn^h$
anchor groups of size $\le (N/m)n^{o(1)}$. Discard groups smaller
than $N/(mn^{3h})$ at cost $O(N n^{-2h})$ points. Omit triples
with two points in the same base cube, costing $O(N^3 n^{o(1)}/m)$.
Thus the pivot is external to the anchor groups. Before choosing
an ordering in Case I, record for each pivot and ordered group
product the pairs passing the tests of §§4–5 at this pivot
in both anchor orders and every applicable relaxed chart. In Case II
use the prescribed class order. Remove the whole product at this
pivot if fewer than half passed. This at most doubles the failures.
In Case I discard a triangle if any ordering fails. The recorded
sets used for charging stay fixed even if another pivot later
causes deletion of a triangle. All deletions so
far cost $O(N^3 n^{-c_0})$ triangles for some $c_0>0$ when $h$
is sufficiently small. In particular $h'$ occurs without any
factor $n^{2h}$.

For fixed $A,R$ and class pair consider all surviving group pairs
supporting $R$. Take one surviving witness per pair. By §6 all
members of its product satisfy one of the bounded list of strip
tests, and at least half the product passed at this pivot. For a
fixed chart, test and order, (5) integrated in the first anchor
bounds the mass of these passing pairs by $2\delta^b$. The products
are disjoint for ordered group pairs. Each has mass at least
$m^{-2}n^{-6h}$. Summing also over class pairs gives at most

$$
 O(m^2 n^{8h}\delta^b) \qquad (7)
$$

supported group pairs per $A,R$.

Use Cauchy–Schwarz at each radius over the pivot and group
pair, costing at most $O(Nm^2 n^{8h}\delta^b)$. For each of
the at most $m^2 n^{2h}$ ordered group pairs apply S (6) to
the union as anchors and all exterior points as pivots. Pad
the anchors to a common size $(N/m)n^{o(1)}$ dominating every
union by generic new points as in S §4. With $s$ the padded
size and $q=N-O(s)$ the external pivot count, $q\ge s$ for
large $n$ and $\min(q/s,s^{11/5})=m n^{o(1)}$ since
$m\le n^{0.6665+o(1)}$ and $0.6665<11/16$. The resulting
pinned energy per pair is at most

$$
 N(N/m)^{e-2}m^{-90/205} n^{o(1)}.
$$

Thus the energy of the retained triangles is

$$
 \le N^e n^{10h+o(1)} m^{122/205}\delta^b .
$$

Choose $h$ so small that $10h<t(b-(122/205)d')$ and all
previous smallness requirements hold. This is possible since
the projection losses depend only on the base estimates and
the chosen exponents. The energy of the omitted triangles is
$\le N^e n^{-c_0(43/205)+o(1)}$ by S (1). Adding with the
elementary square inequality contradicts (2). This proves the
theorem.

## 8. Scope

For example take $t_i=\exp(-ni)$ and points $(t_i,t_i^2)$
for $1\le i\le n$. They are in general position since the four lift
coordinates span the powers $0,1,2,4$ of $t$, and a nonzero
combination cannot have four positive roots by Descartes' rule.
Every bounded chart on any subset puts all its images in a
bounded number of balls of radius $O(\exp(-n/4))$, uniformly in
the chart. Indeed each coordinate is a ratio of two combinations
of these powers. Put $\xi=\exp(-n/4)$. Any pair of nonzero terms
in one combination has magnitude ratio in $[\xi,1/\xi]$ at most
once. Off boundedly many indices each combination equals its
largest term times $1+O(\xi)$. If leading exponents agree, the
coordinate is within $O(\xi)$ of the coefficient ratio by
boundedness. Otherwise the leading ratio has magnitude at most
two and exceeds $\xi$ at most once per exponent pair, since
it changes by a factor at least $\exp(n)$ per step in one
direction. This gives the cover, including singleton exceptions.

Thus (1) need not hold on any large subset in any chart. This
is a limitation of the criterion and gives no obstruction to
large distinct-radius subsets themselves.

The script `experiments/tubes.py` checks the scale inequalities
and the lift, line and derivative identities on 1,120 exact examples.
These checks are separate from the proof.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these arguments at Fahd Afwallah's request. They await external review.
