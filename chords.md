# Chord directions and repeated circumradii

**Fahd Afwallah · 21 December 2026 · Research note for review**

For a set $P$ of $n\ge3$ planar points with no three collinear and no four
concyclic, let $\alpha(P)$ be the largest size of a subset with distinct
circumradii on all its unordered triples. Write $n_k$ for the least
$n$ forcing $\alpha(P)\ge k$ in this class. Let $m_R$ count triangles
of radius $R$ and $m_{x,R}$ those containing $x$. Put
$E=\sum_R m_R^2$ and $E'=\sum_{x,R}m_{x,R}^2$.

**Theorem 1.** Suppose some invertible real projectivity takes $P$ into
the unit square of an affine chart and, in that chart, every rectangle
of dimensions $n^{-1/4}$ by $n^{-1/2}$ in any orientation contains
at most $C n^{1/4}$ points. Compute all radii in the original plane.
Then

$$
 E\ll n^{79/16},\quad E'\ll n^{63/16},\quad
 |\{R:m_R>0\}|\gg n^{17/16},\quad
 \alpha(P)\gg n^{17/80}(\log(2n))^{1/5}.
 \qquad (1)
$$

In particular $O(k^{80/17}(\log(2k))^{-16/17})$ points suffice under
this hypothesis. Constants may depend on $C$. This applies, for example,
when minimum separation in the square is $\gg n^{-1/2}$, by disk packing.

Our more general result uses a seventh moment of directional counts.
It gives a necessary condition at every scale for approaching the
[nested upper bound](https://github.com/srfahd/erdos-827/blob/1dc5230c7fa1c01501fc7ce1023baf57f8d1c5a8/nested.md). It does not improve the unrestricted
exponent $1025/212$ for [Erdős 827](https://erdosproblemaday.com/problem/827).

For a related use of tangent angles on grid cells see
[Ezra and Sharir, pp. 6–7](https://drops.dagstuhl.de/storage/00lipics/lipics-vol359-isaac2025/LIPIcs.ISAAC.2025.30/LIPIcs.ISAAC.2025.30.pdf#page=6).
Here the counts concern comparisons of bases, including components with
unbounded multiplicity. Section 5 extends the tests to definable functions
and shows a limitation even with tests chosen after seeing all the points.

## 1. Tests on the points

Fix $2\le L\le\sqrt n$. The following tests need only be evaluated on $P$.
Use original affine coordinates $z=(u,v)$. Give the points cell labels,
or omit some of them, as follows.

* One may omit points on the zero set of a nonzero polynomial of degree
  $O(L)$, omitting the entire zero set on $P$, and label the others by
  connected chambers of its complement. The constant polynomial $1$ is allowed.
* One may further label by intervals of scalar functions, using a total
  of $O(L)$ thresholds. Also choose $O(L)$ scalar functions as probes.
  Use thresholds avoiding all measured values, and probes with no ties
  between distinct points. All functions can be chosen after seeing $P$.

For precision, each scalar function is continuously differentiable on the
complement of a plane polynomial zero set of bounded degree disjoint
from $P$, and its two partial derivatives are rational functions of
bounded degree with denominators nonzero there. Take a common fixed bound independently
of $n,L$. Rational functions and $\log|f|$ for rational $f$ avoiding
zeros and poles on $P$ are examples. Ignore functions using no thresholds
unless they are probes. All implicit constants may depend on these complexity
bounds and the constants in $O(L)$.

For each retained $x$ and sign vector $\sigma$, let $d_\sigma(x)$ count
other retained points $y$ in the same cell, including all interval labels,
for which the probe differences from $x$ to $y$ have signs $\sigma$.
Use one empty vector if there are no probes. Put

$$
 M=\sum_{x,\sigma}d_\sigma(x),\qquad
 Z=\sum_{x,\sigma}d_\sigma(x)^7,\qquad
 B_*=1+(Z+L^4M)/n^3.
$$

Only the labels and comparisons enter these numbers.

**Theorem 2.** For every choice of tests,

$$
 E\ll n^{19/4}L^{3/4}B_*^{1/4},\qquad
 E'\ll n^{15/4}L^{3/4}B_*^{1/4},\qquad
 \alpha(P)\gg
 \frac{n^{1/4}(\log(2n))^{1/5}}{L^{3/20} B_*^{1/20}} .
 \qquad (2)
$$

If each cell has at most $C n/L^2$ points, then one can replace $B_*$
throughout by $1+Z/n^3$ since $M\le Cn^2/L^2$.

The probes can measure the directions of chords in a nonlinear map $(f,g)$
of the indicated class. Take projections on normals to bin boundaries,
choosing the boundaries to avoid chord directions if the images are
distinct. Two chords producing the same signs then have directions in
the same sector. Using several such maps simultaneously is allowed
within the total budget. All comparison curves used below are in the
original plane, even if a map is far from injective away from the sample.

## 2. A count on short arcs

Work with a finite collection of distinct absolutely irreducible real
curves of fixed degree from two to six, with homogeneous coefficient
points in a complex projective variety of bounded complexity and
dimension at most $s$, $s\in\{5,6,8\}$. Let $r_C=|C\cap P|$ count
**all** the original points, including omissions.

Set aside the curves contained in any test domain wall or the
omission wall. Containment here means divisibility of the wall polynomial
by the curve equation over the complex numbers. These walls have total degree $O(L)$. Thus at most
$O(L)$ curves are set aside. They satisfy

$$
 \sum_{\text{aside}} r_C\le n+O(L^2)=O(n)
 \qquad (3)
$$

by Bézout, charging excess multiplicities at shared points to pairs
of distinct curves. Count the curves only once.

Every other curve loses at most $O(L)$ marked points by cutting at
all those walls, singular points and vertical tangencies. It splits
into $O(L)$ smooth open graph arcs. Indeed the degree is bounded,
the starting number of branches is bounded by the plane component
bound, and each cut removes only boundedly many local branches.
Equivalently start with the regular graphs between the finitely many
critical abscissae and vertical asymptotes, also cutting at the zeros
of the leading coefficient in $v$. Each such extra vertical line
costs boundedly many points.

For a scalar function $h$ and equation $F=0$ the tangent derivative
has the sign of

$$
 (h_u F_v-h_v F_u)/F_v
$$

on the graph oriented by increasing $u$. Its numerator after clearing
denominators either vanishes identically on the curve or has boundedly
many zeros there. Cut at these latter zeros for each function. A probe
constant along arcs allows at most one marked point per arc by the
no-ties requirement. For an interval test with identically zero derivative
each arc has just one label. Otherwise each threshold costs only
$O(1)$ cuts, since for **that individual function** there are boundedly
many domain cuts, critical points and original graph pieces before
overlaying the other tests. Thus all cuts together still cost $O(L)$.

On each resulting arc with at least two marked points, those points have
the same full cell label and all forward chords have one common sign
vector. We claim, for a sufficiently large constant $A$, that

$$
 \sum_{C\ {\text{not aside}},\ r_C>A L} r_C^{j+1}
 \ll L^j\sum_{x,\sigma}d_\sigma(x)^{s-1}
 \qquad(0\le j\le s-1).
 \qquad (4)
$$

Every marked point on such an arc is retained.

Here are the details ensuring that special tuples do not spoil the count.
Any sufficiently large constant number of points on one curve contains
$s$ distinct ones whose evaluation hyperplanes cut out the given form
as an isolated point of the coefficient variety. At each step take the
positive-dimensional irreducible components of the current intersection
through that form. Their number and degrees are uniformly bounded by
Bézout. Each contains at least two distinct irreducible forms because
irreducibility in fixed degree is Zariski open and one such form is
already present. At most 36 marked points per component can have
evaluation hyperplane containing the whole component, by intersection
of two such plane curves. Avoid those exceptions and any previously
chosen points. The maximum local dimension drops until isolation, in
at most $s$ steps. Pad to length $s$ and order along the arc. Conversely
a fixed tuple can isolate only boundedly many forms by Bézout, even
in the presence of positive-dimensional components.

An arc with $b$ marked points above a fixed constant therefore supplies
$\gg b^s$ such tuples. This follows by counting subsets of the constant
size just used and dividing by the maximum number containing a fixed
tuple. For $r_C>A L$, the long arcs together have at least $r_C/2$
points if $A$ is large, counting both discarded marks and short arcs
in this choice. Convexity yields $\gg r_C^s/L^{s-1}$ tuples per curve.
Fixing the first point and the signs bounds the total number of
ordered tuples by $\sum d_\sigma(x)^{s-1}$. Each tuple occurs on at
most one arc per curve. Multiplication by $L^j$ proves (4), since
$r_C/L\ge1$.

## 3. Multiplicities and excess

For an ordered quadruple $Q=(a,b,c,d)$ of distinct points let $r_Q$
count pivots $x$ outside those four with $R(xab)=R(xcd)$. Use
[the incidence note](https://github.com/srfahd/erdos-827/blob/1dc5230c7fa1c01501fc7ce1023baf57f8d1c5a8/incidences.md) §§1–2 and
[rich comparisons](https://github.com/srfahd/erdos-827/blob/1dc5230c7fa1c01501fc7ce1023baf57f8d1c5a8/pivots.md), denoted by R. With $\ell_{ab}$ signed
distance from the base line, the equation is

$$
 |x-a|^2|x-b|^2\ell_{cd}(x)^2-
 |x-c|^2|x-d|^2\ell_{ab}(x)^2=0.
$$

This nonzero polynomial has degree at most six. Lines and circles have
bounded population by general position. Real irreducible factors that
split over the complex numbers have bounded real population by Bézout.
For all other components with points the table in the incidence note
gives the following pairs $(s,j)$ of upper bounds on coefficient
dimension and multiplicity exponent,

$$
 (8,0),\qquad (6,1),\qquad (5,2).
$$

A given component occurs in $O(r_C^j)$ quadruples. Use the complex
Zariski closures of the semialgebraic coefficient families, separately
by degree. They have the same dimension bounds and uniformly bounded
complexity as explained there. These multiplicity and family statements
are inputs to the present result.

For $u=C_0 L$ with $C_0$ sufficiently large, put
$B=1+n^{-3}\sum_Q(r_Q-u)_+$. At most six components occur per
quadruple, so we need count only components with $r_C>A L$.
For those set aside, (3) bounds even $\sum r_C^3$ by $O(n^3)$.
For the rest apply (4) with the corresponding $j$ and multiply by
the absolute multiplicity constant. Thus

$$
 n^3(B-1)\ll n^3+\sum_{x,\sigma}
 \big(d_\sigma(x)^7+L d_\sigma(x)^5+L^2d_\sigma(x)^4\big)
 \ll n^3+Z+L^4M .
$$

For the last inequality split a count $b$ at $L^{2/3}$.
Above that threshold $b^7$ dominates both mixed terms, and below
it $L^4 b$ does. R Theorem 1 with $V=(u^3 B)^{1/4}$ proves (2).
For bounded $n$ one may enlarge the constants to cover $u>n$.
This proof of the excess bound uses no additional rich-curve estimate.

## 4. Rectangles and the inverse consequence

Enlarge constants to cover $n<16$. For Theorem 1 use $L=n^{1/4}$, a square grid of mesh $1/\lceil L\rceil$
and $\lceil L\rceil$ equally spaced directions modulo $\pi$. Translate the
thresholds and rotate the directions generically, using the two chart
coordinates for interval tests and the normal projections for probes.
The coordinate functions are rational of bounded degree with a common
pole line disjoint from $P$. A cell contains $O(n^{1/2})$ points,
by covering with $O(L)$ rectangles from the hypothesis. For each
$x,\sigma$, the chord endpoints lie in a sector of radius $O(1/L)$
and width $O(1/L)$ in angle, hence in a bounded number of those
rectangles. Consequently

$$
 M\ll n^{3/2},\qquad \max d_\sigma(x)\ll n^{1/4},\qquad
 Z\le M(\max d_\sigma(x))^6\ll n^3 .
$$

Substitution in (2) and Cauchy–Schwarz give (1). Inverting the selection
bound gives the asserted logarithm since $(1/5)/(17/80)=16/17$.
The same proof works with any two scalar functions in §1 whose
joint values satisfy the rectangle bound in the square, provided the
images are distinct and linear combinations stay in the indicated
class. The latter follows by multiplying the two domain polynomials
and combining rational derivatives.

If instead there are $O(n)$ ordered pairs including the diagonal at
image distance at most $n^{-1/2}$, there is a subset of size $\gg n$
separated on that scale. Indeed keep the vertices preceding all their
neighbors in a random order of the proximity graph and use convexity
of $1/(1+x)$. Applying (1) on the subset gives the same distinct-radius
and selection lower bounds for the original set. This extraction alone
does not control the full energies.

**Corollary 3.** Put $e=1018/205$ and $\rho=59/205$. Suppose
$0<\eta\le10^{-4}$ is fixed and $E(P)\ge n^{e-\eta}$.
Delete any set $Y$ of at most $n^{1-5\eta}$ points. For every choice
of tests on the remaining set with cell capacity $O(n/L^2)$ and
$2\le L\le n^{\rho-4\eta}$, one has, for sufficiently large $n$,

$$
 Z\gg n^{3+3\rho-4\eta}/L^3 .
 \qquad (5)
$$

In particular at the largest such scale the lower bound is
$\gg n^{3+8\eta}$. At any of the scales at least
$\gg n^{(1+2\rho)/6}$ neighbors of one point are in its cell and
give the very same probe signs. With the tests fixed on the full
set, more than $n^{1-5\eta}$ points must have that many neighbors,
with a uniform implied constant.

Indeed [shared groups](https://github.com/srfahd/erdos-827/blob/1dc5230c7fa1c01501fc7ce1023baf57f8d1c5a8/shared.md), Theorem 1, bounds the energy of
triangles touching $Y$ by
$O(n^{e-5(43/205)\eta}\log^{O(1)}(2n))=o(n^{e-\eta})$.
The triangle inequality for the vector of radius counts leaves energy
$\gg n^{e-\eta}$ on the remaining points. Apply (2), using
$4e-19=3\rho$. We get $1+Z/n^3\gg n^{3\rho-4\eta}/L^3\ge n^{8\eta}$,
as required. Dividing by $M\ll n^2/L^2$ gives the neighbor assertion.
If too few points qualify, delete them and keep the same tests.
No count can increase, contradicting the same bound after deletion.

The inverse condition is simultaneous over all permitted tests.
To turn (2) into an unrestricted power improvement by this route,
it would suffice to find, on a subset of $n^{1-o(1)}$ points of every
input, tests with
$L^3(1+(Z+L^4M)/n^3)\le n^{3\rho-\epsilon}$
for a fixed $\epsilon>0$. Section 5 gives an obstruction for tests from fixed definable families.

## 5. More general probes and a limitation of the criterion

**Definable functions.** All estimates above using scalar tests
remain valid if the scalar functions come from any fixed definable
family in an o-minimal expansion of the ordered real field.
The constants can depend on that family. Each domain must contain
the sample. Extend the functions elsewhere by zero on the
complement of their definable domains. For projections of maps use
a family including their linear combinations, still definable.

Indeed, use the monotonicity theorem and cell decomposition in
[Coste, §§2–3 and §6](https://arxiv.org/pdf/2611.32426#page=16).
The initial regular graph arcs of §2 form a fixed definable family
before cutting at test walls, by bounded degree and the ordering
of roots over intervals of regular abscissae. On such an arc each
scalar function is piecewise continuous and strictly monotone or
constant, with uniformly boundedly many pieces. The loci where it
is locally continuous and strictly increasing, strictly decreasing
or constant are definable. Their complement is finite and their
component counts are uniformly bounded by cell decomposition with
parameters first. Each threshold adds only boundedly many cuts.
This replaces the scalar domain walls and tangent calculation of
§2. The omission wall is unchanged. The rest of the proof applies
also to this setting.

**Limitation.** Fix any such definable family and constants for the
test budget. There are arbitrarily large sets in general position
on which the sufficient condition at the end of §4 fails, even
allowing any subset of $n^{1-o(1)}$ points and all adaptive choices
of these tests. The examples can have *all* triangle radii distinct.
This limitation includes rational functions and bounded-length linear
combinations of logarithms of absolute rational functions of bounded
degree, by o-minimality of the real exponential field
([Wilkie's result in Coste, §1](https://arxiv.org/pdf/2611.32426#page=7)).
We make no definability assumption on arbitrary primitives in §§1–4.

We give details of the uniformity needed when the tests have real
parameters with no size bound. Work in the three-dimensional space
of pairs $(p,s)$ consisting of a position in the plane and a finite
slope. For any one scalar probe $h$, take the bad set to be the
complement of the following open set of pairs.

* The function is constant in some neighborhood of $p$, or
* it is continuously differentiable in a neighborhood of $p$ with
  $h_u(p)+s h_v(p)\ne0$.

This bad set is definable of dimension at most two. Indeed piecewise
continuous differentiability holds off a set of positions of dimension
at most one by Coste, Theorem 6.7. On the open locus of continuous
differentiability the interior of the vanishing gradient set consists
of locally constant points. Its relative boundary has dimension at
most one, and where the gradient is nonzero at most one slope fails.
For an interval threshold take as bad the product of the boundary
of the strict sublevel set with the slope axis, again of dimension
at most two. For a nonzero polynomial wall take its real zero set
times the slope axis.

For a definable family of such bad sets with $b$ real parameters,
the locus of $(b+1)$-tuples of position-slope pairs all in one
member has dimension at most

$$
 b+2(b+1)<3(b+1).
$$

Indeed work first with the parameters included, use the fiber
dimension formula and then project. Its closure has the same upper
bound by Coste, Theorems 3.18 and 3.22. Thus for any finite list of
these families and any finite desired number of markers we can
choose distinct marker positions and slopes in open boxes and
sufficiently small product neighborhoods of each, so that each bad
set from any family meets at most its own $b$ neighborhoods.
Avoid the finitely many closed exceptional loci for ordered
subtuples of distinct markers and then shrink. A family with more
parameters than markers needs no restriction.

Take $n=t^{100}$ for integers $t$ tending to infinity. Use $t^{58}$
markers, including in the preceding construction the family of
all nonzero wall polynomials through degree $\lceil C n^\rho\rceil$
for the budget constant $C$. Here $b=O(n^{2\rho})$, and
$2\rho<0.58$. Scalar probes and thresholds have a fixed number
of parameters per test. Use neighborhoods consisting of pairwise disjoint disks
times slope intervals. Put $t^{42}$ points in each disk with all
internal secant slopes in its interval and distinct first coordinates.
This is an open nonempty requirement by first placing the points on
a line. Perturb generically to obtain general position and distinct
radii. For the latter, each equality of different triangles excludes
the zero set of a nonzero polynomial, as seen by varying one vertex
present on only one side.

For every allowed list with $L\le n^\rho$, at most $O(n^{2\rho})$
disks meet any corresponding bad set in their product neighborhoods.
In every other disk the internal points share a cell and none is
omitted. Indeed the disk is connected and meets no wall or sublevel
boundary. For each probe its good product neighborhood is connected.
The three open cases of local constancy and the two derivative signs
are mutually disjoint, so one case holds throughout. With at least
two selected points local constancy is impossible by the probe rule.
Integration along a secant then fixes its probe sign solely from
the order of the first coordinates.

The exceptional disks contain $O(n^{2\rho+0.42})$ points,
negligible on every subset of size $n^{1-o(1)}$. If $b'$ points
of that subset are in one good disk, each contributes at least
$((b'-1)/2)^7$ to $Z$ by taking the larger side in the order.
Discard singleton disks and use convexity on the remainder to obtain

$$
 Z\gg n^{8-7(0.58)-o(1)}=n^{3.94-o(1)} .
$$

This exceeds $n^{3+3\rho}$ by a power. Larger $L$ already fails
the sufficient condition by the factor $L^3$. Thus a small seventh
moment alone cannot resolve the unrestricted question. The example
does not force any actual incidences between comparison curves and
eligible pivots.
