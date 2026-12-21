# Three projections on a binary hierarchy

**Fahd Afwallah · 21 December 2026 · Research note for review**

Let $P$ be a planar set of $n$ points, no three collinear and no
four concyclic. Write $\alpha(P)$ for the largest size of a subset
with all triangle circumradii distinct. Determining the least
$n_k$ forcing $\alpha(P)\ge k$ is
[Erdős 827](https://erdosproblemaday.com/problem/827).
The general growth rate remains open.

We refer to [joint partitions](https://github.com/srfahd/erdos-827/blob/3ffe8a487ee2a21e1f0064e2f65d114a05d88fa6/joint.md) as J, [shared groups](https://github.com/srfahd/erdos-827/blob/3ffe8a487ee2a21e1f0064e2f65d114a05d88fa6/shared.md) as S,
[annuli](https://github.com/srfahd/erdos-827/blob/3ffe8a487ee2a21e1f0064e2f65d114a05d88fa6/annuli.md) as A, [projection estimates](https://github.com/srfahd/erdos-827/blob/3ffe8a487ee2a21e1f0064e2f65d114a05d88fa6/tubes.md) as T and
[separated clusters](https://github.com/srfahd/erdos-827/blob/3ffe8a487ee2a21e1f0064e2f65d114a05d88fa6/gaps.md) as G. Write $E$ for the sum of squared radius
multiplicities of the triangle collection in question. The key input
is an additive-energy obstruction to three simultaneous small linear
projections **inside individual subtrees**. The first coordinate of
the projected tree, after a shell-dependent change of chart, inherits
the ultrametric gap at every digit. The second coordinate need not
have this property. Its entropy is charged separately. The angle of
each split is arbitrary. The small gain in the exponent is
unoptimized.

## 1. Statement

**Theorem.** Suppose $n=2^d$ points in general position are indexed by
binary strings of length $d$, and

$$
 |p-p'|\asymp r^l,\qquad l=\text{length of their common prefix},\qquad 0<r\le n^{-100}.
$$

The constants in the comparison are fixed. A similarity is allowed.
Put $Q(u)=r^{ud}$. A prefix at depth $u$ means length
$\lfloor ud\rfloor$. Thus its planar diameter is $O(Q(u-1/d))$ and
points in different prefixes are separated by $\gg Q(u)$. We use
real-valued exponents of $Q$ and take $n$ sufficiently large.
Constants, powers of $n$ and bounded digit shifts can always be
absorbed by an arbitrarily small fixed positive loss in a $Q$
exponent. In the first-coordinate energy argument **within a digit**
we keep powers of $n$ explicitly.

Choose constants as follows.

$$
 T_1=10^{-3},\quad s_i=2^{-20}T_i,\quad \delta_i=10^{-10}s_i,\quad
 e_1=10^{-24}s_1,
$$


$$
 T_2=10^{-30}s_1,\quad e_2=10^{-20}s_2,\quad b=10^{-8}e_2,\quad h=10^{-6} b,\quad \xi=10^{-6}h.
$$

Write $\gamma=212/205,\ \beta=43/205,\ E_0=6-\gamma$. Then for all
sufficiently large $n$,

$$
 \alpha(P)\ \ge\ n^{(\gamma+\beta \xi/2)/5}.
$$

## 2. Two charts as in G

Translate and scale by a bounded factor to fit the unit disk, and use
the lift $(p,|p|^2)$ followed by a generic orthogonal projection to a
planar base $u$ with remaining height $z$, rescaled by a bounded
factor so that $|u|\le 1$. By G §2, we can ensure

$$
 |\det(u_y-u_x,u_z-u_x)|\gg n^{-5}|p_y-p_x||p_z-p_x||p_y-p_z|
$$

on **every triple**. Thus any base strip of halfwidth $Q(9b)$ meets at
most two prefixes of depth $2b$. The same argument applies with $h$ in
place of $b$.

Fit $k=\lceil n^{1-h}\rceil$ points greedily to affine graphs
$z=p_i(u)$ of minimum vertical width $w_i$ exactly as in G §2. The
widths are positive, nondecreasing and bounded above by an absolute
constant. To see that all coefficient norms obey $\|p_i\|\le Q(-8h)$,
choose three captured labels in distinct depth $2h$ prefixes and
invert the three-row linear system, using the determinant bound.

**Case 1.** At some step at least $n^{1-\xi}$ remaining labels obey
$|z-p_i(u)|\le Q(-10T_2) w_i$. Retain them and use
$Z=(z-p_i(u))/(Q(-10T_2)w_i)$ as the new height. Every plane slab of
halfwidth $Q(20T_2)$ in this chart contains $O(n^{1-h})$ labels.
Indeed if the unit normal has vertical coefficient at least $Q(10h)$
in absolute value then it gives a vertical fit of width strictly less
than $w_i$ in the old coordinates. Otherwise the projection lies in an
$O(Q(10h))$ strip by boundedness.

**Case 2.** Otherwise use all points, discarding triangles with a
repeated class or touching the remainder, and make the last removed
vertex $A$ the pivot. As in G §6 the anchors are in classes $i<j$.
Omit $|z_A-p_j(u_A)|\le Q(-10T_2)w_j$, at cost $O(n^{3-\xi})$,
charging each pair of earlier anchors. Use

$$
 D_*=\max(|z_A-p_j(u_A)|,\|p_i-p_j\|),\qquad Z=(z-p_j(u))/D_* .
$$

The two classes lie within $Q(10T_2)$ vertically of graphs
$g=(p_i-p_j)/D_*$ and zero. Either $\|g\|=1$ or $|Z_A|=1$. If
$\|g\|\ge1/5$, require $|g(u)|\ge Q(10b)$ at each anchor. This costs
$O(n^{3+2h-2b+o(1)})$ in total by the base strip bound, since
$g/\|g\|$ is fixed independently of the pivot. As in G §6, for such an
eligible pair of anchors the plane through them and $A$ restricts to a
form of norm $\gg Q(10b)$ on **each** graph, by evaluating at the
opposite anchor or at the pivot. This also applies if the graph tests
are relaxed by a factor two.

In both cases omit triangles using any depth $b$ prefix twice. On
$N\ge n^{1-\xi-o(1)}$ retained labels this costs $N^3 n^{-b+\xi+o(1)}$.
Thus for remaining triples every pair is separated by $\gg Q(b)$ in
the original plane. Their base determinants are at least $Q(4b)$.
Write old chart for $(u,Z)$ in either case. For any participating
label it is bounded by an absolute constant. It is an invertible
affine chart of the original lift. Its **inverse** has linear norm at
most $Q(-12 T_2)$ in Case 1 and $Q(-10h)$ in Case 2, by the
coefficient estimates.

## 3. Height cells and choice of endpoints

From now on in Case $i$ use $T=T_i,s=s_i,e=e_i,\delta=\delta_i$. All
groupings will be independent of the pivot. In Case 1 use spatial
cells at depth $v$ given by prefix at depth $v$ and a nested dyadic
interval of $Z$ of length between $Q(v)/2$ and $Q(v)$. In Case 2 use
just the prefixes. Write $M_v$ for the number of occupied cells.

Use $v_0=s$ and, for $l=1,\ldots,40$, choose

$$
 v_l\in[0.95s\, 2^{l/2},1.05s\, 2^{l/2}],\qquad
 M_{v_l}/M_{v_l-1000e}\le n^{2\delta}.
$$

We require

$$
 M_s\le n^{32s+o(1)},\qquad M_{v_{40}}\le n^{33.6T+o(1)} .
$$

These conditions hold in Case 2 immediately. In Case 1 include $s$ and
$1.05T$, and for each $l$ use a grid of $\lceil 2/\delta\rceil$
candidate levels within the indicated interval with their
corresponding preceding levels $v_l-1000e$. The intervals of length
$1000e$ fit disjointly because
$1000 e_1\lceil2/\delta_1\rceil<3\cdot10^{-11}<0.1\sqrt2\,s_1$.
Regularize cell sizes for this finite set of levels by dyadic
populations from fine to coarse, retaining at least $n^{1-\xi-o(1)}$
labels. Thus sizes at each level are comparable. The product of
successive count ratios at each candidate stage is at most $n$, hence
one can choose a candidate with ratio at most $n^\delta$.

If $M_u\ge n^{32u}$ at $u=s$ or $u=1.05T$, the following direct
argument already finishes Case 1 before proceeding. Use original
planar prefixes at depth $5u$ as clusters, sort by height within each,
and form blocks of size $\lceil N/n^{28u}\rceil$ with possible shorter
last blocks. Every interval of length $O(Q(1.1u))$ meets only $O(1)$
blocks within a cluster by the population bound at level $u$. Apply G
§3's height test with base error $Q(4.9u)$ and $\rho=Q(b)$, using
$|L_3|\ge Q(4b)$ for the true witness. Only these bounds and bounded
coordinates are needed. For each fixed pivot, radius and ordered
cluster pair the perturbed conics hit $O(n^{28u})$ block pairs by the
monotone arc count in G §5, since $4.9u/4>1.1u$. Thus A (2) gives
$E\le N^{E_0} n^{(10-28\cdot83/205)u+o(1)}$ apart from the omissions.
This is a fixed power gain sufficient for §9.

Otherwise fix the chosen levels. Between $v=v_{l-1}$ and $w=v_l$ also
insert the mixed partition (prefix depth $w$, height depth $v$) in
Case 1. These along with the chosen spatial levels are nested.
Regularize again from fine to coarse for all these mixed and chosen
levels, retaining a fraction $n^{-o(1)}$. Counts for originally
regularized levels change by at most $n^{o(1)}$ since their former
cells had comparable populations. For a preceding level $w-1000e$ the
original upper population bound is still valid, so each such cell
contains at most $n^{3\delta}$ surviving spatial cells at depth $w$,
by comparability at $w$. The same claim holds for prefixes in Case 2.
Always $M_w\ge n^{w-\xi-o(1)}$ by the prefix cap. Denote the final
population by $N$ and the terminal count by $M=M_{v_{40}}$.

In any given coarse cell at $v$ let $V$ denote the number of children
at $w$. They have comparable populations and
$V\asymp M_w/M_v$. Write $B$ for the number of distinct depth $w$
prefixes occurring in those children. For each such prefix the number
of children is $O(V/B)$ by mixed regularization. In Case 2 the
children are the $B=V$ prefixes, even if a particular anchor class
uses only some of them.

## 4. Straightening angular distances locally

Fix the pivot $A$ and, in Case 2, the two class indices. Work with
both anchor orders, writing $x$ for first and $y$ for second. Choose
one representative in every terminal cell, in Case 2 separately for
each class with nonempty intersection. Any witness can be moved to
these representatives by $O(Q(v_{40}-1/d))$ in the old chart, by the
graph estimates in Case 2. In tests on representatives use the graph
cutoff of §2 relaxed by a factor two. Every originally eligible
representative is still separated in the required prefix sense. The
representative of each terminal cell and role is always fixed, and in
counting discarded triangles it has weight equal to its actual number
of labels divided by $N$.

**From the radius test to planes.** By T §6, with $\eta=Q(5b)$ and
spatial displacement at most $Q(v_{40}-b)$, for some anchor order and
one of a bounded list of tests, the two representatives lie in a slab
of halfwidth $Q(v_{40}-20b)$ whose central plane passes through the
pivot and the first representative. The plane depends only on that
first representative and the fixed data (including radius and test).
The test index includes the direction chart and the choice of one
of the at most two strips from the factorization in T §6.
Indeed those strips in direction coordinates have width
$O(\text{displacement}/\eta^3)$ before the last relaxation, and pull
back to slabs through the pivot. Use the fixed finite charts with the
strong cutoff on true witnesses and relaxed cutoff on representatives.
Here the base determinant supplies the cross product lower bound
regardless of the choice of order. Only the elementary quadratic
calculation of T §6 is used.

**One chart per shell for the second anchor.** Fix the length of the
common prefix of $A$ and $y$, so that $|p_y-p_A|\asymp D$ where
$D=r^l$ for some $l\le bd$ up to rounding. All labels in the same
starting coarse cell as $y$ have that shell. This step uses at most
$d$ choices. Apply the planar translation by $-p_A$ and scaling by
$1/D$ before forming the lift, writing

$$
 L(p)=((p-p_A)/D,\ |p-p_A|^2/D^2).
$$

Use as new three coordinates two orthonormal linear measurements
$u_1,u_2$ of this normalized lift and the unchanged height $Z-Z_A$.
The map from the old chart centered at $A$ is invertible with both its
linear norm and its inverse norm at most $Q(-e/1000)$. At the same
time we may require

$$
 |u_1(p)|\ge n^{-6}|L(p)|\quad(p\ne p_A),\qquad
 |\det(u(p),u(p'))|\ge n^{-6}|L(p)\times L(p')|
$$

for all distinct labels away from $A$. Here $u$ in this display
denotes just the two new measurements. To see the conditioning, the
linear map $F$ from the centered old chart to the normalized lift has
norm at most $Q(-12 T_2-3b)$ in Case 1 and $Q(-10h-3b)$ in Case 2. On
the horizontal two-space $Z-Z_A=0$ its smallest singular value is
bounded below by an absolute constant, since one recovers the old base
displacements from $L$ by a bounded linear map. Choose the projection
normal with absolute dot product at least $n^{-6}$ also against the
unit normal to the image of this horizontal space. The spherical union
bound for a random orthonormal frame gives all the conditions
simultaneously. The projected map on this two-space has least singular
value $\gg n^{-6}$, so block inversion with the last coordinate
unchanged proves the claim.

Project the new chart from $A$ by using

$$
 q(p)=(U(p),H(p))=(u_2(p)/u_1(p),(Z(p)-Z_A)/u_1(p)).
$$

The following estimates are uniform on the labels used here.

**1.** For $p$ in the fixed second shell the vector $L(p)$ has norm
comparable to one. For **any two labels in this shell**

$$
 n^{-10}|p-p'|/D \le |U(p)-U(p')|\le n^{20}|p-p'|/D .
$$

Indeed use the cross product identity of G §2, the determinant test,
and the denominator bound. It is important that the powers of $n$ here
are genuine polynomial losses, with no factor $Q(-e)$.

**2.** Both first and second points admitted by the prefix tests have
projected norms at most $Q(-e/1000)$ and denominator magnitudes
between $Q(e/1000)$ and $Q(-e/1000)$, using $|p-p_A|\gg Q(b)$ and
$D\gg Q(b)$. Two second representatives in the same depth $v$ cell are
at distance at most $Q(v-e/100)$ in the projected chart, by the chart
bounds, the prefix diameter and the height interval in Case 1 or graph
error in Case 2. This applies at all chosen levels within a fixed
class role. A projected ball of radius $Q(w-100e)$ contains
representatives of at most $n^{4\delta}$ depth $w$ children. Indeed
(1) forces a common prefix at depth $w-1000e$, and the equality
$Z-Z_A=H u_1$ forces height differences at most $Q(w-110e)$, since
$u_1$ is Lipschitz on the shell with constant $O(1/D)$. Thus the
preceding population bound applies, with boundedly many adjacent
height intervals. In Case 2 only the prefix is needed.

**3.** A central plane through the pivot and $x$ as above becomes a line
through $q(x)$. The slab test becomes distance at most $Q(v_{40}-e)$
to that line. In fact changing coordinates costs at most $Q(-e/1000)$
on normalized plane errors, division by $u_1$ at most another such
factor, and the restricted affine equation has linear coefficient norm
$\gg Q(e/1000)$ since it vanishes at $q(x)$. Conversely a strip in
these coordinates through $q(x)$ of width $Q(0.9e)$ pulls back to a
slab in the old coordinates of width at most $Q(e/2)$ on bounded
participating labels, by the same norm bounds.

**4.** For a fixed coarse cell $C$ at depth $v$, choose a center $y_C$
once among second representatives in the shell and class passing the
relaxed graph test. Ignore the cell if none. Consider first
representatives $x$ in the other role passing the relaxed tests with
$A,y_C$ including pairwise distinct depth $b$ prefixes. They include
every possible $x$ in a retained triangle using a second
representative in this cell. Then
$|q(x)-q(y_C)|\ge |U(x)-U(y_C)|\ge Q(e/100)$ by the determinant lower
bound (with distances at least $\gg Q(b)$) and the upper bounds on
denominators. For the direction from $q(x)$ to $q(y_C)$, measured
modulo sign, any angular interval of length $Q(e)$ has
first-representative mass

$$
 O(n^{-h+\xi+o(1)})\quad\text{in Case 1},\qquad O(n^{-2b+o(1)})\quad\text{in Case 2}.
$$

Indeed take a direction occurring in that interval. All the indicated
representatives lie in the $Q(0.9e)$ strip through the center in that
direction, and hence by (3) in a common slab through $A,y_C$ and the
chosen first representative. This extends to the original labels
behind those representatives with at most doubled width. Case 1
follows from the slab cap of §2. In Case 2 the chosen plane has
restrictions of norm $\gg Q(10b)$ to both graphs by §2. Its slab
therefore confines the first labels to a base strip of width
$O((Q(e/2)+Q(10T_2))/Q(10b))\le Q(9b)$ if nonempty, proving the bound.
The direction chart here is fixed for the shell independently of $x$.

## 5. A binary additive-energy estimate

Let $Y$ consist of one projected representative per relevant child at
depth $w$ in a fixed cell at depth $v$. In Case 2 we use only children
containing a second terminal representative in the class passing the
relaxed graph test. We may choose this child representative among such
terminal representatives, omitting unused children. Its weight in
counting discarded triangles is $O(1/M_w)$. Put $B,V$ as in §3, using
**all** children for these counts. Write $q_i$ for the two coordinates
of each representative. The number of ordered additive quadruples
satisfying

$$
 |q_1+q_2-q_3-q_4|\le Q(w-80e)
$$

is at most

$$
 n^{6\delta} V^3 B^{-0.4}. \qquad (5)
$$

To prove this choose one horizontal value $U$ per occupied depth $w$
prefix, at most $B$ of them. All horizontal values on the same prefix
are within $Q(w-e/100)$ by §4 (1), independently of height. Put
$L=Q(w-90e)$. On a list of these scalar values use the smoothed energy
with kernel $(1-|t|/L)_+$ on the alternating sum $t$. This dominates
half the count at tolerance $L/2$. It equals $L^{-1}$ times the
squared $L^2$ norm of the sum of length $L$ interval indicators
centered at all ordered pair sums.

Split the list according to binary prefixes, stopping at depth
$w-100e$. At each earlier split the difference between any two values
in opposite children exceeds ten times both the daughter diameters and
$L$. Indeed at common length $l$ use the lower bound $n^{-10} r^l/D$
up to constants and the within-child upper bound $O(n^{20}r^{l+1}/D)$
from §4 (1). Thus only terms balancing both daughters can contribute
to the energy. If the two daughter energies are $E_1,E_2$, the parent
energy is at most

$$
 E_1+E_2+4\sqrt{E_1E_2}.
$$

For the mixed terms write the alternating sum as a difference of two
within-daughter differences and use Cauchy on the interval indicators
for the two difference lists. Their respective squared norms also
equal $L E_i$ by renaming variables.

For $p=2.6$ and $a,b'\ge0$ one has

$$
 a^p+(b')^p+4(ab')^{p/2}\le(a+b')^p.
$$

Indeed by homogeneity for positive inputs take $a=\exp(t)$ and
$b'=\exp(-t)$. The difference $(a+b')^p-a^p-(b')^p$ equals

$$
 p(p-1)\int_0^1\int_0^1 (\exp(t)x+\exp(-t)y)^{p-2}\,dx\,dy.
$$

This is even and convex in $t$, since each integrand is log-convex (or
zero). At zero the value is $2^p-2\ge4$. Hence the inequality,
including zero inputs by continuity. Each terminal node in the
recursion has at most $2 n^{100e}$ values. Induction therefore bounds
the scalar smoothed energy by $(2 n^{100e})^4 B^{2.6}$. This covers
horizontal quadruples of full-depth prefixes at the necessary error
tolerance. For each of these quadruples the first three actual
children have at most $O((V/B)^3)$ choices by mixed regularity. The
fourth is constrained to a projected ball as in §4 (2), hence at most
$n^{4\delta}$ choices. These estimates imply (5).

## 6. Three transverse small projections contradict (5)

Suppose $V\ge n^{0.001s}$ and $B>V^{0.48}$. In the local chart
consider three unit real linear forms $\ell_1,\ell_2,\ell_3$ on the
two projected coordinates with pairwise sine of angle at least $Q(2e)$.
No subset of $Y$ with at least $V n^{-\delta}$ elements can have all
three images covered by $O(V^{0.51})$ intervals each of length
$Q(w-10e)$.

Suppose otherwise. Write $\ell_3=\lambda\ell_1+\mu\ell_2$, with
$Q(2e)\le|\lambda|,|\mu|\le Q(-2e)$. Discretize
$\lambda\ell_1,\mu\ell_2$ in bins of common width $Q(w-15e)$. The
number of values in either integer coordinate and of their integer
sums is at most $K=C V^{0.51}$, since the true sum is $\ell_3$ before
rounding. Any pair of bin values determines the projected point up to
$Q(w-25e)$ by matrix inversion. Thus by §4 (2) we can retain one label
per pair and obtain an edge set $\Gamma\subset A\times B'$ with

$$
 |A|,|B'|,|\{a+b':(a,b')\in\Gamma\}|\le K,\qquad
 F=|\Gamma|\ge V n^{-5\delta}.
$$

Each exact vector additive quadruple of edges gives a quadruple
counted by (5), again by matrix inversion.

Here is an elementary energy lower bound for such a graph. Put
$p_0=F/K^2$ and $\tau=p_0^2/10$. Count ordered pairs of edges
$(a,b'),(c,d')$ such that both crossed pairs $(a,d'),(c,b')$ are
edges. There are at least $F^4/K^4=p_0^4 K^4$ by two applications of
Cauchy. Those whose first pair has fewer than $\tau K$ common
neighbors cost at most $K^2(\tau K)^2$, by counting ordered neighbor
pairs. The same holds in the second coordinate. Thus at least
$0.9p_0^4 K^4$ pairs have both coordinates good. Each good
first-coordinate difference has $\ge\tau K$ representations as a
difference from the sum list, using any common neighbor. At most
$K/\tau$ differences occur, and likewise in the other coordinate. By
Cauchy the number of ordered additive quadruples of edges is at least

$$
 c\,p_0^8 K^8/(K/\tau)^2
 \gg p_0^{12}K^6 = F^{12}/K^{18}.
$$

This is $\gg V^{2.82} n^{-60\delta}$, contradicting (5), which is at
most $n^{6\delta} V^{2.808}$. Here
$V^{0.012}\ge n^{0.000012 s}\gg n^{66\delta}$.

## 7. Typical first labels enforce few second choices in every block

At any pair of consecutive depths $v,w$, $w\le1.6v$. Work in one fixed
coarse cell $C$ with the tests of §4 (4) and $V\ge n^{0.001s}$. For a
given first representative $x$, let $\ell_x$ be a unit linear form
perpendicular to $q(y_C)-q(x)$. For a **fixed** strip of halfwidth
$Q(v_{40}-e)$ through $q(x)$, the values $\ell_x(q(y'))$ of all its
supported child representatives lie in a common interval of length
$Q(w-10e)$. Here a child is supported when the projected terminal
representative of some descendant $y$ lies in the strip, with $y'$ the
representative chosen for the child. Indeed the strip direction
differs modulo sign from $q(y_C)-q(x)$ by $O(Q(v-e/100)/Q(e/100))$,
using §4 (4). Over $C$ this costs $O(Q(2v-e/20))$ in perpendicular
variation, while the actual strip width and the movement to $y'$ cost
$O(Q(w-e))$ together. The same argument applies when the strip hits a
member of $C$ but misses the center.

If $B\le V^{0.48}$, there are at most $V^{0.49}$ supported children
without any further deletions. Indeed within a single depth $w$ prefix
the horizontal spread is at most $Q(w-e/100)$ by §4 (1). The strip
through $q(x)$ meeting the cell has slope at most $Q(-e/10)$ because
the horizontal separation from $q(x)$ to $q(y_C)$ is at least
$Q(e/100)$ by the determinant estimate, and all coordinates are
bounded as in §4. Thus all supported child representatives within that
prefix are in a ball of radius $Q(w-100e)$, giving at most
$n^{4\delta}$ choices. We have $B n^{4\delta}\le V^{0.49}$.

Otherwise divide $\ell_x$ values into half-open bins of length
$Q(w-10e)$. Mark as bad those children in any bin containing at least
$V^{0.49}$ child representatives. The count of such bins is at most
$V^{0.51}$. The first-representative distribution has total mass at
most one. We may add an inactive atom in independent draws. Define

$$
 \zeta=h/10\text{ in Case 1},\qquad \zeta=b/10\text{ in Case 2}.
$$

The mean number of bad children over first representatives is at most
$V n^{-\zeta}$ for large $n$. Otherwise three independent first
representatives have by Jensen an expected intersection of bad child
sets of size at least $V n^{-3\zeta}$, counting ineligible first
representatives as having empty sets. The probability of any pair of
eligible directions having sine separation below $Q(2e)$ is
$o(n^{-3\zeta})$ by §4 (4). Hence some separated triple has at least
$V n^{-4\zeta}\ge V n^{-\delta}$ common bad children. This contradicts
§6.

Discard all triangles at a pivot where the first and second
representatives use such a bad child, in either test order. For fixed
coarse cell the total pair mass discarded is $O(V n^{-\zeta}/M_w)$ by
the child size bound. Summing over cells gives $O(n^{-\zeta})$ for
each pivot and class pair since $\sum_C V=M_w$. One may charge this
separately for all $O(d)$ shells, and in Case 2 also $O(n^{2h})$ class
pairs. In Case 1 the class factor is absent. Thus the loss over all
pivots, orders and stages is $O(N^3 n^{-\zeta/2})$. The
representatives used for different shell charts are determined by the
fixed terminal choices. The cutoff on discarded pairs is charged
before any other deletions by other pivots.

For the surviving pairs in this cell, each fixed strip as above now
uses $O(V^{0.49})$ possible children. Indeed its projected interval
can meet at most a bounded number of bins and each occupied one
survives only if not bad. If $V<n^{0.001s}$ we use the trivial $V$
count.

## 8. Support summation

Use terminal spatial cells in Case 1, terminal planar prefixes in Case 2.
These are **common** to all pivots. For fixed pivot, radius, class
pair, test, order and first cell the plane test of §4 determines a
strip through the first projected point in each shell chart. It is
fixed as the second terminal cell varies within that shell. Follow
this strip down the coarse tree, starting with at most $M_s$ cells. In
Case 2 intersecting a cell with a specified class can only reduce the
total number of children being considered. In all cases we may use the
full underlying tree counts $V\asymp M_w/M_v$ and the estimates of §7.
The number of surviving second terminal cells is at most

$$
 C^{40} M_s(M/M_s)^{0.49} n^{40\cdot 0.001s}\le M^{0.491}
$$

for large $n$, since $M_s\le n^{32s+o(1)}$ and
$M\ge n^{0.95T-\xi-o(1)}$ with $T=2^{20}s$. Including shells, tests,
orders, class pairs and the $M$ choices of first cell gives at most
$M^{1.492}$ supported ordered products per pivot and radius. Here $2h$
is much smaller than $0.001(0.95T-\xi)$ in both cases. In Case 2,
although the representatives and the test depend on classes, all
surviving products are counted **as pairs of terminal prefixes** for
the common partition.

Assign each surviving unordered triangle one eligible pivot and one
successful test and anchor order as above. All $M$ groups have size
$O(N/M)$ and $M\le N^{11/17}$ in either case. By J (3) at $p=1$, the
energy of the surviving triangles is at most

$$
 N^{E_0} M^{104/205-0.508} n^{o(1)}.
$$

This exponent on $M$ is strictly negative.

## 9. Combining

Each omitted subcollection of $N^3 z$ triangles has energy at most
$N^{E_0} z^\beta n^{o(1)}$ by S (1). We have in Case 1 an overall
saving at least $n^{\beta h/20-o(1)}$ over $N^{E_0}$, whether from §8
or the high height alternative of §3. Since $N\ge n^{1-\xi-o(1)}$, the
ratio $N^6/E$ is at least $n^{\gamma+\beta h/20-\gamma\xi-o(1)}$. In
Case 2, $N=n$ and the saving is $n^{\beta\xi-o(1)}$ including the step
where the large slab is absent. Thus in either case the sampling
argument of G §7 proves the claimed gain.

The method leaves unbalanced general input open. The binary energy
loss used here is genuinely quantitative. In particular with
arbitrarily many children in one step and positions forming arithmetic
progressions the argument of §5 does not directly transfer.

The finite checks in `experiments/binary.py` illustrate the energy and
counting estimates independently of the asymptotic proof.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. They await external review.
