# Quadratically many isolated bases at consecutive radii

Research diagnostic for [the excess bound](../exterior-tail.md).
This was developed after the emailed amendment. It concerns a
single signature, not the sum of excess counts.

**Claim.** For each $m\ge1$ there is a set of $2m^2+2$ points in
general position with pivots $x,y$ and $m^2$ disjoint bases $ab$.
All the bases give the same ordered pair $R(xab)=R$, $R(yab)=S$
of distinct radii. These two radii are consecutive in the list of
**all** distinct triangle radii in the set. The pivot distance can
be made arbitrarily small at fixed $R$. There are $m$ nonsingular
conics $C_i$ covering the endpoints, with one base $(a_{ij},b_{ij})$
on each ordered product $C_i\times C_j$. Each is isolated in the
corresponding product at its prescribed levels. Uniqueness is
only asserted in the local chart used below.

It follows that proximity of the pivots and even consecutive ranks
cannot give a subquadratic bound in $m$ on the number of isolated
bases per signature. This leaves open a smaller cutoff in a bound
allowing an aggregate excess.

## 1. A chart at coinciding pivots

Write $x=(0,0)$, $y_t=(t,0)$ and $G_t(a,b)=4R(y_t ab)^2$.
Use the analytic map
$$
   F_t(a,b)=\left(G_0(a,b),\frac{G_t(a,b)-G_0(a,b)}t\right)
$$
near $a_*=(1,1)$, $b_*=(1,2)$, extending at $t=0$ by the derivative.
Indeed for $a=(u,v)$ and $b=(p,q)$,
$$
 G_t=\frac{((u-p)^2+(v-q)^2)((u-t)^2+v^2)((p-t)^2+q^2)}
             {((u-t)q-(p-t)v)^2}.
$$
At this base $F_0=(10,6)$, and the partial Jacobian matrices are
$$
 A=\begin{pmatrix}-30&10\\-58&16\end{pmatrix},\qquad
 B=\begin{pmatrix}24&8\\32&8\end{pmatrix}
$$
with determinants $100,-64$. Thus the level
$F_t(a,b)=F_t(a_*,b_*)$ is locally a graph $b=\phi_t(a)$,
a diffeomorphism between neighborhoods. Take the domain of $a$
to be a small connected ball, disjoint from the range for $b$.

The parabola $C$ given by $X=1+(Y-1)(Y-2)$ passes through
both specified points. Its tangent vectors there are
$(-1,1),(1,1)$. Their images under $A,B$ respectively have
determinant $-768$. For conics $C_i$ given by sufficiently
small independent perturbations of the coefficients of $C$,
the implicit function theorem therefore gives one local solution
on each $C_i\times C_j$, including $i=j$. They depend analytically
on the coefficients and $t$. All solutions are transverse.
Shrink the perturbations so that the projective conics are
nonsingular. For $t\ne0$ the two coordinates of $F_t$ amount to
an invertible linear change of the two squared diameter levels.

## 2. Freedom to vary up to four bases

Work for now at $t=0$. First make all $a_{ij}$ distinct and all
$b_{ij}$ distinct. Add an infinitesimal quadratic perturbation
$H_i$ to the equation of the $i$-th copy of $C$. Its values at
$a_*,b_*$ can be specified independently. Choose pairwise distinct
values in each of the two lists. On the graph $b=\phi_0(a)$,
the two linearized conic equations for the velocity of $a_{ij}$
have the same invertible matrix for all $i,j$ by transversality,
with right side $(-H_i(a_*),-H_j(b_*))$. Hence all these
velocities are distinct. Invertibility of $D\phi_0$ gives the same
conclusion for the other endpoints. A small nonzero perturbation
gives the desired distinctness, an open condition.

For any collection of at most four distinct ordered index pairs,
the map of conic coefficients to the corresponding first endpoints
has surjective differential at such configurations. Each conic
occurs at most five times among all the endpoints specified by
these pairs, since only its own diagonal pair uses it twice.
The values of a quadratic perturbation at up to five distinct
points of the conic can be prescribed arbitrarily. To isolate
one point, use a product of at most two lines covering the other
points and avoiding that point, possible since no three points
of a nonsingular conic are collinear. This realizes arbitrary
right sides in the linearized equations, whose two-by-two blocks
are still invertible. This proves the assertion. It gives local
independent variation of these bases anywhere in a sufficiently
small open set of coefficients after the first perturbation.

## 3. General position and the gap in the radius list

At $t=0$ use just one copy of the pivot $x$. We can impose general
position and exclude $4R^2=10$ for every triangle other than
$x a_{ij}b_{ij}$. Each test involves at most four bases. If one
of them contributes just one endpoint, that point varies in an
open set independently of the others by §2 and the local
diffeomorphism. A line, circle, or the two circles through two
fixed points at a prescribed radius can be avoided. We first
exclude collinearities, then use the circle tests. A full base
with $x$ is already noncollinear.

The remaining concyclicity test concerns **two complete bases**.
It is an analytic determinant in their two freely variable first
endpoints, with rows $(1,X,Y,X^2+Y^2)$. It does not vanish
identically. Use $a_*,b_*$ and displace the second first endpoint
by $\epsilon(1,0)$ from $a_*$. Its partner has velocity
$-B^{-1}A(1,0)^t=(7/2,-27/4)^t$. Subtracting the first two
rows from the last two gives determinant
$(27/4)\epsilon^2+O(\epsilon^3)$. By analyticity on the connected
product, the zero set has no interior. The submersion in §2
therefore lets us avoid this test too.

For triangles involving both pivots and a moving endpoint
$z=(U,V)$, the limiting squared diameter as $t\to0$ is
$(U^2+V^2)^2/V^2$. The values at the seed endpoints are
$4$ and $25/4$, separated from $10$. All endpoints stay above
the horizontal axis. Also impose distinct values of
$(U^2+V^2)/V$ at all endpoints at $t=0$. Within a base this holds
by proximity to the seed, and across different bases by the
same independent variation. All the exclusions used are finite
in number and hold on open dense subsets of the coefficient
neighborhood.

Fix the resulting coefficients and let $t>0$ be sufficiently
small. The conditions with at most one pivot persist, and
$xy_t z$ is noncollinear. Concyclicity with both pivots would
require equality of $(U^2+V^2-tU)/V$ at two endpoints, impossible
by continuity. The designated levels are now $10$ and
$10+6t+O(t^2)$. Every other squared diameter has a limit different
from $10$, including the cases with both pivots. There are only
finitely many of them. The two levels are therefore consecutive,
which proves the claim.

The [exact calculations](../experiments/curve_pivots.py) verify
the seed and the determinant coefficient. The existence argument
uses open sets and does not rely on numerical tolerances.
