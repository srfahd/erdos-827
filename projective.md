# Distinct circumradii in a projective class

**Research supplement to [the affine theorem](https://github.com/srfahd/erdos-827/blob/ed73cb5427608e957e97381e09d4bd3130ba6e6e/metrics.md) · Fahd Afwallah**

Fix $P$ of size $n$ in the real projective plane with no three
collinear. We consider real projective transformations sending
these points to finite Euclidean points with no four concyclic,
called admissible images. Count transformations up to postcomposition
by similarities. The following strengthens the affine statement by
allowing the inverse line at infinity to vary.

**Theorem.** For $n\ge C k^2$ at most $O(k^{20})$ admissible images
lack a rainbow $k$-subset, meaning one with all circumradii of its
unordered triples different. The constants are absolute. In particular
this statement does not require the projective image under
consideration to be generic within its affine class.

The proof bounds the number of exceptions. It does not exclude
exceptions at a specific transformation such as the identity.

## 1. Parameters

A real projectivity modulo orientation-preserving target similarities
is determined by the ordered inverse images $I,J$ of the two circular
points $(1:\pm i:0)$. Indeed a real projectivity fixing those points
preserves the line at infinity and acts by a direct similarity.
Work in $X=\mathbb P^2_{\mathbb C}\times\mathbb P^2_{\mathbb C}$
in its Segre embedding. At admissible parameters $I,J$ are distinct
nonreal conjugates and the real line $\ell=IJ$ avoids $P$.

Use brackets for determinants of three homogeneous columns. Squared
circumradius, up to a common nonzero factor, is

$$
 r_{ABC}=
 \frac{[ABI][ABJ][BCI][BCJ][CAI][CAJ]}
 {[ABC]^2[AIJ]^2[BIJ]^2[CIJ]^2}.
$$

In fact the two circular brackets of each edge in target coordinates
give the squared distance up to scale after dividing by the squared
last coordinates at the endpoints. The area determinant has one
affine denominator per vertex. Pullback changes the formula by a
common nonzero scalar. All numerators and denominators are nonzero
at admissible parameters. Each pairwise tie after clearing
denominators is a biform of bidegree $(9,9)$, the restriction of
a degree-nine hypersurface in Segre space. We use fixed homogeneous
representatives in comparing these expressions. A change of local
representatives multiplies all scores by the same unit.

## 2. A curve with varying inverse line

Let $\Gamma\subset X$ be an irreducible complex projective curve
of bounded degree through an admissible point $p$. Suppose $\ell$
varies. We prove that we can find $\gg\sqrt n$ points on which
the scores for all triples are pairwise distinct along $\Gamma$,
meaning no two agree identically. Constants in this argument
may depend on the degree bound.

Take the closure of the graph of $\ell$ over $\Gamma$ to include
limits where $I=J$. It has bounded degree by the two incidence
equations $\ell(I)=\ell(J)=0$, keeping the component dominating
$\Gamma$. Its projection to the dual plane is a nonconstant
projective curve. Thus for every $A\in P$ some parameter has
$A\in\ell$, by intersecting with the corresponding dual line.
Discard the $O(1)$ points of $P$ on the finitely many lines above
$I=J$. This bound follows from Bézout and no three collinear.
Here and below we use the degree bound for proper hypersurface
sections and the fact that a projection of a projective curve
in a product has bounded degree, seen by pulling back a general
hyperplane of the target.

Call $A$ ordinary if some parameter $s_A$ has $A\in\ell$ but
$A\ne I,J$ and $I\ne J$. Choose one such witness for each ordinary
point. On the ordinary points forbid a pair $A,B$ when
$B\in\ell(s_A)$, giving at most one outgoing exclusion per point.
Choose a linear fraction avoiding these pairs. Indeed every induced
subgraph has average degree at most two and hence the graph
is three-colorable by successive removal. Next forbid $A,B,C$
if $BC$ contains $I(s_A)$ or $J(s_A)$. This costs $O(n^2)$
triples since each $B$ determines at most one $C$ per specified
point. The case $B=I(s_A)$ or $J(s_A)$ is already excluded.

Every remaining triple containing $A$ has denominator zero and
numerator nonzero at $s_A$, while any triple on this subset missing
$A$ has denominator nonzero there. This distinguishes every two
remaining triples by a vertex in their symmetric difference.
If at least half the retained input points are ordinary, this
gives $\gg n^3$ distinct scores on the curve. Sampling at rate
$c/\sqrt n$ for small $c$ and deleting one point per forbidden
triple gives the required subset.

## 3. When many points have no ordinary witness

Otherwise a positive fraction of the points are nonordinary, hence
on the image of $I$ or $J$. After interchanging them if necessary,
take such a curve $D$ traced out by $I$, of bounded degree $e$.
It is defined over the reals by Bézout with its conjugate, since
it contains many real points. At $p$, the curve contains $I_0=I(p)$
and by conjugation $J_0=J(p)$. A line is impossible by no three
collinear. A conic would therefore become a circle in the admissible
image at $p$, also impossible. Thus $e\ge3$.

For general $s$ all intersections of $\ell(s)$ with $D$ besides
moving $I(s)$ and, if applicable, moving $J(s)$ on $D$, must be
fixed points. Indeed take the incidence curve of all $(s,A)$
with $A\in D\cap\ell(s)$ over the graph above. Its degree is
bounded and no fiber over $s$ has positive dimension. Any
additional component moving in $D$ surjects onto $D$ by projectivity.
Away from boundedly many points where $I=J$ or $A=I,J$, it
would give ordinary witnesses for all but boundedly many points
of $D$. These exclusions are bounded by Bézout since the component
is neither of the graphs. This contradicts the many nonordinary
points on $D$. A constant graph counts as a fixed cut.

Neither moving intersection can be generically tangent. If
$\ell$ is tangent at moving $I$, differentiate $\ell\cdot I=0$
on a smooth analytic arc to get $\ell'\cdot I=0$. The lines
$\ell,\ell'$ are generically independent since $\ell$ varies
in characteristic zero. A second moving tangency or a fixed
point would also lie on both lines, impossible. Generic tangency
has order two since a local graph of a nonlinear curve cannot
have identically zero second derivative. Consequently $e\le3$.
But at $p$ the line $\ell_0$ would have intersection multiplicity
at least two with $D$ at $I_0$ and by conjugation also at $J_0$,
impossible. The argument for $J$ is identical.

All remaining cuts are at a single fixed point $O$, since a
variable line cannot contain two fixed points. The resulting
family runs over the pencil through $O$. Its general member
intersects $D$ there with multiplicity equal to the multiplicity
of $O$ on $D$. If only $I$ moves on $D$, this multiplicity would
be $e-1$. Such an $O$ would be real, since otherwise the line
through $O$ and its conjugate has intersection mass
$\ge2(e-1)>e$. But $\ell_0$ already contains $O$ and the
distinct nonreal points $I_0,J_0$.

Thus both points move on $D$ and the general intersection divisor is
$(e-2)O+I(s)+J(s)$. It specializes to $(e-2)O+I_0+J_0$ at $p$,
by continuity of the roots of the restricted binary form in local
coordinates on the varying line. This also justifies the tangency
specialization above. Since $D,\ell_0$ and $I_0+J_0$ are real,
$O$ is real and distinct from both.

## 4. The residual intersections

Take real projective coordinates with $O=(0:0:1)$. Write

$$
 F(x,y,z)=q_{e-2}(x,y)z^2+q_{e-1}(x,y)z+q_e(x,y)
$$

for the equation of $D$, with $q_j$ homogeneous of degree $j$.
Generically $I,J=(x:y:z_\pm)$ for the two roots over the direction
$(x:y)$ of the pencil. Use the points on $D$, removing $O$ and
singular points. Forbid pairs with joining line through $O$ or
any singular point, or tangent to $D$ anywhere. This graph has
bounded maximum degree. For fixed endpoint $A$ the possible
tangencies occur on the polar $A\cdot\nabla F=0$, a nonzero
form since $F$ is irreducible of degree at least two in
characteristic zero. Bézout bounds their number, and no three
collinear bounds the incidence with each line. Keep an independent
linear-sized set.

For a pair write $[ABZ]=aZ_1+bZ_2+cZ_3$, so $c\ne0$. Put
$d_A=x y_A-y x_A$ and

$$
 g_{AB}(x,y)=\frac{c^2 F(x,y,-(ax+by)/c)}{d_A d_B}.
$$

The numerator is a form of degree $e$. Its roots are the projections
from $O$ of the $e$ distinct cuts of $AB$ with $D$, all distinct
since $AB$ misses $O$. Thus $g_{AB}$ has $e-2$ distinct roots,
which we call the labels of the edge. Direct substitution gives

$$
 [ABI][ABJ]=d_A d_B g_{AB}/q_{e-2},\qquad
 [AIJ]=\pm d_A(z_+-z_-).
$$

Consequently the scores are a common factor times
$g_{AB}g_{BC}g_{CA}/[ABC]^2$. Identically equal scores require
equal multisets of labels since the direction varies.

### Degree at least four

Two distinct labels determine $O(1)$ possible edges carrying both.
Each has at most two preimages on $D$ outside $O$, and two residual
points determine a unique line, containing at most two selected
points. Also a vertex and a label determine $O(1)$ incident edges
since a residual point cannot coincide with that vertex. Thus only
$O(n^2)$ triples have adjacent edges sharing a label. Forbid them.

Given one triangle, its labels determine $O(1)$ other triangles with
the same multiset, hence $O(n^3)$ conflicts in all. For four-vertex
conflicts $ABC,ABD$ with no forbidden triple anywhere on their
union, cancel $AB$. Each label of $AC$ must occur on $BD$ since
it cannot occur on $AD$. Hence $AC$ determines $O(1)$ options
for $BD$, giving $O(n^2)$ such four-vertex conflicts. Sample with
probability $c n^{-1/2}$. Delete a point for each forbidden triple
and each remaining conflict, counting only unions that had no
forbidden triple. The expected losses are

$$
 O(c^3\sqrt n+c^4+c^5\sqrt n+c^6),
$$

smaller than the expected sample size for sufficiently small $c$.

### Degree three

Here $O$ is smooth. On the smooth real points of the cubic use
the group law with a flex as origin, so collinear triples sum to
zero. This group is $\mathbb R$ or $\mathbb R/\mathbb Z$ with
possibly an additional factor $\mathbb Z/2\mathbb Z$, including
the singular cubic cases. See
[Green and Tao, Theorem 2.5 and discussion](https://arxiv.org/pdf/1208.4714#page=16).
The third point on a real chord $AB$ is real and equals $-A-B$.
Equal labels from $AB,CD$ imply either $A+B=C+D$, or their
different residual points are collinear with $O$, giving
$A+B+C+D=O$ in this group.

Fix one component retaining a constant fraction and use the first
coordinate $u$. On the line take a half-line separated by $u(O)/4$.
On the circle take an open arc between successive solutions of
$4u=u(O)$. Discard the bounded set of endpoints and choose a piece
retaining a constant fraction. Four selected coordinates cannot
sum to $u(O)$, and equality of two pair sums lifts to the reals.
Choose a [real Sidon subset](https://arxiv.org/abs/2605.03181)
of size $\gg\sqrt n$. Alternatively apply the two independent
homomorphisms of §1 of the affine paper to the same injective list
of real coordinates. Delete duplicates within boxes. The two gap
congruences there for a repeated real difference force the same
two labels, which suffices. Thus all edge labels are distinct on
the selected subset. Its triangles have distinct label multisets.
This completes the curve argument.

## 5. Counting parameters

Induct on dimension $d$ inside an irreducible variety $V\subset X$
of bounded degree with an admissible point $p$. We claim that $V$
contains $O(k^{5d})$ admissible parameters without a rainbow $k$-set.
Dimension zero is immediate.

For $d\ge1$ we find $2k$ input points with no tie identically on
$V$. We can use a bounded-degree curve through $p$ in $V$.
If $\ell$ varies, intersect $V$ with $d-1$ general hyperplanes
through $p$. They cut the closure of the fiber $\ell=\ell(p)$,
of dimension at most $d-1$, down to a finite set and leave a
curve through $p$ by the dimension theorem. This curve has bounded
degree and $\ell$ varies on it. Use §§2–4.

If $\ell$ is constant, it is a fixed real line missing $P$.
Send it to infinity by a fixed real projectivity. The admissible
maps now differ from that map by affine transformations. The
correspondence from the ordered circular pair on this line to
its projective metric is the product of two linear forms with
these roots. It is linear in Segre coordinates and has fibers
of size at most two. The same relation for the scores holds
over the complex numbers by the formula in §1. A curve through
$p$ therefore maps to a curve in the metric plane. Use the
component assertion in §§2–3 of the affine paper if that curve has
degree at most three. For higher degrees, any nonzero cubic
cannot vanish on the curve, so the full-plane selection suffices.

Each bad parameter lies on at least $k$ tie hypersurfaces for the
selected $2k$ points, counted with repetition. Otherwise deletion
would leave a rainbow $k$-set. There are $O(k^6)$ hypersurfaces
and by construction none contains $V$. Their intersections with
$V$ have boundedly many irreducible components of bounded degree
and dimension $d-1$, by Bézout. Apply induction and divide by $k$.
All degree bounds are absolute throughout the at most four cuts,
so a single sufficiently large $C$ in the size hypothesis works.
Taking $V=X$ proves the theorem.

**Arithmetic consequence.** Every exceptional ordered pair $(I,J)$
has joint projective-coordinate degree at most $6\cdot9^4=39366$
over the field of the coordinates of at most 24 input points.
Indeed follow a chain through that parameter to dimension zero
in the proof, selecting one vanishing comparison per proper cut.
Fix these four comparisons. Starting with $X$, at each stage
discard components contained in the next hypersurface and keep
all components of proper cuts of the others. The final finite
set contains the parameter. Its size is at most $6\cdot9^4$
by Bézout, since the Segre degree is $\binom42=6$. The entire
procedure is invariant under conjugacy over the stated field.
Equivalently one can work over its algebraic closure, taking
all geometric components at each step. This bounds the number
of conjugates and the degree by separability. The argument does
not require isolation in the intersection before discarding
improper components.

## 6. Number of distinct radii

On a curve with varying $\ell$ there are $\gg n^3$ distinct score
functions. For ordinary points this was proved in §2. For $e\ge4$
there are $\gg n^3$ label multisets by bounded multiplicity.
For $e=3$ each edge label determines its pair sum with at most
two choices, so three labels determine twice each vertex with
boundedly many choices. The groups have bounded two-torsion.

On a constant-line curve §5 of the affine paper gives $\gg n^2$
distinct score functions, since there are at least $\binom n3/n$
translation classes. In the induction take $m$ representatives of
distinct functions on the curve appropriate to $V$. At a parameter
with at most $B$ radii, $1\le B\le c n^2$, they give at least
$(m^2/B-m)/2\gg m^2/B$ colliding pairs, for small absolute $c$.
Summing over the $O(m^2)$ comparisons therefore costs a factor
$O(B)$ per dimension. Thus at most $O(B^4)$ admissible images
have at most $B$ radii in that range.

Even for $1\le B\le c n^3$, there are only $O(B^4)$ distinct inverse
lines at infinity admitting such an image. Stop with a count of
one on every constant-line variety, and elsewhere use
$m\gg n^3$. For the weighted lower count choose any finite
collection of the lines to be counted and one witnessing parameter
per line. Apply the same induction to this collection. The resulting
uniform bound proves the assertion.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments at Fahd Afwallah's request. They await external review.
