# Visits to clusters in the circumradius problem

**Fahd Afwallah · 21 December 2026 · Research note for review**

Let $P$ consist of $n\ge3$ planar points, no three collinear and no four
concyclic. Write $\alpha(P)$ for the largest size of a subset with
distinct circumradii on all its unordered triples, $m_R$ for the number
of triangles of radius $R$, and $m_{x,R}$ for the number of these through
$x$. We prove a conditional bound for [Erdős 827](https://erdosproblemaday.com/problem/827).
The main input is a bound for arcs with a prescribed set of endpoint
pairs, also applicable to other algebraic families.

For any four distinct anchors $a,b,c,d\in P$ consider the comparison
curve

$$
 Q_a Q_b\ell_{cd}^2-Q_c Q_d\ell_{ab}^2=0,\qquad
 Q_a(z)=\|z-a\|^2,
$$

where $\ell_{ab}$ is signed distance to the line $ab$. Use the real
absolutely irreducible components of degrees two through six other
than circles. Split each into smooth open graphs in the first
coordinate by deleting $O(1)$ points. For example, cut at the
exceptional abscissae of the leading coefficient and discriminant
in the second coordinate. There are $O(1)$ graphs.

**Theorem 1.** Partition $P$ into groups of size at most $m$. On each
component read the group names of its points of $P$ along each graph.
Suppose at most $H$ different groups occur per component, in at most
$A$ runs in total per component. A run is a maximal contiguous string
of one name on one graph. Take $1\le H\le A\le n$ and set

$$
 Z=nmH^2,\qquad v=\max\{A,(Z^4/n^3)^{1/17}\}.
$$

For $mH^2\le n$ and every $\epsilon>0$,

$$
 \begin{aligned}
 \sum_R m_R^2&\ll_\epsilon n^{19/4+\epsilon}v^{3/4},&
 \sum_{x,R}m_{x,R}^2&\ll_\epsilon n^{15/4+\epsilon}v^{3/4},\\
 |\{R:m_R>0\}|&\gg_\epsilon n^{5/4-\epsilon}v^{-3/4},&
 \alpha(P)&\gg_\epsilon n^{1/4-\epsilon}v^{-3/20}.
 \end{aligned} \qquad (1)
$$

In disjoint disks or rectangles, one per group, $A=O(H)$ suffices
by Bézout. A noncircular nonlinear component can hit the boundary
only a bounded number of times per visited group.

To improve the power in the [nested estimate](https://github.com/srfahd/erdos-827/blob/ddc9afdf140e483d091238c4f088a2ef85510978/nested.md) we need
$v\le n^{59/205-c}$ for some fixed $c>0$. For instance take
$m\le n^{21/50}$. It suffices that $H\le n^{567/2050-c}$ and
$A\le n^{59/205-c}$. These give
$v\le n^{59/205-8c/17}$. Here $567/2050=0.276585\ldots$.
This covers the small generic disks in §5 of the [chord note](https://github.com/srfahd/erdos-827/blob/ddc9afdf140e483d091238c4f088a2ef85510978/chords.md)
if their centers are chosen so no 28 lie on a sextic or a curve of
smaller degree, and their radii are sufficiently small. Indeed
28 point evaluations on polynomials of degree at most six are
generically independent since all evaluations span the dual, and
independence persists in sufficiently small disks for every one
of the finitely many choices of 28 centers.

## 1. Prescribed endpoint pairs

**Lemma 2.** Let $w\ge1$ distinct plane curves of the same bounded
degree have real absolutely irreducible defining forms in a complex
projective coefficient variety of bounded complexity and dimension at
most $s$, with $s\ge2$ fixed. Use graphs as above, excluding vertical
lines. Select closed nontrivial subarcs of these graphs, with disjoint
interiors on each curve. Suppose their endpoints use at most $U$
different unordered pairs of points across the entire family.
For $1\le K\le n^{O(1)}$ and $w\le n^{O(1)}$, the number of selected
arcs satisfies

$$
 L\ll_\epsilon n^\epsilon
 (w+UK^{s-2}+w^{3/2}K^{-s/2}). \qquad (2)
$$

Constants may depend also on the degree, complexity, $s$ and the
fixed polynomial growth bounds. No term for the number of distinct
endpoints is needed.

**Two independent evaluations.** Work in a real affine coefficient chart
containing the finite input. At a smooth point $q$ of an irreducible
parameter variety $V$ of dimension $d\ge2$, take two independent
complex tangent vectors. At a point representing a curve $F=0$,
these are forms $F_1,F_2$ independent modulo the line spanned by $F$,
since the chart normalizes a linear functional to one. The restriction
of $F_1/F_2$ to the curve is nonconstant. Otherwise irreducibility and
the degree bound would make a nontrivial linear combination a scalar
multiple of $F$.

Along the real graphs the ratio is injective on each of a bounded
number of pieces after a bounded number of cuts. Indeed omit zeros
of $F_2$ by Bézout. Choose either the real or the imaginary part of
the ratio which is nonconstant on one nonempty graph interval.
Such a choice exists if there is any selected arc, since constancy
of the complex ratio on an interval is impossible by Bézout.
The chosen part is a real rational function of bounded degree there
and on all the other graphs. The numerator of its derivative along
the graph, using implicit differentiation, does not vanish identically
on $F=0$ and has bounded degree. Cut at its zeros. Strict monotonicity
on each resulting interval proves the claim.

Thus at most $O(1)$ selected arcs on this curve touch cuts, since
their interiors are disjoint. For every other arc, with endpoints
$x,y$, the two conditions of vanishing at $x,y$ have rank two on
$T_qV$, by the nonzero determinant of the evaluations of $F_1,F_2$.
For any **fixed** pair $x,y$, all these smooth parameter points lie
in the union of the dimension $d-2$ components of
$V\cap h_x\cap h_y$, where $h_x$ is the hyperplane of forms vanishing
at $x$. Indeed the rank gives local dimension $d-2$. Components of
larger dimension elsewhere do not affect the count. The degrees and
number of the relevant components are bounded in terms of the
degree of $V$ and the ambient dimension, by Bézout.

**Recursion.** Split the initial variety into irreducible components,
assigning each curve once. In any node with at most one curve each
pair pays for at most one arc. This covers dimension zero. In dimension
one, if at least two curves are present, there are $O(1)$ plane points
whose hyperplanes contain the entire node variety, by Bézout on
those two curves. Arcs touching these points cost $O(1)$ per curve.
Every other point belongs to only boundedly many curves at that node
by Bézout in coefficient space, so charge a bounded amount per pair.

Stop all other nodes at capacity $\max(1,w/K^s)$. At a larger node
of dimension $d\ge2$ and degree at most $D$, take a generic real
linear projection to $d$ coordinates $t$, dominant on $V$ and
injective on the finite input. We first separate off a set of
bounded complexity containing every singular point. For each
complementary coordinate $z_i$, the closure of the projection to
$(t,z_i)$ has irreducible equation $P_i(t,z_i)$ of degree at most
$D$ by the degree bound for linear projection. The partial derivative
in $z_i$ is nonzero on a dense open part of $V$ by dominance and
characteristic zero. Assign exceptional points once to components
of the proper intersections with these derivative zero sets.
Elsewhere the equations have independent differentials and define
a smooth local set of dimension $d$. It locally agrees with $V$ by
dimension. Apply the two-evaluation argument to the remaining curves,
charging $O(1)$ arcs per curve.

Partition the projected real input by a polynomial of degree
$O_s(k^{s/d})$, with at most $w_j/k^s$ points in any open chamber,
where $w_j$ is the node population and $k$ a large fixed integer
([Guth, Theorem 0.1](https://arxiv.org/pdf/1410.8871)).
Use the same $V$ for children over open chambers. The pulled-back
wall cuts $V$ properly by dominance. Assign wall points once to
irreducible components of that intersection. These and the earlier
exceptional children have smaller dimension and degree and count
bounded in terms of $D,k$ and the fixed ambient dimension.

Each surviving pair is present in at most
$O_D(k^{s(d-2)/d})=O_D(k^{s-2})$ open children. Indeed the closures
of the projected relevant components of its double intersection
have bounded degree and dimension at most $d-2$. Apply the real
component bound of [Barone and Basu, Theorem 1.1](https://arxiv.org/pdf/1104.0636)
to their real points off the partition wall. Real and imaginary parts
of defining equations may be used. To recall why the format is
bounded, a variety of degree $D$ in fixed dimension is cut out
set-theoretically by equations of degrees at most $D$ for each
irreducible component. One can separate any exterior point by
projecting the component of dimension $b$ to a hypersurface in
dimension $b+1$, choosing the projective center generically so
the fiber through the exterior point misses the projective closure.
Pull back the hypersurface equation and take a basis of the span.
Real dimension is at most complex dimension, for example by finite
generic real projection in coordinates.

**Costs.** Choose the constants $k=k_d$ successively from dimension
$s$ down to two, bounding degrees after each drop using the preceding
choices. Absorb the open-child constants into $k_d^\delta$ for an
arbitrarily small fixed $\delta>0$. For any fixed sequence of
dimensions and step types with product $z$ of the $k_d$ over open
steps only, summed pair counts are $O_\delta(z^{s-2+\delta}U)$.
There are at most $s$ dimension drops with bounded branching.
Open steps shrink population by a factor at least $k_d^s$, so
$z\le C_\delta K$ including the last step. There are only
polylogarithmically many schedules, since consecutive open steps
at any given dimension number $O(\log(2w))$. At each depth the
curve populations sum to at most $w$.

At ordinary terminal nodes with at least two curves, apply
[Sharir and Zahl, Theorem 1.2](https://arxiv.org/pdf/1604.07877#page=3)
to the $O(w_j)$ open graphs. Their pairwise intersections total
$O(w_j^2)$ by Bézout. The resulting $O(w_j^{3/2}\log^C(2w_j))$
pseudo-segments on those graphs are open subintervals, disjoint
on each graph, covering it except for finitely many points. There
are at most as many missing points as intervals. Each such cut
spoils at most two closed arcs, counting endpoint touches. Each surviving
pair pays at most once in the node since distinct pseudo-segments
cannot contain both endpoints and one graph has a unique subarc
between them. Summed cut costs are $O(w^{3/2}K^{-s/2}\log^C(2w))$,
using $w_j\le w/K^s$ for these nonsingleton nodes. Taking $\delta$
small enough proves (2).

## 2. Refining only the groups reached

Fix one coefficient family as in Lemma 2 and place an arbitrary
subset of marks from $P$ on each curve. Only the marked points enter
the visit and run counts. Suppose $w\le n^{O(1)}$
distinct curves each have at least $u$ marks, in at most $H$ groups
and $A$ runs per curve, with $u\ge n^{2\delta} A$ and $0<\delta<1/10$.
In our application there are at most $6n^4$ curves. Then

$$
 w\ll_\delta n/u+u^2+
 n^{3s\delta} Z^{s/2}u^{-(5s-4)/2}. \qquad (3)
$$

Take $b=\lfloor u/(Hn^\delta)\rfloor$. For a group of size $m_i>b^2$
partition the group by a planar polynomial of degree at most $b$,
with $O(m_i/b^2)$ points per open chamber. For $m_i\le b^2$
use a polynomial of degree $O(\sqrt{m_i})$ vanishing on the group,
by linear algebra. A curve contained in a group's wall loses
all its marks from that group. The total loss for this group is
$O(m_i)$, since there are $O(\min(b,\sqrt{m_i}))$ distinct contained
curves and the excess over one count per point is bounded by the
sum of pairwise intersections, $O(m_i)$ by Bézout. Thus this loss
is $O(n)$ in all.

For each other curve-group combination cut only the runs of that
group at intersections with that wall and drop marks there. Over
all runs of a fixed group on a fixed curve, at most $O(b)$ cuts
or deletions are needed, since the runs span disjoint intervals
on disjoint graph pieces. Drop also the $O(1)$ exceptional graph
points per curve. Joining consecutive surviving marks within each
uncut interval of a run produces at least

$$
 wu-O(n+w(A+Hb))
$$

arcs of disjoint interiors on their respective curves. Here a
run in a contained wall was simply discarded, without splitting
any other run. Both endpoints of each arc are in one group and
one open chamber of its own partition. Thus the number of possible
pairs is at most

$$
 U\ll \sum_i m_i^2/b^2\le nm/b^2\ll n^{2\delta} Z/u^2.
$$

We may assume $wu$ exceeds a sufficiently large multiple of $n$.
Then there are $\gg wu$ arcs for large $n$. Unless
$w\le u^2n^{-2\delta}$, apply (2) with
$K=(n^\delta\sqrt w/u)^{2/s}$ and exponent $\delta/2$.
The terms involving $w$ alone are $o(wu)$, since
$w^{3/2}K^{-s/2}=wu n^{-\delta}$. Consequently

$$
 w^{2/s}\ll_\delta
 n^{(5/2+2(s-2)/s)\delta} Z u^{-3-2(s-2)/s}.
$$

Raising to the power $s/2$ gives (3), including the omitted
small-$w$ cases.

## 3. Multiplicity and selection

We now mark **all** points on each component. Use the classification
in [the incidence note](https://github.com/srfahd/erdos-827/blob/ddc9afdf140e483d091238c4f088a2ef85510978/incidences.md) §2. At each degree there are
three classes with parameter dimension and multiplicity exponent

$$
 (s,j)=(8,0),(6,1),(5,2).
$$

A component with $r$ points comes from $O(r^j)$ ordered quadruples
in its class. The fixed semialgebraic coefficient families lie in
complex varieties of the stated dimensions or smaller, by taking
Zariski closures in charts and complexifying. Lines and circles have
at most three points. A non-real irreducible factor up to scaling
has only $O(1)$ real points by intersecting with its conjugate.

Put $u_0=n^{2\delta}v$. For a dyadic range $u\le r<2u$ above this
cutoff, the cost including multiplicity is $O(wu^{1+j})$. If
$u>n^{11/20}$ we have $w\ll n/u$ for large $n$. Indeed the sum
of squares of point degrees in these incidences is at most
$2wu+36w^2$ by Bézout and at least $(wu)^2/n$ by Cauchy–Schwarz.
The resulting cost is $O(nu^j)=O(n^3)$. For smaller $u$ use (3).
The first two terms cost $O(n^3)$ as well, since $u^{3+j}\le n^{11/4}$.
For the last term it suffices to check

$$
 Z^{s/2} v^{-((5s-4)/2-1-j)}\le n^3 .
$$

For $s=8$ this is the definition of $v$. For $s=6,5$ use
$v\ge (Z^4/n^3)^{1/17}$. The left sides then have upper bounds
$n^{33/17}Z^{7/17}$ and $n^{45/34}Z^{25/34}$ respectively,
both sufficient as $Z\le n^2$.

Let $r_Q$ count the genuine equalities $R(xab)=R(xcd)$ with
$x\in P$ outside the ordered quadruple $Q=(a,b,c,d)$. Each equality
places $x$ on the comparison curve, with at most six components
available per quadruple. The dyadic bounds imply

$$
 1+n^{-3}\sum_Q(r_Q-6u_0)_+
 \ll_\delta n^{24\delta}\log(2n).
$$

For $6u_0\le n$ apply [the excess theorem](https://github.com/srfahd/erdos-827/blob/ddc9afdf140e483d091238c4f088a2ef85510978/pivots.md), Theorem 1,
with cutoff $6u_0$. Its parameter $V$ is
$O_\delta(v^{3/4}n^{30\delta/4}\log^{1/4}(2n))$.
If $6u_0>n$ use cutoff $n$ and the same bound on $V$.
Taking $\delta$ sufficiently small in terms of $\epsilon$ gives (1).

**What must happen near the general bound.** Suppose
$\sum_R m_R^2\ge n^{1018/205-o(1)}$. For every partition with
$m\le n^{21/50}$, and every fixed $0<c<1/100$, there are at least
$n^{556/205-o(1)}$ distinct absolutely irreducible comparison sextics
with the following property. Even after retaining just
$n^{59/205-c/10}$ of their points, rounded up and chosen arbitrarily
on each curve, the marks must use more than $n^{567/2050-c}$
different groups or more than $n^{59/205-c}$ runs.

Indeed [the excess theorem](https://github.com/srfahd/erdos-827/blob/ddc9afdf140e483d091238c4f088a2ef85510978/pivots.md), Theorem 2, supplies at least
$n^{556/205}$ sextics with enough points, taking $\eta=c/100$
there. On every failing curve choose a witnessing
list of marks. Apply (3) with $s=8$, $u=n^{59/205-c/10}$, the stated
group and run thresholds and $\delta=c/100$. Its last term has
exponent at most

$$
 4(1+21/50+2\cdot567/2050)-18\cdot59/205
 -(8-18/10-24/100)c=556/205-5.96c.
$$

The first two terms are smaller. Thus the failing sextics are
negligible. This does not exclude long lists with many groups.
