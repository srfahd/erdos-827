# A bound on the concentration of circumradii

Let $P$ consist of $n$ points of the real Euclidean plane, no three collinear
and no four concyclic. Write $R(abx)$ for a triangle's circumradius.
For any list of $L\ge 1$ distinct positive numbers, let $T$ count the
**unordered** triples in $P$ with radius on the list.

**Theorem.** Uniformly in the list, for every $\varepsilon>0$,

$$
T^2\ll_\varepsilon n^{169/34+\varepsilon} L.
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

## 2. Multiplicity and dimension

Fix a real absolutely irreducible plane curve $\Gamma$ with affine equation
$G=0$, of total degree between 2 and 6, with a real affine point, other
than a circle. Write $r=|P\cap\Gamma|$. We count ordered quadruples of
distinct points of $P$ for which $G$ divides $F$.

**An endpoint on each line.** The projective closure of $\Gamma$ has
a defining form dividing the degree-six homogenization in Section 1.
If neither $a$ nor $b$ belongs to $\Gamma$, restriction to $ab$ shows
that all roots of this form on the projective line must be at $p$,
with total multiplicity at most two. The only possible case is a conic
with a double intersection at $p$. But the local order of $F$ at $p$
is two, since both summands vanish to order at least two and its
restriction has order two. A projective absolutely irreducible conic
is smooth, so its order at $p$ would be one, and that of the cofactor
would also be one. On restriction the latter still vanishes at $p$,
contradicting total order two on the line. This argument works in a
local chart even if $p$ is at infinity. Thus at least one of $a,b$
and at least one of $c,d$ belongs to $\Gamma$.

**A fixed base has boundedly many partners.** Identify a point with
a complex number and use independent complex coordinates
$z=X_1+iX_2$, $w=X_1-iX_2$. Reality means conjugating coefficients
interchanges the variables. Thus $G$ has the same degree $m$ in each.
We have $m\ge2$ since a real equation of bidegree at most $(1,1)$ is
linear or has quadratic part proportional to $X_1^2+X_2^2$. The
latter with real points defines a circle or factors over the complex
numbers in the zero-radius case.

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
has no line factor. Repeating the specialization at $z=d$ puts both
$c,d$ in the union of $E$ and the zero sets of these two univariate
polynomials. Thus given $a,b$, there are only $O(1)$ choices of $c,d$.
The argument applies to either base.

**An endpoint off the curve.** Suppose, after relabeling, that $c$ is
outside $\Gamma$. Then $d$ is on it. If $c\in E$, choose $c,d$ in $O(r)$
ways, which also bounds the number of quadruples up to a constant.
Otherwise $\bar c$ is not a root of $G(c,w)$, so both $\bar a,\bar b$
must be roots. Label the first base so that $a\in\Gamma$. Choose $a$
in $r$ ways and then $c$ in $O(1)$ ways using $G(c,\bar a)=0$.
This leaves $O(1)$ choices for $b$ by $G(c,w)$ and for $d$ by the
fixed-base bound. Thus quadruples having any endpoint off $\Gamma$
contribute $O(r)$. Those entirely on $\Gamma$ contribute at most $O(r^2)$
by choosing the first base.

**The parameter count.** The following step trades large multiplicity for
a smaller family of curves. For each degree take the fixed real
semialgebraic relation between the projective coefficient vector $[G]$
and **all** real quadruples of distinct points with no three collinear
such that $G$ divides $F$. Here one can allow all real polynomial divisors
of the given degree, imposing irreducibility only when counting incidences.
The relation is semialgebraic in coefficient charts by introducing the
coefficients of the cofactor, clearing the nonzero squared base lengths,
and projecting. Its dimension is at most eight, because over each
quadruple the possible $[G]$ are finite by unique factorization.

**Why positive-dimensional fibres lose an extra parameter.** For an
absolutely irreducible $G$ of degree six dividing $F$, the homogeneous
forms agree up to scale. Every endpoint is singular on $F$, since both
summands vanish there to order at least two. An irreducible sextic has
only finitely many singular points by Bézout with a nonzero partial
derivative. Thus only finitely many endpoint quadruples are possible.

For every affine divisor of degree 2 through 5, the homogeneous sextic
must be reducible over $\mathbb C$, including the case of an affine
degree drop. Reducible sextics form a Zariski closed set in projective
coefficient space. Indeed they are the union, for $i=1,2,3$, of the
images of multiplication on the product of projective spaces of forms
of degrees $i$ and $6-i$. These images are closed by projectivity.
The sextic map is polynomial in the eight real coordinates after clearing
denominators, and never zero on our domain. We show below that it misses
this closed set at one real quadruple. The inverse image therefore lies in
the zero set of a nonzero polynomial in eight variables, taking a real or
imaginary part as needed. Its real dimension is at most seven. Finiteness
of the divisor choices then bounds the dimension of the entire relation
for degrees 2 through 5 by seven.

**An explicit witness.** Use $(a,b,c,d)=((1,1),(5,4),(0,5),(2,2))$.
The four signed double areas in lexicographic order are $19,1,-5,13$.
With $X=(x,y)$, clear denominators to get

$$
H=25 Q_a Q_b(3x+2y-10)^2-13 Q_c Q_d(4y-3x-1)^2 .
$$

Modulo seven, $H(x,0)$ is
$h=3x^6+5x^5+5x^4+6x^3+x+2$. For a short check by polynomial division,
the remainders of $x^{49}-x$ and $x^{343}-x$ modulo $h$ are respectively

$$
-2x^5+3x^3-x^2-2x+2,\qquad x^5-3x^4+x^3-3x^2+1 .
$$

Both have monic gcd one with $h$ over $\mathbb F_7$. This rules out
factors of degrees one, two and three, hence proves irreducibility.
By Gauss's lemma $H(x,0)$ is irreducible over $\mathbb Q$. Specialization
preserves the full total degree six, so a nontrivial factorization of $H$
over $\mathbb Q$ would specialize to one of $H(x,0)$.

Finally $H(20,1)=0$ and $H_x(20,1)=209382888$. This smooth rational
point gives absolute irreducibility. Indeed the absolutely irreducible
factors over $\overline{\mathbb Q}$, normalized by a leading coefficient,
are permuted transitively by Galois since $H$ is irreducible over
$\mathbb Q$. A rational zero lies on all conjugate factors and would be
singular if there were more than one. A factorization over $\mathbb C$
would already exist over $\overline{\mathbb Q}$ by the Nullstellensatz
applied to the coefficient equations. Here one fixes positive degrees
summing to six and normalizes a top-degree coefficient of one factor
to one, absorbing its scale into the other. Homogenization preserves this
irreducibility since the affine degree is six.


For clarity, we use the following standard consequences of semialgebraic
triviality. In a fixed semialgebraic family the finite fibres have uniformly
bounded cardinality. The locus of parameters with fibres of dimension $j$
is semialgebraic of dimension at most the dimension of the total space
minus $j$. A zero-dimensional semialgebraic set is finite, and the real
Zariski closure of a semialgebraic set has the same dimension as the set.
See [Coste, Theorems 3.18, 3.20, 4.1 and Corollary 4.2](https://arxiv.org/abs/2611.31550).
We use finitely many projective charts. In each, taking the projective
closure of the affine Zariski closure preserves the dimension.

Let $B_G$ be the fibre of **quadruples** over $[G]$. This fibre is defined
before selecting $P$. Split the nonempty fibres into three classes
according to their real dimension. The following table gives bounds on
the family dimension $s$ and, for $\Gamma$ as at the start of Section 2,
on the number of quadruples from $P$.

| Dimension of $B_G$ | $s$ | Multiplicity |
|:---|---:|:---|
| 0 | 8 | $O(1)$ |
| 1 | 6 | $O(r)$ |
| At least 2 | 5 | $O(r^2)$ |

For degree six the table retains only absolutely irreducible $G$.
For $j=\dim B_G>0$ only degrees below six remain and the dimension
bound is $7-j$. For $j=0$ we use the original bound of eight.
The first multiplicity follows by uniform finiteness and the last was
proved above. For the middle case we need only count quadruples entirely
on $\Gamma$. Project $B_G$ to the first point $a$. Since $\dim B_G=1$,
the set of $a$ with positive-dimensional fibre has dimension at most
zero. It therefore has $O(1)$ elements, uniformly in $G$. In detail,
these exceptional pairs $([G],a)$ form a fixed semialgebraic set by
applying the fibre statement to the projection to $([G],a)$ and
restricting to $\dim B_G=1$. Its fibres over $[G]$ are finite, so the
uniform bound applies. At an exceptional $a$, choose $b$ in at most $r$
ways, leaving $O(1)$ partners. At each of the other at most $r$ possible
$a$, uniform finiteness gives only $O(1)$ triples $(b,c,d)$. This proves
the table.

## 3. Incidences with repeated components

Each class of coefficients is thus contained in a fixed algebraic
family of the indicated dimension or less, of complexity independent
of $P$. We use the coefficient space of polynomials of degree at most
six, padding missing coefficients with zeros.

We use [Sharir–Zahl, Theorem 1.3 and Definition 3.1](https://arxiv.org/pdf/1604.07877#page=13).
For $M$ distinct irreducible curves from one such family of dimension $s$,
with no shared components, put $q=(5s-4)/2$. For any $\zeta>0$ the incidence
bound with $P$ is

$$
I\ll_\zeta n^{s/q}M^{1-1/q+\zeta}
        +n^{2/3}M^{2/3}+n+M.
$$

We can enlarge a lower dimensional family to the stated dimension by
a union with a fixed projective linear space. Sharir–Zahl, Section 3.4,
explicitly allows reducible parameter varieties.

**Weighted estimate.** Fix $C>0$ and select at most $C n^{46/17}$ distinct
ordered quadruples of distinct endpoints in $P$. The total number of incidences
of $P$ with their comparison curves, counting each quadruple separately,
is $O_{C,\varepsilon}(n^{3+\varepsilon})$. We suppress the fixed $C$ below.

To see this, split the polynomials into irreducible factors and count
each factor once per quadruple. This only overcounts. A real irreducible
factor which is not absolutely irreducible has only $O(1)$ real points,
since they lie on the intersection of two distinct conjugate factors.
Lines and circles also have $O(1)$ points by general position. The sum
of all weights is $O(n^{46/17})$ since the degree is bounded. Thus all
components with at most $n^{5/17}$ points together contribute $O(n^3)$.

Group the rest by the three families above and by dyadic ranges $[u,2u)$
starting at $u=n^{5/17}$. If there are $M$ distinct curves in a group,
then $uM\le I$. For $u>36$, Bézout ensures that two absolutely
irreducible factors distinct up to scale cannot give the same rich
curve. Absorb the $O(M)$ term for large $n$ and use
$M=O(n^{46/17})$ in $M^\zeta$. Solving separately for the three possible
dominant terms yields

$$
M\ll_\zeta n^{s+\tfrac{46}{17}q\zeta}u^{-q}+n^2u^{-3}+n/u.
$$

By Section 2 each curve contributes, including its weight, $O(u)$
for $s=8$, $O(u^2)$ for $s=6$, and $O(u^3)$ for $s=5$. The following
are the largest exponents of $n$ after multiplication by the indicated
cost, ignoring $\tfrac{46}{17}q\zeta$ in the first term. Each maximum is at an
endpoint of $5/17\le\log_n u\le1$.

| $s$ | Cost | First term | Second term | Third term |
|---:|:---|---:|---:|---:|
| 8 | $u$ | 3 | $24/17$ | 1 |
| 6 | $u^2$ | $47/17$ | $29/17$ | 2 |
| 5 | $u^3$ | $95/34$ | 2 | 3 |

Choose $\zeta$ with $\tfrac{46}{17}\cdot18\zeta\le\varepsilon/2$ and absorb the
logarithmic number of levels into $O_\varepsilon(n^{\varepsilon/2})$.
This proves the weighted estimate.

## 4. Grouping bases by cells and radius

Set $t=n^{11/17}$ and $D=\lceil\sqrt t\rceil$. We will assign each point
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

Omit any ordered triple if either base endpoint has its copy on the
partition wall, at cost $O(tn^2)$. We do not exclude pivot points on this account.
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
**over all pivots together**, is bounded above by

$$
\left(\sum_i n_i^2\right)^2
    \ll n^4/t^2=n^{46/17}
$$

where $n_i$ denotes the population of cell $i$.
Here $a,c$ share a cell and $b,d$ share a cell. Each original pivot giving
equality lies on the comparison curve of that quadruple. Section 3 therefore
bounds the whole sum of squares by $O_\varepsilon(n^{3+\varepsilon})$.
By Cauchy–Schwarz,

$$
U^2\ll_\varepsilon n^{4+\varepsilon}(t^2+L t^{3/2}).
$$

Since $6T=U+O(tn^2)$ the same bound holds for $T^2$.
For $L\ge\sqrt t$ the second term dominates and $4+(3/2)(11/17)=169/34$.
For smaller $L$ use $T\le Ln^2$, by fixing one pair and a radius and
again using the two possible circles. Then $T^2\le L n^{147/34}$.
This proves the theorem.

## 6. Consequences for the two problems

Let $n_k$ be the least size guaranteeing a $k$-subset with all triangle
radii distinct in every set in the stated general position.
Let $h_P$ be the number of distinct circumradii and $m_1\ge\cdots\ge m_{h_P}$
their triangle counts. Taking all radii in the theorem gives

$$
h_P\gg_\varepsilon n^{35/34-\varepsilon}.
$$

Taking the first $i$ radii gives $(i m_i)^2\ll_\varepsilon n^{169/34+\varepsilon}i$.
Summing the resulting bounds and using $h_P\le n^3$ gives

$$
\sum_i m_i^2\ll_\varepsilon n^{169/34+\varepsilon}\log n .
$$

Call two distinct unordered triples with the same radius a conflict.
Those involving six vertices are bounded in number by the last display.
There are $O(n^3)$ conflicts on four vertices and $O(n^4)$ on five.
In the first case choose one triangle and a shared edge. In the second
choose a triangle, its shared vertex and one further vertex. In both
cases the last vertex has at most two choices.

Write $\beta=7/34$ and fix $0<\varepsilon<\beta$. Keep each point
independently with probability $p=n^{\beta-1-\varepsilon}$. The expected
sample size is $n^{\beta-\varepsilon}$. The expected number of conflicts
remaining is at most a constant depending on $\varepsilon$ times

$$
n^3p^4+n^4p^5+n^{169/34+\varepsilon}(\log n)p^6
=o(n^{\beta-\varepsilon}).
$$

Indeed the three powers of $n$ are $-3/17-4\varepsilon$,
$1/34-5\varepsilon$ and $\beta-5\varepsilon$, respectively.
Some sample has size minus conflict count at least
$\tfrac12 n^{\beta-\varepsilon}$ for all sufficiently large $n$.
Deleting one point per surviving conflict leaves a subset of at least
that size with all its triangle radii distinct. For any $\eta>0$ take
$\varepsilon$ small enough that $1/(\beta-\varepsilon)<34/7+\eta$.
This gives

$$
n_k\ll_\eta k^{34/7+\eta}.
$$

This last step is the standard random deletion argument. It does not give an exact threshold. The
superlinear estimate for $h(n)=\min_P h_P$ likewise leaves its order
of growth undetermined.
