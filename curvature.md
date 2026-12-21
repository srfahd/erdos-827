# Second derivatives and the distinct circumradius threshold

**Fahd Afwallah · 21 December 2026 · Research note for review**

For a planar set $P$ of $n$ points, no three collinear and no four
concyclic, write $m_R$ for the number of unordered triangles of
circumradius $R$. Write $n_k$ for the least size forcing a subset
of $k$ points whose triples all have distinct circumradii
([Erdős 827](https://erdosproblemaday.com/problem/827)).
Use $\lesssim$ for an upper bound up to $n^{o(1)}$, meaning that
any positive power loss is allowed with its own constant.
The analogous convention applies to $k$.

**Theorem 1.** With $\gamma=217/209$ we have

$$
 \sum_R m_R^2\lesssim n^{6-\gamma},\qquad
 |\{R:m_R>0\}|\gtrsim n^\gamma,\qquad
 n_k\lesssim k^{1045/217}. \qquad (1)
$$

This changes the upper exponent from $1025/212=4.834905\ldots$
in [the nested partition note](https://github.com/srfahd/erdos-827/blob/539a3a39c2e048eada5e29c3e65125bbd118b2bb/nested.md), denoted by N, to
$1045/217=4.815668\ldots$. The sharp order remains open.
The argument uses the earlier geometry of N and the new
[three-point comparison theorem](https://github.com/srfahd/erdos-827/blob/539a3a39c2e048eada5e29c3e65125bbd118b2bb/triples.md), denoted by J.

For four distinct anchors $a,b,c,d\in P$ the comparison sextic
is the zero set of

$$
 F_{abcd}=Q_a Q_b\ell_{cd}^2-Q_cQ_d\ell_{ab}^2,\qquad
 Q_a(x)=\|x-a\|^2
$$

where $\ell_{ab}$ is signed distance to the line $ab$. A pivot
$x$ outside the four anchors with $R(xab)=R(xcd)$ lies on this
curve. The degree-six absolutely irreducible case is the main cost.

**Theorem 2.** For $r$ points in the plane and $w$ distinct
absolutely irreducible real comparison sextics, the number of
incidences satisfies

$$
 I\lesssim r^{24/55}w^{52/55}
 \quad(n^{0.87}\le r\le n^{1.02},\ n^{1.75}\le w\le n^{2.8}). \qquad (2)
$$

Both inputs may be upper bounds. The same proof works for a
fixed degree and any fixed complex coefficient variety of dimension
at most eight. In degree one we may discard vertical lines at
a total cost of at most $r$ incidences, as each pivot lies on
at most one. We prove the estimate for sextics. Their coefficient dimension
is at most eight by the map in the eight anchor coordinates after
clearing squared base lengths.

## 1. Arcs carrying triples

We use a variant of Lemma 2 in [the visits note](https://github.com/srfahd/erdos-827/blob/539a3a39c2e048eada5e29c3e65125bbd118b2bb/visits.md).
Select on the $w$ original curves closed subarcs of smooth graph
pieces with interiors disjoint along each curve. Each selected
arc has three marked points in increasing order of abscissa, the
two outer ones its endpoints. Write $U$ for the number of distinct
triples across all selections. Then for $1\le K\le n^{O(1)}$,

$$
 \#\{\text{arcs}\}\lesssim w+U K^5+w^{3/2}K^{-4}. \qquad (3)
$$

Here $w$ can be any polynomially bounded positive count.

**Three evaluations.** Recall that the recursion of the visits
note considers smooth points of irreducible coefficient varieties
in an affine chart. Singularities pass to lower dimensions. In
dimension $d\ge3$ choose three complex tangent directions at
the coefficient point of the irreducible form $F$. They give
forms $F_1,F_2,F_3$ independent modulo $F$. On any real open
graph interval cut at zeros of $F_1$, and write

$$
 p=F_2/F_1,\qquad q=F_3/F_1,\qquad b=q'/p'.
$$

The primes are derivatives in the abscissa. Both $p$ and $b$
are nonconstant even on a short open interval. Constancy would
give a linear relation among the three forms along the curve
and hence modulo $F$ by Bézout. All functions and derivatives
here are rational of bounded degree on the graph by implicit
differentiation.

After $O(1)$ cuts, $p'$ and $b'$ are nonzero and each has
argument in a fixed sector of width at most $\pi/6$ on each
remaining interval. Cut at zeros and poles and at the preimages
of fixed boundary lines through zero in the complex value plane,
using the real graph coordinates. If the image lies in such a
line, a continuous nonzero portion lies in one ray. Otherwise
each cut set is bounded by Bézout. For $x_1<x_2<x_3$ on one
interval the determinant of the evaluations of $(1,p,q)$ is

$$
 \int_{x_1}^{x_2}\int_{x_2}^{x_3} p'(u)p'(v)
                 \int_u^v b'(t)\,dt\,dv\,du .
$$

The products in the triple integral have arguments in a sector
of width at most $\pi/2$, so the determinant is nonzero.
Thus at most $O(1)$ selected arcs per curve touch cuts and on
every other arc the three evaluations have rank three on the
tangent space.

**Recursion and leaves.** For precision, use the coefficient
partition of the visits note §1 with $s=8$. In dimension
$d\ge3$ each fixed surviving triple is supported at smooth points
of local dimension $d-3$ in the triple hyperplane section.
The relevant components have bounded degree by Bézout. Projecting
to dimension $d$ and partitioning at degree $O(k^{8/d})$, with
open child capacity $w_j/k^8$ in a node of size $w_j$, therefore
sends the triple to at most
$O_D(k^{8(d-3)/d})=O_D(k^5)$ open children. Here $D$ controls
the current variety degree. This is the same projected component
bound used for pairs in the visits note. Wall and exceptional
children have lower dimension and bounded format depending on
$D,k$. At dimension two use the two-evaluation argument at
smooth parameters, charging $O(1)$ arcs per curve and leaving
only isolated solutions per fixed pair of outer endpoints.
These cost $O_D(1)$ per triple. The remaining lower dimensions
are handled as there.

Stop ordinary nodes at capacity $\max(1,w/K^8)$. Choosing the
fixed $k$ at each dimension successively as in the visits proof,
products over open steps are $O(K)$, with at most eight dimension
drops. A given sequence of dimensions and step types costs at
most $O_\delta(K^{5+\delta}U)$ terminal triple charges for
arbitrarily small fixed $\delta$, since each open factor absorbs
its constant in $k^\delta$. There are polylogarithmically many
sequences. At ordinary leaves use the pseudo-segment cuts of
[Sharir and Zahl, Theorem 1.2](https://arxiv.org/pdf/1604.07877#page=3)
as in the visits note. Each surviving triple is charged at
most once per leaf by its two outer endpoints. A selected arc
has just one designated triple. The cut count at nonsingleton
leaves sums to $\lesssim w^{3/2}K^{-4}$ by capacity. This gives
(3), with the per-curve costs summed over logarithmically many
depths.

## 2. Curves on a wall

For a fixed nonzero polynomial $H(x,y,s,t)$, the irreducible
curves of given degree having a regular open graph on which
$H(x,f,f',f'')$ vanishes lie in a bounded-complexity coefficient
family of dimension at most two. Bounds here can depend on
$\deg H$.

Indeed decompose the wall cylindrically in this variable order,
using smooth semialgebraic cells. On a nonempty subinterval the
lift lies in a single cell, by semialgebraicity. The cell cannot
be open. Thus at least one of $y,s,t$ is a smooth graph over
preceding coordinates, taking the first such dependency after
the unrestricted $x$ coordinate. The lifted arc therefore follows
a prescribed function of $x$ or solves a prescribed first- or
second-order equation in normal form on an open domain.

For each cell take the relation of an irreducible coefficient
point and a regular contact $(x,y,s)$ on such a subinterval
of its graph. This is a fixed semialgebraic condition with the
wall coefficients as parameters, using implicit differentiation
and quantification over an interval. Over any contact the curve
is unique in the relation, by local uniqueness for the smooth
equation and then Bézout. The relation has dimension at most
three. Over each represented curve the fiber has dimension at
least one, so the coefficient set has dimension at most two.
The format bounds follow by uniform cylindrical decomposition.

Such $w_*$ distinct curves and $r_*$ points give only

$$
 O_k(w_*+r_*^2) \qquad (4)
$$

incidences for $\deg H\le k$. For detail, take the complex
closures of the parameter sets, of bounded degree and dimension
at most two. The uniform degree assertion can also be seen from
quantifier elimination. Write each set as a union of basic
sign conditions. On a complex irreducible component of the
equations, real smooth points satisfying strict inequalities
are Zariski dense if present and the component is real. If
the component is not invariant under conjugation, restrict to
its intersection with its conjugate. For singular points
recurse on lower-dimensional varieties as in the visits note.
All splits have bounded complexity in fixed dimensions and
bounded input degrees. Thus lower-dimensional real pieces do
not increase the dimension of the closure.

On each curve join consecutive points on its smooth open graphs.
The excluded abscissae and first points cost $O(w_*)$ in total.
Use the dimension-two terminal argument of §1 on these arcs,
with only the two endpoints. It costs a bounded number per
curve plus a bounded number per distinct pair, proving (4).
The same reasoning applies to parameters lying on any piece
of the wall, including singular parts.

## 3. Partitioning the second jets

Define the target scale

$$
 T=(r^{24}/w^3)^{1/55}.
$$

Use a large fixed integer $k$ and $l=\lfloor\log_k T\rfloor$,
$h=k^l$. We first explain arbitrarily small losses. Constants in
the branching and capacity bounds per step below depend only
on the degree of the input curves and the ambient dimension.
Products of these constants over $l$ levels are $O(n^\epsilon)$
for any chosen $\epsilon>0$ upon choosing $k$ sufficiently large.
The cost of J's cuts and of (4) may have arbitrary dependence
on $k$ but will only occur as a fixed multiplier outside those
products.

Start with smooth open graph pieces and mark the incidences.
At each node partition the incoming lifts by a nonzero polynomial
of degree at most $k$ in four variables. Use
[Guth's Theorem 0.3](https://arxiv.org/pdf/1410.8871#page=2) with
half the degree budget on the space curves and half on the
two-planes over the marked points, multiplying the two partition
polynomials. The space curves here are the algebraic closures
of the second jets on the regular graphs. They have uniformly
bounded degree and dimension one, since over $F_y\ne0$ the lift is
the rational graph given by

$$
 F=0,\quad F_x+sF_y=0,\quad
 F_{xx}+2sF_{xy}+s^2F_{yy}+tF_y=0.
$$

Take only the component dominating the original curve, by
irreducibility and Bézout. This excludes extraneous planes over
singular points. Distinct original curves with graph arcs give
distinct lifts by projection.

An open chamber gives a child node. Each has at most $C/k^3$
of the parent curve count and $C/k^2$ of the parent point count.
There are $O(k^4)$ chambers per node. Count distinct original
curves or points in a node, independently of how many pieces
or marks they contribute.

If a curve lies on the node wall in the sense of §2, discard
its marks there using (4). Otherwise cut incoming graphs as in
the three-point comparison theorem and pass marked pieces to
their chamber children. Make the cuts on the whole original
graphs of each curve at that node, restricting to the incoming
pieces afterwards. Each original curve in the node thus costs
only $O_k(1)$ new cuts or dropped points. There is no interval
on the wall for a remaining curve. Discard pieces without marks.
Crucially, any two surviving closed arcs sharing three marked
points are in the same leaf. They cannot separate at a first
node by the three-point theorem.

At depth $i$ there are $O(C^i k^{4i})$ nodes. The sum of curve
counts is $O(C_1^i w k^i)$ and the sum of the **squares** of
the point counts is $O(C_1^i r^2)$, by the child capacities.
The initial graph cuts, wall discards and all new cuts together
therefore cost $\lesssim wT+r^2$, which also bounds the final
number of marked pieces. At the final leaves the curve counts
$w_j$ satisfy

$$
 \sum_j w_j\lesssim wT,\qquad
 \max_j w_j\lesssim w/T^3,\qquad
 \sum_j w_j^{3/2}\lesssim w^{3/2}/\sqrt T .
$$

Make one additional planar partition of the points of degree
$O(T)$, with $O(r/T^2)$ points per open chamber. Curves contained
in its wall cost $O(rT)$ by degree. On the others cut at wall
intersections, adding $O(wT)$ cuts and losses. This counts on
the entire original curves, as the same point cannot occur on
two surviving pieces of one curve. On each remaining marked
piece take disjoint consecutive blocks of three marks, selecting
the closed graph arc between the first and third with the middle
mark designated. Fewer than three marks are left out per piece.

Each triple belongs to one planar chamber and can serve just
one leaf by the separation property. Hence the sum of the
distinct triple counts over leaves is $O(r^3/T^4)$. Applying
(3) within leaves gives

$$
 I\lesssim wT+r^2+rT+(r^3/T^4)K^5+
                    w^{3/2}T^{-1/2}K^{-4}.
$$

Set $K=w^{1/8}T^{-3/8}$. The last two terms are both $wT$,
using $T^{55}=r^{24}/w^3$. For the stated ranges, $T\ge1$,
$w\ge T^3$, $w\ge r$ and $r^2\le wT$. The last inequality
is equivalent to $86\log_n r\le52\log_n w$, valid even at
$r=n^{1.02}, w=n^{1.75}$. This proves (2).

## 4. Application to the threshold

We specify the changes needed in N for the unrestricted claim,
using its planar partitions, motion construction and estimates on
failed paths. Set

$$
 d=67/209,\quad D=\lceil n^d\rceil,\quad
 W=n^4/D^4,\quad S=D^{1/3}.
$$

Only $q=n$ pivots are needed in the notation of N. The new
balance equation is

$$
 n^{24/55} W^{52/55} S^{-3/55}
 = n^{232/55}D^{-209/55}\asymp n^3 . \qquad (5)
$$

In particular the value of the parameter called $t$ in N is
now $n^{2d}$. The tree construction in N §§2–5 uses the same
scale choices relative to $D$, including $S/64<P_J\le S$, where
$J$ denotes the number of levels in that construction.

For a list of $L\ge D$ radii group ordered triangles by pivot,
the two leaves of the ordered base, true radius and orientation
as in N §2. There are $\lesssim n L D^3$ groups, and the number
of omitted ordered triangles is $\lesssim n^2 D^2$. Shared
anchors in the squared group count cost $O(n^3)$.
There are $\lesssim W$ matched quadruples with distinct anchors.

**Components below degree six.** We use the classification of
[the incidence note](https://github.com/srfahd/erdos-827/blob/539a3a39c2e048eada5e29c3e65125bbd118b2bb/incidences.md) §2 and N §6. Lines, circles and
factors irreducible only over the reals have bounded population
for the present problem. The remaining families have parameter
dimension at most $s$ and multiplicity $O(u^j)$ on components
containing between $u$ and $2u$ points, with
$(s,j)=(7,0),(6,1),(5,2)$. The bound seven in the first case
uses that a proper component makes the sextic reducible.

Cut off at $u_0=n^{59/209}$, so $Wu_0\asymp n^3$.
For dyadic $u\ge u_0$, the rich-curve form of
[Sharir and Zahl, Theorem 1.3](https://arxiv.org/pdf/1604.07877)
used in N §6 bounds the cost by

$$
 \lesssim u^{1+j}
 (n^s u^{-(5s-4)/2}+n^2u^{-3}+n/u).
$$

The first term has exponent at most
$s-((5s-4)/2-1-j)59/209<3$ in all three cases. The other
two cost at most $n^2$ and $n^3$ respectively, since $u\le n$.

**Absolutely irreducible sextics.** Each occurs with bounded multiplicity. For the
horizontally overlapping intervals of N §3 there are
$\lesssim W/D$ quadruples. Apply (2) to all these sextics with
$n$ pivots to get $\lesssim n^{24/55}(W/D)^{52/55}\lesssim n^3$
by (5). The other quadruples have the terminal assignments of
N §§3–5. We give all parameters of the summation.

Each quadruple has unit total weight. Apart from $O(J)$ exceptions
per outcome, every relevant pivot is counted in its assigned list.
This is the signed comparison in N, since the groups include
orientation. For a fixed stop sequence with completed prefix $P'$
and cumulative dyadic loss $u$, put

$$
 H'=P'2^{-u},\qquad E=2^{-u/2}(P'/S)^{1/6}.
$$

N §5 gives at most $C^J(H')^7$ labels, each with at most
$C^J n/H'$ pivots and with summed quadruple weights at most
$C^J WE$ over the labels. Here $1\le H'\le P'\le S$ and
$J=O(\log\log n)$.

Pad each label weight to at least $WE/(H')^7$. The padded
sum is still at most $C_1^J WE$. The lower bound on each
padded weight is at least $W/S^7$, whose exponent is
$4-4d-7d/3>1.75$. The upper exponent $4-4d<2.8$
allows room for all polylogarithms. The pivot bound lies
between $n^{0.87}$ and $n^{1.02}$ for large $n$, since
$1-d/3>0.87$. Thus (2) applies with those upper bounds.
To bound a fractional sum, each curve has weight at most
a constant, so round the mass up and use the most incident
curves first.

Hölder over labels gives a cost

$$
 \begin{aligned}
 &\lesssim n^{24/55} W^{52/55}(H')^{-3/55} E^{52/55}\\
 &= n^{24/55} W^{52/55} S^{-3/55}
          2^{-23u/55}(P'/S)^{17/165}.
 \end{aligned}
$$

This is at most $n^{3+o(1)}$ by (5). There are at most
$\exp(O((\log\log n)^2))$ stop sequences since each of $J$
steps uses at most $O(\log n)$ loss values. The exceptions
sum to $\lesssim JW$. This bounds the entire squared group
count by $\lesssim n^3$.

**Energy and selection.** By Cauchy–Schwarz the number of ordered
triangles with radii on the list satisfies

$$
 T_P(L)\lesssim n^2D^2+\sqrt{nLD^3\cdot n^3}
 \lesssim n^2 D^{3/2}\sqrt L.
$$

For $L<D$ the same conclusion follows from the two-circle rule
$T_P(L)\ll n^2 L$. Apply this to successive initial lists in
decreasing multiplicity order and sum the squares of the resulting
bounds $n^{o(1)}n^2D^{3/2}/\sqrt i$ at rank $i\le n^3$. Thus
the energy is at most $n^{4+3d+o(1)}$, giving the first part of (1)
since $2-3d=217/209$. The second follows by Cauchy–Schwarz.

As in N §7, there are $O(n^3)$ and $O(n^4)$ unions of two
equal-radius triangles of sizes four and five respectively by the
two-circle rule, and at most the energy for size six. For fixed
sufficiently small $\epsilon>0$, sample points independently at
rate $p=n^{\gamma/5-1-\epsilon}$. The expected number
$O(n^3p^4+n^4p^5+n^{6-\gamma+o(1)}p^6)$ of surviving conflicts is
$o(np)$ since $\gamma/5<1/4$. Deleting at most one point per
conflict proves existence of a subset of size at least $np/2$
for large $n$. Inverting and taking arbitrarily small losses
gives (1).

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. They await external
review.
