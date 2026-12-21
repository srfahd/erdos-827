# A bound on the concentration of circumradii

Let $P$ consist of $n$ points of the real Euclidean plane, no three collinear
and no four concyclic. Write $R(abx)$ for a triangle's circumradius.
For any list of $L\ge 1$ distinct positive numbers, let $T$ count the
**unordered** triples in $P$ with radius on the list.

**Theorem.** Uniformly in the list, for every $\varepsilon>0$,

$$
T^2\ll_\varepsilon n^{499/100+\varepsilon} L.
$$

Two consequences are a superlinear lower bound on the number of radii and a
power saving in the upper bound for the threshold in Erdős problem 827.
We first control how many different comparisons of bases can give the same
algebraic curve. We then count only comparisons with both corresponding
endpoints in the same partition cells.

## 1. The comparison polynomial

For each pair $a,b$ use a signed distance form $\ell_{ab}$ to its line,
with unit normal. Put $Q_a(X)=\|X-a\|^2$. The area formula gives
$4R(abX)^2=Q_a(X)Q_b(X)/\ell_{ab}(X)^2$. Thus for four distinct endpoints
the equality $R(abX)=R(cdX)$ puts $X$ on

$$
F=Q_a Q_b\ell_{cd}^2-Q_c Q_d\ell_{ab}^2=0.
$$

This is the comparison curve of Martínez and Roldán-Pensado, Section 4.
We also use $F$ for its degree-six homogeneous form, homogenizing each factor
separately. In particular a drop of affine degree is allowed. Write $p$ for the
intersection of the two projective lines $ab,cd$, possibly at infinity.
In homogeneous coordinates on $ab$, use the vector $s(a,1)+t(b,1)$.
The restriction is

$$
F|_{ab}=\|a-b\|^4 s^2t^2
       \big(s\ell_{cd}(a)+t\ell_{cd}(b)\big)^2.
$$

Both coefficients in the last factor are nonzero. Thus $F$ is nonzero and
the restriction has three distinct double roots $a,b,p$. The same statement
holds with the bases exchanged.

## 2. How often can a component occur?

Fix a real absolutely irreducible plane curve $\Gamma$ with affine equation
$G=0$, of total degree $D$ between 2 and 6, other than a circle. Write
$r=|P\cap\Gamma|$. Count ordered quadruples of distinct points of $P$
for which $G$ divides $F$. We claim that their number is at most a constant
times

$$
\begin{cases}
n+r^2 & D=2,\\
1+r^2 & D=3,\\
1+r   & D\ge4 .
\end{cases}
$$

**Fibres.** Identify a point with a complex number and use independent
complex coordinates $z=X_1+iX_2$, $w=X_1-iX_2$. Reality means conjugating
coefficients interchanges the variables. In particular $G$ has the same
degree $m$ in each variable. We have $m\ge2$ since a real equation of
bidegree at most $(1,1)$ is a line or a multiple of
$X_1^2+X_2^2$ plus affine terms. An irreducible conic of the latter type
with real points is a circle (the zero-radius case factors over the complex
numbers). Curves without real points can simply be omitted throughout.

There is an exceptional set $E$ of $O(1)$ complex numbers such that for
$c\notin E$, $G(c,w)$ has $m$ distinct finite roots. Take the zeros of its
leading coefficient and its discriminant in $w$. These polynomials in $z$
are nonzero by absolute irreducibility and separability in characteristic
zero, and of bounded degree. Now $Q_a=(z-a)(w-\bar a)$ and
$\ell_{cd}(c,w)$ is a nonzero constant times $w-\bar c$. Hence

$$
F(c,w)=C(w-\bar a)(w-\bar b)(w-\bar c)^2,\qquad C\ne0.
$$

For $c\notin E$ at least one of $\bar a,\bar b$ is a root of $G(c,w)$.
Neither $G(z,\bar a)$ nor $G(z,\bar b)$ vanishes identically since $G$
has no line factor. Consequently, **given $a,b$, there are only $O(1)$
choices of $c,d$**. The argument applies to either base.

If some endpoint, say $c$, is outside both $E$ and $\Gamma$, then $\bar c$
is not a root, so both $\bar a,\bar b$ must be roots. Choosing $c$ first
gives $O(n)$ quadruples. If all endpoints lie in $E\cup\Gamma$, there
are $O((1+r)^2)$ choices of the first base. This proves the conic estimate.

**Intersections with the base.** Now let $D\ge3$ and work projectively.
The degree-$D$ homogenization of $G$ divides the degree-six form above.
Every intersection with $ab$ is at $a,b$ or $p$. At each of these three
points $F$ has local multiplicity exactly two. Indeed both summands vanish
to order at least two there, and restriction to the line has order two.
For any factor vanishing at such a point the order on the line equals its
local multiplicity. Restriction can only increase the order, and the orders
add for a product, with equality already for $F$. In particular the
intersection contributes one at a smooth point of $\Gamma$ and at most
two at a singular point. This also applies at infinity in a local chart.

There are only $O(1)$ singular points on $\Gamma$ by Bézout applied to a
nonzero partial derivative. If $a$ is singular on $\Gamma$, its quadratic
initial form is proportional to that of $F$ at $a$, which in local
coordinates $U$ is

$$
A\|U\|^2-B(\nu_{ab}\cdot U)^2,\qquad A,B>0,
$$

where $\nu_{ab}$ is a unit normal. Here
$A=Q_b(a)\ell_{cd}(a)^2$ and $B=Q_c(a)Q_d(a)$. The two eigenvalues
are distinct even if one is zero. Thus one of two fixed eigendirections
is the direction of $ab$. No three points of $P$ are collinear, so a
singular endpoint gives only $O(1)$ bases and hence $O(1)$ quadruples.
This covers any singular endpoint by symmetry.

Otherwise, if $p$ is singular on $\Gamma$, at least one of $a,b$ lies on
$\Gamma$ since $D\ge3$ and $p$ contributes at most two. Choosing this
endpoint and $p$ determines the line, hence the other endpoint if it exists.
This costs $O(r)$, including a possible $p$ at infinity. In all remaining
cases the restriction of $G$ to the projective line has at most three
simple roots and must have $D$ roots counted with multiplicity. Thus $D=3$
and both $a,b$ lie on $\Gamma$. There are at most $r^2$ such bases.
This proves all the claims.

## 3. Families of curves and incidences

The factors of degree at least four belong to a fixed algebraic family of
dimension at most 8 in coefficient space. For cubics we can use dimension
7, and for conics 5. We give the dimension argument because the saving
for cubics matters.

Allow the endpoints to vary, with nonzero squared lengths of the bases
and $F\ne0$. All coefficients of $F$ are rational in the eight real
coordinates, since the normalizing denominators are squared. Equivalently
clear those denominators. Over the complex numbers take the graph of
the projective coefficient map and adjoin projective factors $G,H$
of degrees $D,6-D$ satisfying $[F]=[GH]$. This is a constructible
incidence set with finite fibres over the parameters by unique
factorization. The dimension theorem for fibres and the dimension
bound for images give dimension at most eight for the Zariski closure
of the projection to $[G]$. All degrees and the family itself are fixed
independently of $P$. Dehomogenizing identifies degree-$D$ forms with
polynomials of degree at most $D$.

For parallel bases the parameter locus already has dimension at most
seven by the determinant equation. For nonparallel real bases the
leading part of $F$ is

$$
(X_1^2+X_2^2)^2
\big((\nu_{cd}\cdot X)^2-(\nu_{ab}\cdot X)^2\big).
$$

It is nonzero. Every real cubic factor has leading part divisible by
$X_1^2+X_2^2$, since the remaining factor on display has degree two.
This imposes two independent linear conditions in the projective space
of dimension nine for cubics. This proves the stated bound by a finite
union. All conics lie in projective dimension five.

We use [Sharir–Zahl, Theorem 1.3 and Definition 3.1](https://arxiv.org/pdf/1604.07877#page=13).
For $M$ distinct irreducible curves from one such family of dimension $s$,
with no shared components, put $q=(5s-4)/2$. For any $\zeta>0$ the incidence
bound with $P$ is

$$
I\ll_\zeta n^{s/q}M^{1-1/q+\zeta}
        +n^{2/3}M^{2/3}+n+M.
$$

One can enlarge a lower dimensional family to the stated dimension by
a union with a fixed projective linear space. Alternatively the bound
is applied to each fixed family separately.

**Weighted estimate.** Select any collection of $O(n^{2.68})$ distinct
ordered quadruples of distinct endpoints. The total number of incidences
of $P$ with their comparison curves, counting each quadruple separately,
is $O_\varepsilon(n^{3+\varepsilon})$.

To see this, split the polynomials into irreducible factors and count
each factor once per quadruple. This only overcounts. A real irreducible
factor which is not absolutely irreducible has only $O(1)$ real points,
since they lie on the intersection of two distinct conjugate factors.
Lines and circles also have $O(1)$ points by general position. The sum
of all weights is $O(n^{2.68})$ since the degree is bounded. Thus all
components with at most $n^{0.32}$ points together contribute $O(n^3)$.

Group the rest by the three families above and by dyadic ranges $[u,2u)$
starting at $u=n^{0.32}$. If there are $M$ distinct curves in a group,
then $uM\le I$. Absorb the $O(M)$ term for large $n$ and use
$M=O(n^{2.68})$ in $M^\zeta$. Solving separately for the three possible
dominant terms yields

$$
M\ll_\zeta n^{s+2.68q\zeta}u^{-q}+n^2u^{-3}+n/u.
$$

By Section 2 each curve contributes $O(u^2)$ for $s=8$, $O(u^3)$
for $s=7$, and $O(nu+u^3)$ for $s=5$, including its weight. To make
the arithmetic explicit, the following are the largest exponents of $n$
after multiplication by the indicated cost, ignoring $2.68q\zeta$ in
the first term. Each maximum is at an endpoint of $0.32\le\log_n u\le1$.

| $s$ | Cost | First term | Second term | Third term |
|---:|:---|---:|---:|---:|
| 8 | $u^2$ | 2.88 | 1.68 | 2 |
| 7 | $u^3$ | 3 | 2 | 3 |
| 5 | $nu$ | 2.96 | 2.36 | 2 |
| 5 | $u^3$ | 2.60 | 2 | 3 |

Choose $\zeta$ with $2.68\cdot18\zeta\le\varepsilon/2$ and absorb the
logarithmic number of levels into $O_\varepsilon(n^{\varepsilon/2})$.
This proves the weighted estimate.

## 4. Grouping bases by cells and radius

Set $t=n^{33/50}$ and $D=\lceil\sqrt t\rceil$. We will assign each point
apart from $O(t)$ exceptions to one of $O(t)$ cells with $O(n/t)$ points
each. For a fixed $x\in P$ we want few occupied groups of the form

$$
(\text{cell of }a,\ \text{cell of }b,\ R(abx))
$$

among ordered triples of distinct points with radius on the list.
The cells will be the same for every $x$.

**Separating the radii.** Put one positive separator strictly between
each consecutive pair of list values in increasing order. For fixed $x$
and separator $s$, use the polynomial in $(A,B)\in\mathbb R^4$

$$
H_{x,s}(A,B)=\|A-B\|^2\|A-x\|^2\|B-x\|^2
       -4s^2\det(A-x,B-x)^2 .
$$

It has degree six and is nonzero. Its sign at $(a,b)$ compares $R(abx)$
to $s$. For every triple under consideration all these comparisons are
strict. Move a copy of each base endpoint a sufficiently small distance,
keeping **all pivots $x$ at their original positions**. There are finitely many
comparisons, so the copies can have jointly algebraically independent
coordinates over the rationals while preserving every required sign.
Only assignment to cells uses these copies. Each radius and each equality
of radii will always refer to the original points.

**Partition.** Apply the polynomial partition theorem of Guth and Katz
([Guth, Theorems 0.1–0.2](https://arxiv.org/pdf/1410.8871#page=1))
to the copies in the plane with degree bound $D$. For the resulting nonzero
polynomial $f$ there are $O(D^2)$ connected components of $f\ne0$, each
with $O(n/D^2)$ copies. Fewer than $\binom{D+2}{2}$ copies lie on $f=0$.
Indeed the determinant of evaluation of the monomials of degree at most $D$
on this many variable points is a nonzero polynomial with integer coefficients.
It is nonzero because evaluations anywhere in the plane span the dual
of the polynomial space, as no nonzero polynomial vanishes everywhere.
Algebraic independence therefore suffices even though $f$ has real coefficients.

Omit from the count any triple having a base endpoint on the partition
wall, at cost $O(tn^2)$. We do not exclude pivot points on this account.
Assign every remaining base endpoint the component containing its copy.

**Occupied groups.** For a fixed $x$ the number of groups is

$$
O(t^2+L t^{3/2}).
$$

Indeed each ordered pair of cells gives a connected product in four
dimensions. If it realizes $j$ list values, it meets the zero sets of
at least $j-1$ distinct separator polynomials, by the signs preserved
above and connectedness. For any one separator, the variety $H_{x,s}=0$
has real dimension at most three. By
[Barone–Basu, Theorem 1.1](https://arxiv.org/pdf/1104.0636#page=3)
it has $O(D^3)$ connected components after removing $f(A)f(B)=0$.
Here the defining degree is at most six, and the single cutting
polynomial has degree at most $2D$. Each component lies in just one
product of open cells. Thus that separator meets $O(D^3)$ products.
Adding the initial one per product proves the bound, also when $L=1$.

## 5. Counting the comparisons

Let $U$ count the retained ordered triples. Across all pivots the number
of occupied groups, keeping different pivots separate, is
$O(n(t^2+L t^{3/2}))$. Consider the sum of squares of their sizes.
It counts ordered pairs of ordered bases $ab,cd$ in one group, so in
particular $R(abx)=R(cdx)$. Pairs sharing an endpoint contribute only
$O(n^3)$, including the diagonal. Indeed for fixed $x,a,b$, a common
endpoint and $x$ determine at most two circles of the prescribed radius,
each with at most one further point of $P$. There are only constantly
many choices for the ordering and the common endpoint.

For disjoint bases the total number of candidate ordered quadruples,
**over all pivots together**, is

$$
\left(\sum_i n_i^2\right)^2
    \ll n^4/t^2=n^{2.68}
$$

as an upper bound, where $n_i$ denotes the population of cell $i$.
Here $a,c$ share a cell and $b,d$ share a cell. Each original pivot giving
equality lies on the comparison curve of that quadruple. Section 3 therefore
bounds the whole sum of squares by $O_\varepsilon(n^{3+\varepsilon})$.
By Cauchy–Schwarz,

$$
U^2\ll_\varepsilon n^{4+\varepsilon}(t^2+L t^{3/2}).
$$

Since $6T=U+O(tn^2)$ the same bound holds for $T^2$.
For $L\ge\sqrt t$ the second term dominates and $4+(3/2)(33/50)=4.99$.
For smaller $L$ use $T\le Ln^2$, by fixing one pair and a radius and
again using the two possible circles. Then $T^2\le L n^{4.33}$.
This proves the theorem.

## 6. Consequences for the two problems

Let $h_P$ be the number of distinct circumradii and $m_1\ge\cdots\ge m_{h_P}$
their triangle counts. Taking all radii in the theorem gives

$$
h_P\gg_\varepsilon n^{101/100-\varepsilon}.
$$

Taking the first $i$ radii gives $(i m_i)^2\ll_\varepsilon n^{4.99+\varepsilon}i$.
Summing the resulting bounds and using $h_P\le n^3$ gives

$$
\sum_i m_i^2\ll_\varepsilon n^{4.99+\varepsilon}\log n .
$$

Call two distinct unordered triples with the same radius a conflict.
Those involving six vertices are bounded in number by the last display.
There are $O(n^3)$ conflicts on four vertices and $O(n^4)$ on five.
In the first case choose one triangle and a shared edge. In the second
choose a triangle, its shared vertex and one further vertex. In both
cases the last vertex has at most two choices.

Write $\beta=101/500$ and fix $0<\varepsilon<\beta$. Keep each point
independently with probability $p=n^{\beta-1-\varepsilon}$. The expected
sample size is $n^{\beta-\varepsilon}$. The expected number of conflicts
remaining is at most a constant depending on $\varepsilon$ times

$$
n^3p^4+n^4p^5+n^{4.99+\varepsilon}(\log n)p^6
=o(n^{\beta-\varepsilon}).
$$

Indeed the three powers of $n$ are $-0.192-4\varepsilon$,
$0.01-5\varepsilon$ and $\beta-5\varepsilon$, respectively.
Some sample has size minus conflict count at least
$\tfrac12 n^{\beta-\varepsilon}$ for all sufficiently large $n$.
Deleting one point per surviving conflict leaves a subset of at least
that size with all its triangle radii distinct. For any $\eta>0$ take
$\varepsilon$ small enough that $1/(\beta-\varepsilon)<500/101+\eta$.
This gives

$$
n_k\ll_\eta k^{500/101+\eta}.
$$

The energy and sampling steps do not give an exact threshold. The
superlinear estimate for $h(n)=\min_P h_P$ likewise leaves its order
of growth undetermined.
