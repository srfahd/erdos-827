# A fixed dense obstruction for all motion assignments

Exploratory calculation, outside the submitted proofs. This strengthens
the one-sided reduction and does not settle the unrestricted estimate.

Use [Rich comparisons](../pivots.md), denoted by R, and
[Nested partitions](../nested.md), denoted by N. Write
$d_0=66/205$, $\rho=59/205$, $\omega=556/205$. Suppose
$0<\eta\le10^{-6}$ is fixed and

$$
 E\ge n^{4+3d_0-\eta}.
$$

Fix the position tree of R §2 with $d=d_0-\eta$, $D=\lceil n^d\rceil$,
$S=D^{1/3}$, $N_1=n^2/D^2$, $W=N_1^2$, $m=n/D^2$. Throughout, fix
uniform constants in all partition and assignment bounds. Use the same
axes, copies, tolerances and leaves throughout. Choose them with all
radius separators and both equality signs as in R §2.

An experiment consists of either orientation tree for each horizontal
order as in N, with one extra motion step at
$K=\lceil n^{1/2000}\rceil$, using no extra position refinement.
Use each ordered matched pair in its own increasing orientation.
The constructions in separate experiments may be completely different.
Require just the assignment, compatibility and failure bounds supplied
by N §§3–5. In particular every failure is supported on the final
local chambers crossing its node's planar obstruction. Arbitrary
further choices are allowed subject to these bounds. At each anchor an
experiment may also specify up to $\lfloor n^{0.04}\rfloor$ nodes across
the two trees at the late depths, defined by $P_j>S n^{-1/2000}$,
$j\le J$. Include the parents of the extra step among late nodes.

At a late node define the incident weight of an anchor using both
endpoint roles. The node is heavy at that anchor when this weight
is at least $m n^{-0.02}$. On an ordered matched pair sample one
outcome with its fractional probability. Call it

* red if it **fails** at a late node heavy at both its endpoints,
* blue if it completes the extra step and at neither endpoint
  visits any specified node or any heavy late node.

These events are disjoint and need not exhaust the probability.

**Conclusion.** There exist two fixed sets $A,B$ of ordered matched
pairs, each of size at least $N_1 n^{-3\eta-o(1)}$, for which
every experiment satisfies

$$
 \frac1{|A|}\sum_{e\in A}\Pr_e(\text{red})\ge1-n^{-\eta/2+o(1)},
 \qquad
 \frac1{|B|}\sum_{e\in B}\Pr_e(\text{blue})\ge1-n^{-\eta/2+o(1)}.
$$

In particular the motion construction may be chosen after learning
$A$ and $B$. The upper bound on the blue exceptional fraction holds
even if the specified nodes are chosen after learning the assignments.

## Accounting for two experiments

Run independent outcomes from any two experiments on the two
ordered matched pairs $(a,c)$ and $(b,d')$ of an ordered comparison
$xab,xcd'$. Run the pivot list reductions using these two trees, with
the orientation wall of R. The crossing argument in N §5 is uniform
for different trees. There is a set of $O(n^{3-0.04})$ ordered
triangles, allowed to depend on the pair of experiments, outside
which the total comparison weight of outcomes **other** than one
red and one blue is $\lesssim n^3$. For this statement the comparison
is outside the deleted set when both its ordered triangles survive.
Here and below one may close all triangle deletions under vertex
permutations at constant cost.

We give details of the exponents. Shared anchors, horizontally
overlapping intervals and components other than the absolutely
irreducible sextics already cost $\lesssim n^3$ by R §2–3.
Put $B_0=n^{4/9}W^{17/18}S^{-1/18}\asymp n^{3+(205/54)\eta}$.
At a failure following scale $P'$ with prefix loss $u$, the
R §2 bounds give total mass $\lesssim W\min(2^{-u},P'/S)$,
at most $C^J(P'2^{-u})^7$ labels and lists of size at most
$C^Jn/(P'2^{-u})$. Use the geometric mean for the mass and
the usual N §5 padding. The cost for each schedule is at most

$$
 \lesssim B_0(P'/S)^{5/12} 2^{-5u/12}.
$$

Thus failures before a late depth and prefixes with
$u>0.003\log_2 n$ are negligible, retaining half the geometric
decay to sum schedules. This also applies at $J$ before the extra
step. For two completions of the extra step use that same product
crossing bound through the extra step, at total scale $P_JK$.
For loss $u$ the mass is $\lesssim W2^{-u}$, and the total cost
is $\lesssim B_0 K^{-1/18}$ after summation. The padding is at
least $W/(SK)^7>n^{1.75}$ and the smallest pivot bound exceeds
$n^{0.87}$. All these costs are $\lesssim n^3$.

There are $\lesssim nK^{10}$ incidences between late nodes and
anchors at which a failure can occur. Indeed, as in
[the one-sided reduction](diffuse.md), sum at prefix $P'$ over
$\lesssim (P')^4(P_J/P')^2$ compatible motion and depth-$J$
position histories and then over $O(K^{10}D/P_J)$ final local
chambers, charging $\lesssim m$ anchors in each. For an old step
the obstruction degree is $O(K^{10})$ since $S/P'<n^{1/2000}$
and R uses denominator ten. Failures light at either end have
single-plane weight $\lesssim N_1n^{-0.015}$, hence cost at most
$\lesssim n^{4/9}(W n^{-0.015})^{17/18}\ll n^3$ by N (3)
without filtering.

The remaining outcomes with a failure have a red failed pair.
If the other pair is not blue, then it either fails at a heavy
late node or visits a specified or heavy late node at at least one
endpoint. We may run both outcome paths all the way to their own
terminations even though joint pivot filtering stops earlier.
Each anchor has $\lesssim n^{0.02}$ heavy late nodes by its total
incident weight. For a base in either triangle, take at one
endpoint every heavy witness and at the other every heavy or
specified witness. Their ancestors at the earlier of the two
depths determine a pivot list. Delete that triangle if its pivot
belongs to that list and the prefix loss is at most
$0.003\log_2 n$. Include both choices of base and both roles
of that base in the comparison. The count is at most

$$
 \lesssim n^{3+0.02+0.04+0.003+1/2000}/S=O(n^{3-0.04}).
$$

The heavy witness on the failed side is available at *both* anchors,
so the other witness can be used at whichever anchor it occurs.
The common prefix precedes the first failure. All pivots missed
by these lists cost $O(JW)$ by the pointwise exceptional bound.
This proves the assertion.

## A random choice of trees

Take any finitely supported distribution on experiments, with
independent draws for the two planes. Put $\tau=n^{-\eta/2}$.
Delete triangles for which the probability of the preceding
deletion is greater than $\tau/8$. This costs
$O(n^{3-0.04}/\tau)$ triangles and $O(n^{5-0.04}/\tau)$ energy,
which is $o(E)$ by the two-circle rule. Delete triangles having any vertex on a position wall
as well, at cost $\lesssim n^4D^2$ in energy.

For each matched pair let $p_e,q_e$ be the marginal probabilities
of red and blue, averaging over both the experiment and the
outcome. For the surviving triangles, apart from $\lesssim n^3/\tau$
ordered comparisons,

$$
 p_e q_f+q_e p_f>1-\tau,
 \qquad e=(a,c),\quad f=(b,d').
$$

Indeed any violation contributes at least $3\tau/4$ to the
averaged forbidden weight outside the experiment-dependent deletions,
by a union bound over the two triangles. Since $p_e+q_e\le1$, the
left side is at most $\max(p_e,q_e)$ and likewise for $f$.
The two larger probabilities must be opposite colours, since
otherwise the left side is at most $2\tau$.

Group surviving triangles by pivot, radius and ordered leaves.
R §3 still gives $\gtrsim n^{3+2\eta}$ comparisons. The
group counts can only decrease under deletions, and the energy
lost is negligible. The bad comparisons just bounded are therefore
negligible. Impose also R (5), using its same exclusions for the
full matched quadruple set. By the sublist bound in R §3 the
remaining comparisons require at least $\lceil n^{\omega+\eta}\rceil$
distinct absolutely irreducible sextics. Choose one representative
per sextic and order the two matched pairs with the red one first,
exchanging the two bases' endpoint roles together if needed.

## Removing the dependence on the distribution

Consider the finite list of all possible representatives with
richness in R (5), with the two matched pairs ordered either way.
For each set of $\lceil n^{\omega+\eta}\rceil$ of these with
distinct curves take the uniform probability measure on that set.
Use the loss on a representative $(e,f)$ under an experiment $T$

$$
 \ell_T(e,f)=2-\Pr_{e,T}(\text{red})-\Pr_{f,T}(\text{blue}).
$$

Against every finite distribution of experiments some such
uniform measure has average loss at most $2\tau$ by the preceding
argument. Finite minimax applied to any finite set of experiments,
then the finite intersection property on the compact convex hull
of the uniform measures, gives a **single** probability measure
$\mu$ in that hull with expected loss at most $2\tau$ for
every experiment. Each curve has mass at most $n^{-\omega-\eta}$,
and an ordered pair in either marginal has mass at most
$\lesssim N_1 n^{-\omega-\eta}\asymp n^{3\eta}/N_1$ because
there are $\lesssim N_1$ choices of the other matched pair.

For each marginal take a dyadic class of masses carrying
$\gtrsim1/\log n$ probability, discarding entries below $n^{-5}$.
Its support has size at least $N_1n^{-3\eta-o(1)}$. On this
support the uniform average loss on the given side is at most
$O(\tau\log n)$ for every experiment. Taking the two supports
proves the conclusion.

## A simultaneous condition inside one radius

For the given distribution of experiments one can also find
three different leaves and a radius with a linear tripartite
system of triangles of that radius, all nonisolated vertices
having degree at least $n^\eta$. For every two triangles sharing
a vertex, the two matched pairs at the other vertices have opposite
colours with the respective probabilities above $1-\tau$.
Both directed orders can be required. This conclusion can depend
on the distribution and is separate from the minimax assertion.

Indeed discard triangles touching the same leaf twice,
at cost $\lesssim n^5/D^2$ in energy. Take a dyadic class of $L$
radii containing $T$ surviving unordered triangles with
$T^2/L\gtrsim n^{4+3d_0-\eta}$ by pigeonhole. Necessarily
$L\ge D$ by the two-circle rule. The number of groups with
designated pivot, radius and other leaves is
$G\lesssim nLD^3$. Mark as bad the links violating the probability
condition in any order, and all links sharing two vertices.
Here a link is between distinct triangles sharing the designated
pivot with their other two vertices in matching leaves. Diagonal
comparisons are excluded in this random sampling step. The bad count is $\lesssim n^3/\tau$ in total.

Retain triangles independently with probability $p=T/n^{3+3\eta/4}$.
The expected bad count is $\lesssim p^2n^3/\tau=o(pT)$.
Remove one triangle per surviving bad link. Some outcome still
has $\gg pT$ triangles. Since $pT/G\gtrsim n^{5\eta/4}$,
repeatedly removing the triangles of nonempty groups of size
below $n^\eta$ costs at most $G n^\eta=o(pT)$. Take any remaining
triangle, fixing its three leaves and radius. Each group through
a vertex in that block belongs to the same block, proving the claim.
For a uniform distribution on fewer than $n^{\eta/4}$ experiments
the same opposite colours work in every one of them with probability
at least $1-n^{-\eta/4}$ over its own fractional outcomes.

**Remaining issue.** To contradict the fixed dense obstruction it
would suffice to construct, for each candidate $A$ of the indicated
size, an admissible experiment succeeding on a fraction at least
$n^{-\eta/3}$ of it. The original upper bound on failed mass is too
large at the extra step. No such generally successful construction
is provided here.

## Density and confidence parameters

More generally keep the energy parameter $\eta$ and take
$\eta\le t\le10^{-6}$, $d=d_0-t$, with the position construction
of R using $t$ in place of its small parameter. Choose fixed
$\lambda,\sigma$ with

$$
 0<\lambda<3t-\eta,\qquad
 \frac97\left(\frac{43}{54}t+\eta\right)<\sigma<1/8.
$$

Then the same conclusion for $A,B$ holds with sizes at least
$N_1 n^{-\sigma-o(1)}$ and losses at most $n^{-\lambda+o(1)}$.
Indeed use $\tau=n^{-\lambda}$. The deletion and forbidden mass
estimates still hold. The comparison lower bound becomes
$\gtrsim n^{3+3t-\eta}$, which exceeds $n^3/\tau$ by a power.
Use R (5) with $t$ in place of $\eta$ and no excluded pivots.
The richness exclusions cost $\lesssim n^3$. For the sublist use
the $\delta^{7/9}$ bound of R §2 at $\delta=n^{-\sigma}$.
Its exponent $3+(205/54)t-7\sigma/9$ is below $3+3t-\eta$.
Thus take the uniform measures on $\lceil W n^{-\sigma}\rceil$
distinct-curve representatives, giving marginal point masses
$\lesssim n^\sigma/N_1$. This proves the claimed variant. For
example $t=\eta$, $\sigma=7\eta/3$ and $\lambda=3\eta/2$ work.
When $\eta/t$ is very small, the density cost exponent can be
taken close to $43t/42$, while the confidence exponent can be
taken close to $3t$.

For these parameters the tripartite minimum degree may be taken to
be $n^c$ for any fixed $0<c<3t-\eta-\lambda$. Use retention
$p=T/n^{3+\lambda+\epsilon}$ with
$0<\epsilon<3t-\eta-\lambda-c$. All other steps are unchanged.

## Excluding a partition into clusters, even with arbitrarily many clusters

Here is a different consequence for any fixed distribution of experiments.
Assume $0<\eta\le10^{-7}$ and use $t=10\eta$ and
$\tau=n^{-t/5}$ in the preceding variant. For each unordered matched pair,
draw a red edge if $p_e>1-\tau$ in either directed order and a
blue edge if $q_e>1-\tau$ in either order. Some pairs may have
neither colour and some may have both.
Put $k=n^{6t/5}$. The following partition of the surviving anchors
is impossible, with the two colours also interchangeable throughout.

* On a first part, the red graph in every leaf has fractional
  chromatic number $\lesssim k$.
* On the second part there are $\lesssim N_1/k$ blue edges in total.

It suffices in the first condition to require a probability distribution
on independent subsets of the indicated graph, each vertex included
with probability $\gtrsim 1/k$. This is precisely the fractional
colouring condition by normalizing the weights on the independent sets.

After the experiment-dependent triangle deletions averaged as above,
pick two vertices in the same part in each surviving triangle as its
base. Treat each of the two parts separately and group by pivot,
radius and ordered leaves. The energy assumption requires
$\gtrsim n^{3+3t-\eta}=n^{3+2.9t}$ comparisons in these two
collections together, by the R §3 grouping argument applied to
each collection and the elementary square inequality. In either
collection call links failing the opposite-probability conclusion
bad, including diagonal and shared-endpoint links. Their total is
$\lesssim n^{3+t/5}$.

For the first part take any group of size $g$. Independently
sample one of the indicated red-independent sets from each leaf
role, even if the leaves coincide. The expected number of bases
whose two entries lie in these sets is $\gtrsim g/k^2$.
Hence every clique of good comparisons has size $\lesssim k^2$,
since the selected bases contain no good comparison and a clique
admits at most one selected base. If $b$ is the count of bad
ordered comparisons in the group including the diagonal, the
independent set bound of R §3 gives a good clique of size at least
$g^2/b$. Here one can call an unordered comparison bad on violation
in either direction, at most doubling the bad count. Thus
$g^2\lesssim k^2 b$. Summing gives $\lesssim n^{3+2.6t}$.

In the second part each good comparison contains a blue edge.
Their matched quadruples lie in a sublist of size $\lesssim W/k$.
The R §2 sublist estimate at its $7/9$ exponent bounds the
absolutely irreducible sextic contribution by

$$
 \lesssim n^{3+(205/54)t} k^{-7/9}
 =n^{3+(773/270)t}
$$

up to logarithms, and $773/270<2.9$. Other components and bad
links are harmless. This contradicts the required comparison count.

In particular it is impossible to have a partition of each leaf
into any number of blocks such that the red edges run only
between blocks and the blue edges only inside blocks. Take as
first part the vertices of blocks of size greater than $m/k$.
They use $\lesssim k$ blocks per leaf. Blue edges on the remaining
vertices number at most $nm/k=N_1/k$. The criterion also excludes
more general covers by independent sets on one part, with no
condition on the blue graph there or on the red graph on the
second part.

## A large subset with no large independent sets in either graph

In the two-part criterion one can instead require fractional chromatic
number $\lesssim k$ for the **blue** graph on every leaf of the second
part. Indeed the first-part argument works unchanged on that part
with red and blue interchanged.

Consequently there is a set $C$ of at least $n^{1-\eta-o(1)}$
anchors on which every within-leaf subset of size at least $m/k$
contains a red and a blue edge. To see this, repeatedly remove from
each leaf an independent set in either graph of size at least $m/k$,
placing the removed vertices into a part according to the graph used.
Each leaf has $\lesssim m$ anchors, so each part has at most
$\lesssim k$ independent sets per leaf. Take $C$ to consist of the
remaining vertices. The claimed edge property follows immediately.

If the triangles avoiding $C$ still contributed a fixed positive
fraction of the original energy along a subsequence, apply the
two-part criterion there to obtain the same power contradiction.
Thus the triangles meeting $C$ must contribute $\gg E$ in squared
counts by the elementary square inequality. For them use a fresh
position and motion construction at $D_0=\lceil n^{d_0}\rceil$
with pivot in $C$, as in [the two-colour calculation](cartesian.md).
The full comparison count is $\lesssim n^3$ since all pivots
may be admitted for that estimate. On any $L\ge D_0$ radii the
number of occupied groups is $\lesssim |C| L D_0^3$.
The ordered rank bound or the exceptional radii argument of R §1
therefore bounds the energy of these triangles by

$$
 \lesssim n^3 |C|D_0^3 + n^4 D_0^2.
$$

This includes the cost of the new wall deletions and the first
$D_0$ ranks by the ordinary two-circle bound. The original energy
assumption implies the asserted size bound on $C$.

In particular some residual leaf has at least $m n^{-\eta-o(1)}$
points and independence numbers below $m/k$ in both graphs.
With only the fractional colouring tests one may use any
$k=n^a$ satisfying $2a+t/5<3t-\eta$.

One may require the red and blue graphs to be disjoint by choosing
the distribution on symmetric experiments. Use the same assignment
on the increasing order of each unordered matched pair, reflecting
the horizontal coordinate and reversing the motion in time to give
the opposite order. In oriented lift coordinates the transformation
is $(u,y,\alpha,c)\mapsto(-u,y,-\alpha,c)$, preserving all degree
and chamber bounds and the endpoint tolerances. The old obstructions
are reflected too. Use no specified nodes, or use matching reflected
lists within the indicated budget. Then both directed orders have the
same marginal probabilities for a given unordered pair and the two
graphs are disjoint for $\tau<1/2$.

**A density strengthening.** In fact every subset of a residual leaf
of size at least $m/k$ may be required to have edge density above
$n^{-11t/10}$ in each of the two graphs. Let $a=6t/5$, $b=11t/10$.
Repeatedly remove blocks of exactly $r=\lceil m/k\rceil$ vertices
with density at most $n^{-b}$ in at least one colour and place each
block in the part of its sparse colour. A larger set of low density
also has such a block by averaging over its $r$-subsets.

There are $O(nr)=O(N_1 n^{-a})$ ordered pairs internal to the
removed blocks. At most $O(nr n^{-b})$ are of the designated sparse
colour of their block. For triangles avoiding the residue, choose
the base within one part as before. Split each pivot, radius and
ordered leaf group further by **both** endpoint block indices, at
a cost $\lesssim k^2$ by Cauchy–Schwarz. Within a subgroup a good
comparison must use a sparse-colour pair in one of the two roles.
The other matched pair too must be internal to one block.

Here is a useful version of the sublist bound. Let $U,V$ be ordered
matched pair lists, the first recording the sparse-colour pairs and
the second all within-block pairs. In **each** leaf they have sizes at
most $\lesssim m^2 n^{-a-b}$ and $\lesssim m^2 n^{-a}$ respectively.
This follows from the count of blocks per leaf and the uniform block
size. Apply fresh N motion trees to $U$ and $V$ separately with
the old positions and the R schedule. This is a new incidence bound
on the Cartesian sublist, independent of the experiment defining the
colours. Include also the reverse ordering of the two lists.

With $\delta=n^{-2a-b}$ the total product mass is $\lesssim W\delta$.
Every bound on failed mass in N (6) gains the corresponding density
factor in that plane by the per-leaf bounds just proved. The other
plane contributes at most its full list mass. With R's schedule
the failure factor is $P'/S$ by R §2. The product crossing bound
gains $\delta$ as well, since it is proportional to the product
of the parent masses. Thus the mass for loss $u$ at scale $P'$ is

$$
 \lesssim W\delta\min(2^{-u},P'/S).
$$

Take the geometric mean and put $H=P'2^{-u}$. Pad to
$W\delta (H/S)^{1/2}/H^7$ per label, at least
$W\delta/S^7\gg n^{1.75}$. The usual $\lesssim H^7$ labels
and $\lesssim n/H$ pivots per label give, by N (3) and Hölder,

$$
 \lesssim B_0\delta^{17/18}(H/S)^{5/12}.
$$

The losses sum as before. Thus, including the other components,
the horizontal overlaps, the bad comparisons, and the block
splitting, a bound for the original grouping is

$$
 \lesssim k^2\left(n^{3+t/5}+n^{3+(205/54)t-17(2a+b)/18}\right).
$$

Both exponents are strictly below $3+2.9t$. The second requires

$$
 b>\frac{18}{17}\left(\frac{43}{54}t+\eta\right)+\frac{2}{17}a
 =\frac{278}{255}t .
$$

At the chosen $b$ the saving in the second exponent is $t/108$.
This proves the same size bound on the residue with the asserted
density property, using the fresh construction for triangles
meeting the residue as above.

## A limitation of both tests together

The linear tripartite construction at the end of
[the Cartesian note](cartesian.md) can have high density in both
colours on every large subset. In each part of size $m=s^2$ keep the
forced colours on pairs differing in a single coordinate. Give all
other pairs independent fair colours. For any $r\ge m/k$ with
$k=o(s)$, the forced pairs on an $r$-set number at most $rs=o(r^2)$.
By the Chernoff bound the chance that either density falls below
$1/3$ is at most $2\exp(-c r^2)$ for some absolute $c>0$.
Summing over the three parts and at most $m^r$ sets of each size
gives a probability tending to zero. This preserves the opposite
colours on every link and minimum degree $s$. This calculation
only concerns the abstract graphs and the single-radius pattern.
It provides neither assignments valid across experiments nor
a planar configuration.

## A fixed set of anchors before the experiment is chosen

One can keep the large residual set fixed while varying the experiment,
at the expense of exceptional leaves. Keep $t=10\eta$, and now take

$$
 a=0.3t,\quad b=t,\quad \lambda=2.2t,\quad
 \tau=n^{-\lambda},\quad k=n^a .
$$

For every finite distribution of experiments the density argument
still gives some $C$ of size at least $n^{1-\eta-o(1)}$. Indeed
$2a+\lambda<3t-\eta$, the threshold for $b$ is $251t/255<t$,
and the loss from the averaged triangle deletions remains negligible.
This argument uses the two-block splitting directly, independently
of the earlier criterion for a sparse part. Choose one direction
witnessing each undirected coloured edge. Keep both records in the
case of two colours. Call the resulting object a pattern.

Consider the finite set of all patterns meeting the size and
density requirements, with no reference to a distribution. In
particular require $|C|\ge n^{1-0.105t}$. The loss against a single
experiment is the sum over its pattern's oriented edge records of
one minus the probability of the indicated colour. Against every
finite distribution some pattern has average loss at most
$\lesssim N_1 n^{-2.2t}$ by construction. The same compact minimax
argument as above supplies one law on patterns with that bound
against every experiment.

Let $C_*$ consist of the vertices of inclusion probability at least
$n^{-0.11t}$. Thus $|C_*|\ge n^{1-0.11t}$ for large $n$, by the
expected size bound. Fix any subset $Z$ of $C_*$ in one leaf with
$|Z|\ge m n^{-0.18t}$. The expectation of $Y=|C\cap Z|$ is at
least $|Z| n^{-0.11t}\ge m n^{-0.29t}$. The part where
$Y< m n^{-0.3t}$ contributes negligibly to this expectation.
By Cauchy–Schwarz and the density property, for each colour the
expected number of records on $Z$ is at least

$$
 c |Z|^2 n^{-1.22t}\ge c m^2 n^{-1.58t}
$$

for an absolute $c>0$.

For any one experiment discard leaves where its expected loss
exceeds $m^2 n^{-1.8t}$. There are at most
$\lesssim D^2 n^{-0.4t}$ such leaves, using $N_1=m^2 D^2$.
On each remaining leaf at most $m^2 n^{-1.6t}$ records in
expectation have probability below $1-n^{-0.2t}$ for their
indicated colour in this experiment. Each unordered pair has at
most one record of each colour in a pattern. Thus on every such
$Z$ simultaneously, a fraction at least $n^{-1.23t}$ of unordered
pairs has some direction with red probability at least
$1-n^{-0.2t}$, and the same holds for blue. The set $C_*$ is
fixed before the experiment, only the exceptional leaves may
depend on it. The conclusion is nonvacuous since the exceptional
leaves hold $\lesssim n^{1-0.4t}$ points in total and leaves
below the size threshold hold $\lesssim n^{1-0.18t}$ points.
This is still a necessary condition, not a contradiction.

## Retaining deterministic sets of pairs too

With $t=50\eta\le10^{-6}$ one can also fix two sets of oriented
pairs that have small total losses in **every** experiment and
are each dense in every large subset of every retained leaf.
Use $a=0.15t$, $b=0.98t$, $\lambda=2.6t$. Then
$2a+\lambda<3t-\eta$, and

$$
 \frac{18}{17}\left(\frac{43}{54}t+\eta\right)+\frac{2}{17}a < b.
$$

As above take a minimax law on patterns with
$|C|\ge n^{1-0.025t}$, total expected loss $\lesssim N_1n^{-2.6t}$,
and retain vertices of inclusion probability at least $n^{-0.03t}$.
There are at least $\tfrac12 n^{1-0.025t}$ such vertices.
On every within-leaf subset $Z$ of these vertices with
$|Z|\ge m n^{-0.10t}$, the expected intersection has size at
least $m n^{-0.13t}$. The second moment argument now gives expected
record count at least $c |Z|^2 n^{-1.04t}$ for each colour.

For each colour retain the oriented pairs of inclusion probability
at least $n^{-1.05t}$ whose endpoints were retained. On each $Z$
the omitted records inside $Z$ contribute at most
$|Z|^2 n^{-1.05t}$ in expectation. Thus the retained pairs of
each colour number at least $c'|Z|^2 n^{-1.04t}$ there. For
every experiment the sum of their unweighted losses is
$\lesssim N_1 n^{-1.55t}$ since the inclusion probabilities
lower-bound the weights in the expected loss.

To enforce disjointness even after forgetting orientations, use
one symmetric experiment as a reference. A pair of both colours
incurs loss at least one, since the two orders give the same
probabilities. Remove both colours on these pairs. Discard leaves
losing more than $m^2 n^{-1.25t}$ records, costing
$\lesssim D^2n^{-0.30t}$ leaves and $\lesssim n^{1-0.30t}$
vertices. Every retained $Z$ still has the asserted count up
to a constant, since $|Z|^2n^{-1.04t}\ge m^2n^{-1.24t}$.

The leaves below the size threshold have negligible total
population. Cauchy–Schwarz over the remaining leaves gives at
least $N_1 n^{-1.09t-o(1)}$ pairs in each colour. Thus the
average loss in either set of pairs in any experiment is at most
$n^{-0.46t+o(1)}$. If both orientations of one colour were kept,
retain one arbitrarily, losing at most a factor two. Obtaining
a single experiment that violates even one such average would
suffice for a power improvement. The calculation does not give
that experiment.
