# A single motion experiment with two hereditarily dense colours

This is a barrier to using the two colours of **one** symmetric
experiment in isolation. It models the actual motions, chamber
capacities, late heavy nodes and extra failures, including planar
separation. It also permits the abstract tripartite links. It does
not model the exact circumradius equalities, rich sextics or the
quantifier over **every** experiment in the minimax statement.

Use the notation of the [minimax calculation](minimax.md) with $t=10\eta$,
$0<\eta\le10^{-7}$, $k=n^{0.3t}$, $K=\lceil n^{1/2000}\rceil$,
and $m=n/D^2$. Write $Q=P_J\asymp S$ and set $L=\lceil n^{0.75t}\rceil$.
Here $S/1024<Q\le S$ so $L=o(K)$ and $K^2=o(Q)$.
To respect the literal degree of each position partition, set
$g_i=k_i/2$, $H_p=\prod_{i\le p}g_i=P_p/2^p$ and $H=H_J$.
For the slope and clock subdivisions put $F_p=P_p$ for $p<J$
and $F_J=F=Q/2$. In particular $F_0=1$, $F_p/F_{p-1}$ is either
$k_p$ or $k_p/2$, and $K^2=o(F)$.
As $J=O(\log\log n)$, the loss $Q/H$ is polylogarithmic.

## Position grid and colours

Use ordinary rectangular grids with $g_i$ subdivisions along each
axis at step $i$, and $F^2$ subdivisions per axis in the final
local grids. The respective degrees $2(g_i-1)$ and $2(F^2-1)$
are at most $k_i$ and $D/Q$, respectively, for large $n$.
The last grid has $F^2\asymp D/Q$ subdivisions per axis, giving
the required local population bound. Zero cuts mean the partition
polynomial is constant.
There are $H^2$ depth-$J$ parents and $H^2F^4$ leaves. Put
$M=\lfloor n/(H^2F^4)\rfloor$ points in each leaf, distributing
any remainder one extra point per leaf. In each parent use labels
$(i,j)\in[F]^2$ for the final columns, in lexicographic order.
Take the points inside a fixed bounding rectangle, even for the
outer unbounded cells. Note $m/2\le M\lesssim m$, allowing
polylogarithmic factors in the upper bound.

Inside a leaf, choose a large positive slope $A$ as specified below.
In the coordinates $(u,v)=(u,y-Au)$ put roughly equal numbers in
$L\times L$ microcells, indexed by $(a,b)\in[L]^2$. The
horizontal order is lexicographic in $(a,-b)$, with any tie breaking
inside a microcell. The $v$ order is lexicographic in $(b,a)$,
breaking ties in the **reverse** of the horizontal order. Declare
an edge red when $(u-u')(v-v')>0$, blue otherwise.
This test is of bounded semialgebraic complexity within each leaf.
All pairs in one microcolumn $a$ are blue, and all pairs in one
microrow $b$ with different $a$ are red. In particular every vertex
has $\gg M/L$ neighbours of each colour.

Every subset of size at least $m/k$ has density $\gg 1/L$
in both colours, by the following direct argument. For a blue-free
set of microcells there can be no strict discordant pair, and for
a red-free set there can be no strict concordant pair. Either type
of family has size at most $2L-1$, by reflecting one axis if
necessary and observing that it is a chain in the product order.
For either colour, put a graph on the microcells by using only the
strict comparisons in both coordinates that imply that colour.
Its independence number is at most $2L-1$. Sample a microcell with
probability proportional to its population in the subset. Two
independent samples either coincide or span an edge with probability
at least $1/(2L-1)$ by weighted Turán (or apply ordinary Turán to
the blowup with each occupied cell made a clique). The coincidence
probability is at most $\lceil(M+1)/L^2\rceil k/m$.
Since $M/m\lesssim 1$, $k/L=n^{-0.45t+o(1)}$ and $L^2=o(M)$,
the latter bound is less than $1/(4L)$ for large $n$.
Thus each colour has density $\gg1/L>n^{-t}$ for large $n$.

## Real motions with freedom to choose a clock band

Choose $F$ successive disjoint slope intervals $I_i$ in the positive
half-line. Inside each $I_i$ put $K$ consecutive disjoint subintervals
$I_{i,h}$, each with a chosen interior scale $A=A_{i,h}$. Make
each subinterval so wide that it contains
$[A/4,10000(M+1)A]$ in its interior. This needs only a finite
geometric progression. Divide the indices $j$ into $K$ nearly equal
consecutive groups, and cycle $h=h(j)$ through $[K]$ within
each group. Use slope $A_{i,h(j)}$
for column $(i,j)$ in every parent. The initial scale can be made
arbitrarily large. Also divide $(1,2)$ into $F$ open clock bands
$J_j$ with only the cut points missing.

Choose horizontal coordinates in an interval of length $1/(100A^2)$
strictly inside the final column, spaced at least
$1/(300(M+1)A^2)$ apart in the indicated order, separated into
the $L$ consecutive microcolumns by $L-1$ vertical lines common to
all rows of this column within the parent. This is possible by giving
each microcolumn equal width and using the nearly equal populations.
Use a sufficiently small vertical spread in $v$, and translate
the pattern vertically into the intended leaf. Then
every increasing pair has secant slope $s\in[0.99A,1.01A]$ and
mean clock $C=1/\Delta u\in[100A^2,300(M+1)A^2]$.
Take a generic perturbation preserving all strict conditions, giving
general position, distinct abscissae and algebraically independent
copies as close as needed in the nested construction.

For **any** $r\in(1,2)$ such a pair has a continuously differentiable
motion with slope $\alpha\in I_{i,h}$ and clock $c=r\alpha^2$ at
all times. Indeed choose a continuous slope on its horizontal interval
with mean $s$ and second moment $C/r$. For the lower extreme use
the constant $s$. For the upper extreme use a two-valued function
with values $A/4,10000(M+1)A$ and the same mean. Its second moment
is $s^2+(s-A/4)(10000(M+1)A-s)>C/r$. Smooth the jump by linear
interpolation on a sufficiently short symmetric interval, preserving
the mean and the strict inequality. Convex interpolation with the
constant then gives the required moment. Integrating the slope
gives the exact endpoints, and the positive clock integrates to
one. Both coordinates are monotone, so the path stays inside its
leaf rectangle.

## A balanced assignment

At each original motion step $p$, take the grid walls for the
next position subdivision, the $F_p/F_{p-1}$-fold subdivision of
the ordered slope intervals, and the same number of subdivisions of
the clock bands by the walls $c-r\alpha^2=0$. Here the subdivision
of the ordered intervals refers to grouping successive indices by
their prefixes. Each local polynomial has degree $O(k_p)$. A motion history records a position prefix, slope
index prefix and clock band prefix. The corresponding sectors are
connected, as seen in the coordinates $(u,y,\alpha,c/\alpha^2)$
on $\alpha>0$. Include exterior boundaries if needed.

In column $(i,j)$ assign all red edges to slope index $i$ and
clock band $J_j$. Split each blue edge uniformly among all
$J_{j'}$ with $j'\ne j$ using the same $i$. The preceding motions
witness all these assignments through the entire tree. At depth
$p$ a specified position prefix contains $H^2/H_p^2$ parents at
depth $J$. Inside each parent the slope prefix retains $F/F_p$
values of $i$, with $F^2$ rows. For each fixed $i$ and row the
clock prefix retains weight $\asymp (F/F_p) M^2$, just by the
red column contributions and the uniform blue rule. Indeed each
colour occupies a constant fraction of a whole leaf by comparing
points in opposite quadrants of its microgrid. Thus mass per
occupied history is $\asymp H^2F^4M^2/(H_p^2F_p^2)$, and local child
capacity is $O(1/k_p^4)$ times parent mass. Position compatibility
is automatic. Use the reflected experiment in the opposite order.

At a depth-$J$ history with position parent and labels $(i,j')$,
put the $L-1$ vertical cuts separating the microcolumns of column
$(i,j')$ into the extra motion polynomial. Every red pair there
is now genuinely separated, even with sufficiently small endpoint
tolerance. No blue pair there belongs to that column.
Add vertical position cuts separating the $K$ consecutive groups
of $j$ within the fixed $i$ of the history and horizontal cuts
dividing the rows into $K$ nearly equal groups.
Also add the $K$ slope subintervals inside $I_i$ and $K$ clock
subbands inside $J_{j'}$, splitting blue weights uniformly over
the latter. The degree is $O(K+L)=O(K)$ and all blue motions
exist as above. The vertical cuts alone certify every failure.
These cuts are also an allowed planar obstruction in the projection
construction, since they are position-only factors.

Each group and slope subinterval then retains $O(F/K^2)$ original
columns. The row test retains $O(F^2/K)$ rows. Blue assignment
to this history had weight $1/(F-1)$ per blue edge on each eligible
column. Splitting over the $K$ clock subbands gives child weight
$O(F^2 M^2/K^4)$, as required because history weight is
$\asymp F^2 M^2$. Further splitting by the red vertical cuts
can only reduce the child weights.

The failed depth-$J$ history is heavy at both ends of each red
pair by the degree lower bound $\gg M/L$. A blue edge visits
any given late prefix at depth $p$ with probability at most
$2/F_p$. Thus even after specifying $n^{0.04}$ late nodes per
anchor the chance of hitting a heavy or specified node at either
end is $\lesssim n^{0.04+1/2000}/S$, using the usual
$\lesssim n^{0.02}$ heavy-node bound. In particular blue edges
have the high confidence required in the hereditary test.

## Simultaneous abstract tripartite links

Take three leaves and one point per microcell in each. Use the
triples $((a,b),(b,c),(c,a))$ for all $a,b,c\in[L]$.
Any two vertices in distinct parts determine at most one triple.
Each vertex has degree $L$. At every pivot, the varying index in
the other parts changes just the first coordinate in one part and
just the second in the other, giving one red and one blue edge.
Disjoint copies use all but the rounding remainder of each
microcell. This gives degree greater than $n^c$ for any
$c<0.7t$, as required by the tripartite test with
$\lambda=2.2t$.

This construction does not force any such triples to have a
common radius. One may also reassign **all** the edges as for the blue
ones, with uniform choice of $j'\ne j$. The preceding capacity
bounds still hold, and now the extra cuts cause no failures.
Thus this example explicitly fails the universal quantifier.
