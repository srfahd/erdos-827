# Nested partitions for distinct circumradii

**Fahd Afwallah · 21 December 2026 · Research note for review**

A planar set is in general position if no three points are collinear
and no four are concyclic. Let $n_k$ be the minimum size forcing a
$k$-subset with all its unordered triangle circumradii distinct
([Erdős 827](https://erdosproblemaday.com/problem/827)). Let $h(n)$ be
the minimum number of distinct circumradii determined by $n$ points
([Erdős 831](https://www.erdosproblems.com/831)). Both minima are for
sets in general position. Use $\lesssim$ for a bound allowing a factor
$C\log^C(2n)$, or $C\log^C(2k)$ for a bound in $k$, with $C$ absolute.

**Theorem.** Writing $m_R$ for the number of triangles of circumradius
$R$ on any such $n$ points, we have

$$
 \sum_R m_R^2\lesssim n^{6-212/205},\qquad
 h(n)\gtrsim n^{212/205},\qquad
 n_k\lesssim k^{1025/212}.
$$

The upper exponent in [the previous construction](https://github.com/srfahd/erdos-827/blob/5aa3fe691ec98f2d903dabc9a84e4795b7fe456e/motions.md)
was $455/94$. The general order is still open. We give the geometric
argument here, including the path construction. We need the factor
analysis in [the incidence note](https://github.com/srfahd/erdos-827/blob/5aa3fe691ec98f2d903dabc9a84e4795b7fe456e/incidences.md) §2. For the main
bounds the auxiliary pivot set below can simply be the input set.

**Idea.** A close comparison between two bases uses a motion of
each endpoint. A partition of position and velocity in dimension
four distributes these motions. Combining them in pairs only
requires seven parameters, because common scaling of the velocities
is immaterial. The saving comes from restricting the possible pivots
for the comparison. The difficulty with repeating this process is
that a small class of motions can become concentrated near a wall.
We now partition positions at the same sequence of scales as the
motion classes. A position cell together with a motion chamber costs
only as many choices, in order of magnitude, as a motion chamber
alone. This controls the total weight lost to obstructions even when
an individual class is concentrated.

## 1. Counting triangles on a list

Let $P$ be the set of $n$ anchors. Take $X=P$, or allow $X$ disjoint
from $P$ with each $P\cup\{x\}$ in general position for $x\in X$,
where $n\le q=|X|\le n^{1.01}$. For a list of $L$ positive radii
let $T_X(L)$ count ordered triangles $xab$ of distinct points with
$x\in X$, $a,b\in P$ and radius on the list. We prove uniformly that

$$
 T_X(L)\lesssim q n t^{3/4}\sqrt L,\qquad
 t=n^{192/205}q^{-60/205}. \qquad (1)
$$

In fact put $D=\lceil \sqrt t\rceil$, $N=n^2/D^2$, $W=N^2$.
The reason for the choice of $t$ is

$$
 q^{4/9} W^{17/18} D^{-1/54}
 \asymp q^{4/9} n^{34/9}t^{-205/108}=qn^2. \qquad (2)
$$

If $L<D$ the two-circle rule gives $T_X(L)\ll qnL$ and suffices.
Indeed given a pivot, a second vertex and a radius, at most two
circles are possible and each allows at most one more anchor.
Henceforth $L\ge D$.

For an ordered base $a,b$ let $\ell_{ab}$ be signed distance to its
oriented line. With $Q_a(x)=|x-a|^2$, define

$$
 f_x(a,b)=\frac{\ell_{ab}(x)}{\sqrt{Q_a(x)Q_b(x)}}.
$$

Then $|f_x(a,b)|=1/(2R(xab))$. A signed equality between bases
$ab$ and $cd$ implies

$$
 F_{abcd}(x)=Q_a(x)Q_b(x)\ell_{cd}(x)^2-
               Q_c(x)Q_d(x)\ell_{ab}(x)^2=0.
$$

Distinguish absolutely irreducible sextics from all smaller components.
We use two incidence bounds, justified in §6.

1. For $r$ pivots and $w$ distinct absolutely irreducible sextics
   from these comparisons the number of incidences satisfies

$$
 I\lesssim r^{4/9} w^{17/18}
 \quad(n^{0.87}\le r\le n^{1.02},\ n^{1.75}\le w\le n^{2.8}). \qquad (3)
$$

   The two inputs can be upper bounds. Each such sextic has bounded
   multiplicity in ordered quadruples of four distinct anchors.

2. Given $\lesssim W$ ordered quadruples of four distinct anchors,
   the total cost of the other components in genuine comparisons,
   counted with multiplicity, is $\lesssim qn^2$.

## 2. A hierarchy for the anchors

We recall two standard partition facts used below. In fixed dimension
$m$ one can partition finitely many points by a nonzero polynomial
of degree at most $d$ into open chambers containing $O_m(n/d^m)$
points each, leaving wall points aside
([Guth, Theorem 0.1](https://arxiv.org/pdf/1410.8871#page=1)).
A chamber means a connected component of the complement. There are
$O_m(d^m)$ chambers. A nonzero polynomial of degree $b=O(d)$
has zeros in at most $O_m(bd^{m-1})$ chambers by
[Barone–Basu, Theorem 1.1](https://arxiv.org/pdf/1104.0636#page=3).
Indeed if its zero set has dimension $j<m$, the component bound
after cutting is $O_m(b^{m-j}d^j)$. An empty zero set costs nothing.

Put $S=D^{1/3}$. Starting with $P_0=1$, while $S/P_{i-1}\ge 64$
let

$$
 k_i=2^{\lfloor \log_2(S/P_{i-1})/6\rfloor},\qquad
 P_i=P_{i-1} k_i.
$$

Stop after $J$ steps and put $Q=P_J$, $R_0=\lceil D/Q\rceil$.
Thus $S/64<Q\le S$, $R_0\asymp S^2$ and $J=O(\log\log(2D))$.
For the last assertion the logarithm of the remaining ratio decreases
from $z$ to at most $5z/6+1$ and decreases by at least one whenever
$z\ge6$. All factors $C^J$ are therefore allowed by $\lesssim$.

Use generic copies of the anchors inside a bounded open rectangle,
keeping the original points for all equalities. Rotate so their
original first coordinates are distinct, with minimum gap $\Delta>0$.
Choose copies with jointly algebraically independent coordinates,
preserving all gaps to within $\Delta/4$. They may be required to
be arbitrarily close to the originals, as specified in §3. Also
preserve all strict comparisons to separators placed between
successive radii on the list. This needs only finitely many open
conditions.

Build a tree of point lists. At level $i$ use a fresh planar point
partition of degree $k_i$ on each parent list. Keep the lists of
copies in open chambers as children. After level $J$ use one final
partition of degree $R_0$ per parent. A child records its local
chamber, without requiring the intersection of successive chambers
to be connected. Each wall loses $O(d^2)$ points for its local
degree $d$, by the nonzero evaluation determinant of the planar
monomials of degree at most $d$ at generic points. At level $i$
there are $O(C^i P_i^2)$ lists, each of size $O(C^i n/P_i^2)$.
Thus altogether $\lesssim D^2$ points are lost, and there are
$\lesssim D^2$ leaves of size $\lesssim n/D^2$.

Group the surviving triangles by pivot, leaf of each endpoint,
radius and sign of $f_x$ at the original base. The number of groups
is $\lesssim q L D^3$. Indeed each ordered leaf pair contributes
at most a constant times one plus the number of separators crossed.
A separator $s$ lying between two radii realized there has its wall

$$
 |a-b|^2 Q_a(x) Q_b(x)-4s^2\det(a-x,b-x)^2=0
$$

meeting the product of the two local chambers at **every** level
by continuity and connectedness of that product. For fixed parents
and local degree $d$ this gives $O(d^3)$ possible child pairs,
by cutting the wall in four dimensions by the product of the two
partition polynomials. Multiplying along the tree gives $\lesssim D^3$
for each pivot and separator. The initial $\lesssim D^4$ per pivot
fits since $L\ge D$.

The sum of squared group sizes counts comparisons. A shared anchor
costs $O(qn^2)$ overall by the two-circle rule. For distinct anchors
the two pairs $a,c$ and $b,d$ must each be matched, meaning that their
copies share a leaf. There are $\lesssim N$ matched pairs and hence
$\lesssim W$ quadruples, independently of pivots. It remains to show
that the irreducible sextics give $\lesssim qn^2$ comparisons.
Then §1 and Cauchy–Schwarz give

$$
 T_X(L)\lesssim qnD^2+\sqrt{qLD^3\cdot qn^2},
$$

proving (1).

## 3. Restricting pivots using motions

Along a differentiable motion of a base $(a,b)$ with distinct endpoints
write a dot for differentiation. Where the pivot $x$ is away from the
endpoints, we have

$$
 \dot f_x=-\frac{G(x)}{2(Q_a(x)Q_b(x))^{3/2}},\qquad
 G=\ell_{ab}(\dot Q_a Q_b+Q_a\dot Q_b)-2\dot\ell_{ab}Q_a Q_b.
$$

This polynomial in $x$ has degree at most five and is nonzero for
every nonzero velocity. Otherwise restriction to the base line first
forces $\dot\ell_{ab}$ proportional to $\ell_{ab}$, hence zero since
the normal has unit length. The two relatively prime squared distances
must then divide their respective derivatives, of degree at most one.
Both velocities would be zero.

Let $\|G\|$ denote the Euclidean coefficient norm. Choose a fixed small
$\epsilon>0$ such that at most 30 distinct pivots on any one of the
original irreducible sextics can satisfy $|G(x)|\le\epsilon\|G\|$
for any such $G$. For each 31-element set of pivots on one such
sextic, the maximum absolute evaluation on the unit sphere of
polynomials of degree at most five has positive minimum by Bézout and
compactness. There are finitely many sets.

Orient each matched pair by reversing the horizontal coordinate of its plane
if needed, so that motion from $a$ to $c$ and from $b$ to $d$ increases
the first coordinate. Use all four orientations separately. Temporarily
exclude pairs of horizontal intervals on the copies overlapping in the
original axes. For each fixed vertical line $\lesssim D$ leaves can
contain pairs straddling that line, by the same multiplication of
crossing bounds as in §2. Hence $\lesssim N/D$ matched pairs straddle
any fixed coordinate. One of the four endpoints must be in the other
interval for overlap, so the cost is $\lesssim W/D$ quadruples.
Applying (3) directly to the corresponding sextics costs $\lesssim qn^2$
by (2), since $D^{-17/18}\le D^{-1/54}$.

Use horizontal coordinates $u,v$ and lifts

$$
 (u,y,\alpha,c_1),\qquad(v,z,\beta,c_2).
$$

A lift describes the graph height, slope, and a positive clock density
$dt_{\mathrm{time}}/du$ or $dt_{\mathrm{time}}/dv$. Both motions have duration
one. Using $u$ as parameter gives the velocity $(1,\alpha,\rho,\rho\beta)$
with $\rho=c_1/c_2$. In the seven variables of positions, slopes and
$\rho$, undo the two possible reflections to compute $G$, and form
$G_0=|a-b|^3G$, polynomial in all variables. Use the band walls

$$
 G_0(x)^2-\epsilon^2\|G_0\|^2=0,\qquad x\in X. \qquad (4)
$$

We can decrease $\epsilon$ so none of these polynomials is identically
zero, as each excludes at most one positive value.

**Accuracy.** The paths will stay in the fixed rectangle, increase
horizontally within the intervals on the copies and approximate their
two ends arbitrarily closely. The horizontal gap throughout is then
at least $\Delta/2$, and the first motion has horizontal length at
least $\Delta/2$. For any pivot with a signed equality the simultaneous
path has a point in the closed band of (4). In fact if an endpoint of
the moving base meets the pivot, $G(x)=0$ directly. Otherwise apply
the mean value theorem to $f_x$ using $u$ as parameter. Over the closed
rectangle with gap at least $\Delta/2$, nonvanishing and compactness
on unit velocities give $\|G\|\ge c_0|\dot Y|$ for the base $Y$,
and $|\dot Y|\ge1$. The denominator of $\dot f_x$ is bounded above.
Thus sufficiently small absolute derivative puts $x$ in the band.
Take the initial perturbations and subsequent endpoint errors small
enough that all required changes of $f_x$ across equalities are this
small after division by $\Delta/2$. This uses continuity at just the
finitely many original admissible bases. All accuracy requirements so
far precede the tree in §2. Now take the endpoint error allowed in
the motion construction even smaller than the distances from every
retained copy to all its own local partition walls. This new tolerance
is strictly positive.

**Cutting the list.** For any list of $r$ pivots and any scale $h\ge2$,
there is a nonzero polynomial $H$ of degree $O(h)$ in the seven
variables such that each open chamber in $\rho>0$ meets the walls
of at most $O(r/h)$ pivots. This is the partition theorem for
hypersurfaces [Guth, Theorem 0.3](https://arxiv.org/pdf/1410.8871#page=2),
or follows directly by the sign argument of §4 below. Count indexed
walls with multiplicity. There are $O(h^7)$ chambers. Make one list of
these pivots per chamber. At $h=1$ use the entire list.

If a simultaneous lift remains in one such chamber, every pivot
on the old list giving a signed equality on the original irreducible
sextic is on the new list with at most 30 exceptions. Indeed
the band witness forces membership everywhere in the chamber when
the wall misses it. Evaluating at any one point of the lift bounds
these exceptions by the choice of $\epsilon$. In particular this
argument allows a different witness for each pivot.

## 4. A balanced choice of paths in a plane

We give details to separate the geometric input from the counting.
Use oriented coordinates and any finite weighted list of matched
pairs in a plane, with weights at most one and total mass $a_0$.
Let $k\ge2$ be a local degree parameter. There exists a polynomial
$B$ of degree $O(k)$ in $(u,y,\alpha,c_1)$ and a fractional assignment
of pairs to chambers of $B\ne0$, $c_1>0$, with these properties.

* Each assigned fraction has a continuously differentiable motion
  as in §3 whose whole lift stays in that chamber. The chamber mass
  is $O(a_0/k^4)$.
* Each pair distributes its full weight or is left unassigned.
  All unassigned pairs lie in final local chambers of §2 meeting
  a single nonzero planar polynomial of degree $O(k^{10})$.
  This polynomial can depend on the weighted list.

**Projection and shooting.** First take any nonzero polynomial $B$
of degree $O(k)$. Eliminate $c_1$, using open sectors of positive
values. In general, for degree $d$ take the distinct irreducible
factors, ignoring the factor of the eliminated variable itself when
only positive values are used. Form the product of factors independent
of that variable, leading coefficients of the others, their
discriminants and pairwise resultants, and in the positive case
also their constant coefficients. This is a nonzero polynomial of
degree $O(d^2)$ by primitivity, separability and the degree bounds
for resultants. Over any connected open set missing this projection,
the real roots, restricted to positive roots when appropriate, are
ordered continuous analytic sheets by simplicity and local constancy
of their number.

This gives a polynomial $A(u,y,\alpha)$ with
$d=\max(1,\deg A)=O(k^2)$.
We show that an obstruction of degree $O(d^5)$ in the plane suffices
for the slope. Project out $\alpha$, include the horizontal sides
of the rectangle, project out $y$, and include the vertical sides.
The two projections have degrees $O(d^2),O(d^4)$. Their complement
inside the rectangle consists of strips

$$
 u\in I,\quad l(u)<y<b(u),\qquad
 q_1(u,y)<\cdots<q_m(u,y),
$$

where $l,b$ are analytic boundary roots, and the $q_i$ are the
slope roots, possibly none. Further cut $I$ so that on any compact
subinterval the signs of $q_i(u,l(u)+e)-l'(u)$ and
$q_i(u,b(u)-e)-b'(u)$ are constant for sufficiently small $e>0$.

Here is the degree count. For each irreducible boundary factor
$C(u,y)$ of degree $a$ depending on $y$ and each slope factor $F$
of degree $f$ depending on $\alpha$, expand in $e$

$$
 C_y^f F(u,y+e,-C_u/C_y).
$$

If all coefficients are divisible by $C$, the boundary derivative
agrees with a slope root on this shifted boundary and the index
is fixed by simplicity and continuity. Otherwise take the first
coefficient not divisible by $C$. Its degree is $O(af)$, so the
nonzero resultant with $C$ in $y$ has degree $O(a^2 f)$. Cut at
its real zeros. On each compact subinterval the coefficient on
the boundary is bounded away from zero and $C_y\ne0$. For small
shifts of either sign the test cannot vanish, giving the required
signs for each root by continuity. The total cut cost is $O(d^5)$
since $\sum a=O(d^2)$ and $\sum f\le d$. The projection products,
rectangle sides and vertical cuts form the planar obstruction.

For endpoints $(u_0,y_0),(u_1,y_1)$ in the same strip take a compact
smaller strip over $[u_0,u_1]$ with boundaries $L=l+e$, $U=b-e$,
choosing $e$ small enough for all sign tests and both endpoints
strictly interior in height. Append constant slope knots
$q_0=-M$, $q_{m+1}=M$ with $M$ exceeding all absolute root values,
boundary derivatives in absolute value and the absolute secant slope.

Interpolate these knots in a parameter $r\in[0,m+1]$ as follows.
On the lower boundary interpolate linearly between successive
integer knot values, inserting $L'(u)$ at $i+1/2$ if it lies
strictly between knots $i,i+1$. Its index is constant by the sign
tests. If it equals a knot, no insertion is needed. This prescribes
the interpolation weight $w_L$ of the upper knot in each interval.
Use $U'$ similarly for $w_U$. At height $y=(1-s)L+sU$ interpolate
the two adjacent roots at $(u,y)$ with weight $(1-s)w_L+s w_U$.
The resulting slope field is continuous and uniformly Lipschitz
in height on the compact strip, by smoothness and separation of
the knots. Extend it by clamping the height to this strip.

Solve the scalar differential equation for a graph starting at
$(u_0,y_0)$ with this field. Final height depends continuously on
$r$, and the extreme parameters bracket $y_1$. Any solution reaching
an interior height at the other end stays strictly inside the
smaller strip. At each boundary its velocity relative to the boundary
has constant sign for fixed $r$. A strict sign prevents either
exit or reentry, and for sign zero uniqueness prevents touching.
A parameter reaching $y_1$ therefore works, or if integral we use
nearby nonintegers to approximate $y_1$. The entire graph lift
$(u,y,y')$ then lies in one open sector of $A$.

Along this graph the positive clock roots are continuous separated
sheets. Append zero and a constant larger than all roots and
$1/(u_1-u_0)$. Linear interpolation between successive knots using
a single scalar parameter gives an integral increasing continuously
from zero to above one. Take the parameter of integral one. If it
is integral in the knot numbering, use slightly larger noninteger
parameters and truncate the graph on the right when the integral
reaches one. The new endpoints converge to the old by uniform
convergence and strict positivity of the original density. Thus
arbitrarily small endpoint tolerance is possible inside one open
chamber of $B$. Inverting the time integral gives a continuously
differentiable position on the common time interval $[0,1]$.

**Balancing.** Take a product of coefficient spheres indexed by
$1\le i\le s$ of dimensions $2^{i-1}$, with $2^s\asymp k^4$.
Use degree $O(2^{i/4})$ in four variables for the $i$-th polynomial,
possible by monomial count. Their product $B$ has degree $O(k)$.
A sign means a vector $\sigma\in\{\pm1\}^s$ of strict signs of
these factors.

For each matched pair and each sign let the event be existence of a
motion satisfying the strict endpoint error requirement of §3 with
lift entirely in that sign region. The motion is only required to
have the stated regularity, interval, rectangle and duration properties,
independently of the projections used above. The event is open on
the coefficient product by fixing a witnessing compact lift. With
an antipode-invariant metric, write $d_\sigma$ for distance to its
complement, taking one for an empty complement. For each pair set

$$
 v_\sigma=\min(1,d_\sigma/\eta),\qquad
 w_\sigma=\frac{v_\sigma}{\max(1,\sum_{\sigma'}v_{\sigma'})}
 \qquad(\eta>0).
$$

Sum $w_\sigma$ times the individual pair weights. The sums are
continuous and equivariant under each coefficient antipode, which
flips that coordinate of the sign. Thus the nonconstant Fourier
coefficients of this array satisfy the respective sign-change
conditions of [Guth, Theorem 1.2](https://arxiv.org/pdf/1410.8871#page=3).
At a simultaneous zero all sign sums agree, so each is at most
$a_0/2^s$.

Take a convergent subsequence of such coefficient choices as
$\eta\downarrow0$. At the limit use the planar obstruction just
constructed. Any pair in a final local chamber missing this
obstruction has strictly feasible sign at the limit. Its two copies
are in the same component of the complement of the obstruction,
since that local chamber is connected. The feasible sign distance
is positive and therefore exceeds $\eta$ along the tail. By finiteness
one sufficiently late actual choice works for all these pairs.
At that choice discard every pair with $\sum w_\sigma<1$ and
choose a witnessing motion for every remaining positive fraction.
Each lift lies in one chamber and each chamber has only one sign.
This proves both assertions. Only the failure certificate comes
from the limiting coefficients.

For clarity, the same sign argument gives the wall partition of
§3 with multiplicities. Use seven variables and $2^s\asymp h^7$,
and for each indexed wall use the open event of meeting a sign
region. Sum $v_\sigma$ directly without normalization. Each wall
meets $O(h^6)$ chambers, so each equalized sum is $O(r/h)$.
At the limit each actual sign hit has positive distance and was
eventually counted fully. The conclusion follows also for chambers
restricted to $\rho>0$.

## 5. Counting the failed paths and the pivot lists

In each oriented plane form a motion tree, independently of the
other plane. Begin with all its matched pairs of weight one. At
step $i$ apply §4 at every node at parameter $k_i$. Stop the failed
pairs at that node. Each motion chamber gives one child with the
weights assigned to it. Weights of a pair sum to their original
value over all its terminal outcomes, including failures.

**Simultaneous count of two trees.** Call a position node of §2
and a motion node at the same depth compatible if some pair with
positive weight in the latter has both copies in the former.
At depth $i$ the number of compatible pairs of nodes is

$$
 \le C^i P_i^4. \qquad (5)
$$

Indeed condition on a compatible parent pair. Pull back the local
position polynomial $A_0$ to the first two oriented lift coordinates,
undoing any reflection. Let $B$ be the motion polynomial for this
motion parent. For any compatible child pair the initial point of
an assigned lift lies in the correct position chamber by §3 and in
its assigned motion chamber. Thus it witnesses a chamber of

$$
 c_1 A_0 B\ne0
$$

in four dimensions. A connected chamber specifies both child
chambers, so the number of choices is $O(k_i^4)$. Only the initial
point needs to witness compatibility. The motion can leave that
position chamber. Multiplication proves (5).

Before step $i$ put $P'=P_{i-1}$. Each compatible position node has
at most $C^{J-i+1}(Q/P')^2$ descendants at depth $J$. There are
therefore at most $C^J(P')^4(Q/P')^2$ incidences of current motion
nodes with represented position nodes at depth $J$. For each such
incidence the obstruction at this motion node has degree
$O(k_i^{10})=O(R_0)$, since $k_i^{10}\le(S/P')^{5/3}\le S^2$.
It meets $O(k_i^{10} R_0)$ final local chambers at that position
node. Each contains at most $C^J n^2/D^4$ matched pairs. Summed
over **all** current motion nodes, failed mass is at most

$$
 C_1^J (P')^4 (Q/P')^2 k_i^{10} R_0 n^2/D^4
 \ll C_2^J N \frac{(P')^2 Q k_i^{10}}{D}
 \le C_2^J N (P'/S)^{1/3}. \qquad (6)
$$

This is why failure of even just one of the two assignments can
be paid for at the new scale. No lower bound on an individual
node mass was used.

**Products of assignments.** Use product weights from the two
motion trees. Stop at the first failure in either plane, using
the last pivot list obtained before the failure. If both succeed,
consider each entire product of the two child chambers. On it
the map from the eight lift coordinates to the seven of §3 with
$\rho=c_1/c_2$ is continuous. The pullback of a degree-$O(h)$ wall
$H$ of §3 after clearing denominators is nonzero of degree $O(h)$
since the map covers the positive speed region on the full domain.
For $1\le h\le k_i$, at most $O(h k_i^7)$ products meet the wall.
Indeed the products are chambers of the product of both motion
polynomials and the two clock coordinates in eight dimensions,
restricted to positive clocks. Apply the crossing bound of §2.

Starting with the parent pivot list, try $h_i=k_i 2^{-s_i}$ for
$s_i=0,1,\ldots,\log_2 k_i$. Use the same polynomial for a given
list and scale. At the first scale where the chamber product misses
the wall, assign it the resulting new list from §3, using the
trivial list at scale one if necessary. At $s_i\ge1$ products
still under consideration met the preceding wall. For parent
masses $a,b$ their total mass is at most

$$
 O(2h_i k_i^7)\,O(a/k_i^4)\,O(b/k_i^4)
 =O(ab\,2^{-s_i}).
$$

This also holds trivially at $s_i=0$. Each pair of motion nodes
has a unique ancestor sequence, with the pivot tests classifying
whole products and never changing either one-plane assignment.
Thus the product weights used here are valid at every round.
The loss of at most 30 pivots per quadruple per round in §3 costs
$\lesssim JW$ overall by summing with terminal weights.

**Summation.** Fix the completed steps $1,\ldots,j$ and their
integers $s_i$, and write

$$
 u=\sum_{i\le j}s_i,\qquad P'=P_j,\qquad H'=P'2^{-u}.
$$

Count outcomes that stop at a failure in the next step, or all
outcomes completing the tree if $j=J$. The mass is
$O(C^J W 2^{-u})$ by multiplying the preceding estimate, with an
absolute constant per round. It is also
$O(C^J W(P'/S)^{1/3})$ by (6) on either side times the full mass
in the other plane, or by $Q\asymp S$ at the end. Take the
geometric mean. Thus there are at most $C^J(H')^7$ labels, each
with at most $C^J q/H'$ pivots, and total weight at most

$$
 C^J W E,\qquad E=2^{-u/2}(P'/S)^{1/6}.
$$

Here and below $C$ may increase by an absolute factor. At each
label, if the weight of the relevant quadruples is $w_i$, use
$\max(w_i,WE/(H')^7)$ as upper bound in (3). These padded weights
still sum to $O(C_1^J WE)$. The individual weight of a quadruple
is at most one even after merging outcomes, so (3) applies up to
a constant by bounded multiplicity, taking the most incident curves
first and rounding up. The ranges hold for large $n$. Indeed the
padding is at least $W/S^7$, the pivot bound is at least $q/S$,
and $n^{0.640}<t<n^{0.667}$, so

$$
 4-2(0.667)-7(0.667)/6>1.75,\qquad
 1-0.667/6>0.87 .
$$

The upper bounds have room for the logarithmic factors as well.
By Hölder the cost is at most

$$
 \begin{aligned}
 &\lesssim q^{4/9}W^{17/18}(H')^{-1/18} E^{17/18}\\
 &= q^{4/9} W^{17/18} S^{-1/18}
        2^{-5u/12}(P'/S)^{11/108}.
 \end{aligned}
$$

The suppressed logarithmic factor is uniform in the sequence.
The geometric series in each $s_i$ costs only an absolute factor,
so summing all sequences and stopping times costs at most another
fixed power of the logarithm. Since $S^{-1/18}=D^{-1/54}$, (2)
proves the desired sextic bound. This completes the geometric part
of (1).

## 6. The two incidence estimates

We supply details because these estimates are used over many
different ranges. We use Bézout and the results of
[Sharir and Zahl](https://arxiv.org/pdf/1604.07877) on distinct
bounded-degree curves without shared components. For the algebraic
classification we refer to [the incidence note](https://github.com/srfahd/erdos-827/blob/5aa3fe691ec98f2d903dabc9a84e4795b7fe456e/incidences.md) §2.
We count the original incidences everywhere, even when perturbing
parameters to define groups.

**Sextics.** Take one original quadruple per curve. Clear denominators
in $F$ and replace equality for each pivot by the open parameter
band $|F|<\delta$, where $\delta>0$ is smaller than every nonzero
absolute entry of the finite evaluation matrix, or arbitrary if
there are none. Move the eight-dimensional parameter points into
jointly algebraically independent position preserving all strict
tests. The two boundary levels per pivot are nonzero polynomials of
bounded degree in the parameters, since the comparison can be zero.
Partition the moved parameters with degree

$$
 b_0=\lceil w^{5/36} r^{-1/9}\rceil .
$$

At most $O(b_0^8)$ parameters are on the wall or in singleton cells
by the evaluation determinant and chamber bound. Their original
curves give $O(r+b_0^8\sqrt r)$ incidences. Indeed any two curves
meet in at most 36 points, so the sum of the squares of the degrees
at the pivots is bounded by the incidence count plus $O(b_0^{16})$.
Use Cauchy–Schwarz. In every remaining chamber at most 36 bands
contain the whole chamber for the same reason. Their cost is $O(w)$.

In chamber $i$ let $w_i$ be the number of parameters, and $r_i$
the number of remaining bands meeting it. Each such band has
a boundary meeting this chamber by connectedness. Thus
$\sum r_i\ll rb_0^7$ and $w_i\ll w/b_0^8$. Apply the weak
incidence bound [Lemma 3.1](https://arxiv.org/pdf/1604.07877#page=14)
to the corresponding original curves and pivots. By Hölder,

$$
 \sum_i I_i\lesssim\sum_i
 (r_i^{2/3} w_i^{2/3}+r_i+w_i^{3/2})
 \ll r^{2/3}w^{2/3}b_0^2+r b_0^7+w^{3/2}b_0^{-4}.
$$

Write $r=n^a$, $w=n^b$, $e=5b/36-a/9$ and $v=4a/9+17b/18$.
Throughout (3), $e>0$, $v>b$, $v-a-7e=(8a-b)/36>0$ and
$v-8e-a/2=(5a-b)/6>0$. The first and last terms have exponent
$v$. This proves (3). The proof used upper bounds throughout.

**Smaller components.** A line gives no valid comparisons by
[the reflection argument](https://github.com/srfahd/erdos-827/blob/5aa3fe691ec98f2d903dabc9a84e4795b7fe456e/exchange.md) §1. No positive-radius
circle occurs by [the circle argument](https://github.com/srfahd/erdos-827/blob/5aa3fe691ec98f2d903dabc9a84e4795b7fe456e/filter.md) §1. A component
irreducible only over the reals has boundedly many real points
by intersecting two distinct conjugate factors. Measure richness
in $P\cup X$. For the remaining components of degrees at most five,
the factor analysis gives finitely many bounded-complexity families
of dimensions at most $s=7,6,5$, with respective multiplicities
$O(1),O(u),O(u^2)$ at richness in $[u,2u)$. In the last family,
on any one component each first base has boundedly many partners.
The same analysis gives bounded multiplicity for the sextics.

Richness below $n^{0.287}$ costs $\lesssim W n^{0.287}\ll qn^2$
up to the allowed logarithms. Indeed with $\theta=\log_n q$,
$\log_n(qn^2/W)\ge(85\theta-26)/205\ge59/205$.
Above this cutoff use dyadic ranges beginning there. The rich-curve
form of [Theorem 1.3](https://arxiv.org/pdf/1604.07877#page=14)
bounds the number of curves in each family by

$$
 O_\epsilon(q^s n^\epsilon u^{-(5s-4)/2}+q^2 u^{-3}+q/u).
$$

This follows by dividing the incidence estimate by the richness
and solving for the curve count, using that all counts are polynomial
in $n$ and taking the theorem's loss sufficiently small.
Multiply by $u,u^2,u^3$ respectively. For the first term the three
exponents apart from $\epsilon$ are at most $2.9085,2.903,2.8975$.
The second term costs $O(n^{2.02})$. The third costs $O(n^{2.91})$
except for $s=5$, $u>n^{0.95}$. Here there are $O(q/n^{0.95})$
curves in total by the same count. By Bézout at most $O(n^{0.12})$
pivots lie on multiple such curves. They cost $O(n^{0.12+0.06+2})$
by the partner bound, and the remaining pivots cost $O(qn^2)$.
This proves the second estimate of §1.

## 7. Energy and selection

Write $m_R^X$ for the ordered counts in §1 at a single radius.
By (1) the $i$-th largest count is

$$
 \lesssim J_q/\sqrt i,\qquad J_q=qnt^{3/4}=n^{349/205}q^{160/205}.
$$

Summing squares up to $qn^2$ ranks gives $\sum_R(m_R^X)^2\lesssim
J_q^2$. With $\gamma=212/205$, Cauchy–Schwarz gives

$$
 \sum_R m_R^X m_R^P \lesssim J_qJ_n
 = n^{6-\gamma}(q/n)^{32/41}.
$$

Taking $X=P$ and dividing by 36 proves the energy bound. Apply
Cauchy–Schwarz to $\sum_R m_R=\binom n3$ to obtain the bound on $h(n)$.

For two distinct unordered triangles with equal circumradius, call
their union a conflict. With four or five vertices there are
$O(n^3)$ or $O(n^4)$ conflicts respectively. Choose one triangle
and either both shared vertices or the shared vertex and one new
vertex. The two-circle rule bounds choices of the last vertex.
For six vertices the energy bound suffices. Retain each point
independently with probability $p=n^{\gamma/5-1}\log^{-B}(2n)$
with $B$ sufficiently large. The expected number of conflicts is

$$
 O(n^3p^4+n^4p^5+n^{6-\gamma}p^6\log^C(2n))=o(np)
$$

since $\gamma/5<1/4$ and $5B>C$. Removing at most one point per
remaining conflict leaves some rainbow subset of size at least
$np/2$ for large $n$. Inverting gives the asserted exponent
$1025/212=4.83490566\ldots$ up to logarithmic factors.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments at Fahd Afwallah's request. They await external review.
