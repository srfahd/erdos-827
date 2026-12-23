# Reconstruction up to the curve threshold

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $P$ consist of $n$ real plane points, no three collinear and no
four concyclic. Let $\alpha$ be its maximum size of a rainbow subset,
one whose triangles have pairwise distinct circumradii. Use the
notation of [global recovery](global-pivots.md). A tie is a pair of
distinct triangles of equal circumradius. Each certificate specifies
the triangles in its ties, with known and unknown points labelled.
Compute squared circumdiameters $F$ by the rational formula in
[two-pivot energy](two-pivot-energy.md) with the bilinear metric,
then clear denominators.

**Theorem.** Fix $1/3<g<47/140$. One sample of
$O_g(\alpha(1+\log^+(n/\alpha^{1/g})))$ points suffices to recover
all but $O_g(\alpha^{1/g})$ points. Every recovered point has one of
the following certificates with **unique solution over $\mathbb C$**.

* Three ties in one unknown point on at most 15 distinct inputs.
* Seven ties using two sides $XA_1,XA_2$ with three unknown points
  and at most 28 distinct inputs. Here we impose nonvanishings
  specified below. All three points are recovered jointly.

Inputs are points of the sample and exclude the unknowns of their
own certificate. There are no prescribed numerical radii.
The coordinates are rational over the inputs of that certificate
by the automorphism argument of [global recovery](global-pivots.md).
Taking $1/g=140/47+\epsilon$ for small fixed $\epsilon>0$ lowers
the power in the exceptional set below three.
This is a structural reduction for [Erdős 827](https://www.erdosproblems.com/827).
The general bound on the size of the recovered class is open.

## One step

Work in one round on $H$, $|H|=m>C_g\alpha^{1/g}$, and write
$L=m/\alpha\ge m^{1-g}$. Seek a constant fraction of $H$ recoverable
from a common sample of size $O_g(\alpha)$. Remove the recovered
vertices and iterate with the original $\alpha$. Within a round keep
the rules for discarding triangles fixed on $H$. In arguments selecting
vertices one by one, shrink a current set $B$ and keep each vertex's
original tests. Stop the round as soon as a small constant fraction
has been selected. Otherwise $|B|\gg m$ throughout, including after
the constant-factor initial restrictions and Markov deletion below.

## Sampling principle

At a point $x$, a list of $W$ usable tests with $f$ distinct free
vertices per test suffices at rate $K/L$ if the number using any
$j$ prescribed free vertices is $O_g(W/L^j)$, $1\le j\le f$.
Use the variance proof of [global recovery §4](global-pivots.md#4-finding-disjoint-inputs-using-one-sample) with fresh common
samples for a bounded number of steps. A constant fraction of a
list may be retained adaptively after prior steps. Previously used
free vertices and a bounded number of forbidden vertices cost $o(W)$
by the $j=1$ bound. Failure probabilities can be made arbitrarily
small by the constant $K$, then use Markov on failures and sample size.
For one unknown planar point, if each false point satisfies $o(W)$
tests, three cuts suffice by the same component argument. The
anticipated lists and any auxiliary choices below are made using the
actual configuration. Their construction need not be recovered from
the sample.

## Four-point conflicts

The hyperbolas of [four-conflicts §§1–3](../four-conflicts.md) with more than $10\sqrt m$
points have population sum at most $25m/24$ and hence count at most
$25\sqrt m/240$. Remove all points on at least two such hyperbolas,
at cost at most four times the number of pairs of hyperbolas. On
each remaining support retain its more populous branch. This leaves
$\gg m$ vertices. No four-point tie lies on one such retained
branch. In the $xy=1$ formula of [hyperbola §1](../hyperbola.md) equality with a shared
side forces the two other parameters to have equal squares, or
the product of the four squared parameters to be one. On one branch
the former gives identical points and the latter gives concyclicity.

Call a triangle here clean if it is not on a hyperbola richer than
$10\sqrt m$. In a four-point tie at least one of the two triangles
is clean, since two different rich supports cannot share a retained
vertex. Charge to the unshared vertex $x$ of a clean triangle.
Discard ties whose opposite-pair hyperbola has population
$u>m^{3/10}$. Those above $10\sqrt m$ are already absent, and the
others cost $O(m^{14/5})$ by the dyadic bound
$O((m^4/u^7)u^3)$ of four-conflicts §3. Degenerate levels have at
most four points.

For $W\ge c m^3/\alpha^3=cL^3$ ties charged to $x$ use
$F_X(a,b)=F_y(a,b)$ on the three other points. A false $X'$ passes
$O(m^{3/2})$ tests. Indeed by two-pivot-energy §4 the possible $ab$
come from disjoint hyperbola levels opposite $x,X'$ of population
at most $10\sqrt m$ by cleanliness, plus $O(m)$ exceptional bases
including zero determinants. Each $ab$ allows at most two $y$.
The overlap bounds are $O(m^{13/10}),O(m^{3/10}),O(1)$. A fixed $y$
uses disjoint levels of size at most $m^{3/10}$, a fixed shared
vertex leaves $O(m)$ possibilities, and $y$ and one shared vertex
specify the hyperbola. Thus sampling applies. Unless enough vertices
have been selected, remove those meeting this threshold and continue.
The remaining four-point conflicts cost at most
$c m L^3+O(m^{14/5})$, where $c$ may be taken arbitrarily small.

## Rules for larger conflicts

For five and six vertices redefine cleanliness. A dirty triangle
lies on a real absolutely irreducible noncircular nonlinear curve of
degree at most six with more than $10\sqrt m$ points of $H$.
There are $O(\sqrt m)$ such curves and their populations sum to
$O(m)$ by Bézout and Cauchy. A nonreal component with a real arc
has a real representative. Components without real arcs have only
boundedly many real points. The pinned and ordinary squared norms
of all dirty triangle counts are respectively
$O(m^{7/2})$ and $O_\eta(m^{121/28+\eta})$, by [pivot lists](pivot-lists.md),
[the threshold on curves](../curve-threshold.md) and the triangle inequality. These are
$o(mL^4)$ and $o(mL^5)$ for small enough $\eta$, since
$6-5(47/140)=121/28$. Mixed comparisons are included by the
inequality $(a+b)^2\le2a^2+2b^2$ on the two count vectors.

Let $d_z$ denote the pinned squared norm for clean triangles through
$z$, on the indicated current set. Initially points with
$d_z\ge m^{14/5}$ admit the three diagonal cuts of global-pivots §3,
since $14/5>8/3$, using two-pivot-energy. This assertion for *small*
$\alpha$ requires one adjustment. The case $\alpha\le c_0 m^{1/3}$
for sufficiently small absolute $c_0$ is already covered in one step by global-pivots with the same sample
size. Hereafter take $\alpha>c_0m^{1/3}$ so $L=O(m^{2/3})$.
This ensures that all diagonal overlap bounds fit. If few such
vertices are found, remove them before continuing.

## A two-side certificate

First exclude $O(\sqrt m)$ vertices $x$ from the current set.
For each rich curve $\Gamma$ used in the dirty rule discard those
exceptional for either isotropic projection as in curve-threshold §1.
For all other points $p$ both sections $z=z_p$ and $w=w_p$ of each
$\Gamma$ have at least two distinct affine points. Here
$(z,w)=(p_1+ip_2,p_1-ip_2)$, each coordinate injective on real points.

**Claim.** For fixed such $x$ and any $X'\ne x$ in the complex
plane, outside $O(\sqrt m)$ exceptions $a\in H\setminus\{x\}$,
uniformly for every $A'$ with $Q(X'-A')\ne0$, only $O(\sqrt m)$
real input pivots $b$ with $xab$ clean can satisfy
$$
                     F_b(x,a)=F_b(X',A')
$$
after clearing. Here $Q$ is bilinear squared length and $F$ denotes
the squared circumdiameter as in global-pivots.

Exclude $a=X'$. The comparison polynomial in $b$ is nonzero of
degree at most six. Equality as rational functions would identify
the nonisotropic pole line and its intersections with the isotropic
zero lines, hence the unordered base. It suffices to show that any
rich component $\Gamma$ of this polynomial contains both $x,a$.

For each $\Gamma$ exclude the exceptional projection values for $a$.
Let $T$ consist of $X'$ and all points of $\Gamma$ in the two
sections of $x$. Exclude $a$ if any point of either section of $a$
on $\Gamma$ shares any coordinate with a point of $T$. This costs
$O(1)$ per curve by Bézout with the coordinate lines and real
injectivity. Now assume identity on $\Gamma$. Every point of the
two sections of $a$ other than $a$ misses the line $xa$, so is
a true zero on the left. By clearing, it shares a coordinate with
$A'$ since $X'$ is excluded.

* If $a\notin\Gamma$, two distinct points above $z_a$ force
  $z_{A'}=z_a$, and likewise $w_{A'}=w_a$. Hence $A'=a$.
  Now (9) in two-pivot-energy §4 applies algebraically to $a$ and
  generic $b\in\Gamma$ with pivots $x,X'$. Indeed the factors at
  $a$ are nonzero by $Q(a-x)Q(a-X')\ne0$, and generic $b$ avoids
  all forbidden lines. One of the two cleared levels through $a$
  contains $\Gamma$ by irreducibility. They are nonzero quadratics
  or lower, hence $\Gamma$ must contain $a$, a contradiction.
* If $a\in\Gamma$ but $x\notin\Gamma$, choose one residual point
  in each section of $a$. They have distinct $z$ and distinct $w$,
  so both coordinates of $A'$ are used to cover them. Neither can
  cover any point in the two sections of $x$ by construction of
  $T$. These sections again consist of true zeros, forcing $X'=x$.

This proves the claim, since all other components have $O(\sqrt m)$
real inputs each and a rich one containing $x,a$ gives no clean
triangle.

Suppose more than $C_*\sqrt m$ sides $xa$ each have a list of
$W_e\gg L^f$ tests $F_b(X,A)=r$ meeting the sampling conditions,
where $r$ is given by the sampled triangle on the other side.
In the five-point case $f=3$ and the other triangle is $bcd$.
In the six-point case $f=4$ and it is $cde$ disjoint from $xab$.
All true triangles are clean. Four disjoint tests on one such side
give boundedly many ordered complex candidates $(X,A)$ by
[four seeds §1](four-seeds.md#1-two-tests-for-recovering-a-pair), imposing its nonzero side squares, triple and
four-point determinants on the six points consisting of that side
and the four known pivots. We can make these choices so that $X=x$
forces $A=a$ as well. In fact for any $A'\ne a$ with $Q(x-A')\ne0$
there are only $O(\sqrt m)$ eligible $b$ with
$F_b(x,a)=F_b(x,A')$ after clearing. The line $xA'$ has at most
two real inputs. Outside that line (9) in [two-pivot energy §4](two-pivot-energy.md#4-one-changed-pivot-and-a-list-of-levels)
with pivots $a,A'$ and base $xb$ puts $b$ on one of two levels
through $x$. A rich rectangular hyperbola would contain $a,x,b$,
contrary to cleanliness. Each $b$ has at most $O(m)$ partners for
$f=3$ and $O(m^2)$ for $f=4$ by the two-circle rule. These costs
$O(m^{3/2})$ and $O(m^{5/2})$ are $o(L^f)$ in the respective cases.
Use the first three choices to cut down the $A$-plane at $X=x$
on the open $Q(x-A)\ne0$, keeping $a$, then take a fourth disjoint
test. The finite-list conclusion for varying $X$ holds for any
four such disjoint tests.

For every false $X'$ in this projection
avoid the exceptional $a$ in the claim. With $C_*$ large there is a
second side $xa_2$ avoiding all these exclusions and previous inputs
and distinct from the first. For fixed false $X'$ and arbitrary
$A_2'$ with $Q(X'-A_2')\ne0$, at most $O(m^{3/2})$ or $O(m^{5/2})$
of its tests hold, by the claim times the $O(m)$ or $O(m^2)$
partners of each pivot. This is $o(L^f)$ in either case. Three cuts
in the $A_2'$ plane kill all false projections simultaneously, using
the bounded component argument on the open $Q(X'-A_2')\ne0$.
At the same time cut down the plane for $X=x$ to $A_2=a_2$ by
the preceding fixed-$x$ argument. At each step choose one false
representative of each component that has a false point, in each
of boundedly many planes. Their union excludes only $o(W_e)$
tests. Dimension drops on every such component, so three steps
suffice. Require $Q(X-A_2)\ne0$ on this side and avoid the first
unknown side's other endpoint as a sampled input. True solutions
persist. This gives joint recovery on at most $7f$ known points.

## Five-point ties

Count clean pairs $xab,bcd$ sharing exactly $b$. Discard comparisons
whose two bases $xa,cd$ admit more than $m^{3/5}$ true pivots on
$H$, at total cost $O(m^3)$. For fixed first base, such a comparison
must have at least half its pivots on rich components. For each such
component only $O(1)$ second bases represent the same function on
it by [proper factors §4](../proper-factors.md#4-counting-the-comparisons),
even for endpoints off the curve. The populations sum to $O(m)$.

Let $F$ be the remaining tie count. While $F\ge c m L^4$, let $W_x$
count ties with $x$ unshared. Draw an arrow $x\to c$ if more than
$W_x/L$ use $c$ as opposite unshared vertex. Outdegree is at most
$2L$. A tie blocked at all four unshared vertices (each has such an
outgoing arrow across this tie) has two vertex-disjoint arrows
since a bipartite graph of matching number one is a star. Hence
$O(m^2 L^2)$ possible blocked base quadruples. These give $o(mL^4)$
ties by [the harmonic estimate (2)](../harmonic-threshold.md), as absolutely irreducible sextics
have bounded multiplicity by singular endpoints and
$m^{280/761+o(1)}(m^2L^2)^{726/761}=o(mL^4)$. Other cases use
[proper factors §4](../proper-factors.md#4-counting-the-comparisons) with $M=m$, retaining $O(m^2L^2)$ for conjugate
intersections by the actual quadruple count, all others $O(m^{7/2})$.

Since $\sum W_x=4F$, some $x$ has $W\gg F/m$ ties unblocked at $x$
and $W\gg W_x$. Retain these. Mark sides $e=xa$ with $W_e\ge W/L$.
Each marked side has $f=3$ overlaps $O(m),O(m^{3/5}),O(1)$, by the
pivot cutoff for fixed $c,d$ and two circles otherwise.
If more than $C_*\sqrt m$ marked sides, use two-side recovery.
Otherwise drop all marked sides at cost $O(m^{5/2})=o(W)$.
Single-$X$ tests with $f=4$ have overlaps bounded by constant times
$W/L,m,m^{3/5},1$. Indeed $a$ uses lack of marking, $c,d$ lack of
arrows, fixed $b$ costs $\sqrt{2m d_b}=O(m^{19/10})=o(L^3)$
by Cauchy along $xb$. Choose $b$ first when two points unspecified.
When only $b$ missing use the cutoff. False $X'$ passes $O(m^{5/2})$
by the clean hyperbola count times $O(m)$ partners. Three cuts work.

Select and remove $x$, recalculating on the new set. Unless enough
selected, remaining clean pinned squared norm is $O(cmL^4)+O(m^3)$,
including four-point ties and diagonal. Discard a small fixed fraction
at most by Markov so every $d_z=O(L^4)$, persistent under restriction.

## High labels and six points

Recompute before every selection. If clean labels of multiplicity
at least $L^3$ cover $\ge c m L^2$ triangles, take at most
$\lceil cm/L\rceil=O(\alpha)$ such labels reaching this target. Some $x$ has
$\gg L^2$ bases on them. False $X'$ passes only $O(m^{9/8}\sqrt\alpha)
=o(L^2)$ by global-pivots §2 and Cauchy on the label list. Three
cuts work. Sample a base first, with overlaps $O(\alpha),O(1)$,
then a disjoint triangle for its true label using a fresh sample,
with at least $L^3$ options before exclusions and overlaps $O(m),O(1),O(1)$.
Forbid $x$ and all earlier inputs, leaving at least $L^3-O(m)$ options. This avoids the large overlap
of opposite triangles for a fixed base.

Otherwise omit these high triangles. The energy $E$ on low clean
triangles is $\gg mL^5$ by deletion at probability $C/L$. Choose
$C$ to expect at least $2\alpha$ sampled vertices, then $c$ tiny.
High triangles directly cost $c C^3\alpha$, four and five ties
$O(c(C^4+C^5)\alpha)+o(\alpha)$ including dirty by norm bounds,
six ties at most $2(E+o(mL^5))(C/L)^6$.

Some $x$ has $W\gg E/m$ disjoint low clean ties $xab,cde$, since
shared vertices cost $O(m^4)$. Count each tie towards both sides $xa,xb$ of its first
triangle through $x$, marking a side $e$ at $W_e\ge W/L$ again.
Side tests with $f=4$ have overlaps $O(L^3),O(m),O(1),O(1)$
by low labels for fixed $b$, Cauchy giving $\sqrt{2m d_c}$ for fixed
$c$, then two circles. Use two-side recovery if many marked sides.
Else drop them at total cost $O(\sqrt m\sqrt{mE})=o(W)$ by Cauchy
along $xa$. Single-$X$ tests with $f=5$ have overlaps
$O(W/L),O(L^3),O(m),O(1),O(1)$. First uses unmarked sides or
$\sqrt{d_x d_c}$, second uses the low cutoff or
$\sqrt{2m d_x},\sqrt{2m d_c}$. False points pass
$O(m^{9/8}\sqrt E)=o(W)$ by global-pivots §2. Remove and repeat.

## Iteration and limit

Use the successive samples of the sampling principle on the lists
recorded in this round. With positive probability their union has
size $O_g(\alpha)$ and certifies a fixed positive proportion of $H$.
Remove the certified vertices. In at most
$O_g(1+\log^+(n/\alpha^{1/g}))$ rounds we reach the claimed exception
count. For small $\alpha$ the bounded initial sizes may be absorbed
into the constant. As in global recovery, the first step alone
reduces an upper bound $O_g(k^{1/g})$ to sets in which every vertex
outside a specified sample of $O_g(k)$ points has one of the
certificates. Include all auxiliary points of successful two-side
certificates when forming this set. They are themselves recovered
by those certificates. We do not have this upper bound.
The dirty triangle estimate loses its slack at $g=47/140$.
