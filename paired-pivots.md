# Two pivots and the fourth power in the rainbow problem

**Fahd Afwallah · 22 December 2026 · Research proof for review**

Let $P$ consist of $n$ points in the real plane with no three
collinear and no four concyclic. For a pivot $x$ and a base
$e=\{a,b\}$ disjoint from $x$, put $R_x(e)=R(xab)$. Let
$\alpha(P)$ be the largest size of a subset with all triangle
circumradii different. We give two results towards
[Erdős 827](https://erdosproblemaday.com/problem/827).

**Theorem 1 (a criterion for the fourth power).**
For distinct pivots $x,y$ write
$$
 k_{xy}(R,S)=\#\{e:R_x(e)=R,\ R_y(e)=S\}.
$$
Only eligible bases are counted. Fix an integer $U\ge1$ and put
$$
 B=\sum_{x\ne y}\sum_{R\ne S}(k_{xy}(R,S)-U)_+,\qquad
 \beta=1+B/n^3.
$$
Write $m_R$ for the number of unordered triangles of radius $R$.
Then
$$
 \sum_R m_R^2\ll n^{19/4}U^{1/2}\beta^{1/4},
 \qquad
 \alpha(P)\gg n^{1/4} U^{-1/10}\beta^{-1/20}.                 \tag{1}
$$
In particular $\alpha(P)\gg n^{1/4}$ if some bounded $U$ has
$B=O(n^3)$. This allows exceptional signatures of arbitrarily
large multiplicity and places no condition at all on $R=S$.

**Theorem 2 (unconditional selection).** There is a subset of
size at least $n^{8429/21780-o(1)}=n^{0.387006\ldots-o(1)}$
in which **every two distinct pivots distinguish all bases**.
Precisely, in this subset $k_{xy}(R,S)\le1$ for every choice
of pivots and entries, even if $R=S$ or the bases share an
endpoint. This is equivalent to saying that two different bases
can give equal circumradii at at most one pivot of the subset.

The second theorem does not impose the first theorem's condition
on the entire input. Applying the first after selection would
lose too much. A rainbow subset would require distinct radii
even for triangles without a common pivot. The best
[general bound in this project](harmonic-threshold.md) remains
$n_k\le k^{8747/1877+o(1)}$.

## 1. Nearby pivots and ranks

For each ordered $x,y$ and each $R\ne S$ retain any $U$ bases
of that signature, or all if fewer. Exactly $B$ records are
omitted across the whole input, where a record is $(x,y,e)$.
Let a list of $L$ distinct radii account for $t=u n^3$ incidences
$(x,e)$ on the list. We can suppose $u>0$.
Put
$$
                     L_0=n^{5/4} U^{-1/2}\beta^{-1/4}.
$$
We will prove that either
$$
 u\ll\sqrt{\beta/n}\qquad\text{or}\qquad
 u\ll(L/L_0)^{3/5}.                                         \tag{2}
$$

Take $q_0=\lceil C_1\beta/u\rceil$, $h=C_2 q_0/u$ with
successively large absolute constants. If $h>n$ use the first
case of (2). Otherwise make a partition of the pivots into
$O(n/h)$ cells of size $O(h)$ with the following property.
Fix a separator in each gap between consecutive list radii. For
any base $e$ and any of these separators, at most $O(\sqrt{n/h})$ cells have eligible list pivots
on both sides of the separator.

Indeed for each base $ab$ and separator $s$ use the strict signs at
eligible list incidences of the polynomial
$$
       |a-b|^2|x-a|^2|x-b|^2-4s^2\det(a-x,b-x)^2 .
$$
Make arbitrarily close generic copies of the pivots preserving
all these finitely many strict signs, keeping the bases fixed.
Apply [planar polynomial partitioning](https://arxiv.org/pdf/1410.8871#page=1)
at degree $O(\sqrt{n/h})$ to the copies. Use the connected
open chambers and add the points on the wall as singletons.
There are $O(n/h)$ such points by genericity, using nonsingularity
of the evaluation determinant of planar monomials through the
wall degree. Each sign split on the list forces the test curve
to meet the chamber, and that bounded-degree curve meets
$O(\sqrt{n/h})$ chambers by Bézout and the bounded number of
its real arcs, ignoring any components in the wall. This proves
the property for the pivots on the list, which are the only ones
used below.

For each base and cell let $p$ count the pivots giving list
incidences there. The cases $p<q_0$ cost
$O(n^3 q_0/h)\le t/4$ incidences. In each remaining base and
cell form all ordered pairs of pivots with different radii.
The same radius occurs at most twice on a given base, by the
two possible circles and general position, so there are at
least $p(p-2)$ pairs. Charge them with weight $1/p$ each.
Omitted records lose at most $B/q_0\le t/C_1$ weight.
Consequently the retained pairs have weight $\gg t$.

Group these by dyadic ranges $q\le p<2q$ starting at $q_0$,
and let $A$ be the retained weight in a range. There are
$O(\log(2/u))$ ranges. In a nonempty one the number of records
is between $qA$ and $2qA$. Order the radii on the list by
size. The sum of the **unweighted** absolute rank differences
in this range is $O(n^2 L\sqrt{n/h}\,q^2)$. In fact each
separator can contribute at most $4q^2$ per split cell and base.
Thus at least half the records have rank difference at most
$$
                D=C n^2 L\sqrt{n/h}\,q/A.
$$
For such records there are $O(nh)$ pivot pairs in common
cells, $O(LD)$ ordered radius pairs, and at most $U$ retained
bases for each choice. All rank differences considered are
positive integers. It follows that
$$
          qA\ll nh L D U,\qquad
          A^2\ll n^{7/2}\sqrt h\,L^2 U .
$$
Summing the weight bounds and inserting $h\asymp\beta/u^2$
gives $u^{3/2}\ll (L/L_0)\log(2/u)$. Use
$\log(2/u)\ll u^{-1/6}$ to obtain the second case in (2).

## 2. Energy and a rainbow subset

Order the radii by decreasing multiplicities $m_i$. Apply (2)
to the first $i$ radii, for which $i m_i\le t$. In the first
case $m_i\ll n^{5/2}\sqrt\beta/i$. Also $m_i=O(n^2)$
by the two-circle rule. Summing the squares of the smaller of
these bounds costs $O(n^{9/2}\sqrt\beta)$ by splitting at
$\sqrt{n\beta}$. This fits (1) since $\beta\le1+n$.
For the other indices sum
$$
       n^6 i^{-2}\min(1,(i/L_0)^{6/5})
$$
up to a constant. This costs $O(n^6/L_0)$ also for $L_0<1$,
giving the first conclusion of (1).

Sample independently with probability $p=c n^{-3/4}
U^{-1/10}\beta^{-1/20}$. The expected number of conflicts on
six points is $O(p^6 n^{19/4}\sqrt U\,\beta^{1/4})$.
Those on four or five cost $O(p^4 n^3+p^5 n^4)$ by fixing
all vertices but one unshared vertex and applying the two-circle
rule. Their sum with the first bound is at most $np/2$ for
small fixed $c$. Deleting one point per conflict proves (1).

## 3. A partition for two simultaneous entries

We now prove Theorem 2. Given a set of $m$ points and an integer
$L\ge2$, take an ordinary planar polynomial partition of degree
at most $L$ on the actual points. Use a squarefree wall $A$.
Take open chambers as parts. On the wall take singular points
as singletons. There are $O(L^2)$ of them by Bézout with a
generic directional derivative. The regular locus of the wall
has $O(L^2)$ connected components by the
[Barone–Basu bound](https://arxiv.org/pdf/1104.0636#page=3)
with the additional test $|\nabla A|^2$. Each component is a
smooth arc or a closed loop. By cutting away from the inputs,
divide these into consecutive pieces of capacity
$\lceil m/L^2\rceil$ input points, using $O(L^2)$ cuts in all.
Thus the partition has $O(L^2)$ parts of size $O(1+m/L^2)$.
A fixed absolutely irreducible sextic visits $O(L)$ parts
unless it divides the wall. This follows by Bézout on the wall
and the component bound off the wall.

Use two such partitions, possibly with different polynomials,
on any two sets of eligible endpoints. For fixed $x\ne y,R,S$,
the ordered bases occupy at most $O(L^2)$ **products of parts**,
also when $R=S$. To prove it, in the four coordinates of
$(p,z)$ impose the polynomial radius equations of §1 at
$(x,R)$ and $(y,S)$. Require both area determinants and the
four-point concyclicity determinant for $x,y,p,z$ to be nonzero.
Impose these conditions by adding one variable times the product
of those determinants equal to one. The resulting real algebraic
set has dimension at most two. For any $p$ there are at most two
circles through $x,p$ of radius $R$ and two through $y,p$ of
radius $S$. Coincident circles are excluded, so there are at most
eight choices for $z$ and the auxiliary variable is determined.
Both endpoint projections thus have fibers of size at most eight.
All actual bases satisfy the conditions by general position.

On this bounded-degree variety the component bound for sign
conditions on the two wall polynomials and their squared gradient
norms gives $O(L^2)$ connected components altogether. Singular
endpoints give only $O(L^2)$ points by finite fibers. Any
component with one endpoint on a regular wall projects there
into a smooth curve with fibers of size at most eight. We must
still remove the preimages of the arc cuts. There are $O(L^2)$
such points in total. Deleting one of these points from its
current connected semialgebraic component creates at most 16
components. Indeed, each new component has that point in its
closure by connectedness and finiteness of the set of components.
Each has positive dimension since a different singleton cannot
accumulate there. Its image in the relevant regular wall is
connected, nonconstant by finite fibers and accumulates at the
projected point. By semialgebraicity it includes a one-sided
neighborhood there. At most eight images counted with repetition
can do so on each side. This proves the claimed total bound,
since after deletion each remaining component projects into
a single product of parts.

## 4. A first moment at every level

Write $\lesssim$ for a bound allowing $n^\epsilon$ for every
fixed $\epsilon>0$. Put
$$
 d=901/2904,\quad \kappa=d-1/9=1735/8712,\quad
 Z=4-1/3+2\kappa=17707/4356 .
$$
Take a fixed large integer $J$. Make two independent trees
of partitions of $P$ by §3 down to depth $J$, for base endpoints
and pivots respectively. At every step the local degrees are
$\lceil n^{\kappa/J}\rceil$ and $\lceil n^{1/(3J)}\rceil$
respectively. At level $i$ put
$$
         K_i=n^{\kappa i/J},\qquad T_i=n^{i/(3J)} .
$$
The parts then have capacities $O_J(n/K_i^2)$ and
$O_J(n/T_i^2)$ respectively, and their counts are $O_J(K_i^2)$
and $O_J(T_i^2)$. Constants may depend on $J$ below.
We order bases and endpoints when counting comparisons, requiring
the underlying unordered pairs to be distinct unless indicated.

Call bases $ab,cd$ matched at level $i$ if $a,c$ share an
endpoint part and so do $b,d$. Write $d(e,f)$ for the number
of agreeing pivots outside the two bases. We claim
$$
        \sum_{\text{matched at }i}d(e,f)
                  \lesssim n^{3+3d}/K_i^3=:I_i .             \tag{3}
$$
This first moment does not use the pivot tree.
Independently refine each endpoint part by a local polynomial
partition at degree $L=\lceil n^d/K_i\rceil$. Use generic copies
for this refinement only, preserving strict disk tests as in
[the threshold proof, §2](harmonic-threshold.md). A closed disk
trace on the finite input has a representative taking all tests
strictly, by slight enlargement. For each trace preserve one
such representative. The $O(K_i^2 L^2)=O(n^{2d})$ points on
the new walls affect $O(n^{2+2d})$ pivoted triangles. Each has
$O((n/K_i^2))$ partners in its group of fixed pivot, radius
and ordered original parts, by the two-circle rule after choosing
one matched endpoint. This costs $O(n^{3+2d}/K_i^2)=O(I_i)$.

After these deletions each such group has only $O(L^3)$
occupied pairs of refined parts. Apply
[the center sweep, §2](center-sweep.md) to the union of
the two original parts. Each disk trace splits $O(L)$ of the
refined parts in this union, by the circle crossing bound
for each of the two local partitions. There are $O(L^2)$
such parts and at most two other points on each circle
through the pivot. These are the inputs of the sweep.

Cauchy–Schwarz bounds the sum of squared group counts by
$O(L^3)$ times that for the refined counts. The latter is
$\lesssim n^3$. Comparisons sharing an endpoint cost $O(n^3)$
by the two-circle rule. For disjoint bases the comparison curve is
$$
        Q_aQ_b\ell_{cd}^2-Q_cQ_d\ell_{ab}^2=0 ,
$$
where $Q_a(x)=|x-a|^2$ and $\ell_{ab}$ is signed distance
to the base line. Call the absolutely irreducible sextics
ordinary. For the proper-factor count restore the discarded endpoints in
singleton parts so that all pivots remain available.
The remaining comparisons cost $O(n^3)$ by
[proper factors](proper-factors.md) with $M=O(n^{1-2d})$
since $d>1/4$. The $O(n^{4-4d})$ ordinary comparisons have
bounded multiplicity since the four endpoints are singular,
and coefficient dimension at most eight by varying the anchors.
The [harmonic incidence theorem](harmonic-incidence.md) costs
$\lesssim n^3$, since $980/503<4-4d<8$ and
$(280+726(4-4d))/761=3$. This proves (3).

## 5. Iterating the second moment

For a pivot cell $C$ let $d_C(e,f)$ count the agreeing pivots
in $C$. Define $F_i$ to be the sum of
$d_C(e,f)(d_C(e,f)-1)$ over level-$i$ pivot cells and ordered
ordinary comparisons matched at level $i$. We need
$$
                      F_0\lesssim n^Z .                       \tag{4}
$$
Consider first all **other** comparisons matched at level $i$.
The sum of their squared $d_C$ is
$$
                         O(n^4/T_i^2).                        \tag{5}
$$
Here we may include identical bases, counting all eligible pivots
for them. Indeed the latter cost $O(n^3 q)$ for $q=n/T_i^2$,
since $\sum_C d_C^2\ll qn$. The same bound for bases sharing
one endpoint follows from their first moment $O(n^3)$ and
$d_C=O(q)$.

Use [proper factors, §§1–4](proper-factors.md) on the disjoint
comparisons. The $O(n^2)$ real line cases cost $O(n^3 q)$.
A component irreducible over the reals but splitting over the
complex numbers contains only $O(1)$ real points by Bézout on
conjugate factors. Absolutely irreducible real components without
real arcs also have only boundedly many real points, since every
such point is singular. Bounded costs per matched comparison sum to
$O(n^4/K_i^4)$, which fits (5) since $2\kappa>1/3$. It remains
to treat the real components with arcs of the $O(n^3/K_i^2)$
comparisons that are real reducible or of degree below six
outside the line cases. Sum squares per component at a loss
of a factor at most six.

Write $u$ for a component's total population and $u_C$ for its
population in a pivot cell. For $u>10\sqrt n$ the sum of $u$
over distinct components is $O(n)$ and each has multiplicity
$O(u^2)$ by §4 of the linked proof. Since $\sum_C u_C^2\ll qu$,
the cost is $O(q\sum u^3)=O(qn^3)$. For $u\le10\sqrt n$
and cells with $u_C\le10\sqrt{C_0 q}$, where each cell has at
most $C_0 q$ pivots, use $\sum u_C^2\ll\sqrt q\,u$ over those
cells. This costs $O(n^4/(T_i K_i^2))$ in total, sufficient since
$T_i\le K_i^2$. Finally fix a cell and use distinct remaining
components with $u_C>10\sqrt{C_0 q}$. Their populations in
the cell sum to $O(q)$ by Bézout and Cauchy–Schwarz. Indeed
if the sum is $V$ and the number of curves is $w$, then
$V^2\le C_0 q(V+36w^2)$ and $w\le V/(10\sqrt{C_0 q})$.
Even the crude multiplicity $O(n^2)$ thus costs $O(n^2q^2)$
per cell, or $O(n^4/T_i^2)$ in all. This proves (5).

### The recursion

Write $k=K_i/K_{i-1}$, $t=T_i/T_{i-1}$ for $1\le i\le J$.
In each parent pivot cell of size $m$, at most $O(t)$ ordinary
curves divide the local wall. Their multiplicities are bounded,
so their total cost there is $O(tm^2)$ and overall $O(t n^2)$.
Every other ordinary curve visits $O(t)$ children. Bound its
squared pivot count in the parent by $O(t)$ times the sum of
squared counts in the children. The terms repeating the same
pivot are bounded before this factor by (3) at level $i-1$.

For the other terms fix two distinct pivots in a common child,
two prescribed radii and two ordered endpoint parts at level
$i-1$. All bases with these data occupy $O(k^2)$ products of
child endpoint parts by §3. Apply Cauchy–Schwarz to their
populations, bounding even the full square of the parent count.
All comparisons in the resulting squares are now matched at
level $i$. The ordinary terms sum to $F_i$ and the others
cost (5), before the factors. Thus
$$
       F_{i-1}\lesssim t\left(n^2+I_{i-1}
                           +k^2(n^4/T_i^2+F_i)\right).         \tag{6}
$$
The accumulated factor on $F_i$ is $O_J(T_i K_i^2)$, using
ordinary big-O for the coefficient of $F_i$ in each step.
The costs of (3) and (5) after accumulation are respectively
$$
 T_i K_{i-1}^2 I_{i-1}
   =n^{3+3d} T_i/K_{i-1}\le n^{Z+\kappa/J},
 \qquad
 n^4 K_i^2/T_i\le n^Z .
$$
Here $1/3>\kappa>1/6$ and $3+3d+1/3-\kappa=Z$.
The $n^2$ term is smaller.

### The terminal cells

At depth $J$ each pivot cell has $O(n^{1/3})$ points.
Use the [Wronskian cuts of §2](harmonic-incidence.md) on the
ordinary curves. After boundedly many deletions and cuts per
curve, any eight distinct points on one remaining piece occur
together in pieces of only boundedly many curves. Thus in a
cell with $q'$ pivots the sum of squares is bounded by a constant
times the sum of first powers plus $O((q')^8)$. Indeed for
bounded population use the first powers. Otherwise one piece
has a fixed proportion of all the curve's pivots in this cell,
at least eight of them. Charge the square to the eight-element
subsets on that piece. Multiplicity of the original comparisons
per curve is bounded too. Summing gives
$$
           F_J\lesssim I_J+T_J^2(n^{1/3})^8=O(n^{10/3})
                  \quad\text{up to the allowed loss}.
$$
Multiplication by $T_J K_J^2$ gives exponent $Z$.
Taking $J$ arbitrarily large, with the incidence loss arbitrarily
small, proves (4). In particular the sum of $d(e,f)(d(e,f)-1)$
over all disjoint bases is $\lesssim n^Z$ by (5) at level zero.

## 6. Selection including overlapping bases

Pass to a subset of size $\gg n$ without opposite pairs on
rectangular hyperbolas containing more than $10\sqrt n$ input
points, by [four-point conflicts, §2](four-conflicts.md).
For distinct bases with a shared endpoint in this subset we have
$$
                       \sum d(e,f)^2\ll n^{13/4}.             \tag{7}
$$
Indeed their first moment is $O(n^3)$ by the two-circle rule,
so $d(e,f)\le n^{1/4}$ poses no problem. For larger values
the two unshared vertices are opposite on a rectangular
hyperbola containing the common endpoint and every agreeing
pivot, by §1 of the same reference. A degenerate conic holds
only four points. In a dyadic range of hyperbola populations
$u\ge n^{1/4}$ up to $10\sqrt n$, there are $O(n^4/u^7)$
possible hyperbolas by §3 of that reference. Each gives
$O(u^2)$ choices of opposite pair and common endpoint together,
and the square of the pivot count is $O(u^2)$. Summing
$O(n^4/u^3)$ proves (7).

Put $\theta=(6-Z)/5=8429/21780$. Sample the surviving points
independently with probability $p=n^{\theta-1-\delta}$ for
arbitrarily small fixed $\delta>0$. An unwanted agreement at two
distinct pivots involves six points for disjoint bases and five
for bases sharing an endpoint. By (4), (5) and (7) the expected
counts are
$$
                \lesssim p^6 n^Z+p^5 n^{13/4}=o(np).
$$
Here $5\theta=6-Z$ and $4\theta<7/4$ and we choose the loss
smaller than $\delta$. Remove one point per unwanted agreement
to prove Theorem 2.

## 7. A sharp test of the two-pivot condition

On a rectangular hyperbola $B=0$ at $U=4$. To see this take
the model $(t,1/t)$ up to similarity, write $X,Y$ for the
squared pivot parameters and $A,B'$ for the squared endpoint
parameters. Put $p=AB'$, $q=A+B'$. By the
[area formula](hyperbola.md) the first squared diameter is
$$
          4R^2=(1+1/p)(1/X+q+pX).
$$
Different radii require $X\ne Y$. Subtracting the second
squared diameter and dividing by $X-Y$ gives
$$
       (1+p)\left(1-\frac{1}{pXY}\right).
$$
Its derivative in $p>0$ is $1+1/(p^2XY)>0$. Thus the two
radii recover $p$, then $q$, then the unordered squared
endpoint parameters. Independent choices of signs give at
most four bases.

This bound is attained with $n=2m$ parameters
$\pm 2,\ldots,\pm(m+1)$ for $m\ge4$. There are no collinear
triples by Bézout. Substitution in a circle gives a monic
quartic of constant coefficient one, whereas four parameters
here have product of absolute value greater than one. For
two different absolute pivot parameters and two further
different absolute endpoint parameters, all four bases work
and the radii differ by the displayed formula. Thus lowering
$U$ to three gives $B$ of order $n^4$ in this family. This
tests the role of the cutoff. The stronger
[threshold for curves](close.md) is already known here.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments under Fahd Afwallah's direction. They await
external review.
