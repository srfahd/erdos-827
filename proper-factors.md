# Proper factors of a circumradius comparison

**Fahd Afwallah · 22 December 2026 · Research proof for review**

Let $P$ consist of $n$ points in the real Euclidean plane, no three
collinear and no four concyclic. For four distinct anchors $a,b,c,d$
write $Q_a(X)=|X-a|^2$ and let $\ell_{ab}$ be signed distance to
the line through $a,b$. The comparison polynomial is
$$
          F=Q_a Q_b \ell_{cd}^2-Q_cQ_d\ell_{ab}^2.
$$
It is nonzero by restriction to $ab$. At a point $X$ off both
base lines it expresses $R(Xab)=R(Xcd)$ by the area formula.

**Proposition.** Among ordered quadruples of four distinct anchors
from $P$, at most $O(n^2)$ have a real line factor. No $F$ has
a real circle factor of positive radius. Outside the line cases,
reducibility over $\mathbb R$ implies at least one of
$$
       |a-b|=|c-d|,\qquad R(abc)=R(abd),\qquad R(acd)=R(bcd).
$$
In these cases of real reducibility each real irreducible factor
contains both endpoints of at least one base.

As a result, if $a,c$ and $b,d$ respectively must be in common
parts of a partition into parts of size at most $M$, then
the total number of incidences at $X\in P$ from comparisons other
than absolutely irreducible sextics is
$$
                         O(n^3+n^{5/2}M+n^2M^2).
$$
The proof uses the fixed-base argument from the
[earlier comparison estimate](incidences.md) and avoids the
dimension count for families of proper factors.

## 1. Line components

Neither base line can divide $F$. Parameterize a putative real
line component by unit speed. Every off-line anchor contributes
a monic irreducible real quadratic to its side via $Q$, and every
on-line anchor a square of a linear polynomial. The two sides
agree as polynomials on the line. The distance forms are nonzero
of degree at most one, so the two multisets of irreducible quadratics
coincide. The anchors off the line must therefore occur in pairs
reflected in it, with one on each base.

With two such pairs, their projections onto the line must be
different, since otherwise the four anchors would be collinear.
But then a unique point on the line is equidistant from the
two pairs, violating the circle condition. Thus there is just
one reflected pair, say $b,d$, and $a,c$ are on the line.
In coordinates write them as
$$
           b=(u,v),\quad d=(u,-v),\quad
           a=(s,0),\quad c=(t,0),\qquad v\ne0,\ s\ne t.
$$
At $X=(x,0)$ the squared distance to $ab$ is
$v^2(x-s)^2/|a-b|^2$, and the analogous formula holds for $cd$.
Cancellation in the two products gives $|a-b|=|c-d|$.
Consequently $2u=s+t$. For each of $O(n^2)$ choices of $a,c$
there are at most two choices of $b$ on their perpendicular
bisector, and $d$ is then prescribed. The finitely many relabelings
cost a constant.

## 2. Circle components

Let $C$ be a circle of radius $\rho>0$ dividing $F$.
It contains at least one endpoint of each base by
[the restriction argument in §2](incidences.md). Here are details.
Homogenize $F$ to degree six, allowing a drop of affine degree.
On $ab$ the restriction has exactly three double roots $a,b,p$,
where $p=ab\cap cd$ may be at infinity. Indeed $Q_a,Q_b$
restrict to scalar multiples of the corresponding squares and
$\ell_{cd}$ vanishes simply at $p$. At $p$ both terms of $F$
vanish to order at least two. If the smooth projective conic
$C$ contained neither $a$ nor $b$, its intersection divisor on
this line would have to be $2p$. The cofactor vanishes at $p$
as well, contradicting the restriction multiplicity. Exchange
the two lines for the other assertion.

Say $a,c\in C$. For any $y\ne a$ let $t$ be the other intersection
of $ay$ with $C$, counted with multiplicity. Along $C$ we have
$$
            4\rho^2\ell_{ay}(X)^2=Q_a(X)Q_t(X).
$$
For $t\ne a$ this is the area formula on $Xat$, and for $t=a$
it follows by a secant limit. Let $t$ be this point for $ab$,
and $u$ the corresponding point for $cd$. Substituting and
canceling away from finitely many points gives
$$
                     Q_b(X) Q_u(X)=Q_d(X) Q_t(X)
                     \qquad (X\in C)
$$
by continuity. If $b\in C$, then $t=b$ and $Q_u=Q_d$ identically
on $C$, forcing $u=d$ and all four anchors on $C$. Similarly
$d\notin C$. With both $b,d$ off $C$, evaluation at $t$ forces
$u=t$, and hence $Q_b=Q_d$ on $C$, impossible.

## 3. Two factors of bidegree $(2,2)$

In independent isotropic variables $z=X_1+iX_2$, $w=X_1-iX_2$,
$Q_a=(z-z_a)(w-\bar z_a)$ for $z_a=a_1+i a_2$.
The distance forms have degree one in each variable, so $F$ has
degree at most four in each. For any anchor $i$, denote the two
endpoints of the opposite base by $k,l$. Then
$$
      F(z_i,w)=C_i(w-\bar z_i)^2(w-\bar z_k)(w-\bar z_l),
                   \qquad C_i\ne0.                              \tag{1}
$$
Indeed just one product survives, and the distance form for the
base containing $i$ restricts to a nonzero multiple of
$w-\bar z_i$. This proves that the degree in $w$ is four for
every choice of the bases. Conjugation of coefficients interchanges
$z,w$ in each real polynomial, so the degree in $z$ is four too.

Work outside the line cases. A nonconstant real factor with
degree at most one in each variable would be a line or an equation
$$
                 \lambda (X_1^2+X_2^2)+L(X_1,X_2)=0
$$
with $\lambda\ne0$ and $L$ affine. Section 2 excludes positive
squared radius and its first paragraph also excludes negative
squared radius, since the smooth projective conic would have no
real endpoints. A zero-radius equation factors as
$(z-z_0)(w-\bar z_0)$, and $F$ has no factor $z-z_0$. Indeed at
$z=z_0$ neither distance form vanishes identically in $w$, as its real linear
part has nonzero $w$ coefficient. For $z_0=z_i$ use (1).
Otherwise both products are nonzero with simple factors for
the two anchors on their respective sides and a squared linear
factor. The sets of roots of odd multiplicity are disjoint
and nonempty. This also handles coincidence with a squared
factor.

Every real factor has equal degrees in the two variables.
Thus if $F$ is reducible over the reals it must be a product
$G H$ of two real irreducible factors of bidegree $(2,2)$.

### The zero pattern

For each factor $G$ define a matrix on the four anchors by
$$
       \lambda_i=\frac{1}{\prod_{k\ne i}(z_i-z_k)},\qquad
       M^G_{ij}=\lambda_i\overline{\lambda_j}\,G(z_i,\bar z_j).
$$
It is Hermitian by reality, and all its row sums vanish. Indeed
for every polynomial $f$ of degree at most two,
$\sum_j\overline{\lambda_j}f(\bar z_j)=0$ by taking the cubic
coefficient in Lagrange interpolation at the four $\bar z_j$.
Apply this to $f(w)=G(z_i,w)$. The same facts hold for $H$.

By (1), $M^G_{ab}$ and $M^G_{cd}$ are nonzero, as are the two
entries for $H$. For each of the four cross pairs $ac,ad,bc,bd$,
exactly one matrix has a zero entry, since the corresponding
root in (1) is simple. Count each pair once, using Hermitian
symmetry. Both $G(z_i,w)$ and $H(z_i,w)$ have degree two for
each $i$, again by (1). Thus if $i$ belongs to $k_i$ cross pairs
with zero entry in $M^G$, the multiplicity of $\bar z_i$ as a
root of $G(z_i,w)$ is $2-k_i$. For $k_i=0$ the point $i$ is
singular on $G=0$, since the $w$ derivative vanishes there and
the $z$ derivative is its conjugate.

If $M^G$ has zero or one vanishing cross pair, $G$ contains
all four anchors and is singular at two or more of them.
Take the circle through two such singular anchors and a third
anchor, with complex center $o$ and radius $\rho>0$. The polynomial
$$
              (z-o)^2 G\left(z,\bar o+\frac{\rho^2}{z-o}\right)
$$
has degree at most four by the bidegree bound. It has at least
five roots counted with multiplicity, since the singular points
give double roots and none of these points is the center.
It would vanish identically, making the circle a factor by
Bézout, contrary to §2. The same applies to $H$. Each matrix
therefore has exactly two vanishing cross pairs.

### The two possibilities

Normalize by a similarity so $z_a=0$, $z_b=1$, $z_c=C$ and
$z_d=D$. The comparison polynomial changes only by a nonzero
scalar under this change of coordinates, and the substitution
preserves the bidegrees. Construct the matrices above for the
normalized comparison, absorbing any scalar into one factor.
Their entrywise products satisfy
$$
 \begin{aligned}
       M^G_{ab}M^H_{ab}
          &=\frac{1}{4CD(1-\bar C)(1-\bar D)},\\
       M^G_{cd}M^H_{cd}
          &=-\frac{1}{4|C-D|^2 C(C-1)\bar D(\bar D-1)} .
 \end{aligned}                                                    \tag{2}
$$
Indeed these are the values of $\lambda_i^2\overline{\lambda_j}^2
F(z_i,\bar z_j)$ for the respective pairs. For either base $ij$
one has $\ell_{ij}(z_i,\bar z_j)^2=-|z_i-z_j|^2/4$, by evaluating
the linear distance form there.

**A shared endpoint.** If the two vanishing cross pairs in $M^G$
share an endpoint, exchange bases and reorder endpoints before
normalizing so the pairs are $ac,ad$. Those for $M^H$ are $bc,bd$.
The row sums at $a$ for $G$ and at $b$ for $H$ then make
$M^G_{ab},M^H_{ab}$ real, since the diagonal entries are real.
By (2), $CD/((1-C)(1-D))$ is real. Hence the directed angles
at $c,d$ subtending $ab$ sum to zero modulo $\pi$, by taking
arguments of $(1-C)/(-C)$ and $(1-D)/(-D)$. Their absolute
sines agree, giving $R(abc)=R(abd)$ in this ordering. In this
case both factors contain $c,d$ by the rule $2-k_i$.

**Disjoint pairs.** Otherwise the vanishing pairs in each matrix
are disjoint. All diagonal entries vanish, so both factors
contain all four anchors. In each matrix the nonzero entries
of each row are now two numbers summing to zero. The nonzero
unordered pairs form a four-cycle containing $ab,cd$. By
Hermitian symmetry all entries along the cycle have equal
absolute value. Comparing the absolute values in (2) gives
$|C-D|=1$, which means $|a-b|=|c-d|$ in the original coordinates.
This proves the classification.

## 4. Counting the comparisons

Call a quadruple matched when $a,c$ share a part and $b,d$
share a part. There are at most $n^2M^2$ such quadruples.
All line cases cost $O(n^3)$ incidences by §1. For a real
irreducible factor that splits over $\mathbb C$, each real
point is common to two distinct conjugate factors. Bézout
therefore bounds the contribution of these factors by
$O(n^2M^2)$, including when $F$ itself is irreducible over
$\mathbb R$ and splits over $\mathbb C$.

The three alternatives in the proposition each leave $O(n^2M)$
matched quadruples. For the length equality choose $a,b,c$ in
at most $n^2 M$ ways. A circle centered at $c$ of radius $|a-b|$
allows at most three choices for $d$. For $R(abc)=R(abd)$,
the same three anchors determine a side and a radius for $abd$,
giving at most two circles with room for at most one further
point on each. For the other equality exchange the bases.
An affine degree drop from six requires parallel base lines by
the top homogeneous part of $F$. This also leaves at most
$n^2 M$ choices, since $a,b,c$ allow at most one other point
on the parallel through $c$.

It remains to count the absolutely irreducible real components
of these $O(n^2M)$ comparisons. Each contains both endpoints
of at least one base by §3 if $F$ is reducible over $\mathbb R$,
and by (1) otherwise. Components with at most $10\sqrt n$ input points
therefore contribute $O(n^{5/2}M)$ including repetitions.

For the other components let $w$ count distinct curves and $I$
their unweighted number of incidences with $P$. By Cauchy–Schwarz
on point degrees and Bézout,
$$
            I^2\le n(I+36 w^2),\qquad w\le I/(10\sqrt n).
$$
Thus $I=O(n)$.

A fixed such component $\Gamma$ with $u$ input points has
multiplicity $O(u^2)$. Choose the ordered base lying on it in
at most $u^2$ ways, exchanging the bases if necessary. We recall
why this leaves only boundedly many choices for the other base,
as in [the fixed-base argument](incidences.md) §2.
Write $G(z,w)$ for the absolutely irreducible equation of $\Gamma$.
Its degree in $w$ is at least two by §3. Outside a bounded set
of values of $z$, its leading coefficient and discriminant in $w$
are nonzero by irreducibility and separability. Thus if $a,b$ are
fixed and $z_c$ is outside this set, $G(z_c,w)$ has at least two
distinct roots. By divisibility and (1) at least one is
$\bar z_a$ or $\bar z_b$. The polynomials $G(z,\bar z_a)$ and
$G(z,\bar z_b)$ are nonzero since $G$ has no line factor.
Their roots and the exceptional set give boundedly many choices
for $c$, and the same argument applies to $d$.

The weighted incidence cost of these rich components is therefore
$O(\sum_\Gamma u^3)=O(I^3)=O(n^3)$. This proves the claimed
estimate.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments under Fahd Afwallah's direction. They await external review.
