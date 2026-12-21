# Circumradii in three arrays and in group tables

**Fahd Afwallah · 21 December 2026 · Research note for review**

Let $P$ be any finite set in the real Euclidean plane with no three
points collinear and no four concyclic. This is the general position
condition of [Erdős 827](https://erdosproblemaday.com/problem/827).
Write $R(X,Y,Z)$ for the circumradius of three distinct points.
We study a possible source of many repeated radii on such sets.

**Theorem 1.** Fill three $s$-by-$s$ arrays $X_{ij},Y_{jk},Z_{ki}$
with points of $P$. Require each row and each column of each array
to have distinct entries. Repetitions elsewhere are allowed, even
between arrays. Given arbitrary positive numbers $r_i$, the number of
index triples with distinct point entries satisfying

$$
 R(X_{ij},Y_{jk},Z_{ki})=r_i \qquad (1)
$$

is $O(s^{3-1/63})$. If all the prescribed radii are equal, the
bound is $O(s^{3-1/56})$. All constants are absolute.

**Corollary 2.** Let $G$ be any finite group of order $s$ and
$A,B,C:G\to P$ any three injections. For a fixed $r>0$,

$$
 \#\{(g,h)\in G^2:R(A(g),B(h),C((gh)^{-1}))=r\}
 \ll s^{2-1/56},
$$

where only genuine triangles are counted. These triangles determine
$\gg s^{1/56}$ distinct radii for sufficiently large $s$.

Indeed set $X_{ij}=A(i^{-1}j)$, $Y_{jk}=B(j^{-1}k)$ and
$Z_{ki}=C(k^{-1}i)$. Each pair $g,h$ arises exactly $s$ times,
and at most $3s$ of the pairs have two equal point entries by
injectivity. This proof includes noncommutative groups. The
conclusion applies in particular to every group labelling of a
general-position set itself.

The pattern with $3s^2$ distinct entries and all triples of the
same radius arises in [an abstract model](https://github.com/srfahd/erdos-827/blob/8a34213006a7a99c9c9789a7d96fde11e54a4498/notes/cartesian.md)
of the obstruction left by the [nested estimate](https://github.com/srfahd/erdos-827/blob/8a34213006a7a99c9c9789a7d96fde11e54a4498/nested.md).
There every vertex lies in $s$ triples and every pair in at most one.
The theorem rules out even a fixed positive density of the indicated
triples as $s$ tends to infinity. It does not impose this pattern
on general families of equal-radius triangles. In particular it
does not determine the unrestricted rainbow threshold or give a
power saving for arbitrary triples of a prescribed circumradius.

## 1. Six auxiliary comparisons

Replace the three copies of $P$ by disjoint colour classes, keeping
at least $1/27$ of the successful triples. Indeed colour each point
independently with one of three colours and require that the $X,Y,Z$
entries have their respective colours. Keep the arrays intact but
call only the retained triples edges. Write $\delta s^3$ for their
number. We may suppose $\delta s\ge 24$, since otherwise the
desired bound follows at once.

At least half the edges have each pair of indices in at least
$\delta s/6$ edges. In fact each of the three types of low-degree
pairs accounts for at most $\delta s^3/6$ edges. On each index axis
independently sample two distinct auxiliary indices uniformly. For
each of these good edges, the probability that replacing any one
index by either of the two auxiliary indices in its axis always
gives an edge is $\gg\delta^6$, even requiring both auxiliary
indices to differ from the original one. Fix the six indices to
retain a set of at least $c\delta^7 s^3$ edges with all six
replacements present in the original coloured edge set.

Call the auxiliary indices $0,1$ on their respective axes by
relabelling. Form the records

$$
 \begin{aligned}
 U_i&=(X_{i0},X_{i1},Z_{0i},Z_{1i},r_i),\\
 V_j&=(Y_{j0},Y_{j1},X_{0j},X_{1j}),\\
 W_k&=(Z_{k0},Z_{k1},Y_{0k},Y_{1k}).
 \end{aligned}
$$

They are distinct within each list. Use ambient dimensions $9,8,8$
or $8,8,8$ if the radius is fixed and its record entry suppressed.
The two auxiliary radii $r_0,r_1$ are fixed constants.

For each retained edge the point $X_{ij}$ is one of at most
eight candidates determined by $(U_i,V_j)$. The pairs
$Y_{jl},Z_{li}$ for $l=0,1$ each prescribe at most two circles of
radius $r_i$. Their four entries are distinct by the colouring and
the row and column conditions. No circle belongs to both lists.
Intersect the two lists of circles pairwise. The same reasoning
applies to $Z_{ki}$ from $(W_k,U_i)$ and to $Y_{jk}$ from
$(V_j,W_k)$, using $r_0,r_1$ for the latter.

All these tests define a constructible relation of bounded complexity
over $\mathbb C$ on $(U,V,W,X,Y,Z)$ containing every retained
tuple. Require genuine triangles, nonzero squared distances for
distinct points in each test, the cleared circumradius equations
including (1), nonzero radii, and the nonvanishing circle determinant
on the four auxiliary points in each reconstruction. The determinant
uses the columns $1,x,y,x^2+y^2$. Over $\mathbb C$ a circle of
nonzero radius is irreducible. Two distinct such circles meet in
at most two affine points by subtraction. Thus the finite choices
above also hold over algebraically closed extension fields.

## 2. Passing from many edges to one dominant component

We claim that if the retained edge density on the three lists is
$\epsilon$, then

$$
 \epsilon\ll s^{-1/d},\qquad d=9\ \text{or}\ 8
 \qquad (2)
$$

with $d$ the largest record dimension. We describe the quantitative
reduction here and prove the geometric contradiction in §§3–5.
Combining (2) with $\epsilon\ge c\delta^7$ proves Theorem 1.

Start with the three full complex record spaces as irreducible
varieties $A,B,C$. During the argument keep sublists on these
varieties and use the original retained edges on the sublists.
A restriction always reduces one dimension by at least one.
All complexities are bounded by absolute constants since at most
$3d$ restrictions are made. We use Bézout and
[bounded-complexity Chevalley, Guth–Zahl Theorem 2.4](https://arxiv.org/pdf/1503.02173#page=3).
In particular boundedly many projections, Boolean operations
and quantifiers in bounded dimensions preserve bounded complexity.
Taking components does too. For closed sets this follows from
Bézout and equations of bounded degree for each irreducible
component. For instance a degree-$D$ variety is separated from
each exterior point by a polynomial of degree at most $D$, by
generic linear projection to one dimension above its dimension,
then one takes a basis of the space of such vanishing polynomials.

At the current edge density $\epsilon'$ consider this alternative.

* If a proper subvariety of bounded complexity in any one record
  space contains at least $c_1\epsilon'$ of that list, restrict
  to such a variety **provided** the density on the restricted
  product is still at least $c_1\epsilon'$. We require the new
  variety irreducible and allow a sufficiently small constant
  $c_1>0$ depending only on the current complexity bounds.
* If the current smallest list has size $O(1/\epsilon')$, we
  are done. Each list has undergone at most $d-1$ restrictions
  if its space still has positive dimension. Thus on such a list
  $s\epsilon^{d-1}\ll 1/\epsilon$, as needed. If a space has
  become a point, its original list has distinct records, so
  $s\epsilon^d\ll1$ directly.

Here is why one of these alternatives must apply. Intersect the
constructible relation of §1 with the record constraints
$A\times B\times C$ and decompose its closure into irreducible
components. Ignore components missing the relation. We can
work throughout with components invariant under complex conjugation.
If one is not invariant, all its real points lie on the intersection
with its conjugate, so restrict the relation to that intersection
and repeat, lowering dimension. Each resulting component contains
a dense open subset satisfying the tests. In particular generic
squared distances and triangle determinants needed in §1 are
nonzero. All three record spaces can be assumed invariant too,
by the same intersection argument when restricting a real list.

A component not dominant onto $A\times B\times C$ contributes
record triples in a proper closed subset of bounded complexity.
On a dominant component let $(U,V,W,X,Y,Z)$ be the generic tuple.
The last three entries are algebraic over the corresponding pairs
of record fields. Consider the plane closure of $X$ over the
algebraic closure of $\mathbb C(U)$. We call the component
exceptional if this image lies on a line or circle, or is a point.
Make the same test for $X$ given $V$ and for the four other
analogous choices.

On an exceptional component, outside a proper closed subset in
the conditioning factor, all possible $X$ for any fixed $U$ lie
on boundedly many lines or circles. To justify uniformity, consider
the generic fiber over $A$. Its geometric components are conjugate
over the function field since the generic fiber is integral before
algebraic closure. Their number is bounded by the degree bound
on the fiber. On each component a nonzero equation of the form
$e Q(X)+f X_1+g X_2+h=0$, $Q(X)=X_1^2+X_2^2$, vanishes. The
condition that the whole fiber is covered by this bounded number
of nonzero equations is first-order over the algebraically closed
field, quantifying their coefficients. It holds generically, hence
on a nonempty open subset with complement of bounded complexity
by Chevalley. Even for complex coefficients any one equation
contains at most three points of $P$, by taking a nonzero real
or imaginary part. By row injectivity there are $O(1)$ possible
$j$ per $i$ there. The same count uses column injectivity when
the other parameter is fixed.

The next sections rule out every nonexceptional dominant component.
Consequently unless the smallest list is $O(1/\epsilon')$, at
least half the edges are covered by boundedly many proper closed
conditions on the product of the three record spaces. This gives
the stated restriction step, as we now detail.

First ignore vertices in each list with degree below $\epsilon'/12$
times the product of the other two list sizes. This loses at most
a quarter of the edges. On the surviving vertices some polynomial
not identically zero on $A\times B\times C$ vanishes on a fraction
$\gg\epsilon'$ of the original product size. A proper closed
condition on just one factor is allowed here. A polynomial on a
product with that many zeros puts a fraction $\gg\epsilon'$ of
one original list, all surviving, in a proper subvariety of bounded
degree. Indeed, expand in a basis of polynomial restrictions on
$A$ of the requisite degree. If at least half the zeros occur over
pairs in $B\times C$ giving a nonzero restriction on $A$, fix such
a pair with many zeros. Otherwise a nontrivial coefficient vanishes
on $\gg\epsilon'$ of the original pair count among the surviving
pairs. Repeat with that coefficient on $B\times C$. Choose an
irreducible component containing many of the resulting vertices,
descending through intersections with conjugates as necessary.
Keep those high-degree vertices on that component and the original
current lists on the other two axes. This last point ensures
the asserted lower bound on the new density. The constants for
the next step are determined by these degree bounds alone.
This completes the reduction.

## 3. Independent choices of conjugates

Suppose we have a nonexceptional dominant component. Work with
its generic tuple in an algebraic closure of its function field.
Complex conjugation on the constants fixing the generic Cartesian
coordinates is an automorphism of the function field by invariance.
Extend this automorphism to the algebraic closure. We only need
its action on the indicated coordinates and stability of their
algebraic closures. Put $K=\mathbb C$, write $L_1,L_2,L_3$ for
the algebraic closures of $K(U),K(V),K(W)$ there, and $L_{12}$
etc. for the analogous closures from two parameters. Set
$F=L_1L_2L_3$. Thus $X\in L_{12}^2$, $Y\in L_{23}^2$,
$Z\in L_{31}^2$. The radius $r$ in (1) is in $L_1$. Dominance
makes the three parameter tuples independent over $K$, in the
sense that their transcendence degrees add.

For independent tuples $U,V,W$ we have

$$
 L_{12}\cap (L_{13}L_{23})=L_1L_2.
$$

Indeed, express an element of the intersection rationally in finitely
many elements of $L_{13},L_{23}$. Specialize $W$ to a sufficiently
general point of $C(K)$ holding $L_{12}$ fixed. Each of the finitely
many elements from $L_{13}$ satisfies a monic polynomial over
$K(U,W)$, and likewise on the other side. Their specializations
belong to $L_1,L_2$, respectively. To justify the specialization,
work over $L_{12}$ on $C$, adjoining the finitely many algebraic
elements and the inverse of the denominator. After localization
this is a finite integral extension, so any point of the resulting
open set lifts. The points $C(K)$ are dense even over $L_{12}$,
by expansion in a $K$-basis. This proves the intersection.
Since $L_{12}$ is Galois over $L_1L_2$, it is linearly disjoint
from $L_{13}L_{23}$ over that field. In particular any conjugate
of $X$ over $F$ can be chosen while fixing $Y,Z$, and similarly
for both other points. All these choices may be combined.

Use isotropic coordinates $(p,q)=(x+iy,x-iy)$, with $Q(p,q)=pq$
and $J$ a quarter-turn. If $a,b$ are two points with $Q(a-b)\ne0$,
the two centers for the generic radius $r$ from $U$ are

$$
 \frac{a+b}{2}\ \pm\ \frac{J(a-b)}{2}\sqrt{D(a-b)},
 \qquad D(v)=\frac{4r^2-Q(v)}{Q(v)}.
$$

The circumcenter of our triple is rational in the three points.

Each point has at least two conjugates over $F$. For instance,
if $Y\in F^2$, then $D(X-Z)$ is a square in $F(X,Z)$. Hold $U$
fixed, taking $L_1$ as constants. The square identity is already
defined on the product of two varieties over $L_1$, using a finite
extension of $L_1(V)$ for $X$ and one of $L_1(W)$ for $Z$, including
the finitely many one-parameter coefficients needed in the identity.
These are independent factors because $V,W$ are independent over
$L_1$. Each conditional plane image is either the plane or an invariant
curve other than a line or circle. On such a curve either isotropic
coordinate has degree at least two on its smooth model. Indeed the
degrees agree since the extended conjugation exchanges the two coordinates and bidegree $(1,1)$ or less would give
a line or circle. Thus there is a divisor on the product along which
$p_X=p_Z$ but $q_X\ne q_Z$, with simple vanishing of the first
difference. This gives a simple pole of $D(X-Z)$, a contradiction.

For precision, take the geometric generic fibers over the common
first coordinate, with the two factors taken independently. Each
pair of components gives a component of their product. Descending
its generic point gives a divisor dominant over both varieties.
Indeed each component under algebraic base extension dominates
its original irreducible generic fiber. On smooth open sets where
both coordinate maps are smooth, the equation $p_X-p_Z=0$ cuts
the divisor with multiplicity one, by generic smoothness in
characteristic zero. We call such divisors moving. On a curve
image every value of the second coordinate above a generic first
one occurs on some component by dominance after base extension.
On a plane image the second coordinate is transcendental over the
first, and varies independently of the opposite factor. This
proves the asserted choice of unequal second coordinates.
For the other two choices of the point to conjugate, hold the
shared record of the two remaining points fixed. Then $r$ belongs
to one factor and is a unit on every moving divisor.

Changing just $X$ to a distinct conjugate must change the center.
Otherwise the center would be algebraic over $L_{12}$, since it
is at the given distance $r$ from two distinct elements $X,X'$ of
that plane and $r\in L_1$. A nonzero-radius circle cannot
contain two distinct points with the same isotropic coordinate,
as one sees from its product equation. This would place $Z$ on a circle over
$L_{12}$, contrary to its conditional closure over $L_1$, which
is unchanged by extension of constants from $L_1$ to $L_{12}$ since $L_{13}$ and $L_{12}$ are independent over $L_1$. The same
holds for changing $Z$. If changing only $Y$ to $Y'$ preserved
the center, conjugate $X$ independently while fixing $Y,Y',Z$.
This gives two distinct centers whose circles contain $Y,Y',Z$.
Two distinct circles of the same nonzero radius have at most two
common points, even over the complex plane. Also $Z$ is distinct
from $Y'$ by independence of conjugates. This is impossible.
As each of the conjugate points gives a center on the same pair
of unchanged points, and there are at most two such centers,
there are precisely two conjugates of each point, and the two
corresponding centers sum to the sum of the two unchanged points.
Write $X_0,X_1$ etc.
for the choices. Summing the four centers with $Z$ fixed in two
orders gives

$$
 X_0+X_1=Y_0+Y_1=Z_0+Z_1.
$$

The common half-sum belongs to $L_{12}\cap L_{23}\cap L_{31}=K$
and is real by conjugation. Translate it to zero. The choices are
now $\pm X,\pm Y,\pm Z$.

In the quadratic extension $F(X,Y,Z)/F(X,Z)$, both centers through
$X,Z$ and through $-X,Z$ obtained with the same $Y$ change under
the nontrivial automorphism. Hence both corresponding square roots
generate that extension and

$$
 D(X-Z)/D(X+Z)\quad\text{is a square in } F(X,Z). \qquad (3)
$$

Neither argument of $D$ has squared length zero or $4r^2$, by the
two distinct centers and generic conditional variation.

## 4. The two conditional curves

Hold $U$ fixed and scale by $1/r$ so the radius is one.
Use a product of two varieties carrying (3) as above. For a common generic value $a$ of $p_X,p_Z$ put
$\beta=a q_X$, $\delta=a q_Z$. For generic points on any pair of geometric
fiber components as in §3, one has

$$
 \beta=\delta\qquad\text{or}\qquad \beta+\delta\in\{0,2\}. \qquad (4)
$$

Indeed for unequal values the simple pole of $D(X-Z)$ must be
matched in parity by $D(X+Z)$, forcing $Q(X+Z)=0$ or $4$.
For a plane image the free second coordinate would violate (4) generically. Thus only curves remain and the relation holds for all pairs of values over the generic first coordinate.

The two finite fiber sets both have size at least two, and each
value is nonconstant since $Q$ is nonconstant on either curve.
The possible neighbors of $b$ in (4) are $b,-b,2-b$. For distinct
$b,b'$ their neighbor sets overlap in at least two elements only
when $b'=-b$ or $b'=2-b$, in which cases the overlap is precisely
$\{b,b'\}$. This follows by direct comparison, using nonconstancy
to exclude exceptional numerical values. Thus the fibers agree and
are exactly $\{b,-b\}$ or $\{b,2-b\}$. In particular both images
are the same irreducible curve $H$ of bidegree $(2,2)$.

In the second case the curve is preserved by $(p,q)\mapsto(p,2/p-q)$
and by the conjugate map $(p,q)\mapsto(2/q-p,q)$. Their composition
fixes $h=pq$ and multiplies $p$ by $h/(2-h)$. This contradicts
finiteness of the generic fiber of nonconstant $h$.

In the first case $H$ is preserved by each coordinate sign change.
Its irreducible equation is even in each coordinate, since an odd
equation would have a coordinate factor. Thus

$$
 A p^2q^2+B p^2+C q^2+E=0. \qquad (5)
$$

## 5. Excluding the last curve

Consider a generic $x$ on $H$. There are four intersections $z$
with $H$ of the circle $Q(x-z)=4$, counted with multiplicity
in $\mathbb P^1\times\mathbb P^1$ by bidegrees. All are affine
and smooth on $H$ for generic $x$. Indeed the circle has points
at infinity with the other coordinate equal to the corresponding
coordinate of $x$, and no fixed affine point can be on all these
circles. Each intersection varies dominantly with $x$.

Here $Q(x+z)\ne0$, because a single opposite coordinate forces
$z=-x$ or a single sign change by the two-point fibers, giving
$Q(x-z)=4Q(x)$ or zero. Also $Q(x+z)\ne4$. Otherwise
$z=\lambda Jx$ with $\lambda^2=(4-h)/h$, $h=Q(x)$.
Substitution in (5) and elimination of $Bp_x^2+Cq_x^2$
give $A h(4-h)+E=0$, impossible since $h$ is nonconstant
and $A=E=0$ would make (5) reducible.

By (3) every intersection multiplicity is even. Indeed the
projection maps from the two varieties carrying (3) onto $H$
are smooth on dense open subsets in characteristic zero and
retain all moving divisors with their generic multiplicities.
Equivalently one can work on smooth models of the two copies of
$H$, then pull back the divisor by the independent maps.

An intersection of order at least three cannot persist. Differentiate
on the moving correspondence, writing primes for differentiation in
a local parameter. Tangency gives $(x-z)\cdot z'=0$, and the distance
identity also gives $(x-z)\cdot x'=0$. Order at least three gives
$Q(z')=(x-z)\cdot z''$ by differentiating twice in the second curve
with the first point held fixed. Differentiating the tangency along
the correspondence would now imply $x'\cdot z'=0$. But both
derivatives are nonzero and lie in the same nonisotropic line.

There must therefore be two distinct double contacts. They are
$x\pm2n$, where $n$ is either unit normal at $x$, and both have
the same normal direction as $x$. Repeating at each new generic
point gives $x+2rn\in H$ for every positive integer $r$.
This forces a line component, a contradiction.

This proves the contradiction required in §2 and finishes the proof.

## 6. Finite checks

The small case $s=2$ admits equality on all eight triples. Take
eight unit vectors $u_{ijk}$ and use the sum over the missing
index for each entry of each array. At a triple the three
entries are at unit distance from $u_{ijk}$. The script
`experiments/arrays.py` gives rational vectors and checks
all triples and quadruples of the twelve entries for general position.
It also compares the radius counts in the group and array models
for six labellings using the symmetric group on three letters.
These finite tests are separate from the asymptotic proof.

## 7. Why the array estimate alone cannot close the gap

The abstract colouring proposition of [rich comparisons](https://github.com/srfahd/erdos-827/blob/8a34213006a7a99c9c9789a7d96fde11e54a4498/pivots.md)
§4 can be strengthened as follows. In that proposition there are
$N$ vertices, $M=\lceil N^{212/205}\rceil$ colours on unordered
triples, no equal colours on triples sharing two vertices, and
largest rainbow size $\asymp(M\log N)^{1/5}$. One may keep all
its conclusions while requiring **simultaneously** for every
array in Theorem 1 and every choice of prescribed colours $r_i$
that at most $O(s^{5/2})$ index triples succeed. Here success
requires three different vertices with the prescribed colour.
Thus even a stronger array bound together with the numerical
constraints of that proposition would be insufficient for a
better power in selection. These abstract colourings are not
realizable as circumradii in general position.

Choose the uniform proper colouring used there. We first claim
that with probability tending to one, whenever $l\le\sqrt N$,
three $l$-by-$l$ arrays, this time allowing blanks but with all
filled entries **globally distinct**, have at most $12l^2$
successes. A success uses three filled cells. For any fixed
choice of these arrays and colours, $H=12l^2$ successful
index triples require prescribed colours on $H$ distinct
unordered triples. The probability of these specified colours
is at most $(2/M)^H$ by the conditional estimate in that proof.
Thus for $l\ge12$ a union bound gives

$$
 (N+1)^{3l^2} M^l\binom{l^3}{H}(2/M)^H
 \le (N+1)^{3l^2} M^l (e l/(6M))^{12l^2}
 \le N^{-2l^2}
$$

for sufficiently large $N$. Sum over $l$, with smaller $l$
automatic. Intersect this high-probability event with those
of the cited proposition.

Now take any arrays of side $s$ as in Theorem 1, so $s\le N$.
For sufficiently large $s$ sample $l=\lfloor\sqrt{s}/10\rfloor$
indices uniformly without replacement on each axis, independently
across axes. Blank every cell whose entry occurs more than
once anywhere in the three sampled arrays. Fix a success and
condition on sampling its three indices. Each of its three
entries occurs in at most $s$ cells in each array. Among the
other occurrences per array, at most two can share exactly
one of the fixed indices by row and column injectivity. None
can share both, because the three fixed cells contain
distinct entries. Each occurrence sharing one is retained
before blanking with probability at most $l/s$, and each
sharing neither with probability at most $(l/s)^2$. Thus
the chance the success survives blanking, under the conditioning,
is at least $1-9(2l/s+l^2/s)\ge1/2$ for large $s$.

If the full number of successes was $T$, the expected surviving
number is at least $T(l/s)^3/2$, and the blanked arrays always
have at most $12l^2$. Therefore $T\ll s^3/l\ll s^{5/2}$.
Bounded $s$ can be absorbed in the constant.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these arguments at Fahd Afwallah's request. They await external review.
