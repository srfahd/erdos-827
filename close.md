# Close triples on algebraic curves

**Fahd Afwallah · 21 December 2026 · Research note for review**

In [Erdős 827](https://erdosproblemaday.com/problem/827) general
position excludes three points on a line and four on a circle.
A rainbow subset has pairwise distinct circumradii on its unordered
triples. Let $P$ consist of $n$ planar points in general position on an algebraic
curve of fixed degree at most $D$. Write $m_R$ for the number of unordered
triangles of radius $R$ and $\alpha(P)$ for the largest rainbow subset.
For any $\epsilon>0$ we obtain

$$
 \sum_R m_R^2\ll_{D,\epsilon} n^{13/3+\epsilon},\qquad
 |\{R\}|\gg_{D,\epsilon} n^{5/3-\epsilon},\qquad
 \alpha(P)\gg_{D,\epsilon} n^{1/3-\epsilon}
 \qquad (1)
$$

when the supporting curve is absolutely irreducible. For a reducible
support the last two conclusions follow by taking a largest component.
On one rectangular hyperbola the last two estimates improve to
$n^{17/10-\epsilon}$ and $n^{17/50-\epsilon}$ respectively.
The corresponding threshold exponents are $3$ on bounded-degree
curves and $50/17$ on one rectangular hyperbola, with an arbitrarily
small positive loss in either exponent.

We adapt the three-coordinate proximity argument of
[O. E. Raz, §§2–3](https://arxiv.org/abs/2510.12191).
The main issues are common components and multiplicities. Our use
of right angles below recovers a critical value without assuming
that every comparison component is a graph of an automorphism.
Monodromy then allows us to count repeated components by a second
incidence estimate on real point pairs.

## 1. Close comparisons

Work first on an absolutely irreducible real plane curve $\Gamma$ of
degree $d\le D$ with infinitely many real points, other than a line or
circle. We use its complexification for all arguments about functions and
correspondences. A component not invariant under complex conjugation
has $O_D(1)$ real points by Bézout. Lines and circles have bounded
population by general position. We can remove singular points, at a cost
of $O_D(1)$ points. Restoring them in the energy estimate adds
$O_D(n^4)$ ordered pairs of triangles, by the two-circle rule for the
second triangle.

Partition the smooth real part into $O_D(1)$ semialgebraic graph arcs
and exceptional points by a generic linear coordinate, using the
critical points and vertical asymptotes. Split the arcs into a total of
$O_D(t)$ intervals, each with $O(n/t)$ input points, for $1\le t\le n$.
Here and below isolated exceptional points may be put in singleton
cells. Call two points matched if they are in the same interval or
singleton, allowing equality. There are $O_D(M)$ ordered matched pairs,
where $M=n^2/t$.

For a fixed radius $R$ only $O_D(t^2)$ ordered products of three cells
contain a triangle of that radius. In fact the relation on the product
of three curves has dimension at most two, by the two-circle rule
and Bézout on the third curve, on the open set of genuine triangles.
Use the area equation, encode nonvanishings by adjoining a reciprocal
variable, and cut on each triple of graph arcs by the $O_D(t)$ endpoint
coordinates. The sign-condition bound of
[Barone–Basu, Theorem 1.1](https://arxiv.org/pdf/1104.0636#page=3)
gives $O_D(t^2)$ components. One may include the fixed semialgebraic
tests defining the arcs. Equivalently, on each triple of arcs use
one cutting polynomial of degree $O_D(t)$, the product of those linear
tests, choosing interval endpoints away from the inputs. With one
vertex fixed, the same argument gives $O_D(t)$ products for the other
two vertices.

Thus the full energy is at most $O_D(t^2)$ times the number of
ordered comparisons

$$
 f_{ab}(X)=f_{cd}(Y),\quad
 X\sim Y,\ a\sim c,\ b\sim d,\qquad
 f_{ab}(X)=\frac{Q(a-b)Q(X-a)Q(X-b)}{\det(X-a,X-b)^2},
 \quad Q(v)=v_1^2+v_2^2.
 \qquad (2)
$$

This is Cauchy–Schwarz separately in each color. The formula is $4R^2$.
The pairs $(X,Y)$ in (2) form a set of size $O_D(M)$ on $\Gamma^2$, and the
last two matched pairs supply $O_D(M^2)$ parameter tuples.

## 2. A finite list of exceptional correspondences

We restrict to parameters $a,b,c,d\in\Gamma$ with
$Q(a-b)Q(c-d)\ne0$, imposing no conditions between the two bases.
For each such tuple take the irreducible curve components $C$ of (2)
on $\Gamma^2$ meeting the open set where the denominators are nonzero.
They have bounded degrees and both projections are dominant. Indeed
$f_{ab}$ is nonconstant for every allowed base. A constant nonzero
level is contained in the union of the two circles with the prescribed
squared radius through $a,b$, also over the complex numbers. The zero
level is contained in the isotropic lines through $a,b$. Neither can
contain $\Gamma$. These observations also give bounded fibers.

Use isotropic coordinates $z=x+iy,w=x-iy$ on the plane. The defining
equation of $\Gamma$ has degree at least two in each variable, since
the two degrees agree by reality and bidegree at most $(1,1)$ would
give a line or circle. For all but $O_D(1)$ points $a$, there is an
affine point $A\ne a$ on $\Gamma$ with $z_A=z_a$, by the leading
coefficient and discriminant in $w$. At every such point $f_{ab}$ has
a zero, since the nonisotropic line $ab$ misses $A$. In particular
a fixed function $f_{ab}$ admits only $O_D(1)$ representations as
$f_{cd}$. Either $c$ is one of the exceptional points or $z_c$
is among the $z$-coordinates of its boundedly many zeros, and likewise
for $d$. For a fixed $C$ and fixed $a,b$, (2) determines $f_{cd}$
uniquely by dominance. Hence there are only $O_D(1)$ partners, and the
same holds with the bases exchanged.

**Claim.** Only $O_D(1)$ distinct components $C$ have a two-dimensional
family of parameter tuples. All dimensions in this section are complex.

To justify the use of families, one may take any finite collection
of the components under consideration and a single generic real
linear projection of $\mathbb C^4$ to $\mathbb C^2$. The images have
distinct irreducible curve closures of bounded degree. Indeed at a
chosen point of one curve outside another, a generic projection
separates that point from the second projective curve, by a dimension
count on kernel directions. A generic center also misses their points
at infinity. Alternatively the parameter sets for one fixed $C$
are obtained directly by imposing the cleared equation on more than
its Bézout bound of distinct points of $C$. These are bounded-degree
conditions, together with open conditions on the bases. The denominators
cannot vanish identically on $C$ by dominance.

Fix such a component $C$ and a two-dimensional irreducible family
$S$ of tuples, taking closures where needed. Its projections onto
$(a,b)$ and $(c,d)$ are dominant by the finite partner bound. We show
that after an exchange of $c,d$, the family $S$ is the product of two
irreducible curve correspondences on $(a,c)$ and $(b,d)$.

For generic $a$ take the point $A$ above and a point $B$ such that
$(A,B)\in C$. These choices are finite, and both points are generic
on $\Gamma$ as $a$ varies. Since $f_{ab}(A)=0$, the numerator on the
other side vanishes at $B$, even if its denominator also vanishes.
Thus $c$ or $d$ shares a $z$- or $w$-coordinate with $B$. Each option
restricts the corresponding pair $(a,c)$ or $(a,d)$ to an algebraic
relation of dimension at most one, by taking the closure of this
finite-choice construction. By irreducibility one such relation holds
on $S$. The same argument applies to $b$. They cannot both constrain
the same one of $c,d$, since the relevant one-dimensional relations
are dominant in both coordinates and $a,b$ vary independently.
After the exchange, $S$ is contained in the product of the two
irreducible projection closures and fills it by dimension.

We next show that for generic members of $S$, the number $Q(c-d)$
is one of the $O_D(1)$ critical values of $f_{ab}$ on the smooth
projective model of $\Gamma$. The identity

$$
 f_{cd}(Y)=Q(c-d)\left(1+
 \frac{((Y-c)\cdot(Y-d))^2}{\det(Y-c,Y-d)^2}\right)
$$

gives a critical point at a right angle. Such right-angle points
occur for generic $c,d$, avoiding any fixed finite exceptional set.
Indeed start with generic $Y,c$ and take $d\ne Y$ on the line through
$Y$ perpendicular to $Y-c$. This line varies in a pencil and meets
the curve also at another finite point, since $d_{\Gamma}=\deg
\Gamma\ge2$. The projection onto $(c,d)$ of a dominating component
of this relation has finite fibers, since $Y$ lies on the circle
of diameter $cd$ or a degenerate such circle. Thus it too is
dominant. The construction avoids isotropic sides and vanishing
determinant on the generic locus. Outside a finite set of $Y$, the
correspondence $C$ has smooth points $(X,Y)$ with both projections
locally invertible, by separability. The identity on $C$ transfers
the critical value to $f_{ab}$. The bound on their number follows
from the bounded degrees, for instance by differentiating on smooth
affine arcs and treating singularities and infinity on the normalization.

We now count the possible $C$. Take any finite sublist and choose
$N>D^2+2D+3$ generic parameters $a_i$ and $N$ generic $b_j$ common to
all its members. For each $C$ use the product description of $S$ to
choose partners $c_i,d_j$ so that the entire grid of tuples lies in
the good open locus above. This is possible simultaneously, since
the projections of the two correspondences are generically finite
and dominant and the grid has finitely many entries. We may assume
that the $c_i$ are distinct with the first three noncollinear, and
likewise the $d_j$, by dominance. The array

$$
 (Q(c_i-d_j))_{i,j}
$$

has only $O_D(1)$ possibilities by the critical value bound applied
at each $(a_i,b_j)$.

Two choices with the same array differ by invertible affine maps
$T,S_0$ on the $c_i,d_j$ respectively. Indeed subtracting the first
column from the second and third gives two independent affine
coordinates of each $c_i$ in both realizations. Use rows for the
other map. Both maps preserve $\Gamma$ by Bézout. Also

$$
 Q(Tx-S_0y)=Q(x-y)\quad (x,y\in\Gamma)
$$

by applying Bézout separately to the two variables on the grid.
Write the linear parts as $U,V$. Taking rectangular differences
gives $U^t V=I$, since differences on $\Gamma$ span the plane.
If $d>2$, comparison in $x$ and $y$ shows $U^tU=V^tV=I$. If $d=2$
and $H$ is the real symmetric matrix of the homogeneous quadratic
part of an equation of $\Gamma$, we have
$U^tU=I+\lambda H$ and $V^tV=I+\mu H$. The two matrices are inverses.
We distinguish the two ranks of $H$.

For $H$ invertible, $(\lambda+\mu)H+\lambda\mu H^2=0$ forces
$\lambda=\mu=0$ since $H$ is not scalar. Hence in this case and
when $d>2$, both maps are complex Euclidean isometries. The isometries
preserving $\Gamma$ are finite in number, uniformly in $D$. An infinite
algebraic group of these isometries would admit a nonconstant analytic
arc through the identity with nonzero derivative. Its infinitesimal
motion is a nonzero translation or a rotation about a possibly complex
center. Tangency everywhere would force a linear function or the
squared distance to that center to be constant on $\Gamma$, impossible.
The uniform bound follows from bounded-degree equations for the
group, imposing preservation of the defining polynomial up to scale.
For $H$ of rank one put the parabola in the form $y=x^2$ by a real
similarity. Any affine automorphism has the form
$(x,y)\mapsto(px+q,p^2y+2pqx+q^2)$ with $p\ne0$, by comparing
coefficients on the parabola. The off-diagonal and second diagonal
entries of $U^tU=I+\lambda H$ give $q=0,p^4=1$. The argument for
$V$ is identical. In all cases there are only $O_D(1)$ choices for
$c_i,d_j$ once one realization of an array is fixed. Finally
$(a_1,b_1,c_1,d_1)$ determines only boundedly many components.
This proves the claim uniformly on every finite sublist.

## 3. Generic irreducibility and a second incidence problem

We claim that outside a proper bounded-complexity algebraic subset of
$\Gamma^4$, the comparison has just one component on the eligible open
set. In addition every combination of one zero of the first function
with one zero of the second, away from the two denominators, lies on it.

**Critical values.** Use the smooth projective model of $\Gamma$.
For any fixed finite $\lambda\ne0$, for generic $(a,b)$ the value
$\lambda$ is unramified for $f_{ab}$. Here is a justification also
giving uniform control of the exceptional sets.

First work at affine points. Avoid $Q(a-b)=0,\lambda$, and assume the
base line transverse at the two smooth endpoints. The two circles
through $a,b$ of squared radius $\lambda/4$ have distinct centers.
Writing their equations with leading part $Q(X)$, their product
times $Q(a-b)$ is the numerator of $f_{ab}-\lambda$ after clearing
the denominator, by direct expansion. Both centers are generic in
the plane. Indeed any fixed center gives only boundedly many choices
of $a,b$ by Bézout. Centers whose circles meet a singular point
or are tangent to the smooth affine locus have dimension at most one.
At a smooth point the center must be on the normal line at the
prescribed nonzero squared distance, hence there are at most two
choices. Thus all affine zeros of the product on the curve are simple
except at $a,b$, the only common points of the two circles. At each
endpoint the order is two, cancelled exactly by the denominator.
Other denominator zeros cannot contribute.

At a branch at infinity at least one of $z,w$ has a pole. If both do,
the numerator grows as a nonzero constant times $z^2w^2$, whereas
the determinant is only linear in $z,w$, giving a pole of $f_{ab}$.
If $z$ has a pole and $w$ tends to $w_0$ finite, the limiting value
for generic bases is

$$
 -4\frac{(z_a-z_b)(w_0-w_a)(w_0-w_b)}{w_a-w_b}.
$$

It varies, since for fixed generic $w_a$ there are at least two
choices of $z_a$. The other case is symmetric.

These exclusions are uniform. The finite nonzero critical values
attained at smooth affine points off the denominator are described
by the level equation and vanishing tangential derivative. Also add
both regularized endpoint values in the finite nonzero range when present. For
example at $a$ with tangent vector $v_a$ the value is
$Q(a-b)^2Q(v_a)/\det(v_a,a-b)^2$ by taking the limit. At finite
singular points add their values, excluding bases whose line meets
any such point. At infinity add the finitely many expressions above.
The preceding argument shows that no fixed finite nonzero value is
in this enlarged list for generic bases. The list is constructible
of bounded complexity, with finite fibers, after the stated exclusions.
For each fixed value the base locus has dimension at most one.
The tuples having a common listed value therefore lie in a set
of dimension at most three, by counting over that value. We use
bounded-complexity projections and closures as in
[Breuillard, Green and Tao, Lemmas 3.2 and 3.4](https://arxiv.org/pdf/1005.1881#page=9).

**Monodromy.** Also require all four endpoints to have generic
$z$-coordinates for the finite-fiber construction in §2. In particular
$f_{ab}$ has a simple zero at an alternate point $A$ over $z_a$.
Here $z-z_a$ has a simple zero, $w_A\ne w_a$ and we may exclude
$w_A=w_b$. The same exclusions apply with all other endpoints and
their corresponding bases. These too cost only a proper algebraic
subset after taking closure.

Delete the branch values of both maps and $0,\infty$ from the
target sphere. On the resulting punctured sphere consider the
permutation action of loops on each fiber. Both actions are transitive
since each covering surface is connected after deleting finitely many
points. The normal subgroup generated by small loops around branch
values of the first map other than $0,\infty$ acts trivially on the
second fiber. On the set of its orbits in the first fiber the full
action is generated by a loop around zero. Indeed all other puncture
loops except infinity act trivially there, and the product relation
determines the action around infinity. This generator fixes an orbit
since the simple zero gives a fixed sheet. A transitive cyclic action
whose generator fixes a point has just one point. Thus the subgroup
acts transitively on the first fiber.

It follows that the full action is transitive on the product of the
fibers. See also [Hidalgo, Reyes-Carocca and Vega, proof of Proposition 2.6](https://arxiv.org/pdf/1611.07880#page=6)
for this interpretation of the orbits. The fiber product over the punctured sphere is a connected
smooth curve, hence irreducible. Every eligible affine component
dominates the target by §2 and therefore comes from this same curve.
At the alternate zeros above, the equation is regular on a product
of smooth arcs, and these pairs of zeros lie on its closure.
This proves the claim in the form needed below.

**Controlling weights.** Let $C$ be the resulting comparison curve
for one of these good tuples. For each matched pair $(a,c)$ there
are only $O_D(1)$ good tuples with this $C$. Indeed choose $A$ as above.
The fiber of $C$ over $A$ contains an alternate zero over $z_d$ for
every such tuple, by irreducibility. There are boundedly many points
in this fiber by Bézout and dominance. Hence there are boundedly
many possible $d$, and then boundedly many $b$ by §2.

Define $Z(C)$ to be the plane closure of the image of $C$ under
$(X,Y)\mapsto(z_X,z_Y)$. Let $D(C)$ be the inverse image of $Z(C)$
on $\Gamma^2$ under the same map. Every matched $(a,c)$ witnessing
a good tuple lies on $D(C)$, by the pair of alternate zeros over
$z_a,z_c$. These matched pairs are real even though the alternate
zeros need not be real. Thus the weight is bounded by $O_D(1)$ times
the number of incidences of real matched pairs with $D(C)$.

The inverse image is cut out by one nonzero equation on the surface
and has boundedly many curve components. Each maps dominantly to
$Z(C)$ since the coordinate fibers are finite. Each also has both
projections dominant. A component determines $Z(C)$ by taking its
image closure, and $C$ is itself one of the boundedly many components
of that inverse image. Thus the new list has bounded repetition.

## 4. Incidence estimate for general curves

Project the two finite lists of curves on $\Gamma^2$ generically
to a plane as in §2 by a real linear map, also requiring injectivity
on the finite point set. Use actual incidences before projection
for all counts, bounding them from above by the planar counts.
Each original curve in either list is incident to $O_D(n)$ matched
pairs, by bounded fibers. A nonreal projected irreducible curve has
$O_D(1)$ real points by intersection with its conjugate.

Let $S_C$ be the set of all eligible tuples giving $C$, before
the restrictions to the input and to matched pairs. Its dimension
$j$ is at most two by §2. For the selected $C$ with $j\ge1$ both
projected lists belong to families of dimension at most three and
bounded complexity. Here are details.

For each possible degree use as coordinates the projective coefficients
of a plane irreducible equation. Require a tuple and an equation to
have more than a Bézout bound of distinct projected witnesses from
the tuple's comparison with both denominators nonzero. This constructible relation has bounded
complexity by projection, with finite fibers over tuples. Indeed the
equation must cut out the closure of a projected curve component.
The same reasoning applies to the second list. First introduce
an irreducible plane equation for the $(z,z)$ image using distinct
witnesses as above, and then do the same for the real linear
projection of its full inverse image on $\Gamma^2$. There are still
only boundedly many choices at each tuple. Irreducibility on an
exact-degree stratum is a constructible test by excluding products.
All operations here are in bounded dimensions and degrees.

Each tuple–equation relation thus has dimension at most four.
For a projected equation arising from $C$ or a component of $D(C)$,
its tuple fiber contains $S_C$, even if it admits additional witnesses.
Consequently if $j\ge1$ the projected equation belongs to a locus of
dimension at most three, by the dimension of fibers theorem.
Positive-dimensional fibers can be detected by requiring more
distinct tuples than a uniform bound for zero-dimensional fibers.
Taking Zariski closures preserves the complexity bound. For real
equations one can adjoin the conjugate closure. One may pad the
parameter variety by a fixed projective linear subspace to the
dimension used in the incidence theorem, raising the degree cap
if necessary. Without a restriction on $j$ the same argument gives
dimension at most four.

Apply [Sharir–Zahl, Theorem 1.3](https://arxiv.org/pdf/1604.07877#page=5)
to the distinct projected curves. For $O_D(M)$ points and $L$ curves
in a family of dimension $s=3,4$ the estimate we use is

$$
 \ll_{D,\epsilon} n^\epsilon
 (M^{2s/(5s-4)}L^{(5s-6)/(5s-4)}
     +M^{2/3}L^{2/3}+M+L).
$$

All lists are of polynomial size, and arbitrarily small losses
absorb dyadic logarithms. Take $t\asymp n^{2/3}$ so $M\asymp n^{4/3}$.

* For $j=0$ the weights are bounded by the direct description of
  $S_C$ in §2. There are $O_D(M^2)$ curves. Using $s=4$ the cost
  is $O_{D,\epsilon}(n^\epsilon M^{9/4})$.
* For $j=2$ only $O_D(1)$ curves occur by §2. Each first triangle
  has boundedly many partners for each curve, by the finite partner
  bound and the finite fibers over $X$. The cost is $O_D(n^3)$.
* For $j=1$ the weights are $O_D(n)$, by taking a nonconstant
  coordinate projection on each curve component of $S_C$.
  The tuples excluded from the good set in §3 have total weight
  $O_D(nM)$. Indeed for fixed $(a,c)$ the exceptional locus in
  $(b,d)$ is proper except on a proper locus of $(a,c)$, by
  dimension and bounded complexity. A proper locus on the product
  of two curves contains $O_D(n)$ input pairs by projection onto
  a nonconstant coordinate. This gives $O_D(Mn+nM)$, including
  the fibers that are the entire product. In a dyadic range of
  exceptional weights $[w,2w)$ apply $s=3$ with $L=O_D(nM/w)$,
  multiplying by $2w$. Summing gives at most
  $O_{D,\epsilon}(n^\epsilon(nM^{15/11}+nM^{4/3}+nM))$.

It remains to consider the good weights for $j=1$. In either of the
two lists of dimension at most three, let $r$ be the incidence count
on matched pairs. Above an absolute threshold depending on $D$,
the number with $r\ge u$ is at most

$$
 O_{D,\epsilon}(n^\epsilon M^3u^{-11/2}+M^2u^{-3}+M/u)
$$

by rearranging [Sharir–Zahl](https://arxiv.org/pdf/1604.07877#page=14),
applying the loss only to its first term.
The same estimate holds for the total $r^*(C)$ over the components of
$D(C)$ by bounded repetition and bounded component count. With
$u_0=M^{2/9}$, dyadic summation to $O_D(n)$ gives, for either count,

$$
 \sum_{r\ge u_0}r^2
 \ll_{D,\epsilon} n^\epsilon M^3u_0^{-7/2}+M^2/u_0+Mn
 \ll_{D,\epsilon} n^\epsilon M^{20/9}.
$$

Write $w$ for the good weight of $C$. Those with $r(C)<u_0$ cost
$O_D(M^2u_0)$ by total weight. For $r(C)\ge u_0$ use
$w r(C)\le r(C)^2$ if $w<u_0$, and otherwise
$2w r(C)\le w^2+r(C)^2$. By §3, $w\ll_D r^*(C)$, so the second
square sum also satisfies the displayed bound, changing $u_0$ by
a constant factor. The whole contribution is $O_{D,\epsilon}
(n^\epsilon M^{20/9})$.

Together the costs are $O_{D,\epsilon}(n^{3+\epsilon})$.
Multiplication by $t^2$ proves the energy bound in (1). The
distinct-radius conclusion follows by Cauchy–Schwarz.

There are $O_D(n^{11/3})$ five-point ties by the fixed-pivot
estimate in [the arithmetic note, §3](https://github.com/srfahd/erdos-827/blob/ab679b077b64d88e20b0f55b07e702f94af8473d/arithmetic.md), independent
of its arithmetic input. Four-point ties cost $O(n^3)$ by the
two-circle rule. Sampling at rate $n^{1/3-1-\epsilon}$ and
deleting one point per tie gives (1), using the energy estimate
with a sufficiently small loss.

## 5. A stronger estimate on the rectangular hyperbola

By similarity take $xy=1$. Use the positive labels given by squared
abscissae, allowing each label up to twice. The energy estimates in
this section hold for the entire hyperbola. For labels $x,b,c$ put

$$
 F(x,b,c)=\frac{(1+xb)(1+xc)(1+bc)}{xbc}
 = g_p(x)+g_p(1/b),\qquad
 p=bc,\qquad g_p(x)=(1+p)x+(1+1/p)/x .
$$

This is $4R^2$ by the area formula. Use the same match relation
on the set of distinct labels from $t$ consecutive intervals. The
bounded multiplicity of each label costs only an absolute factor in
the counts, and comparisons between labels may include repetitions. The fixed level
has dimension at most two, or at most one with a label fixed, by
the quadratic fibers. Thus §1 applies directly to the positive labels.

For two matched pairs $b,b'$ and $c,c'$ the comparison in $x,y$ is

$$
 g_p(x)-g_{p'}(y)=K,\qquad
 p'=b'c',\quad K=g_{p'}(1/b')-g_p(1/b).
 \qquad (3)
$$

After multiplication by $xy$ this is an irreducible cubic over
$\mathbb C$ unless $p'\in\{p,1/p\}$ and $K=0$. Indeed the discriminant of the
quadratic in $y$, over $\mathbb C(x)$, is
$(g_p(x)-K)^2-4(1+p')(1+1/p')$. For this to be a square both
levels $K\pm2\sqrt{(1+p')(1+1/p')}$ must be branch values of
$g_p$, hence must be $\pm2\sqrt{(1+p)(1+1/p)}$ in some order.
The conclusion follows since $p,p'>0$. The cleared polynomial is
primitive in $y$. In the exceptional case $b,c$ determine $p'$ up
to two choices, then $b'$ up to two choices by the quadratic
$g_{p'}(1/b')=g_p(1/b)$, then $c'$. Each $x$ admits at most two
values of $y$. These comparisons cost $O(n^3)$.

A nonexceptional cubic recovers $p,p',K$ from its projective
coefficients, using $(1+p)/(1+1/p)=p$ and its analogue for $p'$.
Write $r(C)$ for its incidence count on the matched pairs of
labels. Crucially its weight $w(C)$ in (3) is at most the incidence
count of the cubic with parameters $(p,p',-K)$ on the reciprocals
of the matched pairs. Indeed the pair $(1/b,1/b')$ lies there,
and determines $c,c'$ from $p,p'$. Negating $K$ is injective on
this family. Both incidence problems concern a three-dimensional
family of cubics with $O(M)$ points, where again $M=n^2/t$.

For either incidence count $r$, the number of distinct selected
cubics with $r\ge u$ satisfies

$$
 O_\epsilon(n^\epsilon M^3 u^{-11/2}+M^2u^{-3}+M/u)
$$

above a sufficiently large constant, by Sharir–Zahl as before. The projective coefficient family is
contained in the closure of a bounded-degree rational image of the
three parameters.
There are at most $O(M^2)$ cubics in either list and each has
$O(n)$ incidences by the quadratic fibers. Put $u_0=M^{2/9}$.
For $r\ge u_0$, dyadic summation gives

$$
 \sum r^2 \ll_\epsilon n^\epsilon M^{20/9}+Mn
 \ll_\epsilon n^\epsilon M^{20/9}.
$$

For $r<u_0$ the sum of squares is not needed. In
$\sum_C w(C)r(C)$ those with $r(C)<u_0$ cost $O(M^2u_0)$ by the
total weight. On the rest use $w(C)r(C)\le r(C)^2$ if $w(C)<u_0$,
and $2w(C)r(C)\le w(C)^2+r(C)^2$ otherwise. Both square sums
are controlled by the preceding rich-curve estimates.

Taking $t\asymp n^{13/20}$ makes $M^{20/9}\asymp n^3$.
Consequently

$$
 \sum_R m_R^2\ll_\epsilon n^{43/10+\epsilon}.
$$

For the five-point terms fix the common label $c=c'$ and now take
$t\asymp n^{1/2}$. The nonexceptional curves (3) belong to a
two-dimensional family with bounded weights, since $p,p'$ recover
$b,b'$ and thus determine $K$ rationally. There are $O(M)$ curves on $O(M)$ points and $M\asymp n^{3/2}$.
Sharir–Zahl gives $O_\epsilon(n^{2+\epsilon})$ incidences, and the
exceptional part costs $O(n^2)$. The one-pivot version of §1 costs a factor
$t$, so the sum of $\sum_R m_{v,R}^2$ over all pivots $v$, where $m_{v,R}$ counts
triangles containing $v$ with radius $R$, is $O_\epsilon(n^{7/2+\epsilon})$.
This and the full energy estimate give the distinct-radius conclusion
by Cauchy–Schwarz. For the rainbow conclusion, retain a positive
proportion of points on one branch with labels strictly greater
than one, interchanging coordinates if necessary and dropping labels
equal to one. All retained labels are distinct and $g_p$ increases
strictly on $(1,\infty)$ for $p>1$. Thus there are no four-point
ties. Sampling at rate $n^{17/50-1-\epsilon}$ and deleting as before
proves the asserted rainbow estimate.

## 6. Arithmetic consequences for arbitrary configurations

Use [the quadratic note](https://github.com/srfahd/erdos-827/blob/ab679b077b64d88e20b0f55b07e702f94af8473d/quadratic.md), with its notation.
For any $\epsilon>0$ the exceptional hyperbolas in its theorem may be
reduced to $O_\epsilon(k^{16/23+\epsilon})$. Moreover the remaining
multiquadratic extension is generated by
$O_\epsilon(k^{50/17+\epsilon})$ independent square roots.
In particular its algebraic realization can be taken to have joint
degree at most $\exp(O_\epsilon(k^{50/17+\epsilon}))$.

For the first conclusion use the variable $b$ in §6 of the quadratic
note, now with $0.55<b<15/23$. In the six-point heavy-curve estimate use
§5 above, so that the exponent $2+6\eta+5b/2$ becomes
$2+6\eta+(23/10+\xi)b$ for arbitrarily small $\xi>0$. This is
strictly below $7/2-\eta/2$ for sufficiently small $\eta,\xi$. The five-point
exponents $1+3\eta+3b$ and $2+6\eta+b$ are below $3-2\eta/5$, and the
unwanted heavy-triangle exponent $1+3\eta+b$ is below $2-\eta/5$. All other
terms are unchanged. The resulting exponent $2-2b$ can be taken
arbitrarily close to $16/23$ from above.

For the second conclusion let $S$ be an inclusion-minimal subset
generating the remaining extension over the final field, $N=|S|$.
Every vertex is quadratic and has its conjugate available while
fixing all others, by minimality. Use the level sets of §§1, 4 and 5
of the quadratic note at each exclusive vertex. In this argument
there is no cap on the number assigned to any hyperbola. Call a
hyperbola heavy at $r_H=|S\cap H|\ge 10\sqrt N$. Then
$\sum_{H\,\mathrm{heavy}}r_H=O(N)$ directly by Cauchy and Bézout.

In a five- or six-point tie, a triangle has at least two exclusive
vertices. Forbid all triangles in those ties for which two such
vertices supply different hyperbolas or one supplies a level set of
bounded size. There are $O(N^2)$ of them by fixing those two vertices
and using the level set intersection bound. If both supply a common
light hyperbola, forbid the triangle too. These cost
$O(N^2\log(2N))$ by the centered line incidence argument of §4
of the quadratic note. That argument still applies since the dyadic
parameter there now satisfies $s\le 10\sqrt N$, and the bound
$Ns^2+N^{3/2}s=O(N^2)$ is unchanged. All surviving triangles in such
ties lie on heavy hyperbolas. In fact all four-point ties cost only $O(N^2)$. In a tie $R(xab)=R(yab)$
the two distinct circles exhaust the choices through $a,b$ at this
radius. Conjugate $x$ while fixing $y,a,b$. Its real conjugate $x'$
gives the same radius and cannot be on the circle through $y,a,b$
since the nonzero circle determinant stays nonzero. Thus $x'$ lies
on the circle of $x,a,b$. Given $x,a$, the distinct points $x,x',a$
determine this circle and there is at most one further original
point $b$ on it. The two-circle rule then bounds the choices of $y$.

For six-point ties, summing the square roots of the full energies
of §5 above gives at most

$$
 O_\xi\left(\left(\sum_{H\,\mathrm{heavy}}
 r_H^{43/20+\xi/2}\right)^2\right)=O_\xi(N^{43/10+\xi})
$$

ties. For five-point ties use the same triangle inequality for the
vectors indexed by (pivot, radius) from the hyperbolas, extended by
zero at absent pivots. The count is $O_\xi(N^{7/2+\xi})$. Sampling
at rate $p=N^{17/50-1-\eta}$ with $0<\eta<1/100$ and $\xi=\eta$
gives expected deletion cost

$$
 O_\eta\big(N^2\log(2N)p^3+N^2p^4
       +N^{7/2+\eta}p^5+N^{43/10+\eta}p^6\big)=o(Np).
$$

Hence $\alpha(S)\gg_\eta N^{17/50-\eta}$. This proves the claimed
generator count after adjusting $\eta$ to $\epsilon$. The model
degree follows by multiplication as in §§7–8 of the quadratic note.

**Scope.** The field reduction applies to arbitrary bad configurations.
It does not bound the number of points already defined over the
resulting field. The unrestricted gap remains open.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments at Fahd Afwallah's request. They await external review.
