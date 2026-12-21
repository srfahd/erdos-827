# Four disjoint conjugate pairs and a Sidon selection

**Fahd Afwallah · 21 December 2026 · Research supplement for review**

Use the notation of [Five conjugate metrics](https://github.com/srfahd/erdos-827/blob/bae2623db442b175d974d69725c73f20f323914b/five.md). Let $P$ be
a set of $n$ real planar points with no three collinear. Write $K$
for the field generated over $\mathbb Q$ by all their coordinates.
Consider an admissible positive definite metric

$$
 Q(x,y)=(x+\tau y)(x+\bar\tau y),\qquad \Im\tau>0,
$$

so no four points of $P$ are concyclic in this metric.

**Theorem.** Suppose the orbit of $\{\tau,\bar\tau\}$ over $K$
consists of four pairs with eight distinct endpoints. Then $P$
has a subset of size $\gg n^{2/5}$ in which all unordered triangles
have different circumradii. In particular $n\ge Ck^{5/2}$ suffices
for a rainbow $k$-set in this case, with an absolute constant $C$.

The endpoints form exactly the orbit of $\tau$, since $K$ is real
and complex conjugation interchanges the original two endpoints.
At metric degree four this hypothesis excludes the case of a
four-cycle on the conjugates. The proof leaves open the quadratic
threshold even for four disjoint pairs. Its main selection step
uses a finite hyperbola and bounds the probability for five fixed
points separately from that for two disjoint triangles.

## 1. Counting labels

Let $p$ be an odd prime. Choose one representative of each pair
$\{u,-u\}$ in $\mathbb F_p^\times$, forming a set $H$. For a vector
$z$ of nonzero labels write $z^{-1}$ for its coordinatewise reciprocal.

We will count solutions with all $z_i$ distinct in $H$ to

$$
 Az=e,\qquad A z^{-1}=f. \qquad (1)
$$

Here the rows of $A$ over $\mathbb F_p$ are independent and have
sum zero. For $v$ columns and $r$ rows the bound is $O(p^{v-2r})$
in the following cases.

* $r=0$ or $1$ and $v\le6$.
* $r=2$, $v=5$ or $6$, with no zero column.

For a single row having $s\ge2$ nonzero entries, even without the
sum condition, the two equations on those entries allow
$O(p^{s-2})$ solutions. For $s\ge3$ clear the denominators on
the support. The resulting polynomial is nonzero on the first
affine hyperplane. Indeed over the algebraic closure one can set
one coordinate to zero and keep all the others nonzero there,
leaving a single nonzero term. Now use the polynomial zero bound.
For $s=2$ write $ax+by=e$ and $y=\lambda x+k$, with
$\lambda=-a/b\ne0$. After substitution, the reciprocal equation
gives a polynomial of degree at most two. An identity would require
$f=0$, $k=0$ and $a\lambda+b=0$, hence $\lambda^2=1$. Both signs
are excluded by the labels. This proves the one-row case including
any unused coordinates. The zero-row case is immediate.

Suppose there are two rows and two parallel columns. Take a linear
combination of the rows annihilating the entire parallel class
of size $t\ge2$, and complete it to a row basis, transforming
$e,f$ accordingly. The first row has support $v-t\ge2$ by its
zero sum and nonvanishing. Apply the single-row calculation there.
Once these labels are fixed, the second row has all $t$ remaining
coefficients nonzero. A second application gives the bound.

Assume now that every two columns are independent. Work over the
algebraic closure. Set $V=\ker A$. Any $v-2$ coordinates on $V$
are independent, since the two omitted coordinates can be solved for.
We claim that the closure at infinity of the solutions of (1)
with all coordinates nonzero has dimension at most $v-5$.
Use projective coordinates $[z:w]$ on the affine compactification,
where $Az=ew$. At infinity write $[L]=[z]\in\mathbb P(V)$, a space
of dimension $v-3$. Two zero coordinates already give the desired
bound. Write $A_i$ for the columns.

If just $L_i$ is zero, the equations

$$
 w\sum_j A_j\prod_{k\ne j}z_k=f\prod_k z_k
$$

show, on cancelling $w$ when $f=0$ before taking the closure,
that $f=0$ is impossible in this case. Take a nonzero row
combination $\beta$ annihilating $A_i$, with corresponding
right side $f'$. Clearing denominators using only $j\ne i$
forces $f'=0$ at this point at infinity. Cancelling $w$ in that
equation then gives

$$
 \sum_{j\ne i}\frac{\beta_j}{L_j}=0.
$$

This is a proper condition on $L_i=0$. Each coefficient is nonzero
and the other coordinate forms on that hyperplane have distinct
zero hyperplanes, by independence of any three coordinates on $V$.
Thus the simple poles cannot cancel.

If no $L_i$ vanishes then $f=0$ and $L^{-1}\in V$. Consider in
$\mathbb P(V)\times\mathbb P(V)$ the closed equations

$$
 L_1R_1=\cdots=L_v R_v .
$$

Projection to the first factor is closed, so its image contains the
closure of the possible reciprocal pairs' first coordinates. On any
coordinate hyperplane that image requires disjoint supports for
$L,R$. Each support has size at least three, since each two columns
are independent. For $v=5$ this is impossible. For $v=6$ both
supports then have size three, with each support determining its
vector projectively. The intersection with a coordinate hyperplane
is therefore empty for five and finite for six. By projective
dimension the image has dimension at most $v-5$.

This proves the claim at infinity. Each positive-dimensional affine
component has projective closure meeting infinity in codimension
one, so the affine dimension is at most $v-4$. The sum of degrees over all irreducible components
is bounded by clearing denominators and applying Bézout, taking
only components meeting the nonzero locus. An affine set of bounded
degree and dimension $d$ in fixed ambient dimension has $O(p^d)$
points over $\mathbb F_p$. Indeed on each positive-dimensional
irreducible component slice at the $p$ field values of one
nonconstant coordinate and induct on dimension, using Bézout for
the slice degrees. This proves (1).

## 2. Random marks and a second sample

A shape means a translation class of noncollinear unordered triangles. A subset
is Sidon if distinct ordered pairs of different points have different
differences.

**Selection lemma.** Prescribe at most $Dn^2$ forbidden triples
and $M\le Dn^3$ assignments $(T,U)$ of a triple in $P$ to a shape.
In an assigned conflict the two triangles use at least five distinct
vertices. There exists a Sidon subset avoiding all prescribed triples
and assigned conflicts of size

$$
 \gg_D \min\{\sqrt n,\ n(1+M)^{-1/5}\}.
$$

That is, for an assignment we exclude $T$ together with any translate
of $U$ sharing at most one vertex with $T$.

Use the random homomorphisms and common random offset from
[the translated-triangle selection](https://github.com/srfahd/erdos-827/blob/bae2623db442b175d974d69725c73f20f323914b/translate.md), §1. Explicitly,
map the finitely generated additive group of the points and
specified shape offsets to $\mathbb T^2=(\mathbb R/\mathbb Z)^2$
by two independent homomorphisms with independent uniform images
of a free basis. Add an independent uniform vector to all point
images. For a large constant $B$ depending only on $D$ choose a
prime $B\sqrt n\le p\le2B\sqrt n$. Mark points landing in the boxes

$$
 I_u\times I_{u^{-1}},\quad u\in H,\qquad
 I_j=[j/p,(j+1/3)/p)
$$

using least residues. The expected number marked is
$n(p-1)/(18p^2)$. Images of two distinct points are independent
uniform, as are those of any three noncollinear points, by the
integer character test. The expected number of pairs in the same
box is $O(n^2/p^3)$ and that of marked forbidden triples is
$O(Dn^2/p^3)$.

Keeping one point per occupied box gives a Sidon set. Equality
of differences implies equality of both label differences modulo
$p$ by the rounding error bound $2/3<1$. Given $u-v\ne0$ and
$u^{-1}-v^{-1}$ one obtains $uv$, so the ordered pair is fixed
up to replacing $(u,v)$ by $(-v,-u)$. The second possibility is
excluded by $H$.

We need two more estimates, always requiring distinct labels on
all the indicated vertices.

1. Five fixed distinct points are marked with probability $O(p^{-5})$.
2. A fixed $T$ is marked and some disjoint translate of a prescribed
   shape $U$ is marked with probability $O(p^{-4})$.

For the first estimate take the four offsets of the other points
from the first. For the second take the two offsets of $T$ from
one vertex and the two of a representative of $U$ from one vertex.
No position of the second triangle is specified. In both cases
the four vectors span the real plane and their integer relations
have rank at most two.

We recall the interval estimate of [the selection proof](https://github.com/srfahd/erdos-827/blob/bae2623db442b175d974d69725c73f20f323914b/translate.md),
§1. Choose a shortest nonzero integer relation and a shortest one
independent of it when available, with Euclidean lengths $h_1,h_2$. Retain
only those of length at most $p/100$, say $r$ rows. They remain
independent modulo $p$. For either homomorphism the probability
of prescribed intervals of lengths at most $1/p$ for the four
offset images is

$$
 O\left(p^{-4}\prod_{i=1}^r(p/h_i)\right). \qquad (2)
$$

Indeed the relation lattice is saturated. In rank two the chosen
vectors are a basis, since a nontrivial lattice representative
with both coefficients of absolute value at most $1/2$ would
contradict one of the minimal lengths by the strict triangle
inequality. In rank one the shortest vector is primitive.
The sine of the angle in rank two is at least $\sqrt3/2$ by
minimality after adding or subtracting the first vector. Thus
there are $O(\prod_{i=1}^r(p/h_i))$ relations of norm at most
$2p$, since omitted lengths contribute bounded factors. Majorize
each interval by a translate of a constant times

$$
 \left|\frac1m\sum_{j=0}^{m-1}\exp(2\pi ijt)\right|^2,
 \qquad m=\lfloor p/2\rfloor.
$$

The sine formula gives the majorization when centered at the
midpoint. The Fourier coefficients are $O(1/p)$ and vanish
outside frequencies of absolute value less than $m$. Only
relations survive averaging the product, giving (2).

Expand each retained relation on offsets into a row on the
$v=5$ or $6$ vertices, inserting at each origin the negative
sum of the coefficients based there. The resulting matrix $A$
still has independent rows modulo $p$, each of sum zero. If
$r=2$ it has no zero column. Indeed each entry has absolute value
less than $p$, so a zero column would already vanish over the
integers. For five points this would give two independent affine
relations on four points, impossible by noncollinearity. For
six points each block of three coefficients sums to zero.
A missing column would put both rows on a single difference
in that block and two independent offsets in the other block.
These three vectors admit at most one independent relation.

For any admissible tuple of labels $z$, the offset images are in
intervals of length $2/(3p)$ centered on the prescribed label
differences divided by $p$ in each coordinate. Hence (1) holds
with errors $e_i,f_i$ having representatives of absolute value
at most $2h_i$ by Cauchy–Schwarz. This gives
$O(\prod h_i^2)$ possible error pairs. Use §1 for the label count,
(2) independently in both coordinates, and the independent
uniform offset for the first point to fall in its box. The two
probabilities are bounded by

$$
 O\left(p^{v-2r}\prod h_i^2\cdot
 p^{-8}\prod(p/h_i)^2\cdot p^{-2}\right)=O(p^{v-10}).
$$

For six vertices the test only requires that the four offset
images and the first point meet these conditions. It covers
every possible position of the second triangle at once.

Delete duplicates and one vertex per marked forbidden triple.
The expected size remaining is $\gg_D\sqrt n$ for large enough
$B$. In a Sidon set any prescribed shape occurs at most once,
since a fixed ordered edge of its representative fixes both
endpoints of its image. Thus before a second sample the expected
number of disjoint assigned conflicts is $O(Mp^{-4})$. For an
overlap in one vertex there are at most nine positions of the
second triangle per assignment. The expected number of these
conflicts is $O(Mp^{-5})$.

Keep each remaining point independently with probability

$$
 \delta=c_D\min\{1,(n^{5/2}/(1+M))^{1/5}\}.
$$

Delete one point per surviving conflict. The expected loss is

$$
 O(\delta^6 M p^{-4}+\delta^5 M p^{-5}).
$$

The first term is $O(c_D^5\delta\sqrt n)$ and the second is
$O_D(c_D^4\delta\sqrt n)$ since $M\le Dn^3$. A sufficiently
small $c_D>0$ proves the lemma.

## 3. Finitely many partner shapes

Let the four conjugate metric points be $X_i=(r_i,s_i)$ in
binary factorization, so that the eight projective covectors
$r_i,s_i$ are distinct. As in [the five-pair argument](https://github.com/srfahd/erdos-827/blob/bae2623db442b175d974d69725c73f20f323914b/five.md),
write the binary cubic of a triangle with cyclic edges $a,b,c$ as

$$
 u(r)=\frac{(r\cdot a)(r\cdot b)(r\cdot c)}{\det(a,b)} .
$$

The area formula gives $4\det(Q) R_Q^2=u(r)u(s)$ for the metric
$Q(z)=(r\cdot z)(s\cdot z)$, writing $\det(Q)$ for the determinant
of the Gram matrix. All triangle coefficients are in $K$.
For a tie between cubics $u,v$, conjugation therefore gives

$$
 v(r_i)v(s_i)=u(r_i)u(s_i)\qquad (1\le i\le4). \qquad (3)
$$

Fix $u$. Homogenize these four quadratics in the four coefficients
of $v$ with an extra coordinate $w$. At $w=0$ a nonzero cubic
would have to vanish at one endpoint of each pair, giving four
distinct roots. Thus the projective intersection misses infinity
and is finite. Bézout gives at most sixteen solutions for $v$.

The projective cubic determines three distinct edge directions.
Their unique dependence up to scale determines the triangle up
to translation and common scaling, with the cyclic ordering
chosen to match the directions. Scaling by a factor $t$ multiplies
the cubic by $t$. Thus for a fixed cubic up to sign there are at
most two shapes, interchanged by central reflection. This yields
at most a constant number of partner shapes per triangle. If
$u=\pm v$, corresponding edges have equal differences up to sign,
so two such triangles in a Sidon set necessarily coincide.

## 4. A common edge

If the four metric points lie on one line then every comparison
vanishing at the original metric vanishes on that line by degree
three. The line contains the original real metric and is defined
over the reals since complex conjugation preserves the orbit.
The real-line argument of [the affine theorem](https://github.com/srfahd/erdos-827/blob/bae2623db442b175d974d69725c73f20f323914b/metrics.md), §3,
already supplies a rainbow subset of size $\gg\sqrt n$.

Otherwise the conics through the four metric points form a pencil.
Indeed for each point there is a line through two of the other
three missing that point, since the four are not collinear.
Multiplying by a line through the last point missing the chosen
one proves independence of the four conditions. We only need generators over $K$
if there are two projectively distinct residual comparisons.
In this case their matrices below give those generators directly.

Under binary factorization metric conics correspond to symmetric
three by three matrices on binary quadratics. Indeed substitution
is injective since all binary quadratics factor over the algebraic
closure, and both spaces have dimension six.

For a tie with a shared edge, divide both triangle cubics by its
linear form $\ell$, writing $u=\ell h$, $v=\ell j$. This form
does not vanish at any of the eight endpoints, since it is defined
over $K$ and $[K(\tau):K]=8$. By (3) the symmetric matrix

$$
 hh^{\mathsf T}-jj^{\mathsf T}
$$

belongs to the pencil. Apart from $u=\pm v$ it has rank two,
since proportionality would force the factor to be $\pm1$ by
evaluation at the positive definite metric. If the determinant
on the pencil is nonzero as a polynomial, there are at most
three projective possibilities. Each gives a fixed two-dimensional
column space containing $h$.

Suppose instead that the pencil is singular throughout and
contains two projectively distinct rank-two comparisons. With
just one, its column space suffices. Use the two comparisons as
generators over $K$. By simultaneous congruence write them as

$$
 \begin{pmatrix}P&0\\0&0\end{pmatrix},\qquad
 \begin{pmatrix}X&y\\y^{\mathsf T}&z\end{pmatrix}
$$

with $P$ invertible of order two. The determinant of the first
matrix plus $t$ times the second is

$$
 t z\det(P+tX)-t^2 y^{\mathsf T}\operatorname{adj}(P+tX)y .
$$

Its vanishing gives $z=0$. If $y=0$ all rank-two matrices have
a common column space. Otherwise change the first two coordinates
over $K$ to make $y=(1,0)^{\mathsf T}$. Then $P_{22}=X_{22}=0$.
Both matrices are supported on the first row and column.
Reversing the congruence gives generators $f\odot g_1,f\odot g_2$
with $f,g_1,g_2$ binary quadratics over $K$, the $g_i$ independent,
and $f\odot g=(fg^{\mathsf T}+gf^{\mathsf T})/2$.

Since $f$ is nonzero at all eight endpoints by degree, vanishing
of both generators gives

$$
 g_1(r_i)g_2(s_i)-g_1(s_i)g_2(r_i)=0\qquad (1\le i\le4).
$$

The nonzero alternating biform on the left in variable $r,s$
is divisible by $r_0s_1-r_1s_0$. The quotient is symmetric of
bidegree $(1,1)$, hence a nonzero linear metric equation through
all four points, a contradiction.

We are left with boundedly many fixed two-dimensional spaces of
quadratics containing the residual $h$. Each costs $O(n^2)$
triangles. The two roots of $h$ specify the two residual edge
directions, whose edges meet at the opposite vertex. At most
one root is common to the entire space, so choose an ordered
edge from this vertex whose root is not common. Its root determines
$h$ projectively by one nonzero linear condition on that space.
The other direction now determines at most one further point
from the same vertex by no three collinear. This proves the count.

Forbid these triples and assign to each triangle the boundedly
many partner shapes from §3 for ties with $u\ne\pm v$. There
are $M=O(n^3)$ assignments. The selection lemma handles disjoint
triangles and those meeting at one vertex. The forbidden triples
and the Sidon property handle every remaining tie. This proves
the theorem.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. They await external
review.
