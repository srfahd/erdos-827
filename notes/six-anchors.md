# Six earlier anchors and a degree-eighteen intersection

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $P$ be an ordered set of $n$ real plane points, no three
collinear and no four concyclic. Let $\alpha(P)$ be the largest
size of a subset with all triangle circumradii distinct. For
$x\in P$ and a set $S$ of earlier points let
$$
      d(x,S)=[\mathbb Q(S,x):\mathbb Q(S)]
$$
using both coordinates of the points, with value infinity
for a transcendental extension.

**Theorem.** Suppose some order satisfies
$$
           d(x,S)>18\qquad (|S|\le6,\quad S\text{ earlier than }x).
                                                                  \tag{1}
$$
Then the sum of squares of radius multiplicities is $O(n^4)$
and
$$
                         \alpha(P)\gg n^{2/5}.                  \tag{2}
$$
Thus the threshold is $O(k^{5/2})$ on this class. This lowers
the degree cutoff in the [earlier six-anchor result](fewer-anchors.md)
from 28 to 18 at the same rainbow exponent. The degree test
excludes rational inputs. Section 5 gives an unconditional
version in terms of finite lists. In §4 we
prove that degree 18 is attained in the local intersection used
here, with six integer anchors and a real pivot. The example
does not show that (2) fails if the inequality in (1) is relaxed.

The argument does not use a point-curve incidence estimate.
The idea is to assign a triangle to its **last** vertex. This
lets the same order govern the global energy and the counts
of overlaps even though the last vertex of a pair of triangles
may occur in only one of them.

## 1. Two comparisons with opposite anchors

For $x$ later than all the anchors, consider a comparison
$R(xab)=R(xcd)$ with four distinct anchors. Use
$$
       G_{ab,cd}(X)=Q_a(X)Q_b(X)\ell_{cd}(X)^2
                  -Q_c(X)Q_d(X)\ell_{ab}(X)^2
$$
as in [proper factors](../proper-factors.md), with $Q_a$ the
squared distance and $\ell_{ab}$ signed distance to the base
line. Its coefficients are rational functions of the anchors.
Ignore comparisons with a real line component for now.

By [the orbit argument](online.md#1-two-obstructions-at-the-same-point)
there is just one complex irreducible component through $x$.
Indeed if two distinct factors vanish, all conjugates of $x$
over the anchor field are among pairwise component intersections,
of which there are at most $\binom62=15$ by Bézout. The orbit
under field automorphisms of $\mathbb C$ over that field has
size $d$ for an extension of degree $d$ and is infinite for a
transcendental extension. This follows by extension of embeddings
and use of a transcendence basis. Conjugation of complex numbers
preserves the unique component through the real point $x$, so
the component can be defined over the reals.

Fix a cell $(x,\{a,c\})$ with $a,c$ on opposite bases. We
claim that the component through $x$ is the same for every
comparison in that cell. Otherwise consider two comparisons
in the cell. Their combined anchor field uses at most six
earlier points. If they have a nontrivial gcd, divide it
out over that field. Its degree is at least two because we
excluded real lines. It cannot vanish at $x$ since the two
components there are different. The resulting coprime
polynomials remain coprime over $\mathbb C$ by extension of
scalars. They vanish on the orbit, which thus has size at
most $4\cdot4=16$.

If the equations are coprime, Bézout gives at most 36
intersections with multiplicities. At both $a,c$ each equation
vanishes to order at least two. The orbit avoids these two
points since $Q_a(x)Q_c(x)\ne0$. At degree six each comparison
also vanishes to order at least two at the two circular points
at infinity by its displayed formula. At degree five the
homogenized sextic has lost one line at infinity, so its
degree-five homogenization still vanishes at those points.
Thus if one degree is at most four, or if both are at most five,
the residual bound is at most $\max(4\cdot6,5\cdot5)-8=17$.
At degrees six and five it is at most $30-8-4=18$. At six
and six there are two more common zeros, in coordinates
$z=X_1+iX_2,w=X_1-iX_2$, given by
$(z_a,\bar z_c)$ and $(z_c,\bar z_a)$. Both $Q_a,Q_c$ vanish
there, so the orbit avoids these too. The residual bound is
$36-8-8-2=18$. Each case contradicts (1).

## 2. Charging cells

Let $m^{\rm last}_{x,R}$ count the triangles of radius $R$ with last
vertex $x$. We show
$$
          E^{\rm last}=\sum_{x,R}(m^{\rm last}_{x,R})^2=O(n^3).
$$
Diagonals and pairs sharing a base endpoint cost $O(n^3)$
by the two-circle rule. A side and a radius leave at most
two possible third vertices. For comparisons with a real
line component use [proper factors §1](../proper-factors.md#1-line-components),
which gives $O(n^2)$ anchor quadruples and hence $O(n^3)$
incidences including all their other components.

Every remaining comparison can be assigned to one of the four
cells with opposite anchors, so that each cell receives only
$O(1)$ comparisons. Indeed, by §1 its component through $x$
is fixed in that cell. If the comparison is irreducible over
the reals, it is absolutely irreducible by uniqueness at $x$.
Its four anchors are singular points, giving boundedly many
possibilities by Bézout with a nonzero partial derivative.
Choose any of its four cells.

Otherwise use [the zero pattern in proper factors §3](../proper-factors.md)
for this component, with equation $H(z,w)$ of bidegree $(2,2)$.
Two of the four cross pairs $uv$ are marked, meaning
$H(z_u,\bar z_v)=0$, symmetrically in $u,v$. For each anchor
$u$ the two roots of $H(z_u,w)$ are the conjugates of its
marked neighbors, completed to two roots by copies of $\bar z_u$.
In particular these quadratic polynomials are nonzero.

* If the marks meet, relabel as $ac,ad$. Assign the comparison
  to $\{b,c\}$. From $c$ the other root besides $\bar z_c$
  gives $\bar z_a$. The other root over $z_a$ besides $\bar z_c$
  gives $\bar z_d$.
* For disjoint marks relabel as $ac,bd$. Assign to $\{a,d\}$.
  The other roots at these two anchors determine $c,b$.

The orderings cost a constant factor. There are $O(n^3)$
cells, proving the claim. Each triangle has exactly one last
vertex. For global multiplicities $m_R$, Cauchy–Schwarz gives
$$
               \sum_R m_R^2
                  =\sum_R\left(\sum_x m^{\rm last}_{x,R}\right)^2
                  \le n E^{\rm last}=O(n^4).                            \tag{3}
$$

## 3. The last vertex in an overlap

We need $O(n^2)$ conflicts on four vertices and $O(n^3)$
on five. If the last vertex $x$ belongs to just one triangle,
its circumcircle passes through the two earlier vertices of
that triangle and has radius prescribed by the other triangle.
As in [the two-color argument §1](online.md#1-two-obstructions-at-the-same-point),
the equation for $x$ is a quartic over the earlier anchors, a
union of at most two circles. Exactly one distinct component
passes through $x$ by general position and the two-circle rule.
If two such comparisons use at most six earlier anchors
in total, the components through $x$ agree. Otherwise divide
out the gcd as in §1 and apply Bézout with product at most
16. The common circle fixes the earlier base by general position.

On four vertices any two such comparisons at $x$ use at most
six earlier anchors. With the base fixed, the other triangle
uses the same side and radius, leaving only boundedly many
choices. On five vertices write the comparison
$R(xab)=R(acd)$ and fix $x,c,d$. Any two choices use at most
six earlier anchors, so $\{a,b\}$ is fixed. There are just
two choices for the role of $a$. These bounds suffice.

When the last vertex belongs to both triangles, the five-vertex
case is counted by $E^{\rm last}$. On four vertices write the comparison
as $R(xab)=R(xac)$. By [the shared-side calculation](online.md#1-two-obstructions-at-the-same-point)
the component through $x$ is a rectangular hyperbola centered
at the midpoint of $bc$ or a line reflecting $b$ and $c$ into
one another. In the line case, using the coordinates of that
calculation, $a$ lies on the perpendicular bisector of $bc$.
The line $bc$ is ineligible by general position, leaving only
that bisector. All four-vertex conflicts with this same last vertex
in both triangles have the
same component by (1), since two of their quadratics use at
most six earlier anchors and the same gcd argument applies.

In the hyperbola case $b+c$ is fixed. Two different pairs
with the same sum would have four different endpoints. The
last of the four would be rational over the other three,
contrary to (1). In the line case two distinct pairs reflected
across one line would be collinear or concyclic. Thus there
is only one pair $\{b,c\}$ for each $x$, leaving $O(n)$
choices of $a$. This proves both overlap bounds.

Take a random sample with inclusion probability $p=c n^{-3/5}$.
By (3) and the overlap estimates the expected number of conflicts
is
$$
               O(n^2p^4+n^3p^5+n^4p^6)\le np/2
$$
for sufficiently small absolute $c>0$. Deleting one point per
conflict proves (2).

## 4. A real intersection of degree 18

For the two comparisons of [the six-input count](linked-pairs.md)
take
$$
 (a,c,b,d,h,i)=((1,3),(4,1),(3,-1),(8,2),(-2,1),(7,6)).
$$
The anchors are in general position. For $p,q,r,s$ write
$\Delta_{pq}(X)=\det(X-p,X-q)$ and use the primitive integer
part of
$$
 Q_p(X)Q_q(X)|p-q|^2\Delta_{rs}(X)^2
      -Q_r(X)Q_s(X)|r-s|^2\Delta_{pq}(X)^2 ,
$$
dividing by the positive content. Write $f,g$ for the
polynomials of $(a,b,c,d)$ and $(a,h,c,i)$ in scalar
coordinates $(X,Y)$. The [exact check](../experiments/six_anchors.py)
verifies the following data.

| Polynomial | Coefficient of $Y^6$ | Specialization $X$ | Point modulo 11 | $Y$ derivative there modulo 11 |
|---|---|---|---|---|
| $f$ | $63$ | $7$ | $(0,3)$ | $4$ |
| $g$ | $-63$ | $0$ | $(1,1)$ | $6$ |

Both indicated specializations are irreducible sextics over
$\mathbb F_{11}$. The leading coefficients are nonzero constants
there, so any factorization before specializing would retain
positive degrees in $Y$ in both factors. Each reduction has
a smooth rational point in the table. It follows that the
reductions are absolutely irreducible, since Frobenius acts
transitively on the absolute factors but fixes the unique
factor through that point. This implies absolute irreducibility
in characteristic zero. Indeed a factorization over the algebraic
closure of $\mathbb Q$ can be taken over a number field and
homogenized. At a place above 11, scale each homogeneous factor
to have integral coefficients with at least one unit. Their
product has nonzero reduction and differs from the original
primitive form only by a unit there. Reducing gives two nonzero
factors of the original positive degrees, impossible since the
reduction has full degree and is absolutely irreducible.

The resultant in $Y$ is
$$
      -17791802109900 (X-1)^4(X-4)^4(4X^2-20X+29) D(X),
$$
where $D\in\mathbb Z[X]$ has degree 18 and $D(5)>0>D(6)$.
In ascending order its coefficients modulo 11 are
$$
        (1,4,5,4,7,10,1,3,0,2,6,9,2,4,8,10,5,9,10).
$$
This reduction is irreducible, so $D$ is irreducible over
$\mathbb Q$. Its 18 distinct complex roots all give affine
intersections since neither leading coefficient in $Y$ vanishes.
They avoid the forced abscissas of degrees at most two in §1.
Thus all 18 residual intersections are accounted for. Each
is simple and unique over its abscissa. In particular for a
real root between 5 and 6 the second coordinate is real and
belongs to the field of the first by uniqueness and separability.
The resulting pivot has degree exactly 18 over the anchors.
The check counts four real roots of $D$.

No nonzero rational polynomial in the pivot coordinates of
degree at most two can vanish there. Otherwise all 18 conjugates
would lie on a curve meeting $f=0$ at most 12 times by Bézout.
This rules out coincident vertices, failure of general position
and any right triangle involving the pivot. It also distinguishes
the two radii. For $j=b,h$ put
$$
      D_j=\det(x-j,a-j),\qquad L_j=(x-j)\cdot(a-j).
$$
If the radii of $xab,xah$ agree, the angles subtending $xa$
have equal absolute sine. Thus one of $D_bL_h\pm D_hL_b$
vanishes. Both are nonzero polynomials as is seen on the line
$ab$ away from $a,b$. This would contradict the quadratic
exclusion. The example therefore meets every geometric test of
the six-input count.

### An example respecting the order

Even if the degree test is imposed at every arrival, allowing
equality at six earlier points permits the two different
components in one cell of §1. To see this let $t_0$ be the
integer tuple of twelve anchor coordinates above and perturb
the coordinates to $t$ in a small connected open neighborhood.
Transversality gives a real analytic solution branch with
abscissa $u(t)$. The two comparison equations here are the
polynomial formulas before taking primitive parts. General
position, distinct radii, transversality and absolute
irreducibility persist on shrinking the neighborhood. For the
last property use the closed images of the multiplication
maps on projective spaces of homogeneous forms of fixed degrees.

No nonzero polynomial $\sum_{j=0}^{17} c_j(t)u(t)^j$ with
$c_j\in\mathbb Q[t]$ can vanish identically on this branch.
Indeed take the lowest order at $t_0$ of any nonzero
coefficient polynomial. In that homogeneous part of the expansion
we get a relation among $1,u(t_0),\ldots,u(t_0)^{17}$ with
rational polynomial coefficients in the increments, at least
one nonzero. Taking a nonzero monomial coefficient contradicts
the degree at $t_0$. By the Baire category theorem choose $t$
outside the zero sets of all these countably many nonidentically
zero analytic functions. In particular its coordinates are
algebraically independent. The pivot has degree at least 18
over the six anchors and at most 18 by the orbit bound in §1.
Thus it has degree 18.

Over every proper subset of the six anchors the pivot is
transcendental. Otherwise choose a missing anchor. The other
five and the pivot together still have transcendence degree ten.
An equality involving the missing anchor places it on one
of two circles with the other data given, increasing that
degree by at most one. This contradicts independence of all
twelve coordinates. Put the anchors first in any order and the
pivot last. Only the six-input strict inequality at the pivot
fails. This establishes sharpness for the intersection step.

## 5. A single pass without field assumptions

In any order, each point can be retained or recovered from
at most six earlier retained points on a list of at most 18
candidates, with at most $O(\alpha(P)^{5/2})$ points retained.
Use the following fixed rules with the ordered slots specified.
The list bound is per application. Different labels in any one
comparison denote distinct points. Allow the shared labels
prescribed in §3 and allow repeated anchors across comparisons.
Discard nonreal outputs.

1. For a single comparison in §1 take intersections of pairs
   of different absolute factors. This gives at most 15 outputs.
2. For two equations of §1 with opposite anchors $a,c$ in
   common and no real line factor, divide by the gcd and
   intersect, omitting $Q_a Q_c=0$ and points at infinity.
   Section 1 gives at most 18 outputs.
3. For two circle equations of §3 or two shared-side equations
   there, divide by the gcd and intersect. Use at most six
   inputs in total. The bounds are 16 and four respectively.
4. Return the sum of two earlier points minus a third.

A constant quotient in these rules gives no outputs. Skip
a point if it is on any of the lists and retain it otherwise.
On the retained set repeat §§1–3. Multiple components through
a real pivot of §1 are prohibited by rule 1. Different components
in one cell are prohibited by rule 2. In §3 rule 3 prohibits
the different components and rule 4 prohibits repeated pair
sums by testing the last endpoint of the two pairs. All other
steps use just general position. Hence the retained set has
a rainbow subset of size at least a constant times its size
to the power $2/5$, proving the claim. In particular these
rules can also replace the six-input rules in [the repeated
recovery argument](repeated-recovery.md), which uses only the
single-pass size bound on every induced subset.

**Disclosure.** OpenAI Codex and its agents developed this proof
and its checks under Fahd Afwallah's direction. External review
is pending.
