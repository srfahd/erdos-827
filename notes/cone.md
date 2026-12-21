# A fixed pivot and conics on a quadratic cone

Exploratory calculation, pending adversarial review. This is outside the submitted proofs. The estimate below controls arbitrary lists of
anchor pairs at one pivot. Its exponent by itself does not improve the
unrestricted upper bound for Erdős problem 827.

## 1. Statement

Let $P$ be an $n$-point set in the real Euclidean plane, with no three
collinear and no four concyclic. Fix $x\in P$ and let $A$ be any list of
$M$ distinct ordered pairs $(a,c)$ of elements of $P\setminus\{x\}$
such that $|a-x|\ne|c-x|$. Define $I_x(A)$ to be the number of ordered
pairs $((a,c),(b,d))$ from $A$ for which $a\ne b$, $c\ne d$ and

$
 R(xab)=R(xcd).
$

There are absolute constants $C,D$ such that

$$
 I_x(A)\le C(M^{3/2}+M B),\qquad
 B=\max_{0\ne G\in\mathbb R[X,Y],\ \deg G\le D}
        |P\cap Z(G)|.
 \qquad (1)
$$

There is no maximum-degree condition on the rows or columns of $A$.
One can replace $B$ by the maximum number of pairs of $A$ on any
bounded-degree irreducible complex algebraic curve in pair space projecting nonconstantly
to both planes, enlarging the absolute degree bound if necessary.
For the planar formulation it suffices to control the smaller of the two
maximum curve populations on the two coordinate projections of $A$.

## 2. Conics and the projection to three dimensions

Translate $x$ to $0$, write $q(u)=u_1^2+u_2^2$, and define

$$
 L_a=\{u:2u\cdot a=q(a)\},\qquad
 Q=\{(u,v)\in\mathbb C^4:q(u)=q(v)\}.
$$

Work over $\mathbb C$ for the incidence theorem, using bilinear dot
products. The real points of $L_a$ are the centers of circles through
$0,a$. For each $(a,c)\in A$ form

$$\gamma_{ac}=Q\cap(L_a\times L_c).$$

These are distinct irreducible conics. In the affine parameters
$u=a/2+sJa$, $v=c/2+tJc$ with $J$ the quarter turn, their equations are

$$q(a)s^2-q(c)t^2=(q(c)-q(a))/4.$$

All three coefficients are nonzero. The projections of each conic onto
the coordinate planes are the lines $L_a,L_c$, which recover $a,c$.
For any counted pair the intersection point is the unique pair of centers
$u=L_a\cap L_b$, $v=L_c\cap L_d$, real and finite by noncollinearity.
At most four input conics contain a given real point of $Q$, since each
of its circles through $0$ contains at most two other anchors. Thus each
such point accounts for at most twelve ordered comparisons.

For a real unit vector $e$, use
$\pi(u,v)=(u,e\cdot v)$. Choose $e$ so that $e\cdot Jc\ne0$ for all
second coordinates of $A$ and so that $\pi$ is injective on the finite
set of counted intersection points. These exclude only finitely many
directions. The restriction to each $L_a\times L_c$ is an affine
isomorphism onto its image. Distinct projected conics with the same $a$
are ensured by also avoiding directions for which a reflection across
$\mathbb R e$ takes any two distinct second coordinates $c,d$ to one
another. Indeed, for fixed $u$ on $L_a$ and any fixed $e\cdot v$, the
two solutions for $v$ on $Q$ differ only by this reflection. If projected
conics agree, infinitely many points of $L_c$ belong to $L_d$ or its
reflection, forcing equality of one of these lines with $L_c$.
Different first coordinates already give different lines in the
$u$-projection.

## 3. Surface concentration

We only need surfaces of bounded degree. The map $\pi:Q\to\mathbb C^3$
is finite and surjective, since the remaining perpendicular coordinate of
$v$ satisfies a monic quadratic equation. The inverse image in $Q$ of
an irreducible surface of degree at most $400$ is therefore a union of
boundedly many irreducible surfaces $S$ of bounded degree. This also follows
directly by intersecting the degree-two cone with a polynomial of degree
at most $400$ not vanishing identically on it. The sum of the degrees is
at most $800$.

For such an $S$, either every input conic on it has the same first coordinate
or the same second coordinate, or it contains $O(B)$ input conics. Here is
a proof uniform in $S$. Use the constructible incidence family

$$
 T_S=\{(a,c)\in\mathbb C^2\times\mathbb C^2:
 q(a)q(c)(q(a)-q(c))\ne0,\ \gamma_{ac}\subset S\}.
$$

The bounded-complexity facts used here follow from
[Guth and Zahl, Theorem 2.4](https://arxiv.org/pdf/1503.02173#page=3)
and Bézout. In particular any irreducible component $S$ of a bounded-degree
intersection admits equations of uniformly bounded complexity. One
elementary justification in this case is that a degree-$d$ irreducible
surface in four-space is cut out set-theoretically by equations of
degree at most $d$. For any exterior point, choose a generic linear
projection to three-space whose projective fiber line through that point
misses the entire projective surface and whose center misses the surface.
Its image is closed projectively and has degree at most $d$, giving a
separating equation by pullback. The necessary lines exist since the
surface has dimension two in projective four-space. Taking a basis of
the space of all such vanishing polynomials gives a uniformly bounded
list. Containment in $S$ is the complement of an existential condition
on a point of the conic. Projections of the resulting parameter sets
have bounded complexity by Theorem 2.4. Finite fibers have uniformly
bounded cardinality by applying Bézout to the zero-dimensional pieces
in a Boolean decomposition.

If some fixed $a$ occurs with infinitely many $c$ in $T_S$, then $S$ is
contained in $\{u\in L_a\}$, because it contains infinitely many distinct
curves in that hyperplane. Projection onto the $u$-plane then forces every
conic on $S$ to have that same first coordinate. The same holds with
$a,c$ interchanged. In all other cases both projections of $T_S$ have
uniformly bounded finite fibers.

We show that this last case has $\dim T_S\le1$. If its dimension were
two, choose a two-dimensional irreducible locally closed piece $T$.
Its projection to the $a$-plane is dominant by finiteness of the fibers.
The set

$$
 Y=\{(a,c,u):(a,c)\in T,\ u\in L_a\}
$$

is irreducible of dimension three by the parametrization $u=a/2+sJa$.
It projects dominantly onto the $u$-plane. Indeed a dense open set of
$a$ gives infinitely many distinct lines whose union is dense. This
forces $S\to\mathbb C^2_u$ to be dominant as each $\gamma_{ac}$ projects
onto all of $L_a$. In particular its generic fiber $S_u$ is finite.
We may discard the locus $4q(u)=q(c)$ in $Y$, of dimension at most two
since it gives at most two $u$ on each line. For generic $u$ there are
still infinitely many pairs $(a,c)$ in the remaining fiber of $Y$
by the dimension theorem for fibers. Each corresponding $L_c$ contains **two
distinct** members of the finite set $S_u$, by the conic equation.
Only finitely many lines are possible, hence only finitely many $c$.
This contradicts finiteness of the fibers over $c$.

Thus in the remaining case the first projection is contained in the
zero set of some nonzero polynomial of bounded degree, by constructibility
and dimension at most one. Taking a nonzero real or imaginary part gives
the bound $B$ on real anchors, and each occurs with only boundedly many
partners. This proves the claimed classification. Alternatively the
one-dimensional pieces of $T_S$ itself lie on boundedly many curves of
bounded degree in pair space, with nonconstant coordinate projections by
the finite fibers. This proves the variant of (1).

## 4. Counting the intersections

First remove entire rows or columns of the current list whenever their
size exceeds $\sqrt M$, using the initial $M$. There are at most
$\sqrt M$ removals. No comparison counted by $I_x$ is internal to such
a row or column. For a removed row with fixed $a$ and any surviving
$(b,d)$ the first radius $R(xab)$ is prescribed. At most two $c$ can give
$R(xcd)$ equal to it, by the two possible circles through $x,d$ and the
no-four condition. Either ordering is permitted. The cost over all
removals is $O(M^{3/2})$.

For the remaining $N\le M$ conics apply
[Guth and Zahl, *Algebraic curves, rich points, and doubly-ruled
surfaces*, Theorem 1.2, p. 1](https://arxiv.org/pdf/1503.02173#page=1).
For $N$ distinct irreducible curves of degree at most $d$ in $k^3$, with
$\operatorname{char} k=0$ or $N\le c_1(\operatorname{char}k)^2$, each
$H\ge C_1\sqrt N$ gives one of two conclusions. There are at most
$C_2HN$ points on at least two curves, or an irreducible surface of degree
at most $100d^2$ contains at least $H$ curves. The constants depend only
on $d$. Here $k=\mathbb C$, $d=2$, and the curves are the distinct
projected conics in §2. By §3 and the row and column removal, any surface
of the indicated degree contains at most $C_3(B+\sqrt M)$ such conics.
Take $H$ a sufficiently large constant times $B+\sqrt M$. Only the
first conclusion is possible. Injectivity on the counted points and
the factor twelve from §2 prove (1).

For pairs with $|a-x|=|c-x|$, excluded above, each $a$ has at most three
choices for $c$, including $a$. Given $a,c,b$ there are at most two
choices for $d$. Thus allowing equal lengths adds $O(n^2)$ per pivot
for arbitrary lists. One can equivalently charge
$O(n\,|A_{\mathrm{equal}}|)$ for the excluded sublist.

## 5. The exponent barrier and the role of many pivots

In the comparison step of the general problem, planar cells of population
$O(n/t)$ produce $M=O(n^2/t)$ matched ordered pairs. Suppose that
$B\lesssim n/\sqrt t$, as holds for a hypothetical counterexample in
the range of the current upper bound by the bounded-degree curve result
in [close.md](https://github.com/srfahd/erdos-827/blob/835fd9f011c468e2f3df566294e01607988fac0e/close.md).
At $n\asymp k^{1025/212}$, for instance, that result gives
$B\ll_\epsilon n^{636/1025+\epsilon}$ and at $t=n^{132/205}$ we have
$n/\sqrt t=n^{139/205}$. The curve estimate is used only in this
discussion of applicability.

Summing (1) over $n$ pivots and including equal lengths gives

$$
 \sum_x I_x \ll n^4 t^{-3/2}+n^3.
$$

The number of occupied groups for a list of $L\ge\sqrt t$ radii is
$O(nLt^{3/2})$ by the elementary grouping argument of
[incidences.md, §§4–5](https://github.com/srfahd/erdos-827/blob/835fd9f011c468e2f3df566294e01607988fac0e/incidences.md).
The two factors of $t$ cancel in the leading term after Cauchy–Schwarz,
leaving $O(n^5 L)$ for squared triangle counts. Even with no exceptional
surface, a per-pivot bound $M^\rho$ would require
$\rho<2/(2-132/205)=205/139$ to improve the current exponent by this route.

For a fixed quadruple of distinct anchors with unequal lengths, the
intersection condition as $x$ varies recovers precisely the original
planar comparison sextic. A nontrivial high-multiplicity locus shared by
different such sextics therefore still requires a global argument. In
particular, applying the three-dimensional theorem once to all pivots
by identifying the different cones can create intersections between
different pivots, and gives a worse power $(nM)^{3/2}$ even before
exceptions. The estimate (1) makes no saving for those intersections.

## 6. A saving for Cartesian lists across many pivots

For nonlocal comparisons one can improve on the sum of (1) when the
list has product structure. This argument uses the planar comparison theorem in the project.
It is independent of the cone argument and needs no estimate for
the population of any fixed-degree curve.

Let $U$ be an $m$-element anchor set, let $X$ be a $q$-element pivot
set with $q\ge m$, and suppose $U\cup X$ is in general position.
The sets may overlap. Write $h_{x,R}(U)$ for the number of ordered
pairs $a,b\in U$ giving a nondegenerate triangle $xab$ of radius $R$.
Then for every $\epsilon>0$,

$$
 E(U,X):=\sum_{x\in X,R}h_{x,R}(U)^2
 \ll_\epsilon q^{1+\epsilon}m^2
       (1+m^{24/17}q^{-15/34}).
 \qquad (2)
$$

For $A=U\times V$, allowing all pairs with the same pivot exclusions
as above but **including** equal lengths, the total number of comparisons
is at most $\sqrt{E(U,X)E(V,X)}$ by Cauchy–Schwarz. This gives
a saving against the basic $qM^{3/2}$ scale for product lists unless
one of the sets is bounded or the comparison of exponents is lost
to the arbitrarily small epsilon term.

### A repeated-component estimate with two populations

It suffices first to treat $q^{5/16}\le m\le q$. Otherwise break the
pivots into blocks of size at most $\lfloor m^{16/5}\rfloor$, padding
the last block from $X$ if necessary, and sum the resulting bounds.
The cases $m<2$ are empty. Put

$$
 \alpha=\log_q m,\quad
 t=m^{16/17}q^{-5/17},\quad
 W=m^4/t^2,\quad
 \lambda=(7-2\alpha)/17.
$$

Then $t\ge1$, $Wq^\lambda=q m^2$. Among any $O(W)$ ordered quadruples
of four distinct anchors from $U$, the number of comparisons witnessed
by pivots from $X$ is $O_\epsilon(q^{1+\epsilon}m^2)$.

To prove this claim use the factor analysis in
[incidences.md, §2](https://github.com/srfahd/erdos-827/blob/835fd9f011c468e2f3df566294e01607988fac0e/incidences.md)
on the **anchor set** $U$. Real irreducible factors that fail absolute
irreducibility have boundedly many real points. Lines and circles also
have bounded pivot populations. Components with at most $q^\lambda$
pivots are paid by $Wq^\lambda$. For the rest split into dyadic pivot
populations $[u,2u)$ and the three coefficient families of dimensions
$s=8,6,5$. For a curve $G$ put $r_G=|G\cap U|$. The weights are bounded
respectively by $O(1)$, $O(r_G)$ and $O(r_G^2)$. In particular the
population governing the weights is on the small set, even for
components with many more pivots.

Write $p_s=(5s-4)/2$. For the number $N$ of distinct curves in a
group, [Sharir–Zahl, Theorem 1.3](https://arxiv.org/pdf/1604.07877#page=4)
on the pivots gives, with arbitrarily small power losses in $q$ suppressed,

$$
 N\lesssim_\epsilon q^s u^{-p_s}+q^2u^{-3}+q/u .
 \qquad (3)
$$

These particular suppressed losses can be made $O(q^\eta)$ for any
$\eta>0$ since $N\ll m^4$ and the family dimensions are fixed.
The same theorem on the anchors gives, for $(s,j)=(6,1),(5,2)$,

$$
 \sum_G r_G^j\lesssim_\epsilon
     m^{js/p_s} N^{1-j/p_s}
    +m^{2j/3}N^{1-j/3}
    +m^j+N. \qquad (4)
$$

Indeed for a dyadic class with $r_G\asymp r$ and $N_r$ members, divide
the incidence estimate by $N_r$. This bounds $r$ by the sum of
$m^{s/p_s}N_r^{-1/p_s}$, $m^{2/3}N_r^{-1/3}$, $m/N_r$ and $1$, with
arbitrarily small power losses. Raise to the $j$-th power, multiply
by $N_r$, use $1\le N_r\le N$ in each resulting term and sum the
logarithmically many classes.

If $q/u$ dominates (3), the trivial cost $O(uNm^j)$ fits for
$j\le2$. Otherwise multiply (4) by $u$. The $um^j$ term fits since
$u\le q$. For $s=8$ only the $uN$ term is needed. All other terms
are largest at $u=q^\lambda$ for either of the first two alternatives
in (3). In detail write $N\lesssim_\epsilon q^b$ at that endpoint with
$b=s-p_s\lambda$ or $b=2-3\lambda$. The powers to check are

$$
 \lambda+b,\qquad
 \lambda+\frac{js\alpha}{p_s}+(1-j/p_s)b,\qquad
 \lambda+\frac{2j\alpha}3+(1-j/3)b,
$$

where the latter two are used only for $s=6,5$. They are affine
in $\alpha$. The following table lists the largest such exponent
at each endpoint, taking both alternatives for $b$.

| $s$ | $\alpha=5/16$ | $\alpha=1$ |
|---|---:|---:|
| 8 | $13/8$ | $3$ |
| 6 | $81/52$ | $47/17$ |
| 5 | $515/336$ | $95/34$ |

All are at most $1+2\alpha$. Thus the claim follows after absorbing
the dyadic and incidence losses into $q^\epsilon$.

### Applying the estimate

Use the planar grouping construction of
[incidences.md, §§4–5](https://github.com/srfahd/erdos-827/blob/835fd9f011c468e2f3df566294e01607988fac0e/incidences.md)
on $U$ with partition degree $\lceil\sqrt t\rceil$. For each pivot take separators strictly between each consecutive
pair of its attained radii before the perturbation. For a fixed $x$, sort
the retained radii by nonincreasing retained counts $h'_{x,R}(U)$, and
apply the grouping estimate to each initial list of size $L$. The same
partition works for all those lists, since any two distinct attained
radii are separated by one of the preserved comparisons.
The number of occupied groups for that pivot and that initial list
is $O(t^2+L t^{3/2})$. If $L\ge\sqrt t$, Cauchy–Schwarz gives

$$
 (L h'_{x,L})^2\ll L t^{3/2} Z_x,
$$

where $h'_{x,L}$ is the $L$-th largest retained count, and $Z_x$ is the sum of the
squared group sizes for all radii at this pivot. The first $\sqrt t$ ranks cost $O(m^2\sqrt t)$ per pivot by the
two-circle bound. The others cost $O(t^{3/2}Z_x\log(2m))$.
The $O(t)$ discarded anchors cost $O(tm^2)$ per pivot in squared
counts by the same two-circle bound.

Finally, $\sum_x Z_x\ll_\epsilon q^{1+\epsilon}m^2$ by the claim.
There are $O(W)$ matched quadruples over all pivots, while shared
endpoints cost $O(qm^2)$ by fixing one triangle and a shared
endpoint. This proves (2) since $t^{3/2}=m^{24/17}q^{-15/34}$.

### Quantitative scope

At $q=n$, $m=n^{139/205}$, (2) bounds the Cartesian-list count by
$n^{20019/6970+\epsilon}$ instead of $n^{622/205}$ from the
$qM^{3/2}$ scale. The matched-pair graph in the main problem, however,
is a union of $O(n^{132/205})$ Cartesian blocks of side at most
$O(n^{73/205})$. Bounding each ordered pair of blocks by (2) on the
union of their anchors gives only $n^{21339/6970+\epsilon}$, exceeding
the required $n^3$. Thus this improvement for product lists still
leaves the unrestricted exponent open.
