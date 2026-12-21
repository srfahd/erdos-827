# A four-cycle of conjugates

**Fahd Afwallah · 21 December 2026 · Research supplement for review**

Take $P$, $K$ and $Q$ as in
[the five-pair note](https://github.com/srfahd/erdos-827/blob/bae2623db442b175d974d69725c73f20f323914b/five.md).
For this argument $P$ needs no three collinear, and $Q$ must be
positive definite. We will not need to exclude four concyclic points.

**Theorem.** Suppose the graph of conjugate pairs of the metric is a four-cycle.
Then $n\ge Ck^3$ suffices for a rainbow $k$-subset. We include
comparisons with zero matrix in the count.

Let $a,b$ be the two vertices of one part, with $a$ the endpoint of
the original metric in that part. Conjugation interchanges the two
parts because it sends $a$ to its neighbor $\bar a$. Thus all four
vertices are nonreal, and the other part is $\bar a,\bar b$.

Use a variable $s$ for the dual projective line, with the functional
$(-s,1)$ having kernel of slope $s$. We express the four vertices
in this same coordinate. Represent each triangle by its real cubic
$p(s)$ as in §1 of the five-metric argument, up to sign. It has
three distinct real roots, so it is nonzero at all four vertices.
Partition the triangles by equality of the original circumradius.
For any two cubics $p,q$ in one class, $q/p$ is constant on $a,b$
and takes the reciprocal value on the other part. Indeed the tie
holds at all conjugate metrics. The constant has modulus one.

There is a real linear operator $J$ on real binary cubics multiplying
the values on $a,b$ by $i$ and those on $\bar a,\bar b$ by $-i$.
This follows by interpolation at four distinct points. Write $r=Jp$.
All the class cubics have the form
$$
 q=p\cos\theta+r\sin\theta.
$$
Moreover $H=p+i r$ is determined up to a factor of modulus one by
the class, since $J^2=-I$. We have
$$
 H(s)=u F(s)(s-z),\qquad F(s)=(s-a)(s-b).
$$
Here and below we may choose a common real coordinate chart avoiding
infinity for all edge slopes and all the finitely many residual roots
$z$, by a generic real change of axes. This is legitimate after
forming the conjugate equations since a change of axes transports
their four dual points together and multiplies all transformed
cubics by the same nonzero scalar, with the usual change of variable.

First forbid all triangles from classes with $z$ real. For them the
other two roots $t,v$ obey $F(t)\overline{F(v)}-
\overline{F(t)}F(v)=0$. This follows by writing $p=\Re H$.
For any real $t$ there are at most two such $v$, since the polynomials
$F,\bar F$ are independent and neither vanishes at $t$. Given the
ordered side of slope $t$ beginning at the intersection of those
two sides, the slope $v$ gives at most one other endpoint by no
three collinear. This forbids only $O(n^2)$ triples.

## Displacements on a rational graph

For every remaining class $c$ the cubics $p,r$ have no common
projective root. A common root would be real because $p$ has only
real roots, and $H$ has none. For each real slope $s$ the only
possible class cubic having that root, up to sign, is therefore
$$
 q_s(X)=\frac{p(s)r(X)-r(s)p(X)}{\sqrt{p(s)^2+r(s)^2}}.
$$
If the side of slope $s$ has displacement $(h,hs)$, then
$$
 h^2=D_c(s):=
 \frac{\operatorname{disc}_X\left(
 (p(s)r(X)-r(s)p(X))/(X-s)\right)}
 {p(s)^2+r(s)^2}.                                      \qquad (1)
$$
In fact, for slopes $s,t,v$ the cyclic horizontal displacements
are $\lambda(t-v),\lambda(v-s),\lambda(s-t)$ by closure.
Substitution in the edge product divided by the determinant gives
$\pm\lambda(X-s)(X-t)(X-v)$. Dividing by $X-s$ and taking the
quadratic discriminant proves (1).

The rational functions in (1) have bounded degree and each occurs
for at most two classes. To see the latter, conjugate coefficients
when writing $\bar H$. The denominator is
$H(s)\bar H(s)=|u|^2 F(s)\bar F(s)(s-z)(s-\bar z)$.
At $s=z$ the quadratic inside the discriminant is a nonzero
multiple of $F(X)$, since $\bar H(z)\ne0$ by coprimality. Thus
no cancellation occurs at $z$ or $\bar z$. If either point is a
root of $F\bar F$, the denominator has a double root there.
Consequently the poles off the fixed four roots together with the
double poles among those roots determine $\{z,\bar z\}$. For a
chosen $z$, (1) is proportional to $|u|^2$ and is not identically
zero. This determines $|u|$ and hence $H$ up to phase. Cubics
differing by a change of phase of $H$ give the same radius at the
original metric.

For any fixed ordered edge in a class there are only boundedly
many possible triangles. Indeed $q_s$ fixes all three directions
and then the other vertex is an intersection of two specified lines.

## Counting the ties

Write $m_c$ for the number of triangles in class $c$ and $m_{c,A}$
for the number containing $A$. For each $A$ the distinct points
$$
 \left(\frac{B_y-A_y}{B_x-A_x},(B_x-A_x)^2\right),\qquad B\ne A,
$$
number at most $n$, with no repetitions by no three collinear.
The number $m_{c,A}$ is bounded by an absolute constant times the
number of these points on the graph of $D_c$. Distinct graphs meet
only boundedly often by (1). For $J$ distinct graphs with more
than $M\sqrt n$ points each, their total number $I$ of incidences
satisfies $I^2\le n(I+C J^2)$ by Cauchy–Schwarz. Thus $I\le 2n$
for $M^2>2C$. The multiplicity bound of two shows the rich graphs
contribute $O(n^2)$ to $\sum_c m_{c,A}^2$. The others contribute
$O(n^{5/2})$ since $\sum_c m_{c,A}\le n^2$. Summing over $A$
bounds the number of five-point ties by $O(n^{7/2})$.

For a fixed class, (1) puts all its displacements on a plane
algebraic curve of bounded degree by substituting $s=y/x$ and
$h=x$ and clearing denominators. The equation is nonzero since
$x^2$ varies at fixed slope. A line component has $O(n)$ ordered
pairs with displacement on it by no three collinear. For each
nonlinear irreducible component $G$ count incidences between $P$
and the translates $A+G$ for $A\in P$. All translates are distinct
since invariance by a nonzero translation would force a line in
$G$ by polynomiality. Any two meet boundedly often by Bézout and
any two points lie on boundedly many by applying the same argument
to translates of $-G$. The usual crossing argument gives
$O(n^{4/3})$ incidences. In detail, nonreal components have only
boundedly many real points by intersection with their conjugates.
Take components irreducible over the complex numbers. Use generic
axes so the leading coefficient in the vertical variable is constant.
Cut each real component by the vertical lines through singularities
and vertical tangencies into boundedly many simple arcs, at a cost of
$O(n)$ incidences. Join consecutive incident points along each
arc. Edge multiplicity is bounded by the two-point property,
and the drawing has $O(n^2)$ crossings by the two-curve property.
Keeping one edge per pair and using the crossing lemma gives
the stated bound. Hence $m_c=O(n^{4/3})$ for each class. There are
$O(n^{13/3})$ disjoint ties by $\sum_c m_c\le n^3$.

Four-point ties number $O(n^3)$. Given a triangle and its shared
edge, formula (1) and the uniqueness up to sign of $q_s$ leave only
two possible assignments of the other directions to the two endpoints.
This fixes the other vertex. In fact if the assignments differ,
the two candidate vertices are opposite about the midpoint of the
shared edge. Such a tie is a parallelogram and cannot survive in
a Sidon set.

Finally sample the points independently at rate $\rho=\delta n^{-2/3}$.
Delete one point for each surviving forbidden triple or tie. The
expected loss is
$$
 O(n^2\rho^3+n^3\rho^4+n^{7/2}\rho^5+n^{13/3}\rho^6).
$$
Taking the absolute constant $\delta>0$ small enough leaves
$\gg n^{1/3}$ points, proving the claim.

## Additional bound for six points

After removing a further $O(n^2)$ forbidden triples, the retained
classes satisfy
$$
 \sum_c m_c^2\ll_\epsilon n^{80/19+\epsilon}.             \qquad (2)
$$
This strengthens the disjoint-pair estimate separately. Independent
sampling at the density suggested by (2) still encounters the
four-point obstruction.

Forbid triangles with $z=a$ or $b$. Each choice puts all the cubics
in a fixed two-dimensional real space spanned by the real and
imaginary parts of $F(s)(s-z)$. They have no common real root,
so any given ordered edge fixes the cubic up to scale and permits
only boundedly many completions. This costs $O(n^2)$ triples.
For every remaining class, $H$ and $\bar H$ are coprime with three
simple roots each. At a root $w$ of $H$, the quadratic in (1)
is a nonzero multiple of $H(X)/(X-w)$, with nonzero discriminant.
The conjugate argument applies at roots of $\bar H$. Thus (1) has
six distinct simple poles, with numerator and denominator coprime.

The displacement curve $G_c$ obtained as the closure of
$$
 (x,y)=(h,hs),\qquad h^2=D_c(s),\qquad h\ne0
$$
is irreducible over $\mathbb C$, since $D_c$ has a simple pole and
is therefore not a square in $\mathbb C(s)$. Taking the closure
of the image is legitimate by irreducibility, or by the rational
inverse $s=y/x$, $h=x$. This curve is centrally symmetric. If it were a line, it would
therefore pass through the origin, contrary to its varying slope. Its center is unique, as two
centers would give a nonzero translation symmetry. Therefore equal
curves $A+G_c=B+G_{c'}$ require $A=B$, and hence $D_c=D_{c'}$ by
the inverse formula. In particular these translates have multiplicity
at most two.

The curves $A+G_c$ lie in a bounded-complexity family of dimension
at most five. For explicit coefficient equations write $D_c=N/L$
as in (1), with $\deg N\le4$, $\deg L=6$. The bound for $N$
follows since the polynomial divided by $X-s$ is of bidegree
at most $(2,2)$ after division. An irreducible defining equation
before translation is
$$
 x^6 L(y/x)-x^4 N(y/x)=0.
$$
It is irreducible in the localization at $x$ by coprimality
and the nonsquare property, and has no factor $x$ by the degree
of $L$. Its coefficients after translation are polynomial in
the two coordinates of $A$, $\Re z,\Im z$ and $|u|$ by choosing
the phase of $u$ to be real and positive. The projective closure
of this polynomial image has bounded degree by elimination.
Its dimension is five since the parameters are determined up to
finitely many choices on the open real domain used above.

Take $J$ classes with $R\le m_c<2R$. Counting incidences of the
$n$ input points with all $nJ$ translates and using
[Sharir–Zahl, Theorem 1.3](https://arxiv.org/pdf/1604.07877#page=14),
we get for every $\eta>0$
$$
 RJ\ll_\eta n^{10/21}(nJ)^{19/21+\eta}
                +n^{2/3}(nJ)^{2/3}+nJ+n.
$$
Indeed each ordered edge in a class has boundedly many completions,
and distinct translates after removing duplicates are irreducible
with no common component. For $R\ge n^{23/19}$ the linear terms
are absorbable for large $n$. Since $nJ\le n^4$, rearrangement
gives
$$
 J\ll_\eta n^{29/2+42\eta}R^{-21/2}+n^4 R^{-3}.
$$
Multiply by $4R^2$ and sum on dyadic scales from $n^{23/19}$.
The powers of $R$ decrease geometrically, giving
$O_\eta(n^{80/19+42\eta})$. The classes below this threshold
contribute at most $n^{23/19}\sum m_c\le n^{80/19}$.
This proves (2).

The formal sampling exponent from (2) alone is $34/95$ for the
subset size, up to an arbitrarily small loss. Four-point ties can
still arise from opposite triangles in a parallelogram. At this
sampling rate the previous bound $O(n^3)$ for such ties is
insufficient.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. They await external review.
