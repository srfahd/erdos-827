# A stationary value in the two slope chambers

**Working calculation outside the submission.** This draft has not passed independent review.

This working calculation concerns one possible variation of the nested proof.
It does not improve the unrestricted estimate. A speed ratio is essential
when positions and slopes in the two planes are partitioned separately.

## The proposed test

Orient both horizontal coordinates increasingly and write $A,B$ for
the moving endpoints. Use lifts $(A,\alpha)$ and $(B,\beta)$,
where $\alpha,\beta$ are graph slopes. If the two original horizontal
travels are $g_A,g_B>0$, one may give both paths constant clocks,
with velocities $g_A(1,\alpha)$ and $g_B(1,\beta)$ on a unit interval.
For a pair of open chambers $C_A,C_B$, put $\rho=g_B/g_A$ and list every
pivot $x$ for which
$$
 D_A R(xAB)(1,\alpha)+\rho D_B R(xAB)(1,\beta)=0
 \qquad (1)
$$
somewhere in $C_A\times C_B$, at a nondegenerate triangle. This
test already uses the exact horizontal ratio of the two pairs. The
corresponding derivative of the signed inverse diameter vanishes there too.

On subchambers where the coefficient of $\rho$ is nonzero with fixed
sign, the required ratio is a continuous scalar function $L_x$.
The test then asks for the intervals $L_x(C_A\times C_B)$ containing
the given scalar. The elementary crossing estimate has a square-root
threshold. For example, take rectangular grids of degree $O(z)$
in each three-space and a product box where these functions are
rational of bounded degree with denominators nonzero, and no two
functions identical. Two intervals containing the same scalar need
not give a simultaneous solution for the two functions. However, if
the functions take equal values somewhere in the chamber product,
their difference wall meets it. The latter happens in only $O(z^5)$
products for each fixed pair. Thus even a bound on pairwise order
reversals alone gives at best a square-root estimate for a clique
of reversals in an average product. In fact simple overlap can be
this large in all occupied products in a rectangular experiment.
We do not infer reversals from overlap.

## The configuration

Take arbitrarily large integers $z$, multiples $D$ of $z^2$ and even
$m\ge2$, and put $n=3mD^2$. There are $n$ points in general
position with three parts of $n/3$ points each, and a planar
partition of degree $O(D)$ with $O(m)$ points per chamber.
Use the first part for increasing horizontal pairs in the first
plane, the second part for increasing horizontal pairs in the second
plane and the third part for pivots. A pair is matched when its two
points are in the same planar chamber.

In each plane there is a subset of $\asymp n^2/D^2$ matched pairs
and a degree-$O(z)$ partition of position and slope with $z^3$
occupied chambers. Each chamber receives $\asymp n^2/(D^2z^3)$
pairs. The straight segment of each such pair lifts entirely into
its assigned chamber. For **every** product of two such pairs,
the test (1) at its true horizontal ratio lists
$\gg n/\sqrt z$ distinct pivots. In fact, for each such product one
can choose a single pair of smooth constant-clock motions in the
same chambers witnessing (1) at some time for each of those pivots.
The witnessing times need not agree.

### Calculation near a base

Use $A_0=(-1,0)$ and $B_0=(1,0)$. For $x=(u,v)$ near $(0,2)$
the circumcenter is $(0,T)$, with
$$
 T=\frac{u^2+v^2-1}{2v},\qquad
 \lambda_A=\frac{1-T/v+uT/v}{2},\qquad
 \lambda_B=\frac{1-T/v-uT/v}{2}.
$$
The last two quantities are its barycentric weights at the base points.
Differentiating squared distances to the center and summing with
the three weights cancels motion of the center. Thus at this base
the required ratio is
$$
 L_x=\frac{\lambda_A(1+\alpha T)}{\lambda_B(1-\beta T)} .
$$
For nearby bases use the quotient of the two differentials in (1),
with the appropriate minus sign. It remains positive and smooth including
in the base variables. Put $x(t)=(t^2,2+t)$. At $t=0$,
$A=A_0,B=B_0,\alpha=\beta=0$,
$$
 L=1,\qquad L_t=0,\qquad L_{tt}=12/5,\qquad L_\alpha=3/4 .
$$
Indeed $T=3/4$, $1-T/v=5/8$ and
$L=(1+u T/(v-T))/(1-u T/(v-T))$ when both slopes are zero.

Fix a small interval $[-\tau,\tau]$ about zero. For all base and
slope values in sufficiently small fixed boxes the implicit function
theorem gives a stationary $t_*$ in $[-\tau/2,\tau/2]$. Work with
closed boxes small enough to have $L_\alpha>1/2$, bounded first
derivatives and bounded $L_{tt}$ on the full product. We may choose
small boxes in the position planes with pairwise disjoint horizontal
and vertical projections from each other and from the pivot arc,
by shifting $A_0$ slightly down and $B_0$ slightly up within that
neighborhood. Use one fixed such square for $A$, and a square of
side $c_0 z^{-2}$ about a fixed $B_*$ for $B$. Use slope intervals
$[-c_0,c_0]$ and $[-c_0 z^{-2},c_0 z^{-2}]$ respectively,
with a fixed sufficiently small $c_0>0$.

### Populating the boxes

Divide each position square into $D$ by $D$ equal open squares,
and also into $z$ by $z$ larger ones. Divide each slope interval
into $z$ equal intervals. These coarser position and slope divisions
give the desired degree-$O(z)$ partitions by plane products. In each
coarse position square assign the fine squares equally to the $z$
slope intervals. Denote the assigned midpoint slope by $a$ or $b$.

For a fine square of center $A'$ and assigned slope $a$ put
$$
 L_* = L_{x(t_*)}(A',B_*,a,0),
$$
using the stationary parameter of this tuple. Choose a common
$\varepsilon>0$ much smaller than the finest square widths.
Place two prototype points symmetrically around $A'$ with difference
$(\varepsilon/L_*)(1,a)$. In each fine second-plane square of
center $B'$ place two prototype points symmetrically around $B'$
with difference $\varepsilon(1,b)$. Replace each prototype point
by a packet of $m/2$ points in a sufficiently small open ball.
All cross-packet pairs within each square, in increasing order,
give the claimed balanced lists. Take the balls small enough to
keep the true ratio within $z^{-2}$ of $L_*$, slopes within
$z^{-2}$ of $a$ on the first side and within $o(z^{-3})$ of $b$
on the second side. These are strict achievable conditions.

For the pivots take $D$ equal intervals in $v-2\in[-\tau,\tau]$
and $D$ equal intervals in $u-(v-2)^2\in[-z^{-2},z^{-2}]$.
Put $m$ points in each of the $D^2$ open patches. Their division
lines and parabolas, together with the fine grids and sides of both
position squares, have a product of degree $O(D)$. The parabolas
miss the two squares for large $z$, as follows by shrinking the
original boxes. All populations therefore satisfy the claimed
planar capacity. Choose every point in its prescribed open set,
avoiding all previously forbidden lines and circles and avoiding
repeated first coordinates. General position follows.

### Witnesses

Take any selected pair in each plane. Write $a',b'$ for their true
slopes and use constant horizontal speeds. Keep the second motion
straight. At unit time $s\in[0,1]$ use first slope
$$
 a'+\frac{c_0}{4z}\cos(2\pi s).
$$
The mean is $a'$, giving the correct end height. The whole path
stays in its fine square by the size of $\varepsilon$ and the packet
radii. Both lifts remain in the assigned slope chambers.

Take pivots with $|v-2-t_*|\le c_1/\sqrt z$, where $c_1>0$
is fixed and small. There are $\gg n/\sqrt z$ such pivots by
counting full horizontal rows. At any time, the ratio function evaluated with first slope $a$,
current positions and actual second slope differs from its stationary
reference $L_*$ by at most
$$
 C(c_1^2/z+z^{-2}+\varepsilon).
$$
This uses Taylor's theorem in $t$, the choice of the pivot strip,
the size of the second box and its slopes, and the small first travel.
Choose $c_1$ sufficiently small and $\varepsilon\le z^{-3}$.
At times zero and $1/2$ the actual slope perturbations of opposite
sign then put the ratio function strictly on opposite sides of the
true ratio, since $L_\alpha>1/2$. This gives the claimed witnesses.
All estimates allow arbitrarily small further generic perturbations.

## Scope

This example addresses scalar overlap for a single balanced experiment
and necessary derivative tests. It does not force any genuine equalities
on the selected quadruples. It also does not rule out choosing another
partition, another clock assignment or a path with fewer witnesses.
A method aiming to refine the nested scale by using a universal
$O(n/z^{2/3})$ bound on the overlap in such products would already
fail this example. The source of the loss is the stationary value on
the pivot arc and the nonzero derivative in the first slope.
