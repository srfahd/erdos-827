# Five conjugate metrics and translated shapes

**Research note for review · Fahd Afwallah**

Keep the setting of [the affine theorem](https://github.com/srfahd/erdos-827/blob/bae2623db442b175d974d69725c73f20f323914b/metrics.md) and
[the degree supplement](https://github.com/srfahd/erdos-827/blob/bae2623db442b175d974d69725c73f20f323914b/degrees.md). On a planar set $P$ of $n$
points with no three collinear, a metric is admissible when it is
positive definite and no four points are concyclic in this metric.
Write $K$ for the field generated over $\mathbb Q$ by **all** the
point coordinates. Normalize the metric to

$$
 Q(x,y)=(x+\tau y)(x+\bar\tau y),\qquad \Im\tau>0.
$$

**Theorem.** For $n\ge C k^2$ with a sufficiently large absolute
constant, if no rainbow $k$-set exists for this admissible metric,
then

$$
 m=[K(\tau+\bar\tau,\tau\bar\tau):K]\le4.
$$

Here rainbow means all unordered triangle circumradii are distinct.
The prior degree bound was six over this field. We use a
[selection lemma](https://github.com/srfahd/erdos-827/blob/bae2623db442b175d974d69725c73f20f323914b/translate.md) allowing whole translation classes of
forbidden partners. The arithmetic hypothesis remains significant.
For instance it permits no conclusion here about the standard
Euclidean metric on rational coordinates.

## 1. Counting triangles on a surface of directions

A triangle with cyclic edge vectors $a,b,c$ determines a binary
cubic

$$
 p(r)=\frac{(r\cdot a)(r\cdot b)(r\cdot c)}{\det(a,b)}
$$

up to sign. Its projective point $[p]\in\mathbb P^3$ determines
its directions. Multiplying the triangle by a scalar multiplies
$p$ by that scalar. Conversely a projective cubic with three
distinct roots determines the triangle up to translation and
nonzero scaling, by the unique dependence of the three edge
vectors up to a common scalar. A fixed $p$ up to sign thus
permits at most two translation classes.

**Lemma.** For every nonzero homogeneous polynomial in the four
coefficients of $p$ of bounded degree, at most $O(n^{5/2})$
unordered triples of $P$ have $[p]$ on its zero set.

Clear the determinant denominator. This gives a nonzero polynomial
$F(A,B,C)$ in three planar vertices, invariant under translation
and homogeneous in their differences. Indeed every triple of
distinct real projective directions occurs, giving a real open
set of binary cubics up to scale. The polynomial may have complex
coefficients. The exceptional $A,B$ for which $F(A,B,\cdot)$ is
identically zero use only boundedly many directions $B-A$, by
translation invariance and homogeneity of the coefficients in
$C-A$. This costs $O(n^2)$ triples by no three collinear.

For other ordered pairs factor the resulting plane curves over
$\mathbb C$. Line components cost $O(n^2)$ directly. Each nonlinear
irreducible component $\Gamma$ occurs for $O(n)$ pairs. Here are
details of the multiplicity argument. For a fixed direction of
$B-A$ use a model pair $(0,v)$ and vary $A$ and the scalar
$\lambda$ in $B=A+\lambda v$. Every component is obtained from
a model component by $z\mapsto A+\lambda z$. A nonlinear irreducible
plane curve has a finite stabilizer under translations and scalar
dilations. A nonzero translation preserving it forces the whole
line of translates of any point to lie on it by polynomiality.
Thus the stabilizer maps injectively to the multiplier and is
abelian. Any nonidentity element has a unique fixed point, which
by commutativity is fixed by all elements. For a curve point other
than that center, the orbit lies on its line to the center and
is finite by Bézout. Distinct multipliers give distinct images.

Thus the algebraic family of ordered pairs giving $\Gamma$ has
dimension at most one by projection to the direction. Its complexity
is bounded uniformly. For example, divisibility of $F(A,B,\cdot)$
by the fixed defining equation of $\Gamma$ is a linear test on
the coefficient vector, and one excludes the zero polynomial.
An algebraic set in fixed dimension defined by boundedly many
bounded-degree equations has boundedly many irreducible components
and bounded degree by Bézout. Take just the components meeting
the nonzero locus. Each curve component either has constant first
vertex or has boundedly many points over each first vertex by
intersecting with one nonconstant coordinate level. Thus it
contains at most $O(n)$ pairs from $P$.

Components with at most $M\sqrt n$ points cost $O(n^{5/2})$
since there are $O(n^2)$ occurrences. For the other distinct
components let $J$ be their number and $I$ the sum of their
richnesses. Pairwise Bézout and Cauchy–Schwarz give
$I^2\le n(I+C J^2)$ with a fixed constant $C$.
Since $I\ge MJ\sqrt n$, choosing $M^2>2C$ gives $I\le2n$.
Their multiplicities therefore cost $O(n^2)$, proving the lemma.

## 2. A curve of matrices suffices

Under substitution of the metric $(r\cdot z)(s\cdot z)$,
a comparison becomes the symmetric biform

$$
 p(r)p(s)-q(r)q(s)
$$

by the area formula, as in the degree supplement. This identifies
metric cubics with four by four symmetric matrices. Metric
quadratics correspond to symmetric three by three matrices.
Through a positive definite metric any comparison between
distinct triangles has matrix zero or rank two. Matrix zero
means that the triangles coincide up to translation and possibly
central reflection. The Sidon condition excludes this for distinct
triangles, since corresponding edges have the same differences
up to sign and so coincide as unordered pairs.

Suppose all nonzero comparison matrices of interest belong
projectively to an algebraic set of dimension at most one and
bounded complexity, consisting of matrices of rank at most two.
Then there is a subset of size $\gg\sqrt n$ with no such ties
and no zero-matrix ties.

Indeed, each rank-two matrix has as column space a projective
line containing $[p],[q]$. For any fixed projective line only
$O(n^2)$ triangles have $[p]$ on it by §1 of the degree supplement.
For each curve component generically of rank two, forbid the
triangles whose cubics are in **all** its rank-two column spaces.
This removes at most $O(n^2)$ prescribed triples. Also forbid
triangles on the column spaces of isolated rank-two points.

The union of the remaining lines is contained in a surface of bounded
degree in $\mathbb P^3$. Indeed the incidence variety of points on
these lines has dimension at most two, and bounded degree upon
taking closure, using the three-row minors of the matrix enlarged
by the point column and restricting to rank two. Its image has
closure of dimension at most two and bounded degree by projection.
Equivalently one can work in the Segre embedding and intersect
with general hyperplanes of the image, adding general cuts on
positive-dimensional fibers. A proper subvariety of bounded degree
in projective three-space lies on a hypersurface of bounded degree,
by generic projection to one dimension above its dimension.

By §1 at most $O(n^{5/2})$ triangles are involved. Each remaining
$[p]$ belongs to only boundedly many of these lines counted with
their matrices, since the containing condition is closed on the
rank-two locus and is not identically true on any retained component.
For each such matrix $G$ up to scale, $p$ fixes the partner $q$
up to sign, if one exists. On its two-dimensional support we need
$pp^{\mathsf T}-\lambda G$ to have determinant zero with
$\lambda\ne0$. In a basis of that support the determinant is
quadratic with nonzero leading term and zero constant term.
Thus there is at most one nonzero choice, giving at most two
translation classes for the partner. The [selection theorem](https://github.com/srfahd/erdos-827/blob/bae2623db442b175d974d69725c73f20f323914b/translate.md)
now applies. A nonzero comparison here cannot have a partner in
the same translation class.

## 3. Five disjoint pairs

Let $X_i$ for $1\le i\le5$ be five complex projective metric points
represented by unordered pairs $(r_i,s_i)$ in the binary
factorization, with all ten endpoints distinct and no four of
the $X_i$ collinear. We prove that the projective locus of
rank-at-most-two metric cubics vanishing at all five points
has dimension at most one.

The five points impose independent conditions on quadratics.
For each omitted point pair the other four into two pairs with
neither joining line through the omitted point. This is possible
since no three of those four have the same direction from it.
The product of the lines separates the omitted point.
This also proves independence for cubics by multiplying by a
linear form. Let $H$ be the unique conic equation up to scale
through all five. The cubic space $E$ has dimension five and
contains the three-dimensional space $H$ times all linear forms.
Write $L_u(Q)=Q(u)$, so $L_u=0$ fixes the binary factor
annihilating $u$. Each such line contains
at most one $X_i$. Also $H$ has no such line factor, since
the remaining line would contain at least four points.
The symmetric matrix of $H$ cannot have rank one, since a
rank-one biform is a product $f(r)f(s)$ for a binary quadratic
$f$ and cannot vanish on the five disjoint pairs.

### Rank three for the conic matrix

Write each nonzero symmetric matrix of rank at most two over
$\mathbb C$ as $f\odot g=(fg^{\mathsf T}+gf^{\mathsf T})/2$
for binary cubics $f,g$. This follows by factoring a quadratic
form of rank at most two over $\mathbb C$. The factors are
projectively unique up to interchange. If the asserted locus
had dimension at least two, its inverse image in
$\mathbb P^3\times\mathbb P^3$ would have a component of dimension
at least two. This component meets the resultant divisor for
a shared root of $f,g$ in dimension at least one, since the
resultant of bidegree $(3,3)$ is a hyperplane section after the
Segre and degree-three Veronese embeddings.

A shared root yields a metric cubic $L_u J$ where $J$ is a
quadratic metric form of matrix rank at most two, by factoring
the common linear factor from both binary cubics. The line
$L_u=0$ must contain one of the $X_i$, since otherwise $J$
is proportional to $H$ of rank three. There are ten possible
lines of this kind. For each, the conics through the other four
points form a pencil containing $H$. Its determinant is not
identically zero, so it has at most three projective members of
matrix rank at most two. This leaves only finitely many matrices,
and hence only finitely many pairs of factors, a contradiction.


### Rank two for the conic matrix

Write $H=f\odot g$ with independent binary quadratics. They have
no common root since that would give a direction line factor.
The four binary cubics $r_0 f,r_1 f,r_0 g,r_1 g$ are a basis,
by coprimality. In these coordinates the matrices for $H$ times
linear metric forms are exactly

$$
 \begin{pmatrix}0&X\\ X&0\end{pmatrix},\qquad X=X^{\mathsf T}
$$

with two by two blocks. Their projective rank-at-most-two locus
is a conic given by $\det X=0$.

For the other matrices fix a projective direction in the
two-dimensional quotient of $E$ by these multiples. After fixing
its scale the fiber has form

$$
 M=\begin{pmatrix}A&Y\\Y^{\mathsf T}&C\end{pmatrix},
 \qquad Y-Y^{\mathsf T}\text{ fixed},\quad A,C\text{ fixed}.
$$

We show that rank at most two allows at most a one-dimensional
set of $Y$, and only finitely many $Y$ for all but finitely many
quotient directions. All coordinate changes below use the same
congruence on both blocks.

First, $A=C=0$ is impossible. A nonzero skew part would give,
modulo the multiples of $H$, a form proportional to

$$
 (r_0s_1-r_1s_0)\big(f(r)g(s)-g(r)f(s)\big).
$$

This does not vanish at all five points, since there are ten
distinct endpoints and at most four roots of $fg$. A zero skew
part gives the zero quotient. Moreover neither $A$ nor $C$
vanishes identically as a function of quotient direction. If,
for instance, $A$ did, choose a nonzero quotient vector with
zero skew part. At every pair where $g(r_i)g(s_i)\ne0$ we
would have $r_i^{\mathsf T} C s_i=0$. A root of $g$ on one end
forces a root at the other by $H=0$ and coprimality, so at least
four points must lie on this line of metrics. Thus $C=0$, a
contradiction. The other block is identical.

Here is the rank calculation.

* If $A$ is invertible, take $A=I$ over $\mathbb C$. We need
  $Y^{\mathsf T}Y=C$. If $C$ is invertible and one solution $Y_0$
  exists, the solutions before the skew constraint are
  $O_2(\mathbb C)Y_0$. Each of its two components is an irreducible
  curve stable under negation, as follows from $a^2+b^2=1$ for the
  first column and the two choices for the second. An infinite
  fiber requires the entire component to satisfy the skew constraint,
  so this constraint is zero. Then $Y$ is symmetric and $Y^2=C$.
  If $C$ is nonscalar, its centralizer consists of $uI+vC$ (use
  a cyclic vector). Such a matrix has only finitely many square
  roots of this form for fixed invertible nonscalar $C$, by the
  two Jordan forms. For distinct eigenvalues there are two sign
  choices each. For one nontrivial Jordan block write
  $C=cI+N$, $N^2=0$, $c\ne0$, and solve $u^2=c,2uv=1$
  for the coefficients of $I,N$. Thus an infinite fiber here
  requires $C$ proportional to the original $A$.
* If $A=I$ and $C$ has rank one, $Y$ has rank one and can be
  written $y z^{\mathsf T}$ with $C=zz^{\mathsf T}$ fixed and
  $y^{\mathsf T}y=1$. The skew condition cuts a line in this
  irreducible conic, giving finitely many possibilities. If $C=0$
  the image of $Y$ lies on one of two isotropic lines. On each,
  $Y=y z^{\mathsf T}$ for fixed nonzero isotropic $y$ and variable
  $z$, with one nontrivial linear constraint from the skew part,
  giving dimension at most one. These arguments also apply with
  the two blocks exchanged.
* If neither block is invertible and $A$ has rank one, diagonalize
  it to $\operatorname{diag}(1,0)$. The second row of $Y$ must be
  zero, by the three by three principal minors using the first two
  indices. This leaves dimension at most one after the skew constraint.
  If $C$ also has rank one, interchanging the blocks forces $Y$
  to annihilate its kernel on the right. Thus $Y$ belongs to the
  one-dimensional space of outer products of the two image lines.
  Unless those lines agree, the skew condition determines $Y$
  uniquely. If they agree then $C$ is proportional to $A$ and
  the skew part is zero.

It remains to show that with both blocks nonzero, a zero skew part
and $C=\lambda A$ occur for only finitely many quotient directions.
Here $\lambda\ne0$. At each $X_i$ the equation is

$$
 (r_i^{\mathsf T} A s_i)
 \big(f(r_i)f(s_i)+\lambda g(r_i)g(s_i)\big)=0.
$$

The second factor can vanish for at most two pairs. Indeed neither
$f$ nor $g$ vanishes at those endpoints, and $H=0$ then implies
that $f/g$ takes opposite values with square $\lambda$. This
allows only four possible endpoints. Thus the line
$r^{\mathsf T} A s=0$ contains at least three of the $X_i$.
There are finitely many possible lines, each specifying $A$ up
to scale, and at least one pair off each line fixes $\lambda$.
This proves the assertion about the fibers, and hence the
dimension bound for five points. Complexity is bounded throughout
by the fixed number and degrees of the matrix minors and linear
conditions.

## 4. Returning to the real metric

By the [degree supplement](https://github.com/srfahd/erdos-827/blob/bae2623db442b175d974d69725c73f20f323914b/degrees.md) it is enough to exclude
$m=5,6$. Form the graph on the $d=[K(\tau):K]$ conjugates of
$\tau$ with edges the $m$ conjugate pairs. This is a regular
simple graph by transitivity, and $d\ge4$. For a nonzero comparison
at the original metric, $p/q$ is defined and nonzero on this
graph, with reciprocal values across edges. An odd cycle would
force the value $1$ or $-1$ at a conjugate, hence $p=\pm q$
identically since $d>3$. We can therefore assume bipartiteness.

For $m=5$ or $6$ the only possibilities are a matching, or
a six-cycle. Indeed $d$ divides $2m$ and the regular degree is
$2m/d$. Four vertices of degree three would form the complete
graph. In the six-cycle case $p/q$ takes one value on each part.
These values are distinct, or again $p=\pm q$. The two cubics
obtained by subtracting these multiples of $q$ from $p$ are
determined projectively by the three roots in their respective
parts. Thus all such comparisons use one fixed two-dimensional
column space. Forbid the $O(n^2)$ triples on this one projective
line as in §2 and apply the selection theorem directly.

For a matching, consider the $m$ metric points of the orbit.
If a line contains at least four, there is such a line through
the original metric by transitivity. Every comparison through
the original metric vanishes on the whole orbit, hence on that
line by its degree. Apply the component argument of §3 of
the affine paper. Otherwise choose any five metric points.
Their ten endpoints are distinct and no four metric points are
collinear. The result follows from §§2–3 by increasing $C$
by an absolute factor.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. They await external
review.
