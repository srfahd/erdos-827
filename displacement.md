# Displacement grids for distinct circumradii

**Fahd Afwallah · 21 December 2026 · Research note for review**

Let $A$ consist of $n\ge3$ points in the real Euclidean plane,
no three collinear and no four concyclic. Write $m_R$ for the
number of unordered triangles of circumradius $R$, and $\alpha(A)$
for the maximum size of a subset on which all the triangles have
different radii. The least size forcing $\alpha(A)\ge k$ is the
subject of [Erdős 827](https://erdosproblemaday.com/problem/827).
The general threshold remains open.

Use N for the [nested proof](https://github.com/srfahd/erdos-827/blob/8a34213006a7a99c9c9789a7d96fde11e54a4498/nested.md) and R for
[rich comparisons](https://github.com/srfahd/erdos-827/blob/8a34213006a7a99c9c9789a7d96fde11e54a4498/pivots.md). We improve on the exponent of N
under a hypothesis at just one scale. We can test that hypothesis
after simultaneous changes of coordinates, keeping the original
radii. This gives a necessary clustering property of arbitrary
sets with small $\alpha(A)$ in §6.

Throughout $\lesssim_t$ allows a factor $C\log^C(2n)$, with $2k$
in place of $2n$ for a bound in $k$. The constants may depend on
the fixed parameter $t$, fixed degree and logarithmic bounds, and
the implicit constants in the hypotheses. The symbol $\ll_t$
allows only a constant.

## 1. One distance scale

Put $p_0=22/205$ and fix

$$
 0<t\le t_*=\frac{1-6p_0}{203.1}=\frac{146}{83271},
 \quad d=3p_0-t,\quad q=p_0+68t,\quad
 \gamma=2-3d=212/205+3t.
$$

Here $q$ is a scale exponent. There are $n$ pivots. Define

$$
 b=d+q-3.45t,\qquad \lambda=d+3q+t/10\le1,\qquad
 a=1/2+p_0-38t=b+(1-\lambda)/2.
$$

**Measurements.** Take any list of at most $C\log^C(2n)$ real
functions $F_j$ on the points with each range contained in $[0,1]$.
Each is an affine rescaling of a bounded-degree rational function
or of the logarithm of a positive bounded-degree rational function.
The formulas must be defined on the input. All coefficients can
depend on $A$. Set $\Psi=(F_j)_j$, and count ordered pairs, including
the diagonal, by

$$
 M(r)=\#\{(x,y)\in A^2:\|\Psi(x)-\Psi(y)\|_\infty\le r\}.
$$

Repeated images count with multiplicity. For the ordinary planar
version normalize the diameter to one by a similarity and take
the two coordinates shifted into $[0,1]$.

**Theorem 1.** If

$$
 M(n^{-b})\lesssim_t n^{2-\lambda}, \qquad (B)
$$

then for the original points

$$
 E=\sum_R m_R^2\lesssim_t n^{4+3d},\qquad
 |\{R:m_R>0\}|\gtrsim_t n^\gamma,\qquad
 \alpha(A)\gtrsim_t n^{\gamma/5}.
 \qquad (A)
$$

Consequently $k^{5/\gamma}(\log(2k))^{O_t(1)}$ points suffice in
this class. For example, each of the following implies (B).

* For ordinary coordinates, diameter divided by minimum separation
  is $\lesssim_t n^a$. Indeed disk packing gives
  $M(n^{-b})\lesssim_t n(1+n^{2(a-b)})$.
* We have $M(r)\lesssim_t n+n^2r^s$ at $r=n^{-b}$ with $s b\ge\lambda$.
  Any fixed $s>3/2$ in this pair estimate over all scales gives a gain
  for some $t>0$, since $\lambda/b$ tends to $3/2$ at zero.

At $t=t_*$ one needs only $\lesssim_t n$ close ordered pairs at
distance $n^{-450239/832710}$, giving $\gamma=144254/138785$ and
$5/\gamma=693925/144254=4.8104385\ldots$. The exponents in N are
$212/205$ and $1025/212=4.8349056\ldots$, respectively.

## 2. Weighted positions and displacement grids

Put $D=\lceil n^d\rceil$, $m=n/D^2$, $N_1=nm$ and $W=N_1^2$.
Choose a fixed integer $J>100q/t$ and take $J$ dyadic factors
$k_i=2^{\lfloor(q/J)\log_2 n\rfloor}$. Write $P_i=\prod_{j\le i}k_j$,
$P_0=1$, $Q=P_J\asymp_t n^q$. Thus $k_i^{10}\le n^{t/10}$.
All arguments are for sufficiently large $n$. Build the position
tree of N §2 with these steps and final degree $R_0=\lceil D/Q\rceil$.
Keep the generic copies and use the separators for the entire list of
attained radii. Use the following three families of factors in every
local planar partition of degree parameter $k$.

1. Use the unweighted partition as in N.
2. Use a second partition of the same degree for the integer weights
   $\nu(x)=\#\{y:\|\Psi(x)-\Psi(y)\|_\infty\le n^{-b}\}$ on the
   copies of the original points. This follows from the same
   unweighted theorem by approximating each copy by $\nu(x)$
   distinct nearby points and passing to a limit of normalized
   coefficients. In a limiting open chamber, connect its finitely
   many copies by paths in that chamber and include small closed
   disks about them there. On this connected compact set the
   limiting absolute polynomial has positive minimum. All their
   nearby points are therefore together in one approximating
   chamber for sufficiently late approximations. This proves the
   weight bound off the limiting wall.
3. In each measurement divide the current interval into $k$ equal
   pieces, starting with $[-1,2]$. Include the level walls for
   interior division values, of bounded degree by clearing
   denominators and, for logarithms, exponentiating constants.
   Include the denominator walls and the numerator walls needed
   for positivity, so the formulas remain defined throughout
   every chamber carrying copies. Omit constant functions.
   Continue with the subintervals selected by each child.

The product is nonzero of degree $\lesssim_t k$. Chamber counts,
crossing bounds, compatibility counts and counts of points lost on
walls in N acquire at most logarithmic factors per step, permissible
since $J$ is fixed. Each final leaf $U$ then has

$$
 |U|\ll_t m,\qquad \sum_{x\in U}\nu(x)\ll_t M(n^{-b})/D^2.
 \qquad (1)
$$

Here and below original points inherit their copies' memberships.
For each measurement the copies within one leaf span an interval
of length $O(1/D)$. Choose the copies and endpoint errors small
enough for all errors from original values at either end of a
motion to be $<1/(D Q)$ simultaneously in all measurements.
This is possible by continuity at finitely many points. In addition
impose all accuracy requirements of N §3. These restrictions do
not use a minimum derivative or a bound on coefficients.

In the motion tree use the same $J$ steps. At a node with prefix
$P=P_{i-1}$ maintain a displacement interval of length $2C_0/(DP)$
for each measurement, starting with $[-C_0/D,C_0/D]$ for a large
absolute constant $C_0$. Divide it into $k_i$ equal pieces. For
each interior division value $g$ include the fixed wall

$$
 (F_j)_u+\alpha(F_j)_y-g c_1=0
$$

in the oriented lift coordinates $(u,y,\alpha,c_1)$ of N §3, using
the appropriately reflected formulas. The derivatives are rational
of bounded degree, so clear denominators and include the domain
walls again. Omit nonzero constant factors. An identically zero
expression would require $g=0$ and constant $F_j$, already omitted.
A witnessing path begins in the domain and stays there. Integrating
the expression along the path with respect to horizontal position
$u$ gives the displacement in $F_j$ minus $g$, since the duration
is one. Every child chamber thus fixes a strict side of each cut
for the displacements of its witnessing paths.

Here are two details about this modification.

* In N §4 multiply the variable product polynomial by all these
  fixed factors. Require existence of a motion in the specified
  strict variable signs also missing all the fixed walls. This
  remains an open event on the coefficient product by compactness
  of the witnessing lift, and equivariance is unchanged. At the
  limiting coefficients apply projection and shooting to the entire
  product of degree $\lesssim_t k_i$. A leaf chamber missing its obstruction
  gives a strictly feasible variable sign with the fixed walls also
  avoided. The same compactness argument therefore supplies the
  original capacity and an obstruction of degree $\lesssim_t k_i^{10}$. Use
  the chambers of the entire product for children. The compatibility
  and product-wall counts increase at most by logarithmic factors.
* Motions witnessing different steps do not have to coincide.
  One may take all endpoint errors below $\epsilon_0$ with
  $\epsilon_0\le 1/(D Q)$, in addition to the requirements of N.
  A child takes the subintervals selected by its strict signs,
  using the first or last piece for the unbounded outer sides.
  The original displacement on every pair reaching an ancestor is
  within $2\epsilon_0$ per measurement of satisfying each corresponding
  interval inequality, provided the copies too were chosen so that
  total error from each original endpoint is below $\epsilon_0$.
  The two faces of any current box are inherited from those
  inequalities or from the root. Hence at every prefix $P$ all
  original displacements reaching a specified history lie in a box
  of side $O(1/(DP))$, including the accumulated tolerance. The
  bound uses the maximum error, not a rescaling of previous motions.

## 3. Counting the failed mass

At a fixed step with prefix $P$ the argument of N (5)–(6), before
charging the number of pairs per leaf, bounds the number of possible
incidences of a motion history and a leaf in which a failure can occur
by

$$
 L\lesssim_t P^4(Q/P)^2 k_i^{10}D/Q
 \lesssim_t P^2 QD\,n^{t/10}.
 \qquad (C)
$$

Indeed $d-q>t/10$ throughout the range, so the obstruction degree is
$O(R_0)$. Write $F$ for the single-plane failed mass at this step.
By (1) the trivial estimate per incidence is $O_t(m^2)$, giving

$$
 F/N_1\lesssim_t n^{205.1t}(P/Q)^2,
 \qquad (D)
$$

since $3q-d=205t$.

Here is the key additional estimate. For one incidence in (C),
the displacement box is fixed. Divide measurement space into
half-open cubes of side $r=n^{-b}$ by an axis-parallel grid.
For a fixed source cube, the candidate target cubes meeting
$\Psi(A)$ are contained in a box of side $O(r+1/(DP))$.
There are at most

$$
 \lesssim_t 1+n^{2b}/(DP)^2 \qquad (2)
$$

such cubes. This bound uses dimension **two**, regardless of the
number of measurements. In fact in each coordinate we need only
$O(1+1/(DPr))$ grid cuts in that box. Pull them all back to the
plane including the domain walls. For ties, shift the grid by a
common sufficiently small amount toward smaller values in each
coordinate so every input image is in a grid interior with the
original index. The planar complement has at most a constant times
the square of the total degree in chambers by N §2. On each chamber
meeting the input, all relevant level comparisons are constant.
Any two occupied cubes under consideration have a separating
cut, which proves (2). The bound holds also with source and
target interchanged by negating the displacement box.

For points of $U$ let $N_i$ be their occupancies of these cubes.
Every directed cube pair $(i,j)$ allowed by the displacement
box contributes at most $N_iN_j\le(N_i^2+N_j^2)/2$. The sum of
$N_i^2$ is at most $\sum_{x\in U}\nu(x)$, since two images in one
cube have distance at most $r$. Each pair's weight in the incidence
is at most one. By (1), (2) and (C) it follows that

$$
 \begin{aligned}
 F/N_1
 &\lesssim_t n^{t/10} P^2 QD (1+n^{2b}/(DP)^2)
                 M(n^{-b})/n^2\\
 &\lesssim_t (P/Q)^2+n^{-6.9t}. \qquad (E)
 \end{aligned}
$$

Indeed $3q+d+t/10=\lambda$ and $2b-2d-2q=-6.9t$.
In particular we retained the factor $D$ in the first term.
Keep the first summand and use the minimum of the second and
(D). Interpolating $n^{-6.9t}$ with weight $31/32$ and (D)
with weight $1/32$, using $31\cdot6.9>205.1$, gives

$$
 F/N_1\lesssim_t (P/Q)^{1/16}. \qquad (F)
$$

## 4. A separate angular criterion

One can dispense with (B) and all the measurement tests under the
following hypothesis on a position tree of N §2 with the degrees
in §2 here, including the extra accuracy for secants below.
Suppose for some $0<\sigma\le1$ with
$\sigma q\ge205.1t$, every prefix $P$ before a motion step satisfies

$$
 T(P):=\sum_{\text{leaves }U}
 \#\{a',c,c'\in U:\ c,c'\ne a',\
       \angle(c-a',c'-a')\le\pi/P\}
 \lesssim_t n m^2 P^{-\sigma}. \qquad (3)
$$

Angles are in $[0,\pi]$, and $c=c'$ is allowed. Original positions
determine angles and copies determine membership. This hypothesis
uses no common distance scale among the leaves. It yields (A) too.
It requires $t\le p_0/137.1$ by the constraint on $\sigma$.

At each step include fixed walls at the slopes
$\alpha=\tan\theta$ of the $k_i-1$ internal cuts subdividing the
current angular interval into $k_i$ equal pieces. Start from
$(-\pi/2,\pi/2)$. These extra fixed factors also cost degree $O(k_i)$.
The secant slope is the average of $\alpha$ with respect to horizontal
position. The secant angle of this witness therefore satisfies the same
strict comparisons with the new cuts as the entire lift. Require
endpoint and copy errors small enough in advance to preserve the
signs of all strict original secant comparisons with the finitely
many cuts, in both orientations. Start with the original secant in
the closed root interval. Inductively intersect the inherited closed
interval for the original secant with the closed half-intervals
selected by the current witness. This puts the original secant in
the closed child interval even if the new witness is outside an
inherited face. Thus each history at prefix $P$ uses one closed
angular interval of length $\pi/P$.

For each incidence in (C) and each first endpoint $a'$ in its
leaf, let $w$ be the sum of its failed weights in that incidence
over second endpoints. There are $O_t(Lm)$ entries, summing to
$F$. In the expansion of $\sum w^2$
the triple $a',c,c'$ contributes at most one over all histories and
must be counted by $T(P)$. Indeed for fixed endpoints the leaf
is determined and the weights for each ordered pair sum to at most
one. The history fixes the orientation, so the two rays have angular distance at most $\pi/P$.
Thus by Cauchy–Schwarz

$$
 (F/N_1)^2\lesssim_t n^{t/10}\frac{P^2 Q}{D}
 \frac{T(P)}{n m^2}
 \lesssim_t n^{205.1t-\sigma q}(P/Q)^{2-\sigma}
 \le (P/Q)^{1/8}
$$

up to logarithmic factors. This proves (F). In (3) an individual
leaf contribution is unchanged by an arbitrary similarity of that
leaf if membership is kept fixed. One may also subdivide by quantiles
of a common nonatomic reference measure on unoriented directions.
Then in (3) use pairs of rays whose increasing oriented angles lie
in a common closed quantile interval of mass $1/P$. In a reflected
tree reflect the cut list as well. If the measure has gaps, choose
one nested set of endpoints consistently before imposing the strict
secant tests.

## 5. Pivots and exponents

Use the paired pivot-list construction of N §5 without change.
For each fixed stopping prefix $P$ and loss schedule of total loss
$u$ put $H=P2^{-u}$. There are $\lesssim_t H^7$ labels with lists of
size $\lesssim_t n/H$. The total quadruple mass is

$$
 \lesssim_t W\min(2^{-u},(P/Q)^{1/16})
 \le W(H/Q)^{1/17}
$$

up to constants and logarithms. Indeed (F) handles either first
failure and at a full success $P=Q$. Use the geometric interpolation
with weight $1/17$ on $2^{-u}$. Pad per label to
$W(H/Q)^{1/17}/H^7\ge W/Q^7$ and apply the sextic inequality of N (3)
and Hölder. The cost is

$$
 \lesssim_t n^{4/9}W^{17/18}H^{-1/18}(H/Q)^{1/18}
 \asymp_t n^3,
$$

where $4/9+17(4-4d)/18-q/18=3$. The number of schedules is
$O_t((1+\log n)^J)$ with fixed $J$, so the logarithmic convention
allows summation without retaining extra geometric decay.
The $\lesssim_t W$ exceptional pivots of N §5 are harmless.

For clarity the enlarged range of N (3) follows from its own proof
in N §6. With $r=n^x$, $w=n^y$, it only needs
$4x/5< y<5x$ with fixed margins, which ensure the partition
exponent is positive and all error inequalities there hold.
For $h=\log_n H\in[0,q]+o(1)$ use $x=1-h+o(1)$ and

$$
 4-4d-7h+(h-q)/17-o(1)\le y\le 4-4d+o(1).
$$

The smallest margin in $y-4x/5$ is at $h=q$ and is at least
$0.5146-o(1)$. The margin in $5x-y$ is at least $1.1480-o(1)$.
A constant multiple of each padded weight accommodates rounding
and multiplicity as in N. Horizontal overlaps cost $\lesssim_t W/D$
quadruples up to logarithms, so the unfiltered bound with $r=n$,
$w=(W/D)\log^{O_t(1)}(2n)$ contributes less than $n^3$ up to logarithms.
The other elementary exclusions and group counts in N §§2–3 apply.

For the other components in N §6 replace the cutoff exponent $0.287$
by $0.2765$. Indeed $4d-1\ge 0.28079$ and the low part costs
$\lesssim_t W n^{0.2765}\ll n^3$. For the three families the first
rich-curve terms have exponents
$7-14.5(0.2765)$, $6-11(0.2765)$, $5-7.5(0.2765)$ before the small
incidence loss, all below three. The second and third terms and the
high-richness treatment remain exactly as in N with $n$ pivots.

Apply the group argument of R §1, retaining the sign of the original
value as in N §2. This at most doubles the number of groups.
The sum of squared group sizes
is $\lesssim_t n^3$ by the preceding estimates. For any list of
$D$ radii the number of groups is $\lesssim_t nD^4$, by N §2
with the extra logarithmic factors. Thus except for at most $D$
radii, each radius occurs in $\lesssim_t nD^3$ groups, and
Cauchy–Schwarz bounds the energy outside these exceptions by
$\lesssim_t n^{4+3d}$. The exceptions cost $O(D n^4)$, and the
triangles touching a discarded base point cost $\lesssim_t n^4D^2$
in energy by the two-circle rule. This proves the claimed total
energy. Cauchy–Schwarz gives the count of distinct radii.

For selection take $L_t(n)=C_t\log^{C_t}(2n)\ge1$ covering the
energy loss and use $a_*=(\gamma-\log_n L_t(n))/5$ in R §1.
For large $n$ we have $0.04<a_*<1/4$ and $4a_*+0.03<1$.
The sum of the pinned energies $E'$ is $O(n^4)$ since each
pivot has $O(n^2)$ triangles with multiplicity $O(n)$ per
radius. Hence $E\le n^{6-5a_*}$ and $E'\ll n^{5-4a_*-0.03}$,
as required by the transfer there. This finishes (A).

## 6. A necessary local concentration property

Fix common bounds on the degrees and on the logarithmic list size.
Fix $0<t<t_*$ and $0<\delta<1$ such that
$(1-\delta)\gamma>212/205$. Suppose for some fixed $\epsilon>0$

$$
 \alpha(A)\le n^{(1-\delta)\gamma/5-\epsilon}.
$$

Then for **every** admissible measurement list, for all sufficiently
large $n$, all but fewer than $N=\lceil n^{1-\delta}\rceil$ points
have more than $N^{1-\lambda}$ neighbours (counting themselves)
at distance at most $N^{-b}$ in those measurements. The exceptional
points may depend on the list. Indeed $N$ points failing that
condition, considered by themselves, would satisfy (B) with
parameter $N$ and the same measurements. Their guaranteed subset
has size $\gtrsim_t N^{\gamma/5}$, a contradiction. The same
argument works within any larger subset with measurements chosen
specifically on it, since the functions need only be defined on
the selected points.

For example, after discarding fewer than $N$ points the image is
covered by $O(n/N^{1-\lambda})$ balls of radius $2N^{-b}$.
Take a maximal collection of centres among the remaining points
with distances strictly greater than $2N^{-b}$. Their smaller
balls are disjoint and each counts more than $N^{1-\lambda}$
points of the original set. This statement concerns the joint
measurement vectors, so one cover works for all the coordinates
in the chosen list. General position alone gives no such
lower bound on separation as would automatically imply (B)
for the ordinary coordinates.

## 7. A limitation of the criterion

Even after optimizing the measurements, (B) cannot cover every
set. In fact there are sets in general position with **all** radii
different, lying on no curve of fixed degree as $n$ tends to infinity,
on which every such list satisfies

$$
 M(n^{-b})\gtrsim_t n^{2-b}.
$$

To see this take $l=\lceil\log(2n)\rceil$ and
$h=\binom{l+2}{2}$. Start with $n$ points $(x,x^{l+1})$ in order
at distinct positive abscissae. The evaluation matrix of the $h$
monomials through total degree $l$ restricts on the graph to
distinct powers of $x$. All ordered $h$-row minors are nonzero and
have the same sign. Indeed by Descartes' rule of signs a nontrivial
combination has at most $h-1$ positive roots, and the domain of
increasing positive abscissae is connected. These finitely many
strict signs survive small perturbations in the plane. Choose such
a perturbation in general position and avoiding every repeated
radius by genericity. For two distinct triples one may vary an
entry unique to the first, so the equality after clearing
denominators is a nontrivial polynomial condition. Indeed the
fixed radius would confine the moving vertex to at most two circles. The nonzero
minors also preclude any degree-$l$ curve containing $h$ points.

On this ordered set the signs of any real polynomial of degree at
most $l$, omitting zeros, change at most $h-1$ times. Otherwise
select $h+1$ rows with alternating strict signs. The dependence
of these rows by signed maximal minors has alternating nonzero
coefficients, impossible on the vector of evaluations. A nonzero
polynomial also has at most $h-1$ zeros on the list.

For each measured coordinate, the comparison to any fixed cut
depends on signs of a bounded number of bounded-degree polynomials.
It changes at most $O(h)$ times, even counting ties. This applies
simultaneously to all choices of coefficients once $l$ exceeds the
fixed degree bound. Subdivide $[0,1]$ in intervals of length at
most $n^{-b}$ using $O(n^b)$ cuts. The joint interval indices of
the measured points in the given order have at most
$\lesssim_t n^b$ runs. Within each run all pairs count towards
$M(n^{-b})$. Cauchy–Schwarz gives the assertion. Since $\lambda>b$
this excludes (B) by a power. A successful general argument would
need additional information about actual coincidences or a
different sufficient condition.

## 8. Arbitrary internal configurations can pass the local test

The necessary condition of §6 is also limited when applied to
subsets. Fix $t,\delta$ and the complexity bounds as there and take any
$\delta<c<(1-\delta)\lambda$. For sufficiently large $n$
use $\lceil n^c\rceil$ clusters of
sizes differing by at most one. Inside each we may prescribe
**any** configuration in general position up to a similarity.
We can arrange their union in general position so that for every
subset of size at least $N$ and every measurement list on the subset,
fewer than $N$ points in it have at most $N^{1-\lambda}$ neighbours
in it at measurement distance at most $N^{-b}$. The thresholds
here use the same $N=\lceil n^{1-\delta}\rceil$ throughout.

Take centres for which every $h$ evaluation rows in §7 are
independent. They can be chosen in general position. Fix $n$
large enough that the degree bound is at most $l$ and there
are at least $4h$ centres. Given $\tau>0$, there are sufficiently
small disjoint disks about these centres with the following
uniform property. For any one admissible measurement on any
finite selection of points in the disks, with values in $[0,1]$
on that selection only, the oscillation on the selected points
exceeds $\tau$ in fewer than $4h$ disks.

Suppose otherwise. Shrink the disks to zero and take a sequence
violating the property at the same $4h$ centres. Pass to one
type of formula throughout. By separating the numerator into
components parallel and perpendicular to the denominator in
coefficient space, the underlying nonconstant rational function
can be written as

$$
 B(z+U/Q),\qquad B>0,
$$

where $U,Q$ are orthonormal coefficient vectors and $z$ is real.
Take a subsequence so that $U,Q$ have orthonormal limits and
$z$ converges in the extended real line. All but at most $h-1$
of those centres avoid the limiting denominator zeros. On each
remaining shrinking disk $U/Q$ converges uniformly to some
value $v_i$. Every particular value occurs at most $h-1$ times,
by applying the minor condition to the difference of the limiting
numerator and a multiple of the limiting denominator.

For an affine rescaling of the rational function we may absorb
$B,z$ into the affine coefficients. The coefficient of $U/Q$
must be bounded since points in two of the selected disks have
different limiting values before the rescaling, and all outputs
are in $[0,1]$. Thus the oscillation there tends to zero.
For logarithms first absorb $\log B$ by translation. If $z$
has a finite limit $z_0$, discard at most another $h-1$ centres
where $z_0+v_i=0$. On all remaining disks $z_0+v_i>0$ by
positivity at the selected points. The same argument applies to
the distinct limiting values of $\log(z+U/Q)$. A limit of
$-\infty$ is impossible by positivity, and at $+\infty$ use
$z\log(1+(U/Q)/z)$ in place of $\log(z+U/Q)$, adjusting the
affine coefficients. This converges uniformly to $v_i$ on each
remaining disk. These contradictions prove the uniform property.

Use $\tau=N^{-b}$. For a whole list at most a logarithmic power
of the disks can be exceptional. All other disks have joint
diameter at most $\tau$ on the selected points. The number of
points in the exceptional disks and the disks with at most
$N^{1-\lambda}$ selected points is therefore bounded, on the
selection, by

$$
 \lesssim_t n^{1-c}+n^c N^{1-\lambda}=o(N).
$$

This proves the assertion. The prescribed configurations fit
inside the disks by scaling, even with one common scale. Small
independent translations and rotations ensure general position.
For a forbidden triple or quadruple meeting some disk just once,
vary that disk by translation. For two pairs in different disks,
place the pairs on parallel lines with different perpendicular
bisectors to see that the circle determinant is not identically
zero. Thus finitely many proper analytic zero sets in the motion
parameters can be avoided.

For instance if the clusters are $m_0$ copies of the same set
$B_0$ at the same scale then $E(A)\ge m_0^2 E(B_0)$ just by
counting the replicated internal radii. This preserves actual
equalities inside the disks. Restricting to each cluster gives $\alpha(A)\le m_0\alpha(B_0)$,
which need not approach the scale in §6.

## 9. Using the radii of the clusters

For a partition of $A$ into $m_0$ nonempty clusters of size at
most $s$, take, for each unordered triple $I$ of distinct cluster
indices, a closed interval enclosing every radius of a triangle
with one point in each of the three clusters. Let $K$ count ordered
pairs of such triples whose intervals intersect, including diagonal
pairs. Write $e=4+3(66/205)$. Then

$$
 E(A)\lesssim s^eK+\min\{s^e m_0^4,n^3s^2\}. \qquad (4)
$$

In fact split each radius count into triangles on three clusters
and all others, using $(x+y)^2\le2x^2+2y^2$. The first part of the
energy can have contributions only from the $K$ pairs. The other
triangles have $O(m_0^2)$ possible multisets of cluster indices.
Each pair of index multisets costs at most the energy on the union
of at most six clusters, bounded by N. Alternatively for the second
part there are $O(ns)$ choices of a pair in a common cluster and
therefore $O(n^2s)$ triangles with multiplicity at most $O(ns)$
per radius by the two-circle rule. This proves (4).

If the clusters are sufficiently close to fixed markers in general
position, one can take $K$ equal to the energy of the markers.
Indeed enclose the corresponding marker radius as well and use
continuity and the finite gap between different marker radii to
keep different values separate. If the markers have all radii
different, one gets $E(A)\lesssim s^e m_0^4$, even with arbitrary
internal configurations. This applies in particular to the
construction of §8 with markers chosen generically and sufficiently
small disks.

There is also a gain from internal spacing alone. If each cluster
satisfies (B) at its own size with uniform bounds but possibly
**different** measurements, then

$$
 E(A)\lesssim_t s^{e-3t}K+\min\{s^{e-3t}m_0^4,n^3s^2\}. \qquad (5)
$$

For sufficiently small disks at general-position markers and
$m_0s\asymp n$, applying N to the markers in (5) gives
$E(A)\lesssim_t n^e/s^{3t}$. The allowed disk size here can
depend on the marker configuration.

To prove (5) we show that a union of at most six clusters satisfies
(B) at its own size $u$. First extend each measurement to a new
admissible measurement defined on the union, with a uniform lower
bound on how much of the original variation is preserved in its
home cluster. Empty lists may use a constant zero coordinate.
For clusters of size less than three, (B) is automatic with this
coordinate alone. Other constant measurements can be dropped.

* For a rational $F\in[0,1]$ use $1/2+2F/(4+F^2)$. This is in
  $[0,1]$ on the whole real line, with derivative at least $6/25$
  on the original interval.
* For an affine function of a logarithm write
  $F=(\log T)/L$ with $L>0$ and $1\le T\le \exp(L)$ in the home
  cluster. This uses a positive rescaling and possibly a reciprocal
  of the original rational argument. When $L<1$ first replace
  $F$ by $(T-1)/(\exp(L)-1)$, rational with derivative in $F$ at least
  $\exp(-1)$, and use the previous rule. When $L\ge1$ use

$$
 \frac1{2L}\log\frac{T^2+1}{1+\exp(-2L)T^2}.
$$

  This lies in $[0,1]$ for all real $T$. Its derivative in $F$
  is $T^2/(1+T^2)-T^2/(\exp(2L)+T^2)$, bounded below by
  $(1-\exp(-2))/4$ on the home interval.

In the bounded formulas clear the inner denominators. For
  $F=p/q$ replace $2pq/(4q^2+p^2)$ by
  $2pq/(4q^2+p^2+\xi)$, and for $T=p/q$ replace the final
  logarithm's argument by
  $(p^2+q^2+\xi)/(q^2+\exp(-2L)p^2+\xi)$. Here $\xi>0$
  can be chosen arbitrarily small. The bounds on all outputs
  remain valid even at common zeros. On the finite home cluster
  we retain at least half the lower bounds for the ratios of
  output differences to nonzero original differences.

Concatenate the extended lists and divide their joint target
into cubes of side $r=u^{-b}$. For a given cluster of size $v$,
two of its points in one cube had original measurement distance
at most $C r\le C v^{-b}$ by the preceding construction. The
number of such ordered pairs is $\lesssim_t v^{2-\lambda}$
by (B) at size $v$ and the constant-factor enlargement argument
of (2). Indeed at grid side $v^{-b}$ in its own measurements
each source cube has at most a logarithmic power of occupied
neighbouring cubes at this enlarged distance, and conversely.
Apply the same inequality on products of occupancies as in §3.

Thus the sum of squared joint occupancies on the union is
$\lesssim_t u^{2-\lambda}$ by Cauchy–Schwarz across at most six
clusters. Once more use (2), now on the joint grid at side $r$,
to include all pairs of joint distance at most $r$. This proves
(B) on the union. Applying Theorem 1 in place of N on each union
proves (5).

The script `experiments/velocity.py` checks the exponent margins
and finite instances of the occupancy, minor and cluster arguments. These checks are
separate from the proof.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these arguments at Fahd Afwallah's request. They await external review.
