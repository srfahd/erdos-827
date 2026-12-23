# A moving pair of bases with unequal lengths

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Fix pairs of pivots $(x_i,y_i)$ in the plane and let the four
endpoints of two disjoint bases $e,f$ vary. We ask about the
solutions in eight real coordinates of
$$
                 R(x_i e)=R(y_i f),\qquad 1\le i\le m.         \tag{1}
$$
The common radius in each comparison is free to change. These
are equations of the type occurring with two marked positions
in [marked rank, §4](marked-rank.md#4-cancelling-the-marked-vertices).

**Proposition.** For every $m\ge1$ there are $2m$ distinct fixed
pivots and a nonconstant one-parameter family of solutions such
that throughout an open interval the $2m+4$ points satisfy all of
the following.

* No three are collinear and no four are concyclic.
* All pairwise distances are distinct. In particular the two
  bases have unequal lengths.
* Among all unordered triangles the only circumradius repetitions
  are the $m$ prescribed pairs, with distinct radii for different
  pairs. None of the compared triangles is right.

The family contains infinitely many rational configurations.
For $m\ge11$ the Jacobian of the squared equations in the eight
endpoint coordinates has rank seven throughout the interval.
In particular the local fiber has dimension exactly one there.

The pivots in this example lie on two ellipses, as allowed by
[the two-base recovery theorem](two-mark-fiber.md). This shows
why general position and the number of equations alone cannot
guarantee a finite list, even after excluding equal base lengths.
The construction has only $m$ pairs of equal-radius triangles
and gives no example of extremal energy.

## 1. Two ellipses

Use a separate fixed orthonormal frame for each base. In the
first put the endpoints at $(\pm\sqrt u,0)$ and in the second
at $(\pm\sqrt{2u-1},0)$, for $u$ near 25. Choose the paired
pivots in their respective frames as
$$
            x_i=(X_i,Y_i),\qquad y_i=(X_i,2Y_i),\qquad
            X_i^2+2Y_i^2=1,\quad Y_i>0 .
$$
For a base $(\pm\sqrt u,0)$ the squared circumdiameter at
$(X,Y)$ is
$$
     F(u,X,Y)=\frac{((X-\sqrt u)^2+Y^2)((X+\sqrt u)^2+Y^2)}{Y^2}
             =4X^2+\frac{(u+Y^2-X^2)^2}{Y^2}.
$$
The ellipse identity gives
$$
         (2u-1)+4Y^2-X^2=2(u+Y^2-X^2),
$$
hence $F(2u-1,X,2Y)=F(u,X,Y)$ identically in $u$.
This proves all the equalities for any fixed relative placement
of the frames. At $u=25$ the half-lengths are 5 and 7. A
right angle at an endpoint would require $X=\pm5$ or $\pm7$.
One at a pivot would require $X^2+Y^2=25$ or $X^2+4Y^2=49$.
All are impossible.

## 2. Avoiding unintended coincidences in each frame

Work first at $u=25$. Allow the parameters $t_i$ to vary
independently in $(0,1/3)$, using
$$
                X(t)=\frac{1-2t^2}{1+2t^2},\qquad
                Y(t)=\frac{2t}{1+2t^2}.
$$
We will avoid finitely many proper polynomial conditions on the
tuple. A common rational choice exists by density, since the
complement contains a nonempty open set. Call a side or triangle
pure if all its vertices are in one frame.

General position can be imposed within both frames. For
example, after any previous choices in general position, one
new parameter must avoid only finitely many values for each
frame. The moving point lies on a noncircular ellipse, so each
previous point, line through two previous points or circle
through three previous points excludes only finitely many
values. Start with the two endpoints in each frame. This also
proves that the individual degeneracy conditions are proper.

**Pure distances.** Compare two distinct sides by the sets
of pivot indices they use. For different sets, vary a parameter
occurring on only one side. Distance from a fixed point is
nonconstant on an ellipse arc. When both sets are empty the
lengths are 10 and 14. For one common index, the two endpoint
distances in each frame differ since $X>0$. Both distances in
the first frame are less than 6 and both in the second exceed
6. Indeed $X^2+Y^2<1$ and $0<X<1$. For the same two indices
in different frames, the squared lengths differ by
$3(Y_i-Y_j)^2$, nonzero for distinct parameters on this arc.

**Pure circumradii.** If the pivot index sets differ, varying
one parameter again separates the values. A fixed side and
radius allow at most two circles, neither containing an ellipse
arc. For the same singleton index the only two possibilities
are the prescribed pair.

With the same two indices, the possibilities are those two
pivots with either endpoint, in either frame. To check that
the four squared circumdiameters are distinct as rational
functions, evaluate at parameters $1/2,1/4$. In order of
endpoints $-5,5,-7,7$ they are
$$
              \frac{8840}{81},\quad \frac{14600}{81},\quad
              \frac{1241000}{13689},\quad\frac{10400}{81}.
$$
With the same three indices the only comparison is between
the two frames. At parameters $1/2,1/4,0$ their squared
circumdiameters are $200/81$ and $680/81$. All triangles used
in these evaluations are noncollinear. Evaluation outside the
open parameter box suffices to show a rational identity fails.

Thus every unwanted pure equality is a proper condition after
clearing denominators. In particular different prescribed
pairs have different radii.

## 3. Placing the two frames together

Write $a_i$ for all the points of the first frame, including
its endpoints, and $b_j$ for those of the second, after any
fixed rational rotation. Translate the second frame by $v$.
We again have only finitely many proper conditions to avoid.

Coincident points, collinear triples and concyclic quadruples
with just one point from one of the frames exclude points,
lines and circles in the translation plane. For two points
from each frame, consider the two segments. If they are
nonparallel, translate the second line through one endpoint
of the first, avoiding coincidences. This gives exactly three
collinear points, so the four-point circle determinant is
nonzero. Indeed no circle or line contains all four. For
parallel segments, translate so that their supporting lines
are distinct and their perpendicular bisectors are distinct.
Again the determinant is nonzero. These test placements show
each circle condition is proper.

The offsets $p_{ij}=a_i-b_j$ are all distinct. A collision
between two different offsets would give equal pure lengths.
Mixed squared distances are $|v-p_{ij}|^2$, hence nonconstant
and distinct as polynomials in $v$.

For a mixed triangle the squared circumdiameter as a function
of $v$ is that of a moving pivot $v$ and a fixed base of offsets.
For $a_i,a_k,b_j+v$ the base is $p_{ij},p_{kj}$ by translation.
For $a_i,b_j+v,b_l+v$ it is $p_{ij},p_{il}$ by the isometry
$z\mapsto v+a_i-z$. The unordered offset pair determines the
triangle since it shares either the first or the second index.
For any base $p,q$ the rational function is
$$
      \frac{|p-q|^2\,|v-p|^2\,|v-q|^2}{\det(v-p,v-q)^2}.
$$
Each of the two squared norms depending on $v$ is an irreducible
real quadratic polynomial with its unique real zero at the
corresponding offset. Neither divides the denominator, a
constant times the square of a real affine linear polynomial.
Thus the function is nonconstant and its reduced numerator
determines the base by unique factorization. It can agree
identically neither with a pure value nor with the function
of any other mixed triangle.

Choose $v$ rational outside all the exceptional sets. This
proves every required inequality at $u=25$. By continuity
they all hold on an open interval around 25, while §1 keeps
the prescribed matches exact. To obtain rational endpoints
there, use the rational curve $b^2=2a^2-1$ through $(5,7)$.
A second intersection with the line of slope $s$ through
this point is
$$
                a=5+\frac{14s-20}{2-s^2},\qquad
                b=7+s(a-5).
$$
Use rational slopes tending to $10/7$ and put $u=a^2$.

## 4. Rank along the family

In each frame take local coordinates for its moving base
given by midpoint, direction angle and squared half-length.
These are nonsingular coordinates on the ordered endpoints
near each of our bases. The pivots remain fixed. For the
first base the four derivatives of $F$ are
$-F_X,-F_Y,YF_X-XF_Y,F_u$ at the indicated horizontal
position. Use the same rule with the second frame's own
pivot coordinates and independent squared half-length before
evaluating at $2u-1$.

Write $c=u-1$ and $A=c+3Y^2$. Multiplying each comparison row
by $Y^3$, the eight columns, up to nonzero constant factors
and signs, are as follows. The variable $Y$ in both columns
denotes the first frame's ordinate.

| Parameter | First base | Second base |
|---|---|---|
| Horizontal translation | $XY(c+Y^2)$ | $XY(Y^2-c)$ |
| Vertical translation | $A(c+Y^2)$ | $A(Y^2-c)$ |
| Rotation | $X(c+Y^2)^2$ | $X(Y^2-c)^2$ |
| Squared half-length | $AY$ | $AY$ |

These entries follow by differentiating the formula in §1.
For example $F_X=8X-4X(u+Y^2-X^2)/Y^2$ and
$F_Y=4(u+Y^2-X^2)/Y-2(u+Y^2-X^2)^2/Y^3$.

The four lines of the table have different parities under
the two reflections $X\mapsto-X$ and $Y\mapsto-Y$. Any linear
relation on the whole ellipse therefore separates into four
relations by taking its even and odd parts. Within each of
the first three lines the two functions are independent since
$c\ne0$ and $Y^2$ varies over an interval. This gives seven
independent restrictions to the ellipse. A nontrivial
combination of these seven is a polynomial of degree at most
five not vanishing identically on the irreducible conic.
By Bézout it has at most ten distinct zeros there. Consequently
at any eleven or more distinct pivots in our arc the rank is
exactly seven.

Seven independent equations locally cut out a smooth curve
by the implicit function theorem. The displayed family lies
on it with nonzero derivative in $u$, so fills a neighborhood
there. The argument also holds for the local complex fiber
using the analytic branches of the square roots.

## 5. Exact examples

The [reproduction script](../experiments/marked_fibers.py)
uses only local modules and the Python standard library.
It fixes the pivots and computes the Jacobian in the eight
endpoint coordinates.
Each derivative is checked two ways, by the logarithmic
gradient from [the cube test](../experiments/cube_motion.py)
and by differentiating the numerator and area separately.
In one varying coordinate the numerator has degree at most
four, so the symmetric four-sample derivative formula used
in the script is exact. The general-position checks use all
triple and quadruple determinants after a common scaling.

* In the equal-length case take a base and 26 pivots generated
  with seed 827, and a second copy translated by $(101,-73)$.
  Keep both sets of pivots fixed and move each of the two
  original endpoints arbitrarily, with the corresponding
  translated endpoint following it. This gives a four-parameter
  family by congruence. General position holds near the
  checked configuration and the rank there is four.
* For the ellipses use $u=25$ and $t_i=i/100$, $1\le i\le26$.
  Rotate the second frame by cosine $3/5$ and sine $4/5$,
  then translate by $(101,-73)$. All 1540 distances are
  distinct. Among 27720 triangles there are 27694 radii,
  with exactly the 26 prescribed ties. The rank is seven.
* The unequal bases from [the marked rank experiment](../experiments/marked_rank.py)
  with nine comparisons give rank eight. In fact each of the
  nine eight-row minors is nonzero. Thus this solution is
  isolated even after omitting any one comparison. This
  local calculation does not address other solutions.

For the comparison with the rank argument, in its notation at
two marks $p=t+\mu+K\ge13/2-2\lambda$ and $w=7/8+\gamma$.
The group size exponent is at least $p-2-4w\ge1-2\lambda-4\gamma$.
This exceeds $251/300$ for both sets of constants there, the
curve population exponent in [two-mark fiber](two-mark-fiber.md)
under its small-rainbow assumption. In addition, equal-length
bases account for at most $N^{3+3w+o(1)}$ comparisons. Fix the
witness pair in at most $N^2$ ways and three marked vertices
in at most $N^{3w+o(1)}$ ways. Equal length then puts the fourth
vertex on a prescribed circle with at most three choices.
One of the two remaining pivots determines a radius and leaves
at most two choices for the other. The gap
$p-(3+3w)\ge7/8-2\lambda-3\gamma$ is positive. The obstruction
here therefore concerns the unrestricted local equations.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
