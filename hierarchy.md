# Distinct circumradii on separated trees

**Fahd Afwallah · 21 December 2026 · Research note for review**

Let $P$ consist of $n$ planar points with no three collinear and
no four concyclic. Write $\alpha(P)$ for the largest size of a
subset with all triangle circumradii distinct. Determining the
inverse threshold $n_k$ is [Erdős 827](https://erdosproblemaday.com/problem/827).
The general question remains open.

**Theorem.** Fix an integer $B\ge2$ and $C\ge1$. There are
$r_*,\xi>0$ depending only on $B,C$ such that the following holds
for large $n=B^d$. Label $P$ by all words of length $d$ on $B$
symbols. Suppose there are scales $\rho_j>0$, $0\le j<d$, with

$$
 \rho_{j+1}\le r_*\rho_j\quad(0\le j<d-1),\qquad
 \rho_j/C\le |p-p'|\le C\rho_j
$$

for any two labels with common prefix of length exactly $j$.
Then

$$
 \alpha(P)\ge n^{212/1025+\xi}.
$$

There is no lower bound on consecutive scale ratios. Splits can
become arbitrarily flat and can rotate independently. For example
at every node take $B$ equally spaced sites on a segment and place
still smaller copies, then perturb the leaves sufficiently little
to ensure general position. The theorem includes binary trees.
Equal branching and a common distance scale per level are still
assumptions.

Use D for [the circumdisk bound](https://github.com/srfahd/erdos-827/blob/f13b62cee9f8d591469a2d11ce286ac0b5ad98a6/disks.md), T for
[three nonlinear projections](https://github.com/srfahd/erdos-827/blob/f13b62cee9f8d591469a2d11ce286ac0b5ad98a6/transverse.md) and A for
[the horizontal lemma](https://github.com/srfahd/erdos-827/blob/f13b62cee9f8d591469a2d11ce286ac0b5ad98a6/notes/axis.md).
Use F for [the restriction on scales](https://github.com/srfahd/erdos-827/blob/3820415e2cdb071f8c67ad8990e13dba7aceabda/boxes.md).
The height changes are based on [binary hierarchies](https://github.com/srfahd/erdos-827/blob/f13b62cee9f8d591469a2d11ce286ac0b5ad98a6/binary.md)
and [separated clusters](https://github.com/srfahd/erdos-827/blob/f13b62cee9f8d591469a2d11ce286ac0b5ad98a6/gaps.md). The argument uses real projective
coordinates only to test signs of disks, keeping the radii in
the original plane.

## 1. Contradiction and scale choices

Take $r_*$ sufficiently small in terms of $B,C$ as specified
in §5. If the theorem fails we have a sequence with
$\alpha(P)\le n^{212/1025+o(1)}$. Pass to the subtree of
F §5 and relabel its size $n=B^d$, keeping this inequality.
Rescale by a similarity to $\rho_0=1$, translate to the ball of
radius $C$ and set $R(v)=\rho_{\lfloor vd\rfloor}$. We now have

$$
 \text{for all fixed }0<v<1,\ c>0,\quad
 R(w)\ge R(v)^c\quad\text{eventually for some fixed }0<w<v. \qquad (1)
$$

Throughout, large means size $n^{1-o(1)}$ for label sets, or
$n^{3-o(1)}$ for triangle sets. By F §1 on any large label set
we may take a large triangle sample all of whose large
subcollections have energy $n^{1018/205+o(1)}$. In particular
none can have all its triangles touching a heavy label in its
own disk metric, for any fixed exponents allowed in D (1).
We use the entire current $n$-point tree as host in D.
We may pass to subsequences throughout.

Take the same $0<\eta<1/10$ as in T (2), where the local
argument also works for $B=2$. For any fixed $a\le10^{-6}$,
$a>0$, set $T_0=R(a)$. Using (1), choose fixed numbers
$0<s<q<b<a$ as follows.

* Take $R(b)\ge T_0^{1/20}$.
* Put $\mu=\eta b/10^4$, take $q<\mu/100$ and set
  $J=\lceil 10/\mu\rceil$.
* Take $\theta=R(s)$ with $R(q)\le\theta^{10^5}$ and
  $T_0^{1/(100J)}\le\theta^{10^5}$.

The choices are possible by taking $s$ sufficiently small after
$q,J$ are fixed. Each fixed positive depth fraction gives a
scale tending to zero at least as a fixed negative power of $n$.
Use these parameters twice, with $a_1=10^{-6}$ and
$a_2=s_1$, using subscripts on the choices above when needed.
In particular $T_{0,2}=\theta_1$.

## 2. Two choices of coordinates

Rotate the lift $(p,|p|^2)$ to coordinates $(u,z)$ with planar
$u$ and scalar $z$, rescaling the whole lift by a fixed
constant depending on $C$ so that $|u|,|z|\le1$. There is one rotation for which, for both
sets of parameters, all but $O(n^{3-s})$ triples have doubled
base area at least $\theta^5$. Indeed the number with a repeated
depth $\lfloor sd\rfloor$ prefix is $O(n^{3-s})$. For every
other triple the lifted doubled area is $\gg_C\theta^3$, by
the cross product formula in [separated clusters](https://github.com/srfahd/erdos-827/blob/f13b62cee9f8d591469a2d11ce286ac0b5ad98a6/gaps.md) §2.
For a random projection the expected exceptional fraction on
these triples is $O_C(\theta^2)$, which is $O_C(n^{-s})$ if
$r_*\le1/B$. Use Markov for the two choices. Consequently a
base strip of width $O(\theta^6)$ contains $O(n^{1-s/3})$
points, by counting triples inside it. The same holds for
$|f(u)|\le O(\theta^6)\|f\|$ for a nonzero affine form $f$,
using Euclidean coefficient norm. On the bounded base the
linear part must be comparable to the norm if the set is nonempty.

Fix $0<h<s_2/100$. Greedily choose an affine graph $p_i$ of
least vertical halfwidth $w_i$ capturing $k=\lceil n^{1-h}\rceil$
remaining points, and remove $k$ of them as class $i$. Stop when
fewer than $k$ remain. Existence follows by finite choice and
closedness of the affine evaluation spaces. The widths are
positive since no four lifted points are coplanar, nondecreasing
and bounded above by a constant. For either set of parameters
$\|p_i\|\ll\theta^{-5}$ by interpolation on one triple of
area at least $\theta^5$ among the $k$ points. Such a triple
exists by the exceptional count. Fix choices in case of ties.

**Case I.** For some fixed $h$ along a subsequence some enlarged
set among the then remaining labels,

$$
 |z-p_i(u)|\le \theta_1^{-1}w_i,
$$

is large. Use those labels and the first parameters. Write
$Z=(z-p_i(u))/(\theta^{-1}w_i)$. In the coordinates $P=(u,Z)$,
each plane slab of halfwidth $\theta^{20}$ contains at most
$O(n^{1-h})$ retained labels. In fact if the absolute vertical
component of the unit normal is at least $\theta^7$, this
would give a vertical fit of width less than $w_i$ for the
labels in the slab. Otherwise apply the base strip bound.
The inverse affine change from $P$ to the original lift has
linear norm $O(\theta^{-6})$. We will select a large sample
within this set, after a further restriction in §3. We can
omit all triangles of base area below the cutoff.

**Case II.** Otherwise use the second parameters and choose
the sample on the full tree. For each fixed $h$ the maximum
enlarged size is at most $n^{1-c(h)}$ eventually for some
$c(h)>0$, by the failure of Case I. Discard triples touching
the remainder or with two labels of the same class. Order the
others by removal class. Denote the last label by $A_0$, the
two earlier classes by $i<j$. Discard triples with $A_0$ in
the enlargement at step $j$. For fixed $h$ this costs
$O(n^{3-h}+n^{3-c(h)})$ by counting the two earlier labels
first. We may thus take $h=h_n\to0$ sufficiently slowly that
the total discarded is negligible compared with the sample,
by diagonal choice. Omit small base areas as before. There are
$n^{o(1)}$ pairs $i,j$.

With $A_0$ as pivot use coordinates $P=(u,Z)$ with

$$
 H=\max(|z_{A_0}-p_j(u_{A_0})|,\|p_i-p_j\|),
 \qquad Z=(z-p_j(u))/H,\qquad g=(p_i-p_j)/H.
$$

These coordinates can vary with the pivot. Labels of the two
earlier classes lie within vertical error $T_0=\theta_1$ of the
graphs $g,0$ respectively, by the enlargement test. All
participating coordinates are bounded, and the inverse linear
norm is $O(\theta^{-6})$ as before. Either $\|g\|=1$ or
$|Z_{A_0}|=1$. If $\|g\|\ge1/5$ require
$|g(u)|\ge\theta^7$ at each earlier label. This omission costs
$O(n^{3-s/3+o(1)})$ by the base strip bound, since $g/\|g\|$
is fixed for each pair of classes.

Retain a large subsample on one pair $i,j$. If
$|Z_{A_0}|\ge\theta^7/2$, designate class $j$ for the disk
test. Otherwise designate class $i$. Keep one of these two
types giving a large subsample. In the latter type use for
testing only class $i$ labels passing $|g(u)|\ge\theta^7$,
a condition independent of the pivot since $\|g\|=1$ then.
In either type **every** test label is at chart distance
$\gg\theta^7$ from every retained pivot. Each triangle has
one of its earlier vertices in the test set. In Case I we
may use any vertex as pivot and every retained label for testing.

## 3. Vertical ranks and cells

In Case I we can additionally arrange for the following coarse
partitions to have few cells. For $v=q,a$ take prefixes of
length $\lfloor vd\rfloor$ and dyadic height bins of length
between $R(v)^{1/2}$ and $2R(v)^{1/2}$ in $Z$. We claim we can
restrict to a large set occupying at most $n^{10v}$ cells for
each $v$.

Indeed suppose that the labels in cells of size less than
$n^{1-10v}$ form a large set along a subsequence. Take a large
sample there by §1, omitting small base areas. Each triangle
gives an affine graph over the base with coefficients
$O(\theta^{-5})$, representing its circumcircle on the lift.
An open disk corresponds to one of the two strict signs of the
graph residual. Freeze a base representative $u_0$ in a prefix.
Evaluating the random graph there gives a scalar threshold $Y$.
At any label of this prefix the value changes by at most
$C_0 R(v)\theta^{-5}$ for an absolute choice of $C_0$ depending
on $C$.

For any interval of length $4C_0 R(v)\theta^{-5}$ the probability
that $Y$ is in it is at most $n^{-9v+o(1)}$. Indeed one side
of the triangle forms with $u_0$ a triangle of doubled area at
least $\theta^5/3$, by the signed area identity. Fix this side
and interpolate using the interval center as third height at
$u_0$. The true third vertex lies within vertical error
$O(R(v)\theta^{-10})$ of the resulting graph. Indeed the inverse matrix bound
puts the coefficient difference at $O(R(v)\theta^{-10})$,
so the interpolant still has norm $O(\theta^{-5})$. Within **each** prefix of length $\lfloor vd\rfloor$
the possible third heights therefore fit in a bounded number
of the stated height bins, since $R(v)^{1/2}\ll\theta^{10}$.
Sum over the $O(n^v)$ prefixes and all ordered sides, using
the small cell bound and the sample size.

Within the prefix, group labels by intervals of length $1/(2t)$
in the distribution function $\Pr(Y\le Z)$, with $t=n^{4v}$.
Two labels in a group have disk distance at most
$1/(2t)+O(n^{-9v+o(1)})$ by the endpoint error bounds.
Over all prefixes there are $O(n^{5v})$ groups. Groups smaller
than $n/t^{3/2}$ contain only $O(n^{1-v})$ labels. All other
groups are heavy for D with $\epsilon=1/2$. Thus the large
subcollection touching those groups has energy smaller by
a power, contradicting §1. This proves the claim by removing
small cells for both $v$.

**Choice of resolution.** For a length $r$ with
$T_0^{2/5}\le r\le T_0^{1/10}$ let $k(r)$ be the least depth
$j$ with $\rho_j\le r$. Take cells given by the depth $k(r)$
prefix and, in Case I, a dyadic height interval of length in
$[r,2r)$. In Case II use just the prefixes within each fixed
earlier class. In either case cell diameters in the chart are
$O(r)$, including in Case II by the graph error. These
partitions are nested. The prefix depths are between
$\lfloor bd\rfloor$ and $\lfloor ad\rfloor$.

Use $J$ successive disjoint triples of resolutions $r_0>r_1>r_2$,
in decreasing order in the indicated range, for example exponents
$1/10+l/(20J)$ for $1\le l\le3J$. Consecutive ratios of finer
to coarser are at most $\theta^{10^5}$.

In Case I regularize the large set on all these resolutions
and the coarse partition at $q$. Process from finest to
coarsest, each time keeping a dyadic class of cell populations
with largest total mass. Only logarithmic factors are lost since
the number of steps is fixed. Each retained cell of a processed
level is kept whole or removed at later steps. Now choose the
sample on the remaining large set. In Case II the sample has
already been selected, and we count prefix cells in the full
tree, giving the same upper population bounds.

Write $M(r)$ for the number of cells, counting the two classes
separately only when using the bounds within a specified class
in Case II, where by convention $M(r)=B^{k(r)}$. In Case I
$M(r)\le n^{10a}$ since the partition at $a$ refines these
resolutions, and $M(r)\ge B^{k(r)} n^{-o(1)}$ by prefix sizes.
Every cell has at most $O(n/M(r))$ relevant labels in either
case. The bounds on $M(r)$ hold also in Case II.
The product of ratios $M(r_2)/M(r_0)$ across the triples
is at most $n$. Thus choose one triple with ratio $\le n^\mu$.
Pass to a subsequence so that

$$
 M(r_2)=n^{m+o(1)},\qquad b\le m\le10a,\qquad
 k(r_2)/d\le m+o(1). \qquad (2)
$$

Use coarse cells at $q$ as above in Case I and depth
$\lfloor qd\rfloor$ prefixes in each earlier class in Case II.
Their number is $O(n^{10q})$ and their chart diameters are
$O(R(q)^{1/2})\ll\theta^{50000}$.

## 4. Pencils and their directions

In Case I use all six orderings $(A_0,x,y)$ of every
triangle of the sample. In Case II keep its assigned pivot $A_0$ and use
both orders of the earlier labels. Work with a fixed pivot,
earlier class roles where applicable, and a coarse cell $Q$
for $y$. Write $w_t=P_t-P_{A_0}$ in the chart of §2.
For an admissible triple we have

$$
 |w_x\times w_y|\ge \theta^5,\qquad
 |w_x|, |w_y|=O(1).
$$

For each $x$ admitting at least one such $y$ in this cell,
the first bound persists with half the constant throughout
the cell by its diameter. Define the pencil parameter $f_x(y)$
as the direction modulo sign of the projection of $w_y$ to
$w_x^\perp$. Equivalently this parametrizes the planes through
$A_0,x$ by angle modulo $\pi$. The parameter is defined even
if some auxiliary projective coordinate at $x$ vanishes.

Fix one label $y_*$ of the cell. The corresponding unit normal
$n_x=(w_x\times w_{y_*})/|w_x\times w_{y_*}|$ lies in
$w_{y_*}^\perp$. In any interval of angular length $10\theta^{30}$
modulo sign the number of such $x$ is $O(n^{1-c_0})$ for some
fixed $c_0>0$.

Indeed in Case I they lie in a plane slab of width
$O(\theta^{30})$ through the pivot, so §2 applies. In Case II
take as center normal one of the normals occurring in the interval.
The corresponding affine plane equation with unit normal,
vanishing at the pivot, has restriction of coefficient norm
$\gg\theta^7$ on the graph of the $x$ class. To see this,
if its vertical coefficient is smaller than $1/4$ in absolute
value the linear part on that graph has norm bounded below.
Otherwise, when $\|g\|\ge1/5$, evaluate at the base of an
admissible $y$ for that normal.
The two graph values there
differ by at least $\theta^7$, and the plane value on the $y$
graph is $O(T_0+\theta^{50000})$. If $\|g\|<1/5$, evaluate
at the pivot base instead, since $|Z_{A_0}|=1$.
Thus the $x$ labels fall in a base strip of width
$O((\theta^{30}+T_0)/\theta^7)$ and the base estimate of §2
applies.

For each eligible $x$ mark admissible $y$ in $Q$ as follows.
Split the pencil parameter into bins of angular length
comparable to

$$
 W=r_2\theta^{-50},\qquad \lambda=n^{-m(1/2+\eta/4)} .
$$

Mark a bin if it contains at least $\lambda |Q|$ admissible
labels. Here $|Q|$ counts all retained labels of this cell
in its role, including any not used by the sample.
Write $A_x$ for the marked admissible labels and use the empty
set for other $x$.

## 5. Three marked sets

Take three eligible $x$ labels with normals at $y_*$ having
pairwise absolute sines at least $\theta^{30}$. We show that

$$
 |A_{x_1}\cap A_{x_2}\cap A_{x_3}|\le n^{1-\eta m/2} . \qquad (3)
$$

The margin in this bound will pay for summing over the coarse
cells. Suppose the intersection is larger.

Take one point per occupied $r_0$ cell of the intersection.
In Case I keep one parity of the height bin index so any
two different retained bins are at distance at least $r_0$.
This leaves at least

$$
 n^{m-\eta m/2-\mu-o(1)}
$$

points, by the upper cell population bound at $r_0$ and (2).
Use as word the prefix of length $k(r_1)$. Two different
points with the same word have heights separated by at least
$r_0$, since they must come from different height bins.
In Case II no such repetitions occur.

**Shell chart.** The original distances of the points of $Q$
from the pivot are comparable to a common $D_0\gg\theta^5$.
Indeed eligibility and the area cutoff give that much distance
in the base, the base map is uniformly Lipschitz on the original
planar ball, and the original diameter of $Q$ is $O(R(q))$.
Form the normalized lift

$$
 L(y)=(Y,|Y|^2),\qquad Y=(y-A_0)/D_0
$$

using the original planar locations. We have $L(y)=F_0 w_y$
with an invertible linear map of norm $O(\theta^{-16})$ by
§2 and the cost $O_C(D_0^{-2})$ of the lift normalization.
Restricted to the horizontal two-space $F_0$ has smallest
singular value bounded below by a positive constant, since one
recovers base displacements from $L(y)$ by a uniformly bounded
linear map. These statements follow also by expanding the
square under translation and scaling.

Apply the projective ratio argument of A with
$\epsilon_0=\eta/100$ and weights equal to word multiplicities,
using one representative per word. In this application use
the actual original representatives as leaves. A gives an
orthonormal frame $b_1,b_2,b_3$ and retains at least a fraction
$B^{-\epsilon_0 k(r_1)}/2$ of the total weight. The matrix

$$
 M w=(b_1\cdot F_0 w,b_2\cdot F_0 w,w_3)
$$

has norm and inverse norm $\le\theta^{-20}$ for large $n$.
For the inverse use the normal condition in A on the horizontal
two-space with the lower singular value just proved, then
subtract the contribution of the known third coordinate.
Define

$$
 d_y=b_1\cdot L(y),\qquad (U_y,V_y)=
 (b_2\cdot L(y),Z_y-Z_{A_0})/d_y .
$$

Retain all the chosen words with all their multiplicities.
The denominator is bounded away from zero at the retained
representatives and hence throughout $Q$ by its diameter.
The horizontal distances at first split $j$ are comparable
to $\rho_j/D_0$ by A. This persists for **all** representatives
of the retained words by decreasing $r_*$ if necessary, since
within a word the variation in $L$ is $O(\rho_{k(r_1)}/D_0)$.
All comparison constants can be fixed from $B,C$ alone.
Within one word the first coordinate varies by
$O(r_1\theta^{-5})$. The second coordinate separates distinct
representatives there by $\gg r_0$, since the numerator changes
by at least $r_0$ and the denominator varies by
$O(r_1\theta^{-5})=o(r_0)$.

The resulting point set $\mathcal H$ satisfies
$|\mathcal H|\ge n^{m(1-0.6\eta)}$ for large $n$ by (2).
It remains to show that the pencil parameters give three
functions to which A applies.

**Angle differentials.** Use $(U,V)$ as variables and compute
$f_x$ as the argument modulo $\pi$ of the orthogonal projection
of

$$
 M^{-1}(1,U,V)
$$

to $w_x^\perp$, in an orthonormal basis there. The expression
uses $x$ only through its original chart vector, without any
division by a projective coordinate at $x$. At the point
corresponding to $y_*$ the displayed vector equals
$w_{y_*}/d_{y_*}$. Its projected length is bounded above and
$\gg\theta^5$ by §4. Use a disk of radius $\theta^{10000}$
in $(U,V)$ centered at that point. It contains all our points
since the diameter in §3 costs at most $O(\theta^{-20})$ to
transfer. The projected lengths retain their bounds throughout,
and each angle has a real branch of oscillation $o(1)$.
Its Hessian is $O(\theta^{-50})$ by differentiating the
argument twice, using the inverse matrix bound.

At the center the gradient is, up to sign, the last two entries
of $M^{-T}n_x$ divided by the projected length. Dropping the
first entry changes sizes and two-dimensional areas by bounded
factors on this space. Indeed the transformed normals are all
perpendicular to $(1,U_*,V_*)$ with bounded entries.
Thus the gradient lengths are $\gg\theta^{20}$, and the absolute
sines between them are $\gg\theta^{110}$. For the latter, the
two-dimensional area loses at most a factor $\theta^{-40}$
under the transformation, and normalizing the two transformed
vectors costs at most another $\theta^{-40}$, starting from
$\theta^{30}$.

Divide each function by its center gradient length. With
$\sigma=\theta^{200}$ the resulting gradients differ by
$o(\sigma^2)$ from their center unit vectors. Each image of
$\mathcal H$ is covered by $O(\lambda^{-1})$ intervals of length
$O(r_2\theta^{-70})=o(\sigma^2 r_1)$, by the marked bins and
the real branches. The last horizontal split scale is
$\rho_{k(r_1)-1}/D_0\gg r_1$.
Apply the first lemma of A. For clarity, in its same-word
condition it suffices to require vertical difference at least
$\Delta_0$ and horizontal difference at most $\sigma/10$ times
the **actual** vertical difference. Indeed the only uses are
the lower separation for rounding and the exclusion of two
points of the same word from a row or column, where horizontal
difference would be at least $\sigma/2$ times the point distance.
These conditions hold here with $\Delta_0$ a sufficiently small
fixed multiple of $r_1$, by the $r_0$ separation.
The two required vertical components are available after
permuting the functions because all absolute sines exceed
$3\sigma$. All smallness requirements on $r_*$ in A and T
depend only on $B,C$ and the fixed $\epsilon_0$ and comparison
constants above. They are independent of the scale choices
in (1). We deduce

$$
 n^{m(1/2+\eta/4)}=\lambda^{-1}
 \gg |\mathcal H|^{1/2+\eta}
 \ge n^{m(1-0.6\eta)(1/2+\eta)}.
$$

This is impossible for $0<\eta<1/10$, proving (3).

## 6. Removal and disk tests

For fixed pivot and cell let $x$ be uniform on all $n$ labels,
using empty marked sets for the ineligible ones. For three
independent choices, the probability of eligibility of all
three and of at least one pair of normals violating the sine
cutoff is $O(n^{-c_0})$ by §4. Summing the expected sizes of
the triple intersections over the cells gives, by (3), at most

$$
 O(n^{1-c_0}+n^{1+10q-\eta m/2}) .
$$

Indeed the exceptional contribution costs $O(n^{-c_0}|Q|)$ per
cell. Writing $p_y=\Pr_x(y\in A_x)$ for the marked probability
in the cell of $y$, extended by zero off the role, the sum just
bounded is $\sum_y p_y^3$. Jensen therefore gives
$\sum_y p_y\ll n^{1-\min(c_0,\eta m/2-10q)/3}$. Since $10q<\eta m/2$, discarding all
triangles with a marked $y$ in any of the specified orders
costs at most $O(n^{3-c_1})$ for some fixed $c_1>0$, summing
over pivots. A large subcollection $\mathcal V$ remains.

Take two test labels $a',c'$ in one $r_2$ cell. For each
triangle in Case I choose a pivot away from $a'$ in the
chart, at distance $\gg\theta^5$ by the base area cutoff.
In Case II use the prescribed pivot. Thus $|w_{a'}|\gg\theta^7$
in either case. Choose the order of the remaining vertices
so that $|w_x\times w_{a'}|\gg\theta^{12}$. This follows
by projecting both possible $w_x$ orthogonally to $w_{a'}^\perp$,
since the two candidate vectors are bounded and their cross
product has length at least $\theta^5$.

If the triangle disk separates $a',c'$ the plane through the
three chart points meets the segment of their **chart images**,
by the sign test. The segment length is $O(r_2)$ even in the
pivot-dependent coordinates. Projection orthogonally to $w_x^\perp$
therefore shows that the pencil parameter $f_x(y)$ differs
from the parameter at $a'$ by $O(r_2\theta^{-12})$ modulo
$\pi$. This holds even when $y$ and $a'$ are very close.
Given the pivot and $x$, only boundedly many bins are possible
per cell. Each surviving bin contributes at most $\lambda |Q|$
choices of $y$. Summing over cells, pivot and $x$ and dividing
by $|\mathcal V|$ gives

$$
 d_{\mathcal V}(a',c')\le n^{-m(1/2+\eta/4)+o(1)}.
$$

Put $t=n^{m(1/2+\eta/8)}$, $\epsilon=\eta/8$. By (2) these
parameters satisfy D (1). The test set occupies at most
$n^{m+o(1)}$ terminal cells. Those with fewer than
$n/t^{2-\epsilon}$ test labels contain only $O(n^{1-c_2})$
test labels in total for some fixed $c_2>0$, since
$(1/2+\eta/8)(2-\epsilon)>1$. Thus a large subcollection
of $\mathcal V$ touches heavy labels for its parent metric
$d_{\mathcal V}$. Its energy is smaller by a power by D (1),
contrary to F §1. This proves the theorem.

[Finite checks](experiments/hierarchy.py) test the exponents
and geometric identities on examples. They do not prove the
asymptotic result.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. They await external review.
