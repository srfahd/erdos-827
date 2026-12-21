# Forced failures of motion refinements with the prefix cuts fixed

This is a limitation of a particular approach to the unrestricted
exponent in [nested partitions](../nested.md), abbreviated N. The
example concerns admissible balanced assignments as defined in the
[minimax calculation](minimax.md). We improve on the [single grid
experiment](grid.md) where a change of weights and motions alone
removed every failure.

We construct the position partition and the motion partition
polynomials through depth $J$. Then **for every fractional reassignment
using those same cuts, and every new last cut**, almost all red mass
must fail by the end of the extra step. This allows different paths
at each step with no consistency between them. There is also one
choice of the old assignments for which almost all blue mass must
succeed in **any** admissible extra step. The two colours are both
dense in fairly large subsets of every leaf.

This does not settle the minimax obstruction, since there the old
cuts themselves can be changed. We do not realize actual rich
circumradius comparisons.

## Statement and parameters

Let $n$ run through sufficiently large powers of two. Use the schedule
of [rich comparisons](../pivots.md) §2 at $d=66/205-t$ with
$0<t\le10^{-6}$ fixed, so $D=\lceil n^d\rceil$, $S=D^{1/3}$,
$P_0=1$, and while $S/P_{p-1}\ge 2^{10}$ set

$$
 k_p=2^{\lfloor\log_2(S/P_{p-1})/10\rfloor},\qquad
 P_p=k_pP_{p-1}.
$$

Write $Q=P_J$, $U=P_7$, $F=Q/2$ and $K=\lceil n^{1/2000}\rceil$.
The extra step has parameter $K$ with no extra position refinement.
For fixed $p$ we have $\log_n P_p=(1-0.9^p)d/3+o(1)$.
Thus $U>n^{0.055}$, $k_8>n^{0.005}$, $F/U$ tends to infinity,
$S/1024<Q\le S$ and $J=O(\log\log n)$.

Consider the increasing matched pairs in one orientation, of total
mass $N$ comparable to $n^2/D^2$ up to logarithmic factors. Each
pair starts with mass one. An assigned fraction goes to a connected
open chamber of the local degree-$O(k)$ polynomial in
$(u,y,\alpha,c)$, with positive clock $c$. Here $u$ increases along a
graph with slope $\alpha=dy/du$ and $\int c\,du=1$ as in N §3.
For a parent of mass $a$ each such chamber receives at most
$C a/k^4$ mass. The parameters $k$ are $k_p$ or $K$ and $C$ is an
absolute constant. Paths are allowed small endpoint errors, chosen
before the assignments. Unassigned mass stops as a failure. The
conclusions below hold with either orientation, by reflecting cuts
and reversing time for decreasing pairs.

There is an $n$-point set in general position and a valid position tree
using the schedule above and the rules of N, with $M$ points in each final leaf, together with the prescribed
motion cuts through $J$ and a colouring of the matched pairs, with
these properties.

* For any $1\le k\le\sqrt M/64$ within each leaf, every subset of
  size at least $M/k$ has density $\gg1/k$ in each colour. The
  independence numbers in both colours are $O(\sqrt M)$.
* Among all red pairs, the mass succeeding through the extra step,
  with any choice of its degree-$O(K)$ cuts and any assignment
  throughout the fixed old cuts, is at most
  $O(N/k_8+N/\sqrt K)$. This uses only the chamber capacities and
  path conditions, and even permits arbitrary early discards.
* There is a balanced assignment through $J$ without failures. In
  that assignment at depths $p\ge7$ a blue pair sends mass at most
  $1/U$ to any history. In any certified extra step after this
  assignment the failed blue mass is at most
  $O(N K^{10}(\log n)^{O(1)}/U)$. This last assertion uses the
  obstruction certificate of N §4 as part of the definition of a
  certified step. That section supplies such a step for each weighted
  parent. It need not certify independently prescribed cuts.

In particular the first estimate applies at the size threshold $m n^{-0.10t}$,
$m=n/D^2$, by taking $k=(M/m)n^{0.10t}$ since $M/m$ is
polylogarithmic, as in the final fixed-colour test of the minimax note. It does not assert the stronger density exponents needed at all
the other subset sizes in that note.

## Positions

Use ordinary rectangular grids with $g_p=k_p/2$ subdivisions per
axis per parent, through depth $J$. At the final position step use
$F^2$ subdivisions per axis in each parent. These are allowed since
$2(g_p-1)\le k_p$ and $2(F^2-1)\le D/Q$. One may use the internal
grid lines extended to the full plane and just the intended parts
of the grids inside a fixed rectangle. Put $H_p=\prod_{l\le p}g_l$
and $H=H_J$. Every leaf gets

$$
 M=n/(H^2 F^4)
$$

points, a power of two with $M=n^{1-2d+o(1)}$. This gives the local
population bounds of N since $P_p/H_p=2^p$. There are $H^2F^4$
leaves and $N=H^2F^4\binom M2$. Number the $F^2$ final columns in
each depth-$J$ parent by $(i,j)\in[F]^2$, in the same order in every
parent. Write $i=(i_0,i_1)$ and $j=(j_0,j_1)$ in lexicographic order
using $[U]\times[F/U]$.

Inside a leaf let $M=L_1L_2$, where $L_1,L_2$ are powers of two and
$L_1\le L_2\le2L_1$. Label the points by $(a,b)\in[L_1]\times[L_2]$.
Their horizontal order is lexicographic in $(a,-b)$, and their
vertical order lexicographic in $(b,a)$. Colour increasing pairs red
if also increasing in height, blue otherwise. The counts of either
colour are the same in every leaf.

For the density assertion take a power of two $g\in[8k,16k)$.
Group each index set into $g$ equal consecutive blocks. On the $g^2$
block pairs put edges of one colour according to strict concordance
of the two block indices, and edges of the other colour according
to strict discordance, leaving ties uncoloured. The independence
number for each is at most $2g$. For instance a set with no strict
discordance is a chain in the product order, and reflecting one index
handles the other case. On a subset of size at least $M/k$ each block
pair has mass at most $k/g^2$ under the uniform measure. Two independent
draws coincide at the block level or have the chosen colour there with
probability at least $1/(2g)$ by Turán, replacing each block pair by a
clique of its sampled labels. Coincidences cost at most $k/g^2$, proving
the claim since strict block comparisons persist at the label level.
On the original $L_1$ by $L_2$ grid the same chain argument gives the
independence bounds.

For example, the abstract triples $((a,b),(b,c),(c,a))$ with all
three indices in $[L_1]$ in three different leaves still have opposite
colours on every link. A changing first index with the other fixed
gives red, and a changing second index gives blue. Again no actual
radii are imposed.

## The scales in a column

Choose positive numbers $B_l$ for $l\in[F/U]$, starting at 1 and
growing by a factor $M^{10}$. Set $B_*=B_{F/U}$. Next choose positive
numbers $T_j$ starting above $M^{20} B_*^3$ and growing by a factor
$M^{20} B_*^3$. Write $T_*=T_F$. Finally choose $A_{i_0}$ starting as
large as needed and growing by a factor so large that the intervals

$$
 I_{i_0}=[A_{i_0}/M^3,\ A_{i_0}M^{10}T_*]
$$

are disjoint in increasing order. In column $(i,j)$ write $A=A_{i_0}$,
$B=B_{i_1}$, $C_0=A^3 T_j$. Put the $M$ horizontal ranks at spacing
$1/(M C_0)$ and the $M$ vertical ranks at spacing $AB/(M C_0)$,
translated into their leaf. Use exactly the same horizontal locations
in all rows of that column within the parent. This fits by the free
choice of the initial $A_{1}$ since both spacings tend to zero.
For an increasing pair its secant slope $s$ and required mean clock
$C'=1/\Delta u$ satisfy with slack

$$
 \frac{AB}{2M}<|s|<2MAB,\qquad C_0/2<C'<2M C_0.                 \qquad (1)
$$

The sign of $s$ is precisely the colour. On a straight path of
constant clock its ratio $c/|\alpha|^3$ belongs to the interval

$$
 J_j=\left[\frac{T_j}{M^6 B_*^3},\, M^7 T_j\right].           \qquad (2)
$$

The $J_j$ are disjoint, in increasing order, all above two.
All strict margins in the construction allow sufficiently small
perturbations into general position, generic copies and endpoint
errors as small as required in N. The intervals in (1) can apply
also to endpoints within tolerance of the copies. Positions stay
in the originally assigned grid cells at the endpoints. We will
also preserve the strict vertical cuts between consecutive horizontal
ranks in each column, common to all its rows. Generic perturbations
may even give pairwise distinct radii.

## The fixed motion cuts and an assignment

At each step through $J$ use the same local position cuts at the
corresponding position parent, and the wall $\alpha=0$. Thus every
path receiving a positive fraction must be in its own position child
and must have the sign of its secant slope. A path in an incorrect
slope interval or mean clock interval is impossible by integration.
All interval cuts described below are implemented by putting their
endpoints between the indicated ranges. Chambers outside the intended
ranges may be used in a reassignment.

**First seven steps.** Cut $|\alpha|$ by the prefixes of $i_0$,
at step $p$ subdividing the current prefix into $k_p$ consecutive
equal groups using the gaps of the $I_{i_0}$. These cuts force the
correct prefix. On the positive side, use the prefixes of $j_0$ to cut
$c/\alpha^3$ similarly using the gaps between blocks of the $J_j$.
On the negative side use an auxiliary index $b_0\in[U]$ to subdivide
$(1,2)$ for $c/(-\alpha)^3$, using the same prefix sizes. Only the
internal cuts are needed. All tests are products of linear and cubic
factors of total degree $O(k_p)$. The positive clock cuts have no
zeros on the negative slope side, and conversely. For red use the
straight motion with constant clock, obtaining the true $j_0$
prefix. For blue split each pair uniformly over $b_0$ and use the
appropriate clock band at each step. The chambers for the stated
intervals are connected in coordinates
$(u,y,\alpha,c/|\alpha|^3)$ on each sign side.

Here is why every blue choice is possible. Take any $r\in(1,2)$
in the desired band. We require the positive magnitude $w$ of the
negative slope to have mean $|s|$ and mean cube $C'/r$, keeping
$w$ in $I_{i_0}$. The constant value gives a smaller mean cube by
(2). A two-valued function taking the two ends of $I_{i_0}$ with
the required mean gives a larger one. Indeed writing $a_0,a_1$ for
those ends its third moment is at least
$(|s|-a_0)a_1^2\gg A^3 M^{19}T_*^2>2M C_0$. Approximate this step
function by a continuous linear transition on a short symmetric
interval, preserving the mean. Interpolate with the constant to give
the exact mean cube. Integrate $-w$ to obtain the height and use
$c=r w^3$. The positive clock integrates to one, and monotonicity
keeps the path in the rectangle spanned by its endpoints.

**Remaining steps.** In both signs, refine the $i_1$ index by the
tight slope ranges
$[A B_{i_1}/M^2,A B_{i_1}M^2]$ for $|\alpha|$, and cut the clock $c$
itself, no longer its ratio to a slope power. At each step use
$k_p$ subdivisions per velocity index except $k_J/2$ at the last
step, giving $F/U$ subdivisions altogether. The slope ranges are
disjoint and the true prefix is forced. These cuts may now depend
on the value of $i_0$ determined in the first seven steps.

For red refine the $j_1$ index in its recorded $j_0$ block using the
gaps of $[A^3T_j/2,2MA^3T_j]$ for the clock. At step 8 include also
two outer clock cuts bracketing that whole recorded block and no other
such interval. Missing neighbours on the outside may be replaced by
a smaller positive number and a larger finite one. For blue instead
partition the entire $[F]$ index of $j$ into $F/U$ equal consecutive
groups of size $U$, using the successive subdivisions just given.
This blue clock partition is independent of $b_0$. Implement only
the cuts for the corresponding sign, since a parent already records
the sign. Use straight motions with constant clocks throughout both
signs. In particular these need not be the same as the earlier motions.

The displayed choices give a balanced assignment. At each level
each occupied history records a position cell and the corresponding
velocity prefixes in its sign. The number of final parents within
a position child drops by $g_p^2$ relative to its parent, counting
the child itself when $p=J$. Inside each final parent there are $F^2$
rows and all column indices occur once per row. The slope subdivision
reduces the number of $i$ indices by its subdivision factor at each
step. The same holds for $j$ on the red side. On the blue side the
uniform split over $b_0$ gives the same reduction through step 7,
and the independently chosen clock subdivision of $[F]$ does so in
the remaining steps. The number of pairs of each colour in a leaf
is constant. Thus each child has mass $O(1/k_p^4)$ times parent
mass, also at the first split into signs. The assigned chambers
indeed specify the stated intervals and position cells. No pair
fails, and after step 7 each blue pair has weight at most $1/U$ in
a given history because it retains its $b_0$ prefix.

## Why red cannot be reassigned to avoid the final loss

Allow arbitrary new weights and motions through those same cuts,
still with the required chamber capacities. We count just the
surviving red mass. Through step 7 the position and $i_0$ index
are forced. The recorded $j_0$ is not necessarily the true one.
But a wrong $j_0$ forces an exterior clock chamber at step 8, since
a unit-duration motion has mean clock in its true (1) interval.
There are only $O(k_8^3)$ exterior children per parent, by the
two position coordinates and one slope coordinate, with just two
exterior clock intervals. Here the polynomial is the stated
rectangular product for the positive sign parent. The mass in
exterior children totals $O(N/k_8)$. Parents not reached in the
specified assignment may use the same prescription when the labels
exist and otherwise arbitrary cuts. At step 8 every positive-sign
parent reached without earlier failure has valid labels, since the
first seven steps use only internal clock cuts. Position cuts force
the correct position history and slope cuts the correct slope history
by their respective endpoint and mean tests.

In every other case all later subdivisions are forced inductively by
the true slope and clock means. Thus at depth $J$ the entire remaining
red mass is in histories prescribing the exact position parent and
column of the pair. This conclusion needs no consistency between
motions at different steps.

At such a history choose $\lfloor\sqrt K\rfloor-1$ vertical lines
splitting the $M$ horizontal ranks into almost equal consecutive
blocks. The same lines work in every row of its column, by the
perturbation requirements. Over all histories, the number of input
pairs with both endpoints in one block is $O(N/\sqrt K)$, since
the rank blocks are fixed by the column and $M\gg\sqrt K$.
All other red pairs must cross one of those lines on the next step
to be successful.

An arbitrary motion partition of degree $O(K)$ has at most $O(K^3)$
chambers meeting one prescribed slice $u=u_*$ inside the positive
clock domain. This is the ordinary chamber bound applied to the
restriction in three variables together with the clock coordinate.
If the polynomial vanishes identically on the slice then no open
chamber meets it. Each chamber meeting the slice contains some
connected component of its open complement there. Hence only
$O(K^{7/2})$ children in total at this history can support a path
crossing a chosen line. Its capacity bound gives $O(a/\sqrt K)$
mass in such children for parent mass $a$, regardless of the
blue mass also present. Summing and adding the earlier exceptions
proves the red estimate. In particular putting an old obstruction
curve on a wall or choosing a different last polynomial cannot
eliminate the loss.

## Blue successes for the specified prefix assignment

Return to the given assignment without failures. At an extra
step any failed blue mass in a certified step is supported on the final position
chambers meeting a degree-$O(K^{10})$ obstruction for that history.
Each history has a unique position parent. The local position
degree there is $O(F^2)$, with $K^{10}\ll F^2$. Thus the obstruction
meets $O(K^{10}F^2)$ leaves of the parent by the planar crossing
bound. There are $O(H^2F^2)$ occupied histories, and a single
leaf contributes at most $M^2/U$ blue weight to one history.
Their product gives $O(NK^{10}/U)$, as desired.

For clarity, the conclusion also survives the extra specifications
of the minimax calculation. At any late depth there are at most
$O(M)$ possible partners of an anchor. As each blue edge assigns
at most $1/U$ mass to a particular history, even $n^{0.04}$ specified
histories per anchor catch only $O(n^{0.04}/U)$ of each edge's mass
per endpoint. The heavy histories at that anchor are
$\lesssim n^{0.02}$ in number over all depths, by the degree
threshold in that calculation and $M\lesssim n/D^2$. Thus for
this assignment the total blue loss against specified or heavy
histories is also power-small. For the red outcomes, every
occupied red history at depth $J$ has all increasing red pairs of
its column. Anchors with small red degree can be counted directly
by summing their incident mass. In particular the total over all
leaves of red mass incident at an endpoint with degree below
$(n/D^2)n^{-0.02}$ is $O(Nn^{-0.02})$. All other red pairs have
both endpoints heavy there.

The powers here are for the fixed cuts described above. In particular
the sign split and pure clock cuts after step 7 are part of the
construction. We make no claim that the red and blue conclusions hold
simultaneously against every choice of prefix polynomials, nor that
these positions impose many ties. This leaves both possible routes to
an unrestricted improvement open.

## A second choice with the same cuts

There is also a reassignment forcing nearly every blue edge to fail
at the extra step. In the first seven steps replace the uniform choice
of $b_0$ by $b_0=1+((j-1)\bmod U)$ for every blue pair in a column
with index $j$. Keep the same later cuts. The degree and capacity
estimates hold because for uniform $j$ this residue and
$\lfloor(j-1)/U\rfloor$ are independent uniform indices on their
respective ranges. The negative clock paths exist in the prescribed
bands by the very same argument. Each terminal blue history now
determines the exact column, so the vertical slice argument bounds
the successful blue mass by $O(N/\sqrt K)$ for any extra step.

Thus the example is an obstruction to forcing success on the red
set by changing the weights, old paths and last cuts. It explicitly
fails the universal requirement of maintaining blue diffusion across
experiments. An argument exploiting freedom to concentrate blue
mass remains possible even for these fixed cuts.

[Finite checks](../experiments/forced.py) cover two small assignments,
the colour bounds on sixteen labels and clock inequalities. The
asymptotic obstruction uses the arguments above.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. They await external review.
