# Distinct circumradii in separated clusters

**Fahd Afwallah · 21 December 2026 · Research note for review**

For a set $P$ of $n$ planar points in general position (no three
collinear and no four concyclic), let $\alpha(P)$ be the largest
size of a subset with all triangle circumradii distinct. The
general threshold in [Erdős 827](https://erdosproblemaday.com/problem/827)
remains open. We give a power gain for separated clusters.
This includes some hierarchies with no lower bound of polynomial
size on any distance after the first few levels.

Use S for [shared groups](https://github.com/srfahd/erdos-827/blob/048c8a796f53775035430fb8c44fab7eccb54920/shared.md), T for [projection estimates](https://github.com/srfahd/erdos-827/blob/048c8a796f53775035430fb8c44fab7eccb54920/tubes.md)
and A for [many distance scales](https://github.com/srfahd/erdos-827/blob/048c8a796f53775035430fb8c44fab7eccb54920/annuli.md). Write $E$ for the sum
of squared radius multiplicities. Recall $\gamma=212/205$,
$e=6-\gamma$, $\beta=43/205$. Factors $n^{o(1)}$ include fixed
powers of logarithms. We use $\ll$ for bounds up to constants
independent of $n$ and of the geometric scales.

## 1. Statement

Fix $0<a<1/100$ and set

$$
 h=a/1000,\qquad \epsilon=h/1000,\qquad W=n^\epsilon,\qquad
 K=10^{12},\qquad J=10^8,\qquad D=K^{J+10}.
$$

**Theorem.** Suppose $P$ has diameter at most one and can be
partitioned into $m=n^{a+o(1)}$ clusters of size at most
$n^{1-a+o(1)}$. Suppose distances between clusters are at least
$\rho$ and their diameters at most $\rho^D$, where
$0<\rho\le n^{-10}$. Then for all sufficiently large $n$,

$$
 \alpha(P)\ge n^{(\gamma+\beta\epsilon/2)/5}.
 \qquad (1)
$$

The assertion is asymptotic along any sequence with these
properties. The assumption on diameters relative to distances
is very strong. There is no general position assumption on
approximate cluster centers.

We repeatedly use S (1) on an ambient set of $N$ labels to bound
the energy of $N^3 z$ discarded triangles by
$N^e z^\beta n^{o(1)}$. Also recall A (2). Suppose there are
$\le T_0^2 U$ records, each an ordered pair of anchor sets of
sizes $\le (N/T_0)n^{o(1)}$, for $1\le T_0\le N^{11/16}$.
Assign to each triangle a pivot and one record from which
the two other vertices are drawn. If for any given pivot and
radius there are at most $H T_0$ possible records, then

$$
 E\le N^e U H T_0^{-83/205} n^{o(1)} .
 \qquad (2)
$$

Indeed the proof in A §2 is linear in the number of records,
and the coloring there separates pivots from anchors. If needed,
subdivide each anchor set into $n^{o(1)}$ pieces of size at most
$\lceil N/T_0\rceil$. Both record counts grow by at most
$n^{o(1)}$. All $N$ used here exceed
$n^{0.99}$ for large $n$.

## 2. A planar projection and two choices of height

Translate the set into the unit disk and lift $p$ to $(p,|p|^2)$.
Choose an orthogonal projection to a planar base $u$, writing
$z$ for the remaining coordinate. Rescale by a fixed constant
so the lift lies in the unit ball. We may ensure that all base
distances and absolute doubled areas on two and three points
respectively from distinct clusters are at least $\rho^5$.

Indeed the lifted doubled area on any three points is at least
a constant times the product of their three planar distances.
Translating the first point to zero acts on the lift by an affine
map with bounded linear part and bounded inverse linear part.
For the other vectors $b,c$ the first two coordinates of the
cross product have norm

$$
 \big| |b|^2 c-|c|^2 b\big|=|b||c||b-c|.
$$

Choose a unit projection normal having absolute dot product
at least $n^{-5}$ with every normalized cross product. The
spherical area fraction excluded by each is $n^{-5}$, so a
union bound suffices. The area claim follows since
$n^{-5}\rho^3\gg\rho^5$. The distance claim follows by using a
third cluster and the same bound. In particular any strip of
half-width $\rho^7$ in the base hits at most two clusters.

Greedily minimize $w$ over affine functions $p(u)$ to capture
$k=\lceil n^{1-h}\rceil$ remaining points in $|z-p(u)|\le w$.
Remove $k$ of them as a class and repeat, leaving a short
remainder. Existence follows from finite choice and closedness
of the evaluation spaces. The widths $w_i$ are nondecreasing
and positive since an exact plane cuts the original lift in
a line or circle when it contains four labels. Write $p_i$
for the corresponding affine maps.

**Case I.** At some step the enlarged set
$|z-p_i(u)|\le\rho^{-1000}w_i$ among the remaining points
has at least $n^{1-\epsilon}$ points. Pass to it, and replace
height by $(z-p_i(u))/(\rho^{-1000}w_i)$. Every plane slab
of half-width $\rho^{2000}$ then contains $O(n^{1-h})$ labels.
If the unit normal has absolute vertical component at least
$\rho^{10}$, the original vertical fit error would be at most
$\rho^{990}w_i$, so fewer than $k$ labels are possible.
Otherwise the slab forces $u$ into a strip of width $O(\rho^{10})$,
where the two-cluster bound applies.

**Case II.** At every step the enlarged set contains fewer than
$n^{1-\epsilon}$ remaining points. We keep the original set
and use separate height coordinates for pairs of classes in §6.

In both cases we omit triangles with a repeated original
cluster. The cost on $N$ retained points, where
$N\ge n^{1-\epsilon-o(1)}$, is at most
$N^3 n^{-a+\epsilon+o(1)}$ by the cluster size bound.
All charts below preserve the base, changing height by subtraction
of an affine function and division by a nonzero constant. The
participating labels are always in an absolute bounded ball.

## 3. Two ways to perturb the quadratic condition

For fixed pivot $A$ and radius $R$, put $L=(B-A)\times(C-A)$
in the current three-dimensional chart. The witness $ABC$ satisfies
$L^T M L=0$ for some symmetric matrix $M$ of operator norm one
depending only on the chart, pivot and radius. This is T §6.
Indeed in the original lift the plane equation with coefficients
$t=(t_0,t_1,t_2,t_3)$ satisfies

$$
 t_1^2+t_2^2-4t_0t_3-4R^2t_3^2=0.
$$

This nondegenerate quadratic cannot vanish identically on
the three-dimensional space of forms through the pivot, by
polarization. That space is parametrized linearly by the normal
in the current chart. We always have $|L_3|\ge\rho^5$.

**Direction test.** Project the anchors from $A$ to directions,
using one of a fixed finite set of charts

$$
 B\longmapsto (B-A)/(f\cdot(B-A))
$$

for unit vectors $f$. As in T §5 the chart can be chosen with
both denominators at least half the respective lengths in absolute
value. Use a cutoff of one quarter for moved points.

Move both anchors by distances at most $d$ with $0<d\le\rho^{100}$.
For one of the two anchor orders and one of two tests, the
second projected point then lies in one of at most two strips
of half-width $d^{1/2}$ through the first projected point.
The strips depend only on that first projected point, pivot,
radius, chart and test. Indeed apply the calculation of T §6
with $\eta=\rho^6$, spatial error $d$, giving
$O(d/\eta^3)=o(d^{1/2})$. That calculation uses only the
cross product lower bound, bounded coordinates, the denominator
cutoff and $d=o(\eta^4)$. Explicitly the tests use the quadratic
and the linear form from a normalized largest row of its
matrix in direction coordinates. For the appropriate test and
order the value divided by the second gradient norm is
$O(d/\eta^3)$, and factorization of the homogeneous binary
form gives the strips. Both strips pass through the first
point, even if a factor is complex.

**Height test.** Instead freeze the bases of $B,C$ at fixed
cluster representatives within $d$ with $0<d\le\rho^{200}$ of their
true bases, leaving both heights free as $t=(z_B,z_C)$.
Every witness $t$ is within $d^{1/4}$ of the zero set of
one of at most two nonzero polynomials of degree at most two in $t$
depending only on the fixed bases, chart, pivot and radius.

Indeed the true normal $L(t)$ is affine in $t$, and its two
derivative columns are horizontal with absolute horizontal
determinant $|L_3|$. The smallest singular value is $\gg\rho^5$.
At the true witness let $G=ML$. If $|G|\ge d^{1/3}$,
then $G\perp L$ so its horizontal component has length
$\gg\rho^5 |G|$. Thus the true height gradient of $L^T M L$
has norm $\gg\rho^{10}|G|$. Freezing the bases changes the
gradient by $O(d)$, and gives a polynomial value
$O(d |G|+d^2)$ with bounded Hessian. Moving a distance $d^{1/2}$
in both directions along the gradient gives opposite signs
since $\rho^{10}d^{1/3}/d^{1/2}$ tends to infinity.
This proves the assertion and nontriviality for this test.

If $|G|<d^{1/3}$, take a fixed normalized largest row $V$ of
$M$. Then $|V\cdot L|\ll d^{1/3}$, which forces the horizontal
component of $V$ to have length $\gg\rho^5$ by $|L_3|\ge\rho^5$.
The frozen affine form $V\cdot L(t)$ has gradient of norm
$\gg\rho^{10}$, so the distance to its zero line is
$O(d^{1/3}\rho^{-10})\le d^{1/4}$. Identically zero tests may
always be dropped.

## 4. A rich strip estimate

Let $n^{0.9a}\le M_0\le n^{8a}$, and take at most $M_0$ labels
in a bounded planar disk. Suppose they split into at most $W$
layers, each separated by $\theta\le n^{-10}$, with $\theta>0$.
Suppose every strip of half-width $\theta^{10}$ contains at most
$M_0 n^{-h/2}$ labels. Apart from $O(M_0^2 n^{-h/4})$ ordered
pairs, no pair lies together in any strip of half-width
$\theta^{10^{10}}$ containing at least $M_0^{0.3}$ labels.

For each such rich strip consider its center line with successive
half-widths

$$
 s_i=\theta^{10^{10}-10i},\qquad 0\le i\le J.
$$

At some step the count grows by at most $W$ since
$W^J=n^{100a}>M_0$. Group lines by this step $i$ and the dyadic
range $[k,2k)$ of the narrower count. Thus
$k\gg M_0^{0.3}$ and $k\le M_0 n^{-h/2}$.

In either of two bounded slope charts take a maximal
$s_i\theta^{-2}$-separated family in slope and intercept.
It is finite by boundedness. Every narrow strip in this group
is covered inside the disk by the wider strip of one chosen
line, since $s_{i+1}/s_i=\theta^{-10}$. Each wider strip
contains at most $2Wk$ labels. If there are $L_0$ chosen lines,
this costs at most $4L_0 W^2 k^2$ pairs.

On a single layer, incidences with the chosen narrow strips
number

$$
 O(M_0^{2/3}L_0^{2/3}+M_0+L_0).
$$

To see this, two doubled strips meeting in a slightly larger
bounded disk have slope difference $\gg s_i\theta^{-2}$.
Their intersection there has diameter $O(\theta^2)<\theta/10$.
After a sufficiently small generic perturbation of layer points,
retaining their original incidences inside doubled strips,
connect consecutive original incident points along each strip
by straight segments in longitudinal order. Consecutive
coordinates differ by at least $\theta/2$. No pair is used twice,
and two strips give $O(1)$ crossings since their intersection
can meet only boundedly many consecutive segments on each.
For a graph with $E_0$ edges, sample vertices with probability
$p$. Deleting one edge at each crossing and using the planar
bound gives $p^2 E_0\le3p M_0+O(p^4 L_0^2)$. Take
$p=\min(1,(M_0/L_0^2)^{1/3})$ for $L_0>0$ and add $L_0$
to bound incidences.

Summing over layers gives
$k L_0\ll W(M_0^{2/3}L_0^{2/3}+M_0+L_0)$.
Since $k/W$ tends to infinity,
$L_0\ll W^3 M_0^2/k^3+W M_0/k$. The fraction of pairs charged,
relative to $M_0^2$, is

$$
 O(W^5/k+W^3 k/M_0)\ll n^{-h/3}.
$$

Summing over the fixed number of steps and the logarithmic
number of dyadic classes proves the estimate.

## 5. Case I, partitioning by height

Set $\tau_i=\rho^{K^i}$ for $1\le i\le J+1$. Use nested dyadic
height intervals with lengths between $\tau_i/2$ and $\tau_i$.
Cells are specified by original cluster and height interval.
Go from fine to coarse, each time keeping the dyadic cell
population class carrying the most labels. This costs a factor
at most $(C\log n)^{J+1}=n^{o(1)}$, regardless of $\rho$.
No retained finer cell is split at coarser stages. Thus if $N$
is the surviving population and $M_i$ counts its occupied cells
at level $i$, these have sizes comparable to $N/M_i$, and

$$
 N\ge n^{1-\epsilon-o(1)},\qquad M_i\ge n^{a-\epsilon-o(1)}.
$$

**Many height intervals.** Suppose $M_{J+1}\ge n^{8a}$.
Sort each cluster by height and partition into blocks of
$\lceil N/T_0\rceil$ labels, including a possible shorter last
block, with $T_0=\lceil n^{6a}\rceil$. There are $O(T_0)$
blocks overall. Each interval of length $O(\rho^{D/5})$ meets
only $O(1)$ blocks within a cluster since it meets $O(1)$ finest
height intervals, each with $O(N n^{-8a})$ labels there.

Apply the height test with base errors $O(\rho^D)$. Fix a
pivot, a radius and an ordered cluster pair. For each supported
block pair, the product of its two closed height spans, enlarged
by $\rho^{D/5}$ in each direction, meets one of the two plane
conics. The zero set of a nonzero polynomial of degree at most
two consists of $O(1)$ arcs monotone in each coordinate, allowing
vertical and horizontal lines and single points. This follows
by cutting the conics at horizontal and vertical tangencies and
treating lines separately. The enlarged interval lists have
bounded depth by the height count. Greedily color each list in
order of left endpoints into boundedly many disjoint families.
A monotone arc hits only $O(T_0)$ products in each family pair
by the orders of the intervals. Summing over cluster pairs
gives at most $n^{2a+o(1)}T_0$ supported products per pivot
and radius. By (2) this gives energy at most

$$
 N^e n^{(2-6\cdot83/205)a+o(1)}
$$

apart from the omissions.

**Few height intervals.** Otherwise choose adjacent $i,i+1$
with $M_{i+1}/M_i\le W^{1/2}$, possible since $W^{J/2}=n^{50a}$.
Put $M_0=M_{i+1}$. Take one representative of each fine cell
and use these cells as anchor groups. Each coarse cell contains
$O(W^{1/2})$ fine cells by comparability of populations.

Fix a pivot $A$ and consider representatives outside its original
cluster in one of the direction charts of §3 with relaxed cutoff.
They lie in a bounded disk and admit $W$ layers separated by
$\theta=\tau_i^2$. Indeed divide by the height interval index
modulo three at level $i$ and by the rank among fine cells of
a coarse cell. Distinct original clusters give projected distance
$\gg \rho^5$ by the lower bound on $|L_3|$ and bounded lengths.
In the same original cluster and layer two heights differ by
at least $\tau_i/2$, while the bases differ by $O(\rho^D)$.
The cross product of their displacements from $A$ then has
length $\gg\rho^5\tau_i$, by the base distance to the pivot.
This gives the asserted separation. There are at most
$3O(W^{1/2})\le W$ layers for large $n$.

A projected strip of half-width $\theta^{10}$ pulls back to
an $O(\theta^{10})$ slab through $A$ by multiplying by the
direction denominator. All labels in represented cells then
lie in a slab of half-width $O(\theta^{10}+\tau_{i+1})\le
\rho^{2000}$. By §2 and the population bounds this gives at most
$M_0 n^{-h+\epsilon+o(1)}\le M_0 n^{-h/2}$ representatives.
Apply §4, with $M_0$ as upper bound even for a sparse chart.

Discard all bad ordered products from §4 at each pivot and
chart. This costs $O(N^3 n^{-h/4})$ triangles by cell sizes.
For a remaining witness, the representatives are within
$d=O(\tau_{i+1})$ in spatial coordinates and hence are admitted
in the relaxed version of its strong chart. The direction test
gives strips through the first projected representative of
half-width $d^{1/2}\le\theta^{10^{10}}$ since $K=10^{12}$.
Any such strip supporting a survivor has fewer than $M_0^{0.3}$
representatives. Counting first representatives, charts, tests
and orders gives $O(M_0^{1.3})$ products per pivot and radius.
Use (2) with $T_0=M_0$ to obtain energy at most

$$
 N^e M_0^{0.3-83/205} n^{o(1)}
$$

apart from the omissions. The hypotheses on $T_0$ hold in both
parts since $8a<0.08$.

## 6. Case II, graphs over the base

Here $N=n$. As in T §4 drop triangles hitting the remainder
or repeating a class. Designate the last removed vertex $A$
as pivot and let $B,C$ be anchors in classes $i<j$. Drop
triangles with

$$
 |z_A-p_j(u_A)|\le\rho^{-1000}w_j .
$$

For each $B,C$ this costs at most $n^{1-\epsilon}$ choices of
$A$ by Case II. Subtract $p_j$ from height and divide it by

$$
 D_*=\max(|z_A-p_j(u_A)|,\|p_i-p_j\|),
$$

using coefficient norm. For each fixed $A,i,j$ the two classes
are now within vertical error $\rho^{1000}$ of the graphs
$g=(p_i-p_j)/D_*$ and zero. Either $\|g\|=1$ or $A$ has absolute
height one. If $\|g\|\ge1/5$, require

$$
 |g(u_B)|,\ |g(u_C)|\ge\rho^{10}.
$$

The normalized form $g/\|g\|=(p_i-p_j)/\|p_i-p_j\|$ is
independent of $A$ when defined. A unit affine form on the unit
disk is small only in a strip of comparable width, or nowhere,
since at any small value its linear part has norm bounded below.
The exclusion therefore hits at most two original clusters per
class pair and role by §2. This costs $n^{3+2h-a+o(1)}$ triangles.

Use intersections of original clusters with classes as groups.
For each $A,R,i,j$ take a surviving witness $B,C$ in a given
product. Its plane, with unit normal, restricts to an affine
form of coefficient norm $\gg\rho^{10}$ on **each** graph.
Indeed if this norm is small, the vertical component of the
normal is bounded away from zero as both slopes are bounded.
For $\|g\|\ge1/5$ evaluate at the opposite anchor and use its
separation from the graph. For $\|g\|<1/5$ evaluate at $A$,
whose vertical distance from both graphs is bounded below.

Replace each anchor by a fixed representative of its group,
a spatial change $O(\rho^{1000})$ by the graph estimates and
the base diameter bound. By §3 with $d=\rho^{900}$, for each
first representative the second lies in one of a bounded list
of strips through it of half-width $\rho^{450}$. Each pulls
back to a slab of half-width $O(\rho^{450})$ through $A$.
The central plane agrees with the witness plane up to
$O(\rho^{440})$ in normalized coefficients, up to sign. Indeed
its normal has scalar products $O(\rho^{450})$ with both
original displacements of bounded norm and cross product length
at least $\rho^5$, and the pivot is bounded. Hence the graph
restriction estimate persists. The second representative
therefore lies over a base strip of half-width $O(\rho^{440})$,
if the test set is nonempty. This hits at most two original
clusters by §2.

For each $A,R$ we thus have $O(m n^{2h})$ supported products,
and there are $O(m^2 n^{2h})$ records overall. Use (2) with
$T_0=m$, $U,H=O(n^{2h})$. The energy bound, apart from the
omissions, is

$$
 n^e m^{-83/205} n^{4h+o(1)}.
$$

## 7. Selection

Combining the bounds by Cauchy–Schwarz and including all
omissions via S (1) gives

$$
 E\le
 \begin{cases}
 N^e n^{-\beta h/4+o(1)} & \text{in Case I},\\
 n^e n^{-\beta\epsilon+o(1)} & \text{in Case II}.
 \end{cases}
$$

In Case I we have $N^6/E\ge n^{\gamma+\beta h/4-\gamma\epsilon-o(1)}$,
which exceeds $n^{\gamma+\beta\epsilon}$ for large $n$. Thus in
either case sample at probability
$p=2 n^{(\gamma+\beta\epsilon/2)/5}/N$.
As in A §8 the four-, five- and six-vertex conflicts have
expected counts bounded in sum by
$O(N^3p^4+N^4p^5+E p^6)=o(Np)$. Indeed $Np$ is smaller than
$N^{1/4}$ by a power and $(Np)^5 E/N^6=o(1)$.
Deleting one point per conflict proves (1).

## 8. Balanced hierarchies

Suppose $n=2^d$ and pair distances are comparable to $s_j$ for
labels first differing at the $j$th binary digit, for decreasing
$s_j$. Normalize to diameter one. At $j=\lfloor a d\rfloor$
keep one descendant subtree rooted at level $j+L$ from each depth $j$
prefix, with $L=o(d)$. This retains $n^{1-o(1)}$ points.
The intercluster distances are $\gg s_j$ and the diameters
are $\ll s_{j+L+1}$. Thus if $s_j\le n^{-11}$ and
$s_{j+L+1}\le s_j^{D+1}$, use $\rho=c s_j$ for a sufficiently small fixed $c>0$ to get a power gain.
In particular $s_j=\exp(-2^j)$ works with a fixed sufficiently
large $L$. This argument assumes no structure on angles.

To see why the earlier two criteria alone need not apply, take
these $s_j$ and use the points

$$
 (t,t^2),\qquad t=1+\sum_{j=1}^d b_j s_j,\qquad b_j\in\{0,1\},
$$

allowing perturbations of norm at most $s_d^{20}$ preserving
general position. The unperturbed set is in general position.
A line meets the parabola at most twice and the four roots of
a circle equation on it sum to zero. Distances are comparable
to $s_j$ by the first differing digit. For any origin and any
subset choose a nearest point at distance $r_0$. Each other
distance to the origin is comparable to $\max(r_0,s_j)$ for
some $j$ by minimality and the triangle inequality. Thus only
$O(\log n)$ dyadic annuli are occupied.

Every bounded projective lift chart of T §1 on any subset
has a cover by $O(\log n)$ balls of radius $n^{-1}$ for large
$n$. Indeed each matrix row on the exact parabola gives a
nonzero polynomial in the span of $1,t,t^2,t^4$. Normalize
each separately to coefficient norm one, retaining its original
multiplier. Perturbations change each normalized value by
$O(s_d^{20})$ since the coefficient map is a fixed isomorphism.

Start at the first depth $j_0$ with $s_{j_0}\le n^{-10}$.
There are $2^{j_0}=O(\log n)$ prefixes there. At each depth
$j\ge j_0$ mark any prefix whose parameter interval lies at
distance at most $s_j/10$ from a complex root of any row.
Only $O(1)$ prefixes are marked at each depth by separation.
Recurse only into marked prefixes. On each unmarked prefix the
parameter range has length $O(s_j^2)$, so each polynomial varies
by a relative factor $1+O(s_j)$ by factoring over the complex
numbers. Its magnitude is $\gg s_j^4$ there. Indeed for distant
roots $r$, $|t-r|$ is comparable to $1+|r|$, and the absolute
leading coefficient times $\prod_r(1+|r|)$ is at least one
by coefficient normalization. The same relative estimate thus
holds after perturbation. Since the chart outputs are bounded
by one, each coordinate ratio on the selected labels varies
absolutely by $O(s_j)$, even with arbitrary row multipliers.
Marked prefixes at depth $d$ are singletons. This proves the
cover, ruling out the ball hypothesis of T on any subset of
size $n^{1-o(1)}$ for any fixed positive power.

The script `experiments/gaps.py` checks the powers and finite
geometric examples. The estimates do not depend on these tests.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments at Fahd Afwallah's request. They await external review.
