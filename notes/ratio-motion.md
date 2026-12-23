# Products of circumradii using one moving pivot

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $P$ consist of $n\ge3$ points in the real Euclidean plane,
no three collinear and no four concyclic. Write $R_x(e)$ for
the circumradius of a triangle on a pivot $x$ and an unordered
base $e=\{a,b\}$ disjoint from $x$. Fix an arbitrary positive
number $c_e$ per base. For nonempty finite sets $A,B$ of
positive reals put
$$
       \#\{(x,e): c_e R_x(e)\in A\}=un^3,\qquad u>0.
$$
Write $\lesssim,\gtrsim$ for bounds allowing an arbitrarily
small fixed power of $n$ as a loss. Constants are uniform in
the lists, shifts and point set.

**Theorem.** We have
$$
 \frac{|AB|^2}{|B|}\gtrsim
 \min\left\{ n^{351/274}u^{705/274},\
              n^{879/686}u^{1785/686}\right\}.                 \tag{1}
$$
In particular at constant density the exponent improves from
$23/18$ in [products of circumradii](../products.md) to
$351/274=1.2810218\ldots$. The earlier proof uses only published
incidence and partition results. This improvement uses the
[harmonic incidence theorem](../harmonic-incidence.md) and
the motion construction of [nested partitions](../nested.md),
denoted by N. These inputs are under review.

We count the ratio equations over all nearby pairs of pivots.
The length of a clock on a path between the pivots encodes
the prescribed ratio. This gives a partition in six variables
for a seven-dimensional family of curves. A failed path can
be charged to a triangle because, for a given base, we have
paired its recorded pivots disjointly. This last step uses
the idea of [counting triangles at failures](one-sided.md).

## 1. Parameters and lists

Each value occurs at most twice on a base by the two-circle
rule. Hence $|AB|^2/|B|\ge |A|\ge un$. This suffices when
$u<n^{-1/5}$, by the second term of (1). Assume henceforth
$u\ge n^{-1/5}$, and write
$$
 \begin{aligned}
 L_6&=n^{107/137}u^{284/137},&
 L_7&=n^{268/343}u^{721/343},& L_*&=\min(L_6,L_7),\\
 S_6&=n^{67/274}u^{69/274},&
 S_7&=n^{1/4}u^{3/4},& S_*&=\min(S_6,S_7).
 \end{aligned}                                                \tag{2}
$$
The minimum in (1) is $\sqrt{un}\,L_*$. Fix a sufficiently
small $\epsilon>0$, say $\epsilon<1/1000$. We will contradict
$$
             U^2/|B|\le n^{-10\epsilon}\sqrt{un}\,L_*,
                    \qquad U=|AB|,                            \tag{3}
$$
for large $n$. Use the scales
$$
     D=n^{-\epsilon}\sqrt{un},\qquad
     S=n^{-\epsilon}S_*,\qquad
     W=n^{-5\epsilon} n^2 L_*/u .
$$
In particular $S\gg n^{1/10-\epsilon}$ and
$S^2/D\le n^{-\epsilon}u$.

Take the position tree of N §2 on generic copies of the pivots
with degree product comparable to $D$. Rotate the original
coordinate axes first so that all horizontal coordinates are
distinct. Copies are in a fixed bounded open rectangle, so close
that all horizontal orders are preserved, with further accuracy
as in §3. Only original points are used to count records.

Here are the exact intermediate degrees. Start at $P_0=1$.
While $S/P_{i-1}\ge 2^{12}$ take
$$
 k_i=2^{\lfloor\log_2(S/P_{i-1})/12\rfloor},
                 \qquad P_i=P_{i-1}k_i .
$$
Stop at depth $J$, so $P_J\asymp S$. As in N §2 the logarithm
of the remaining ratio decreases geometrically down to a fixed
range and then by at least one per step. Hence $J=O(\log\log n)$.
Add one final local partition of degree $D_0=\lceil D/P_J\rceil$.
The number of leaves is $O(C^J D^2)$ and their sizes are
$O(C^J n/D^2)$ for an absolute $C$ which may increase below.
Genericity loses at most $O(C^J D^2)$ wall points, costing
$o(un^3)$ records. We will also use a separate tree of generic
copies for the first endpoint $a$ of a base, with only the $J$
intermediate steps. Its wall points cost $O(C^J n^2 S^2)=o(un^3)$
records. Order the two endpoints once per base.

Preserve on the pivot copies the strict tests of the finitely
many gaps between actual radii as in [products, §2](../products.md).
For a fixed base and a positive threshold off the actual radii,
at most $O(C^J D)$ final leaves contain eligible pivots on
both sides. Indeed the corresponding fixed-degree test curve
must meet the open chamber at each step. It meets $O(k)$
chambers at local degree $k$, and the bounds multiply.
The same reasoning applies to horizontal-coordinate thresholds
using vertical lines, taking a strict separator inside a gap.

For each base $e=\{a,b\}$ and pivot leaf split its records by
the sign of $\det(a-x,b-x)$. Within each sign keep one pivot
per distinct value and pair consecutive survivors disjointly
in order of value, omitting any last unpaired survivor. This
gives $\gg un^3$ pairs in all, since the total rounding cost
is $O(C^J n^2D^2)=o(un^3)$. Orient each pair $x,y$ from left
to right. Discard pairs with $a$ horizontally between $x,y$.
For each $a$, two separators on either side of its coordinate
give $O(C^J D)$ possible leaves, since the two pivots differ
from $a$. By disjoint pairing on each base the cost is at most
$O(C^{2J} n^3/D)=o(un^3)$.

Multiply the recorded values by each $b_0\in B$ in turn and
measure gaps of ranks in $AB$. For a base, each separator
in $AB$ can be taken so that after division by $b_0 c_e$ it
misses all actual radii. By the split bound, and summing disjoint
gaps separately for each sign, the total rank gap is at most
$O(C^J n^2 U D)$ per multiplier. Retain the pairs whose mean
gap over $B$ is at most $C^{J+1}UD/(un)$ with $C$ sufficiently
large. There are still $\gg un^3$ pairs.

Let $\Lambda$ be the set of squared ratios
$\lambda=R_x(e)^2/R_y(e)^2$ of the retained pairs. In particular
$1\notin\Lambda$. For one witness per ratio, at least half the
multipliers give a gap at most twice the mean bound. The ordered
pairs of products so obtained are distinct over the different
multipliers for this witness, and ratios distinguish witnesses.
Counting short ordered pairs in $AB$ gives
$$
       |\Lambda|\ll C^J\frac{U^2 D}{|B|un}
                       \ll C_1^J n^{-11\epsilon} L_*.        \tag{4}
$$
There are $O(C^{3J}n^2/D^2)$ possible ordered pivot pairs
in common leaves. Thus the Cartesian product of these pairs,
$\Lambda$ and the $n$ choices of $a$ has size at most $W$ for
large $n$. The comparison with $W$ follows from
$n^3|\Lambda|/D^2\ll C^J n^{-9\epsilon}n^2 L_*/u$.
We need the full product as an upper bound even though the
disjoint pairing depends on the base.

## 2. Irreducible quartics

For a parameter $(x,y,\lambda,a)$ with $a\notin\{x,y\}$ put
$Q_v(b)=|b-v|^2$ and $D_p(b)=\det(a-p,b-p)$. The point $b$
in a retained pair lies on
$$
 F(b)=Q_a(x)Q_x(b)D_y(b)^2
            -\lambda Q_a(y)Q_y(b)D_x(b)^2=0 .                 \tag{5}
$$
Discard the parameters with $Q_a(x)=\lambda Q_a(y)$. For
each $x,y,\lambda$ this requires $a$ on an Apollonius circle,
since $\lambda>0$ differs from one. There are at most three
choices. Even allowing every $b$ costs
$O(C^{3J} n^3|\Lambda|/D^2)=O(W)=o(un^3)$, using
$L_*\le L_6$ in the last step.

For the other parameters (5) is an absolutely irreducible
quartic. Its top degree is four since the two linear parts
of the determinants are independent. In coordinates without
vertical segments on $P$ use the birational change from $b$
to the slopes of $xb,yb$. Off the two verticals through $x,y$
and the line $xy$, this is an isomorphism to the open set where
the slopes differ from one another and from the slope of $xy$.
There (5) is [the irreducible polynomial (4) in products, §1](../products.md)
times a unit, by writing each squared distance and determinant
using horizontal differences and slopes. This uses only
$\lambda\ne1$ for irreducibility in slope coordinates. The
line $xy$ does not divide (5), since on $b=x+t(y-x)$ the
restriction is a nonzero constant times
$t^2(1-t)^2(Q_a(x)-\lambda Q_a(y))$. Neither vertical can
divide it. For example, on the vertical through $x$, take
its intersection with the line $ay$. There $D_y=0$,
$D_x\ne0$ and $Q_y(b)>0$ because the intersection is a
real point different from $a,y$. For the other vertical
exchange $x,y$. This proves the assertion.

The points $x,y,a$ are singular on (5), so the curve determines
their ordered triple up to bounded multiplicity by Bézout with
a partial derivative. For a fixed triple it determines $\lambda$
uniquely since the two terms without their scalar coefficients
are nonproportional. The projective coefficient vectors lie in
a fixed bounded-degree variety of dimension at most seven, by
the polynomial parametrization in the six coordinates of $x,y,a$
and the scalar $\lambda$. Thus the harmonic incidence theorem
applies with $s=7$ to distinct curves.

## 3. One path with prescribed duration

We count the retained records by incidences of the **original**
points $b$ with (5). For each $\lambda$ define
$$
          l=|\log\lambda|/2,\qquad
          \sigma=-\operatorname{sign}(\log\lambda).
$$
Use the two signs separately. Write $p$ for a moving point
with horizontal coordinate $v$, $\dot p=(1,\alpha)$ for its
derivative in $v$, and $c>0$ for a continuous clock density.
The path goes from arbitrarily near the copy of $x$ to
arbitrarily near the copy of $y$, with increasing horizontal
coordinate in their horizontal interval. Its clock
$T(v)=\int_{v_{\rm start}}^v c$ must end at $l$. Write $a'$
for the stationary copy of $a$. In this section abbreviate
$Q_1=|a'-p|^2$, $Q_2=|b-p|^2$, $D_p'=\det(a'-p,b-p)$.
Differentiate
$$
                 e^{\sigma T(v)}D_p'/\sqrt{Q_1 Q_2}.
$$
The derivative is $-e^{\sigma T}G/(2(Q_1Q_2)^{3/2})$, where
$$
 G=D_p'(\dot Q_1 Q_2+Q_1\dot Q_2)
                 -2(\dot D_p'+\sigma cD_p')Q_1Q_2 .          \tag{6}
$$
This has degree at most three in $b$. It is nonzero for every
$p\ne a'$ and nonzero velocity $\dot p$, even with arbitrary
$c$. Indeed $Q_2$ is relatively prime to the real linear form
$D_p'$ and cannot divide the nonzero linear $\dot Q_2$.
If the velocity is zero but $c\ne0$, nonvanishing is immediate.

Let $\|G\|$ denote coefficient norm in $b$. Choose $\rho>0$
so small that for any original quartic of §2 at most 12 input
points on it satisfy $|G(b)|\le\rho\|G\|$ for any nonzero
polynomial of degree at most three. For every 13-element set
on one such curve the maximum absolute evaluation on the unit
sphere of cubics has a positive minimum by compactness and
Bézout. Take the minimum over the finite data, allowing **all**
original ratios before building the trees.

Each actual retained comparison gives such a band witness
somewhere on the path. For exact endpoints and original $a$,
the two end values of the differentiated function agree since
$e^{\sigma l}=R_y(e)/R_x(e)$ and the signs agree. If the path
meets $b$, then $G(b)=0$ directly. Otherwise use the mean
value theorem. To justify the perturbations, let $\Delta>0$
be the minimum original horizontal gap. The initial copies
and all endpoint errors can be required to keep the horizontal
length at least $\Delta/2$ and the distance of $p$ from $a'$
at least $\Delta/2$, by the horizontal exclusion in §1.
On this compact position range nonvanishing on unit vectors
$(\dot p,c)$ gives a uniform positive lower bound for
$\|G\|/|(\dot p,c)|$. We have $|(\dot p,c)|\ge1$, the
denominator in the derivative is bounded above, and
$e^{\sigma T}$ is bounded below by a positive constant for
the finite ratio list. Thus an arbitrarily small absolute
derivative suffices. Require the initial copies and endpoint
errors so close that the absolute difference of end values
divided by $\Delta/2$ is this small, using continuity at the
finite original data. As in N §3, after the position tree take
the allowed endpoint errors still smaller than the distances
of all retained copies to their local position walls.

There are six partition variables $(p,\alpha,c,a')$. For any
list of $m$ candidate points $b$ and any $h\ge2$, cut this
space at degree $O(h)$ so each open chamber in $c>0$ meets
the band boundaries
$$
                  G(b)^2-\rho^2\|G\|^2=0
$$
of at most $O(m/h)$ candidates. This is the indexed wall
partition in N §§3–4 in dimension six. The boundary polynomials
have bounded degree and can be made nonzero by decreasing
$\rho$ to avoid finitely many values. We use $O(h^6)$ chambers
and take the full old list at scale one. If the lift stays
in one open chamber, restrict to its list of boundary hits.
Every eligible incidence on the old list is retained with at
most 12 exceptions per parameter. Indeed a missed boundary
with a band witness implies membership in the band throughout
the chamber. Evaluate at one point of the lift and apply the
choice of $\rho$.

## 4. Distributing paths and charging failures

Apply the fractional motion tree of N §§4–5 to the list of
**indexed** triples $(x,y,\lambda)$ with $x,y$ in one final
pivot leaf, $x$ left of $y$, and $\lambda\in\Lambda$ of the
chosen sign. Use unit input weights. At each step with local
degree $k=k_i$, N §4 assigns fractions of the incoming weights
to open chambers of a polynomial of degree $O(k)$ in
$(p,\alpha,c)$, restricted to $c>0$. Each chamber receives
$O(1/k^4)$ times the incoming mass. Each assigned fraction
has a path with its entire lift in that chamber. A triple
either distributes its full incoming weight or fails at the
node. All failures there have pivot leaves meeting a single
nonzero planar obstruction of degree $O(k^{10})$.

Here are the details needed for variable clocks in this input.
In the projection and shooting proof of N §4 the graph and
the obstruction are constructed before choosing the clock.
For an index of duration $l$ append zero and a constant
larger than all positive clock roots and $l$ divided by the
horizontal length. Interpolate up to an integral greater
than $l$, take the parameter giving integral $l$ and if at
a knot approximate it from above and truncate at integral $l$.
The endpoint convergence uses $l>0$. The balancing argument
uses the open event of a feasible lift for each index with
its own prescribed duration. Fixing a compact witnessing
lift shows openness as before. The same antipodal bisection,
weight normalization and limit argument therefore apply,
summing over the finite list of indices even when many use
the same $x,y$. The obstruction at a node works for **all**
its indices. No separate partition or label is used for
a ratio.

Use product weights with the stationary $a'$ tree, whose
children have at most $O(1/k^2)$ times their parent's
population as measured when the split is made, before later
wall deletions. These capacities suffice after those deletions.
The two trees are built independently. As in
N §5, retain the previous list at a failure and otherwise
test the **whole product** of the child chambers against
the partition of §3 at $h_i=k_i2^{-v_i}$, starting with
$v_i=0$ and proceeding to the trivial test at $h_i=1$.
At the first missed partition wall use the new list.
For each parent product and each $h_i\ge2$, at most
$O(h_i k_i^5)$ child products meet the partition wall,
by the crossing bound in N §2 applied in six variables to
the product of the motion polynomial, $c$ and the stationary
partition polynomial. This uses the same testing polynomial
for a given old list and scale. The child products are chambers
of that product in $c>0$. Thus the mass continuing through
a specified index $v_i$ is at most $O(2^{-v_i})$ times the
parent mass, by testing at the preceding scale for $v_i>0$.

For a fixed stopping depth $j$ and indices $v_i$ through
the $j$ completed steps write
$$
           P'=P_j,\qquad v'=\sum_{i\le j}v_i,\qquad
                          H=P'2^{-v'} .
$$
There are at most $C^J H^6$ list labels, each with at most
$C^J n/H$ points $b$, and total parameter mass for the
schedule at most $C^J W 2^{-v'}$. The list label records
only the successive testing chambers, so different products
with the same label can be merged. Each parameter retains
weight at most one over all its terminal paths. Discarding
the at most 12 exceptions per step in §3 costs $O(JW)$
in total, using the terminal weights. The number of schedules
is $n^{o(1)}$ since $J=O(\log\log n)$.

Suppose the schedule ends at failure of step $j+1$, of degree
$k=k_{j+1}$. Count combinations of a motion node and a
compatible pivot position node through depth $j$, meaning
the position node contains both copies for some represented
triple. There are at most $C^J(P')^4$ such combinations
by N §5 (5). Indeed a compatible child is witnessed by
the starting point of a lift in the correct position chamber.
The product of the two partition polynomials and $c$ has
degree $O(k_i)$ in four variables at step $i$, and counting
its chambers gives the bound by multiplication. There is
no factor for repeated $x,y$.

For each compatible combination there are at most
$C^J(S/P')^2$ represented position descendants at depth $J$.
At each, the obstruction meets $O(k^{10}D_0)$ last local
chambers by N §2, or by the trivial $O(D_0^2)$ bound if
$k^{10}>D_0$. Multiplying by the leaf capacity shows that
the number of possible pairs of motion node and **first
pivot** $x$ of a failed triple is at most
$$
 C^J (P')^4(S/P')^2 k^{10} D_0 n/D^2
                 \ll C_1^J n(P')^2 S k^{10}/D .
$$
For each motion node use at most $n$ choices of the original
$a$. Its stationary path is unique, so together these nodes
specify the old list, with $O(C^J n/H)$ choices of $b$.
For each $x,a,b$ the paired $y$ and $\lambda$ are unique
when they exist, by disjoint pairing on this base. Thus the
weighted number of actual retained comparisons here, apart
from exceptions already counted, is at most
$$
                  C^J n^3 P' S k^{10} 2^{v'}/D .              \tag{7}
$$
If $2^{v'}\le(S/P')^{20/323}$, then $k^{10}\le(S/P')^{5/6}$
and $5/6+20/323<1$. Hence (7) is
$O(C^J n^3 S^2/D)=o(un^3)$ with a power saving.
This pays for these failures after summation over schedules.

## 5. The remaining incidence estimates

Write $H_i=\sum_{j=1}^i1/j$, $a_i=1/H_i$,
$\delta_i=1/(iH_i)$ and $b_i=1-\delta_i$.
Use the harmonic theorem at each label of the remaining
schedules with its actual total weight $w$ and point bound
$C^Jn/H$. For $w\ge1$ it suffices to take the most incident
$\lceil w\rceil$ parameters, up to bounded curve multiplicity,
since the weight per parameter is at most one. For $w<1$
the point term alone suffices. All inputs are polynomially
bounded in $n$. By Hölder across labels and the counts in
§4, the bound per schedule, up to a factor $n^{o(1)}$, is
$$
           W+\sum_{i=1}^7 n^{a_i}W^{b_i}
                   H^{(6-i)\delta_i}2^{-v'b_i}.              \tag{8}
$$
For $i\le6$ bound the last two factors by $S^{(6-i)\delta_i}$.
For $i=7$ they are
$(P')^{-\delta_7}2^{-v'(b_7-\delta_7)}\ll S^{-\delta_7}$
since either $P'\asymp S$ or $2^{v'}>(S/P')^{20/323}$
and $\delta_7/(b_7-\delta_7)=20/323$.

Here is the exponent check. Put $D_i=iH_i-1$ and
$W_*=n^2 L_*/u$. We have
$$
           n^{a_i}W_*^{b_i} S_*^{(6-i)\delta_i}\le un^3
                       \qquad (1\le i\le7).                  \tag{9}
$$
Indeed, on raising to $iH_i$ this is equivalent to
$$
            L_*^{D_i}\le n^{D_i+3-i}u^{2D_i+1} S_*^{i-6}.
$$
For $i\le6$ it suffices to use $L_6,S_6$. The ratio of
right to left then equals $(n u^{-1/3})^{d_i}$ with
$d_i=(213,126,69,32,10,0)_i/274$, all nonnegative.
For $i=7$ the permitted upper bound for $L_*$ is
$n^{263/343}u^{706/343} S_*^{20/343}$, which equals
$L_*$ by (2).

Now $W=n^{-5\epsilon}W_*$ and $S=n^{-\epsilon}S_*$.
Each summand in (8) gains at least $n^{-\epsilon}$ in (9),
including $i=1$ by the fifth power of $S$. Also
$W_*/(un^3)\le n^{-30/137}u^{10/137}$. Thus the total,
including all schedules, failures and exceptions, is $o(un^3)$.
This contradicts the retained count of §1 and proves (1).

## 6. Consequences and scope

For the set $\mathcal R$ of all circumradii take $c_e=1$,
$A=\mathcal R$ and $B=\mathcal R$ or $1/\mathcal R$.
We obtain
$$
          |\mathcal R\mathcal R|,\ |\mathcal R/\mathcal R|
                      \gtrsim n^{351/548}|\mathcal R|^{1/2}.
$$
For a dyadic class $A$ of triangle multiplicities as in
[products, §3](../products.md), take $B=A$ and write
$K=|AA|/|A|$. Its contribution to the energy satisfies
$$
 \sum_{R\in A} m_R^2
   \lesssim K^2\max\{n^{1293/274}u^{-157/274},\
                     n^{3237/686}u^{-413/686}\}.
$$
In particular the bound beats $n^{19/4}$ by a power if
$u=n^{-c}$ and $2\log_n K$ is smaller by a fixed margin than
both $17/548-157c/274$ and $43/1372-413c/686$.
The argument leaves classes of arbitrary multiplicative
doubling uncontrolled and does not improve the unrestricted
rainbow exponent in [Erdős 827](https://erdosproblemaday.com/problem/827).

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
