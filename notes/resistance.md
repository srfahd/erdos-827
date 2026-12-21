# A reduction to paths crossing many chambers

**Research notes, 21 December 2026.** This is a follow-up calculation
to [Rich comparisons](../pivots.md), denoted by R, using
[Nested partitions](../nested.md), denoted by N. It is not part
of the manuscript submitted as mjwfs3. The unrestricted exponent
is unchanged.

## Statement

Assume R (2) with fixed $0<\eta\le10^{-4}$. Use the construction of
R §2. Choose all endpoint tolerances there to guarantee the strict
derivative band $|G_0(x)|<\epsilon\|G_0\|$ for at least one time on
each allowed path with a signed equality. This is possible by N §3
with half the error tolerance. For each nonoverlapping matched
quadruple use the original orientation of its endpoint motions.
A label $i$ of R §3 ends at effective scale $H_i=P'2^{-u}$, with
pivot list $L_i$. Call the label large when $H_i\ge S n^{-5\eta}$.
Set

$$
 h=\lceil n^{76\eta}\rceil,\qquad K=h^{1/34}.
$$

For every large label fix **one** second polynomial of degree
$O(h)$ in the seven position, slope and speed-ratio variables
of N §3. It must be nonzero and every open chamber in $\rho>0$
must meet the walls of at most $O(|L_i|/h)$ pivots of $L_i$.
Here $\rho$ in the chamber condition is the positive clock ratio
of N, distinct from the richness exponent $\rho$ of R. Use the
product of the derivative band and orientation walls as in R §2.
Such polynomials exist by N §3. Use uniform absolute constants.

Then there are at least $n^{\omega+\eta}$ distinct matched sextics
with representatives satisfying R (5), each with some positive
terminal outcome at a large label. For **every** large label of
such an outcome, no admissible simultaneous motion has its
seven-dimensional path covered by the closures of at most $K$
open chambers of the second polynomial for that label. Take
closures relative to the positive speed domain. The representatives
can depend on the chosen cuts.

Admissibility here only requires the motion conditions of N §3,
with the fixed orientation, rectangle, endpoint tolerances and
horizontal intervals, positive continuous clocks and continuously
differentiable graphs. The horizontal separation and first
horizontal travel must both be at least $\Delta/2$. Such motions
include the straight interpolations on the copies. They need
not be any of the paths chosen by the trees.

## Why a short cover gives few incidences

First omit horizontally overlapping quadruples as in R §2. Their
cost $\lesssim B_0D^{-25/27}$ is negligible here. Choose one
offending outcome and one offending motion per
quadruple admitting any such cover at a large label. Keep a
cover of at most $K$ closures and discard unused members.
The list $L_i$ already misses at most $30J$ comparison pivots
by R §2. Each chamber in this cover gives a list of the pivots
of $L_i$ whose wall meets its **interior**.

A signed equality gives a strict band witness. It lies in one
of the closures. By continuity some interior point of that
chamber is also in the strict band. If the pivot is absent
from that chamber's list then the whole chamber is inside
the band and its closure is inside the closed band. Evaluate
at any one point of the path in that closure. There the
derivative polynomial is nonzero of degree at most five,
so at most 30 pivots of the given sextic can be missed for
that chamber by the choice of $\epsilon$ in N §3.

For opposite signs take the inverse images in time of all
the chosen closures. They form a finite closed cover of
$[0,1]$ by nonempty sets. Its intersection graph is connected,
as otherwise two disjoint closed sets would separate the
interval. Fix a spanning tree and a common time for each tree
edge. A pivot in $L_i$ absent from all chamber lists has a strict
orientation sign in each chamber. By continuity those signs
hold weakly on the closures. Both signs occur by the strict
signs at the two ends of the motion. Along a tree edge with
different signs the pivot is collinear with the moving base
at the chosen common time. This costs at most two pivots
per edge by the separation of the two endpoints and general
position. Thus the loss over the entire cover is $O(J+K)$
per quadruple, at cost $\lesssim W(J+K)=o(n^3)$ overall.

## Bounds at the two scales

Up to factors $n^{o(1)}$, there are at most $H^7$ first labels
at a dyadic scale $H\le H_i<2H$. Indeed the number of schedules
is at most $(O(\log n))^{O(J)}=n^{o(1)}$. There are at most
$(Hh)^7 n^{o(1)}$ pairs of first labels and second chambers.
Each second list has size at most $n^{1+o(1)}/(Hh)$. Assign
each offending quadruple to every chamber of its chosen cover,
giving at most $WK n^{o(1)}$ assignments. Within a label and
chamber each quadruple is used at most once, so bounded
multiplicity of the sextics applies. As in R §2, pad each
curve count to at least $WK/(Hh)^7$. This is larger than
$n^{1.90}$ since $Hh\ll n^{d/3+76\eta}$. The upper weights
are below $n^{2.8}$ and the pivot bounds are above $n^{0.88}$
and below $n^{1.02}$. Thus N (3) and Hölder give total cost,
up to factors $n^{o(1)}$, at most

$$
 (n/(Hh))^{4/9} (WK)^{17/18}(Hh)^{7/18}
 = B_0 (S/(Hh))^{1/18} K^{17/18}
 \ll B_0 n^{-33\eta/18}.
$$

This is $o(n^{3+2\eta})$ even after summing the scales, since
$33/18>205/54-2$.

For quadruples having only small labels count the original
fractional weights. For each fixed schedule of stops and losses
with effective scale $H$, their total mass is at most
$W n^{o(1)}\min(2^{-u},P'/S)\le W n^{o(1)}(H/S)^{1/2}$.
Use N (3) on the first lists with padding
$W(H/S)^{1/2}/H^7\ge W/S^7$. As before the incidence cost
up to factors $n^{o(1)}$ is at most

$$
 n^{4/9} W^{17/18} H^{-1/18}(H/S)^{17/36}
 = B_0(H/S)^{5/12}\le B_0 n^{-25\eta/12}.
$$

All terminal weights for each such quadruple sum to one.
The exceptions again cost $\lesssim JW$. Since
$25/12>205/54-2$, this also costs $o(n^{3+2\eta})$ with a
fixed power saving for fixed $\eta$. The exclusions and
sublist argument of R §3 leave the stated number of distinct
sextics. If using the exclusion set $Y$ there, the estimates
here count all pivots and hence apply also after that deletion.

## Consequence for straight paths

For each retained representative, one may perturb the endpoints
of a straight interpolation arbitrarily little within the
tolerances and one-sided horizontal intervals. Choose the
perturbation so the second polynomial is nonzero at the midpoint.
This is possible since the four midpoint coordinates, two slopes
and positive ratio of the two horizontal travels vary over an
open set, by using the first horizontal travel as an eighth
parameter. There are finitely many relevant polynomials. On
the segment the lift coordinates are affine in time, so each
such polynomial must have at least $\lfloor K\rfloor$ distinct
roots in the open interval. Indeed $j$ roots give a cover by
at most $j+1$ chamber closures. This lower bound does not
contradict the degree $O(h)$.

**Remaining issue.** Construct at least one family of the
second cuts admitting short covers for enough comparisons.
A crossing estimate for independently chosen pairs of motion
chambers cannot be used directly, because conditioning on
the first label has already correlated the two endpoint pairs.
