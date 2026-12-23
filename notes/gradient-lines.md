# Gradient lines at a common pivot

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $P$ have $n\ge3$ points in the real plane with no three
collinear and no four concyclic. Use the ordered twelve-point
records of [the two-triple argument](twelve.md). Let $W_{\rm tr}$
count those with a witness at which all six comparison sextics
are pairwise transverse. Let $W_{\rm tan}$ count those with a
witness at which at least two of the six curves are tangent.
A record may contribute to both counts at different witnesses.
Neither count weights by the number of witnesses.

Write $m=m_{x,R}$ for the number of bases $ab$ giving radius
$R$ at $x\in P$. Put $E'=\sum_{x,R}m^2$. The gradients
$$
                 g_x(ab)=\nabla_x(4R(xab)^2)
$$
are taken with the base fixed. Let $M_{x,R}$ be the maximum
number of bases in the list with gradients on a single affine
line, with repetitions counted. Write $\lesssim$ for a bound
allowing $C_\epsilon n^\epsilon$ for any fixed $\epsilon>0$.
We take $n$ sufficiently large in every application of
the partition scales, absorbing smaller inputs in the constants.
Put
$$
       h=5257/1452,\qquad \tau=40/137,\qquad q=33607/6849 .
$$

**Theorem.** With the incidence inputs linked below, we have
$$
 \sum_{x,R}M_{x,R}^2\lesssim n^h,\qquad
 E'\le C_\epsilon n^{h+\epsilon}+C n^{7/4} W_{\rm tr}^{1/4}. \tag{1}
$$
In particular for $0<\delta<188/363$ a uniform bound
$W_{\rm tr}\ll n^{8-\delta}$ suffices for
$n_k\ll k^{20/(5+\delta)}$. We also obtain
$$
 W_{\rm tan}(P)\lesssim n^{8+\tau},\qquad
 W_{\rm tan}(P_0)\lesssim n^{q+3+\tau},                        \tag{2}
$$
where $P_0$ is the same subset of at least half the points as
in [the pivot tail bound](pivot-tail.md). These exponents are
approximately $8.291971$ and $8.198819$. Section 7 improves
the first to $8.237745$. There is no estimate
below eight here for the transverse count. The unrestricted
rainbow exponent remains unchanged.

## 1. Partitioning graphs with bounded fibers

Given $n$ points in the real plane and a finite collection of semialgebraic
graph relations $A\subset\mathbb R^2\times\mathbb R^2$ of the form below,
with bounded finite fibers under both point projections, one can partition
the points into $O(D^2)$ parts of size $O(n/D^2)$ so each relation
uses $O(D^2)$ ordered pairs of parts, for $1\le D\le\sqrt n$.
The constants do not depend on the number of relations.

The relations here are unions of boundedly
many graphs $b=b(a)$, each defined on an open bounded-format semialgebraic
domain by rational operations and one square root of a strictly positive
rational function, all of bounded degree.

Partition the original points by a polynomial $H$ of degree $O(D)$
using the planar partition theorem as in [nested partitions §2](../nested.md#2-a-hierarchy-for-the-anchors). Use the connected
open chambers, each containing $O(n/D^2)$ points. On $H=0$ use connected
components after deleting $O(D^2)$ auxiliary cut points not in the sample.
These can also be chosen to avoid any prescribed finite set.
Indeed the real zero set splits into $O(D^2)$ points and open smooth
arcs by the usual plane curve decomposition (take the square-free
part, rotate, and cut at singular points and critical points, counting
local branches by intersection multiplicities). In detail, at a singular
point of multiplicity $k$ there are at most $2k$ real local half-branches,
while the intersection multiplicity with the vertical partial is at
least $k(k-1)$. Smooth vertical tangencies cost at least one intersection
each. A generic rotation makes the polynomial monic up to a scalar in
the vertical coordinate, so at most twice its degree many arc ends escape
to infinity. These same estimates on the product of the square-free
factors prove the planar sign-condition bound used below. Cut near both ends
of each arc between each end and its first sample point, isolating
the vertices. On an arc with no sample points, cut at an interior
point to separate its ends. Subdivide the remaining open arcs at gaps after every
$\lceil n/D^2\rceil$ points. This requires only $O(D^2)$ cuts in all,
and gives the desired bound on populations. Empty parts need not be used.

Before placing the auxiliary cuts, on each graph domain consider the
two signs of $H(a)$ and $H(b(a))$, allowing zero. The total number of
connected components of these sign conditions is $O(D^2)$. In fact after
clearing denominators, the latter sign is determined by signs of boundedly
many polynomials of degree $O(D)$, by reducing powers of the square root
and comparing squared terms when signs differ. The planar sign-condition
bound applies, including the bounded-format domain tests.
More precisely decompose the plane of $a$ by the square-free
product of the nonzero test polynomials as above. This gives
$O(D^2)$ open chambers, open arcs and point cells on which all
signs are constant. If either projection lands on the wall
throughout a cell in the domain, that cell cannot be open in
the plane, by the finite fiber bounds and semialgebraic dimension.
The auxiliary cuts on the wall therefore remove only points
and subdivide arcs. They remove $O(D^2)$ graph points per
graph, again by finite fibers. There are still $O(D^2)$
connected pieces and each maps into a single pair of parts. This proves the fact in the required case.
In particular no generic perturbation of an exact relation is required.

## 2. Why a fixed gradient line gives a graph

Right triangles contribute $O(n^2)$ entries over all lists. This follows
by fixing their right vertex, where the opposite bases form a matching.
Since $m\le n$, their squared cost is $O(n^3)$. Omit them.

Let $o$ be the circumcenter of $xab$, with affine barycentric coordinates
$\lambda_x,\lambda_a,\lambda_b$. Differentiating the three squared
distance equations and summing with these weights gives
$$
                  g_x(ab)=8\lambda_x(x-o).
$$
All three weights are nonzero for the remaining triangles. A line
through the origin leaves at most two choices of center, hence at most
two bases by general position. This also costs $O(n^3)$ over the lists.

For a line $v\cdot g=c\ne0$, fixing $a$ and $R$ leaves at most
two choices of center, each given by the perpendicular bisector of $xa$
and a square root. Work on $0<|x-a|<2R$. Once the center is chosen,
$$
 \lambda_x=\frac{c}{8v\cdot(x-o)},\qquad
 u=o-\lambda_x x-(1-\lambda_x)a=\lambda_b(b-a)\ne0,\qquad
 b=a+\frac{2(o-a)\cdot u}{u\cdot u}u .
$$
Thus the possible pairs are covered by the two graph types above.
Restrict to defined formulas, noncollinear nonright triangles and
distinct vertices. The formula for the second circle intersection
shows the center is indeed $o$, and collinearity of $u$ with $b-a$
gives the prescribed barycentric coordinate. By symmetry each $b$
has at most two preimages. The excluded right triangles matter for
the finite fiber assertion.

Apply the partition fact with one maximizing line per nonempty list,
fixing them before choosing the cuts. Within each list group the
selected bases by their two ordered parts. This costs $O(D^2)$ groups
per list. By Cauchy–Schwarz (1) follows if the sum of squared group
sizes is $\lesssim n^3$. For that estimate use $d=901/2904$ and $D=\lceil n^d\rceil$, so $3+2d=h$.
The overlapping and diagonal pairs cost $O(n^3)$ by the two-circle
rule. For the other pairs there are $O(n^4/D^4)$ matched quadruples
and [the proper factor bound](../proper-factors.md) with maximum part size $O(n/D^2)$ gives
$O(n^3)$ for the exceptional comparisons. For the absolutely
irreducible sextics apply [the harmonic incidence theorem](../harmonic-incidence.md) with $r=n$,
$w\asymp n^{4-4d}$ as in [the short threshold argument](../harmonic-threshold.md#5-a-shorter-route-to-a-slightly-weaker-exponent). Their bounded
multiplicity follows from their singular endpoints. This uses only
the upper bound on the part sizes, so the wall parts cause no loss.
The result is $\lesssim n^3$ as required.

## 3. Transversality

For the second inequality of (1), discard lists with $M_{x,R}\ge m_{x,R}/1000$ using (1) and use
all the discards in [the two-triple argument §§1–2](twelve.md). In selecting each triple
also require noncollinear gradients. For a retained first pair the two
gradients are different by smoothness, so this costs at most $m^2 M$
triples. A noncollinear triple ensures three distinct tangent directions
since each comparison's normal is proportional to the difference of the
two gradients. In pairing with any fixed first triple, require each
normal of the second triple to avoid all three prescribed directions.
In a given second list this excludes at most $9m^2 M$ triples, by
fixing the direction and the two positions, then the first base and
the free third base. Thus over all second lists it excludes at most
a small constant fraction of the available triples. As before the
same radius, overlapping endpoints and repeated sextics cost $O(n^3)$
triples per fixed first triple. The remaining records have at most 20
possible pivots. Let
$N_x$ count the retained triples there, requiring noncollinear
gradients as well. If $N=\sum_x N_x$, the number of ordered
pairs surviving at $x$ is at least $cN_x^2-Cn^3N_x$, with
absolute $c>0$. Hence
$$
 N^2/n\le\sum_xN_x^2\ll W_{\rm tr}+n^3N,\quad
 E'\ll_\epsilon n^{h+\epsilon}+ (n^3N)^{1/2}.
$$
The Cauchy–Schwarz term in the last bound has an absolute
constant since each remaining list supplies $\gg m^3$ triples.
This proves (1). For $0<\delta<4(15/4-h)=188/363$ choose
$\epsilon<15/4-h-\delta/4$ and apply the sampling step of
[the two-triple argument §4](twelve.md).

## 4. Multiplicity after excluding parallel bases of equal length

Call a pair of segments translates if they are parallel and
of equal length, allowing either endpoint order.

**Translates in a list.** Among nonright triangles on one
gradient line $v\cdot g=c\ne0$ of a list, each base has only
$O(1)$ translates. Put $x=0$ and fix a unit normal $\nu$ to
the base. For any translate its line is $\nu\cdot y=p$ with
$p\ne0$, its center $o$ satisfies $|o|=R$, and $t=p-\nu\cdot o$
is one of two values determined by the chord length and $R$.
These values are nonzero since the chord is not a diameter.
From barycentric coordinates $\lambda_x=t/p$. The gradient
condition becomes
$$
                (8t v+c\nu)\cdot o=-ct .
$$
For each choice of $t$ this allows at most two centers, since
the right side is nonzero. Each gives at most one base.

**Multiplicity lemma.** Exclude pairs of translates and
comparisons with a real line component. For an absolutely
irreducible real component $\Gamma$ with $u$ input points,
the number of remaining comparison quadruples having that
component is $O(1+u)$.

For an irreducible comparison the four singular endpoints
give the assertion by Bézout. Otherwise use the two vanishing
cross pairs for the component equation $G$ from [proper
factors §3](../proper-factors.md). In complex coordinates
$z=X_1+iX_2,w=X_1-iX_2$ it has bidegree $(2,2)$. At each
anchor $i$ the polynomial $G(z_i,w)$ has degree two and its
roots are the conjugates of the cross neighbors with zero
entries, filled up to two by copies of $\bar z_i$. The same
holds with coordinates exchanged.

If the zero pairs meet, relabel as $ac,ad$. Then $b$ is
singular on $G$, so there are $O(1)$ choices for $b$.
Choose $c$ on $\Gamma$ in at most $u$ ways. The other root
over $z_c$ gives $\bar z_a$, and the other root over $z_a$
after $\bar z_c$ gives $\bar z_d$. This proves the bound.

For disjoint zero pairs label them $ac,bd$. All four anchors
are on $\Gamma$ and $|a-b|=|c-d|$ by the same reference.
For a real point $y$ on $\Gamma$ define $T(y)$ by taking
the conjugate of the other root over $z_y$, the first being
$\bar z_y$. By Viète's formula this is a rational map in the real
coordinates, of bounded degree, defined where the leading
coefficient is nonzero. This includes all four anchors. Thus $T(a)=c,T(c)=a,T(b)=d,T(d)=b$.
Consider
$$
             |a-b|^2-|T(a)-T(b)|^2
$$
after clearing denominators on $\Gamma^2$, using the bilinear
squared norm in the complexification. Unless this vanishes
identically there are $O(u)$ possible ordered pairs. Indeed
specialize $b$ at a complex point of the curve giving a
nonidentity in $a$. By Bézout only boundedly many $a$ can
make the original equation an identity in $b$, and each
other $a$ allows boundedly many $b$.

In the identity case any admissible quadruple supplies three
noncollinear anchors with noncollinear images. The isometry
sending these three points to their images also sends the
fourth correctly by distances to three noncollinear points.
Its square fixes all four points. A nonidentity involutive
isometry of the plane is a reflection or a half-turn.
For a reflection the two reflected pairs lie on a common
circle if they have distinct projections on the mirror,
and otherwise are collinear. Both violate general position.
A half-turn makes the two segments translates.
This proves the lemma.

## 5. A cubic moment over all gradient lines

In each list take one base for each **distinct** gradient from
a nonright triangle. On any nonzero gradient there are at most
two such bases by the center argument of [the two-triple
proof §1](twelve.md). For each line $\ell$ containing at least
two of these distinct gradients let $k_\ell$ be their number.
We prove
$$
      \sum_{x,R}\sum_\ell k_\ell^3\lesssim n^{4+\tau}.          \tag{3}
$$
This sums over all lines, including intersecting ones.

First handle $k_\ell\le n^{16/25}$. For a list of size $m$
the number of lines containing at least $K\ge2$ of its distinct
gradients is $\lesssim m^2/K^3+m/K$. For bounded $K$ use
pairs, and otherwise apply [harmonic incidence](../harmonic-incidence.md)
with $s=2$ to the lines. Equivalently this is the usual
Szemerédi–Trotter bound. When inverting with an $n^\epsilon$
loss, if $K\le 2C_\epsilon n^\epsilon$ use the pair bound,
and otherwise absorb the linear term in the number of lines.
The losses remain arbitrarily small. The sum in this range is
$\lesssim\sum_{x,R}(m^2+mn^{32/25})\ll n^{107/25}$ up to
subpower factors. Lines through the origin contain at most two
of the gradients.

### Comparisons on the remaining lines

Work on a dyadic scale $K\le k_\ell<2K$ with
$K\ge n^{16/25}/2$ and $K\le n$. Keep the lines above the
cutoff. Apply §1
simultaneously to their graphs in §2 with
$D=\lfloor c\sqrt K\rfloor$. With a sufficiently small fixed
$c>0$, grouping within each line by ordered parts gives
$\gg k_\ell$ ordered comparisons of disjoint bases
that are not translates.
Indeed the $O(D^2)$ groups give $\gg k_\ell^2/D^2$ comparisons
before excluding the $O(k_\ell)$ overlapping or diagonal ones
and translates by §4.
A comparison at a given pivot is used at most once at this
scale since the two different gradients determine the line and
the pivot and one base determine the list. Thus to bound the
dyadic contribution to (3) we can multiply the number of
matched incidences by $O(K^2)$.

The maximum part size is $B=O(n/K)$, with $O(n^2 B^2)$
matched quadruples. For the absolutely irreducible sextics,
harmonic incidence as in §2 with $r=n,w\asymp n^4/K^2$
applies since the power of $w$ lies between $2$ and
$68/25+o(1)$. Their cost after multiplication is
$$
       \lesssim n^{a+4b}K^{2-2b}\le n^{2+a+2b}
       \le n^{4+\tau},\qquad a=280/761,\quad b=726/761 .
$$
Conjugate intersections cost $O(n^2B^2K^2)=O(n^4)$.
Comparisons with a real line component are already excluded.
By [proper factors §1](../proper-factors.md#1-line-components)
the two bases are opposite sides of a rhombus and thus translates.
For the other comparisons of lower degree or reducible over
the reals use [proper factors §4](../proper-factors.md#4-counting-the-comparisons).
There are $O(n^2B)$ quadruples. Components of population
$u\le n^\tau$ cost $O(n^{2+\tau}BK^2)=O(n^{4+\tau})$.

For components with $u>n^\tau$ the multiplicity is $O(u)$
by §4. As a family they have coefficient dimension
at most eight with bounded degree. Indeed separate the exact
degrees of the comparison and its factors. In projective
coefficient spaces the multiplication equations over the eight
anchor coordinates, restricted to nonzero denominators and
nonzero comparisons, are of bounded complexity with finite fibers
by unique factorization. The closures of their projections have
the stated bounds by the dimension theorem and elimination in
fixed dimension. This argument also covers irreducible
comparisons with degree drop.

For $U\le u<2U$ in this range, apply harmonic incidence with
$s=8$ to the $w$ distinct components, separated by degree.
Writing $H_j=1+1/2+\cdots+1/j$ and absorbing the linear term
in $w$ since $U$ grows by a fixed power gives
$$
 w\lesssim\sum_{j=1}^8 n^j U^{-jH_j}.
$$
Hence before multiplication the cost is
$$
    \lesssim wU^2\lesssim\sum_{j=1}^8 n^j U^{2-jH_j}
                     \ll n^{2+\tau}.
$$
Indeed the $j=1$ term is $O(n^2)$ since $U\le n$, and for $j\ge2$ the largest
exponent at $U=n^\tau$ is $2+\tau$, attained at $j=6$.
Multiplication by $K^2\le n^2$ and summation over the scales
complete (3).

## 6. Counting tangencies between triples

First count records involving a right triangle. Across the
lists these give $O(n^2)$ entries by §2, hence $O(n^4)$
triples involving one, since $m\le n$. For the other triple
we have at most $T_x=\sum_R m_{x,R}^3\le n^4$ choices.

For the other records put $C_{x,R}=\sum_\ell k_\ell^3$ as in
(3). A tangency within a triple requires collinear gradients
since each normal is in the direction of their difference.
Smoothness makes these gradients distinct. Bounded multiplicity
of a nonzero gradient gives $O(C_{x,R})$ such triples.
For a tangency between the triples, write
$$
      b_{R,d}=\sum_{\ell\parallel d} k_\ell(k_\ell-1)
$$
at fixed $x$, summing only over lines of direction $d$.
Parallel lines are disjoint, so Cauchy–Schwarz gives
$\sum_d b_{R,d}^2\le m C_{x,R}$. Up to a constant the number
of cross tangencies is bounded by
$$
 \sum_d\left(\sum_R m b_{R,d}\right)^2
 \le T_x\sum_R m^{-1}\sum_d b_{R,d}^2
 \le T_x\sum_R C_{x,R}.
$$
Here we chose the two positions of the pair in each triple,
used bounded gradient multiplicity, and allowed any third
base. Only nonempty lists are included.

Multiplying the total costs for right triangles and (3) by
$\max T_x$ proves (2). For $P_0$ use
$\max_{x\in P_0}T_x\lesssim n^{q-1}$ from the pivot tail
proof, even with bases allowed in the original set.

## 7. A further saving for the full input

One can improve the first estimate in (2) to
$$
      W_{\rm tan}(P)\lesssim n^{8+\tau-a(1-\theta)}
           = n^{3717929504/451328553},\qquad \theta=3691/4329. \tag{4}
$$
This exponent is approximately $8.237745$. We give the
argument separately to make explicit which multiplicities
use the full input and which use restricted pivots.

Let $X\subseteq P$ have $r$ points, $n^\theta\le r\le n$.
The refined form of (3) is
$$
           \sum_{x\in X,R} C_{x,R}\lesssim
                   n^{4+\tau}(r/n)^a.                         \tag{5}
$$
For small lines use the same estimate per list. Since there
are $O(rn^2)$ entries and $m\le n$, the contribution is
$\lesssim rn^{2+32/25}$, which suffices since $a<1$.
For large lines use the same partition and matched quadruples
as in §5. For ordinary sextics the incidence bound with $r$
pivots is still in range, since $8\theta>68/25$ and
$980/503<2$. The conjugate intersections costing $O(n^4)$
fit because $\tau>a(1-\theta)$.

For the other components let $p_\Gamma$ be the number of
matched quadruples giving $\Gamma$, after the exclusions
of §4. In a dyadic class with $A\le p_\Gamma<2A$ write $w$
for the number of such components. By §5,
$$
       wA\ll n^2 B,\qquad wA^2\lesssim n^{2+\tau} B ,
$$
where $B\asymp n/K$. Indeed for $A\le n^\tau$ the second
bound follows from the first. Otherwise $p_\Gamma=O(u)$
where $u=|P\cap\Gamma|$, and the estimate on $\sum u^2$
in §5 applies down to any fixed positive multiple of
$n^\tau$. Use the full $P$ here even though we are now
counting only incidences on $X$.

Separate the components by degree as in §5. Apply harmonic
incidence to these $w$ distinct curves against
$X$, multiplying by $2A$. The linear curve term and the $j=1$
term cost $O(n^2B)$ before the subpower loss, using $A=O(n)$.
For $2\le j\le8$ put $\lambda_j=1/(jH_j)$, so that
$1-2\lambda_j\ge0$. The corresponding term is bounded by
$$
 \begin{aligned}
 r^{1/H_j} A w^{1-\lambda_j}
 &= r^{1/H_j}(wA)^{1-2\lambda_j}(wA^2)^{\lambda_j}\\
 &\lesssim (r/n)^a B^{1-\lambda_j}
              n^{2+(j-2+\tau)\lambda_j}
 \le (r/n)^a B n^{2+\tau}.
 \end{aligned}
$$
We used $1/H_j\ge a$ and $j-2\le(jH_j-1)\tau$ as verified
in §5. Multiply by $O(K^2)$ and sum to get (5).

Order the pivots by decreasing $T_x$. The first
$\lceil n^\theta\rceil$ cost $\lesssim n^{8+\tau-a(1-\theta)}$
by (5) and $T_x\le n^4$. On any subsequent dyadic block of
ranks $r/2$ to $r$, apply (5) to the first $r$ pivots.
The [pivot tail estimate (6)](pivot-tail.md) bounds $T_x$
in the block by $\lesssim n^4(r/n^\theta)^{a-1}$.
Thus the cost relative to the first bound decays as
$(r/n^\theta)^{2a-1}$ since $2a<1$. The right triangles in
§6 cost $O(n^8)$ on the whole input, proving (4).

The [arithmetic and finite checks](../experiments/gradient_lines.py)
are separate from the proof. In particular they construct a
17-point set in general position with eight distinct gradients
collinear in a single list, checking all determinants over the
rationals. This rules out simply assuming that no three gradients
are collinear. The linked inputs and this argument
await external review.
