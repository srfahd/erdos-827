# A simultaneous geometric restriction on the fixed red graph

**Unreviewed research notes.** Outside the submitted proofs.

This is a consequence of the minimax calculation, not an improved unrestricted exponent. The argument uses the unit duration of a motion at every step. It works even though the motions at different steps need not coincide.

## Statement

Assume the setup at the end of `notes/minimax.md`, with
$t=50\eta\le10^{-6}$ and the corresponding energy lower bound. Keep
the same position construction and schedule as in `pivots.md`. Write
$N_1=m^2D^2$, $B=\lfloor n^{10^{-6}}\rfloor$. One can find at least
$n^{1-0.03t}$ retained anchors, partitioned into their original leaves,
with disjoint red and blue graphs on the matched pairs. For every set
$Z$ of retained anchors within a leaf with $|Z|\ge m n^{-0.10t}$,
each colour occurs on at least $c|Z|^2n^{-1.04t}$ pairs, for an absolute
$c>0$. All conclusions about total losses over every experiment at the
end of that note continue to hold, because only vertices and edges have
been removed.

For the geometric tests only, order each pair increasingly in the original horizontal coordinate. For the loss bounds keep its original record orientation.
For any real polynomial $F$ of degree at most $B$, set
$\Delta F(a,c)=F(c)-F(a)$ on the original positions. Take any two
such polynomials $F,G$ with $\Delta G>0$ on the tested pairs. As an
alternative to $\Delta G$ allow denominator one. The scalar tested is
$\Delta F/\Delta G$ or $\Delta F$.

For **every** such statistic, after the graphs have been chosen, and for
every probability measure $\nu$ on the real line, in every leaf except
at most $D^2n^{-0.0015}$ leaves, the values on all its retained red pairs
are covered by at most $n^{0.006}$ closed intervals whose **open
interiors** have total $\nu$-measure at most $n^{-0.098}$. Degenerate
intervals are allowed. The exceptional leaves can depend on the test and
measure. We can impose up to $n^{0.001}$ such tests simultaneously by
discarding $D^2n^{-0.0005}$ leaves. A stronger, common convex cover of
all tests is given below.

In particular, choosing $G=u$, $F=y$ and the measure
$dz/(\pi(1+z^2))$ gives at most $n^{0.006}$ direction intervals of
total angular width at most $\pi n^{-0.098}$ in a leaf. This uses
angles modulo $\pi$. The same works in any prescribed invertible affine image
by pushing angular measure back to the original directions.
Consequently in every $Z$ as above there is a point with at least
$|Z| n^{-0.0061}$ neighbours in a single sector of opening at most
$\pi n^{-0.098}$. Take a vertex of large red degree, then an interval
and one of its two directed lifts. This is a geometric restriction
even when the red and blue graphs are only known abstractly at the
start. It need not survive a different affine transformation chosen
separately in each leaf.

For $F$ a nonconstant affine function one can also use the empirical
measure on **all** red displacements or on all blue displacements.
Each atom then has mass $O(n^{-0.35})$, since each first point permits
at most two second points by noncollinearity and each graph has at
least $N_1 n^{-1.10t}$ edges by Cauchy and the retained population.
The measure of the union of closed intervals in this case is at most
$2n^{-0.098}$.

## A partition of differences by lift histories

Choose endpoint tolerances and perturbations small enough to preserve
the nonzero signs of
$$
 F(c)-F(a)-z
$$
at the endpoints of every allowed motion for a finite set of tests,
one representative of **every** sign pattern of these expressions on
the finite set of all increasing pairs, for all polynomials $F$ of
degree at most $B$ and constants $z$. This is possible before building
the position tree. There are finitely many sign patterns, and only the
strict entries have to be preserved. In particular no genericity
assumption is needed about the given positions. Shrinking the tolerances
used in the nested proof does not change any asymptotic estimate.
Use a symmetric motion experiment as in `notes/minimax.md`. We can
work just with increasing order.

Put $j$ equal to the first late depth $P_j>S n^{-1/2000}$, $P=P_j$.
For each motion history $h$ at depth $j$, let $V_h$ be the convex hull
of the vectors
$$
 \Phi(c)-\Phi(a), \qquad
 \Phi=(u^i y^l)_{1\le i+l\le B},
$$
for pairs reaching $h$ with positive mass. These vectors use the
original positions. Count only nonempty hulls. There are
$\lesssim P^4$ hulls and each history has mass
$\lesssim N_1/P^4$. Every affine hyperplane in this feature space
strictly crosses at most
$$
 P^3 n^{0.00011}
 \tag{1}
$$
of the hulls, where strict crossing requires points on both open sides.

Indeed choose the representative $(F,z)$ of the sign pattern of that
hyperplane. For a strict crossing there are two pairs with opposite
strict signs. At **each** ancestor step their assigned motions remain
in one common child chamber. The integral with respect to the horizontal
parameter of
$$
 F_u(u,y)+\alpha F_y(u,y)-z c_1
$$
is the endpoint difference minus $z$, since the positive clock $c_1$
integrates to one. The integrand has opposite signs somewhere on the
two paths. Consequently the chamber meets this nonzero polynomial
wall of degree at most $B+1$. The number of such children at step $i$
is $O(k_i^3\min(k_i,B+1))$ by the crossing and chamber bounds in the
nested proof. Multiplying along the tree gives (1). In detail the
first 100 factors beyond $k_i^3$ cost at most $(B+1)^{100}$, and the
remaining product is at most $S/P_{100}$ if the depth exceeds 100.
The recurrence gives $\log_2(S/P_{100})\le(0.9)^{100}\log_2 S+10$,
so the total additional exponent is at most
$0.0001+(0.9)^{100}(22/205)+o(1)<0.00011$. This includes the factors
$C^J$.

## Few histories per leaf on the dense red graph

Take the deterministic red and blue sets in the last section of
`notes/minimax.md`. By symmetry the two orientations have identical
probabilities. Remove red edges whose red probability in this one
experiment is less than $1/2$. This costs
$\lesssim N_1 n^{-1.55t}$ edges. Discard leaves losing more than
$m^2n^{-1.30t}$ red edges, costing $\lesssim D^2 n^{-0.25t}$ leaves.
The hereditary density conclusion is unaltered up to constants, since
$|Z|^2n^{-1.04t}\ge m^2n^{-1.24t}$.

Project each remaining red edge's red outcomes onto the ancestor at
depth $j$. For any late failure both endpoints are in the same leaf
meeting the corresponding planar obstruction. Summing **leaf**
incidences, before multiplying by the population bound in the minimax
argument, gives $\lesssim D^2 K^{10}=O(D^2 n^{0.005}\log^C n)$
possible leaf and late-failure history incidences. Projecting to depth
$j$ cannot increase this total. Discard leaves with more than
$n^{0.006}$ possible depth-$j$ histories at a cost
$\lesssim D^2 n^{-0.001}$ leaves.

Within each remaining leaf discard every leaf-history portion whose
red weight is below $m^2 n^{-0.007}$. This discards at most
$m^2n^{-0.001}$ weight in that leaf. Remove any red edge with no
surviving portion. Its red weight was at least $1/2$, so the cost is
again negligible on all $Z$ under consideration. For clarity all
large portions keep their entire weights, since no removed edge had
weight in a large portion. The leaf deletions remove
$\lesssim n^{1-0.25t}+n^{1-0.001}\log^C n$ vertices out of the
starting $\tfrac12 n^{1-0.025t}$ or more. This leaves the claimed
population.

For every retained leaf $L$ and retained portion $h$ use the convex
hull $V_{L,h}$ on that portion's red pairs. It is contained in $V_h$.
Any one $h$ is retained at most
$\lesssim D^2 n^{0.007}/P^4$ times by its capacity. Thus (1) gives,
uniformly for **all** hyperplanes, at most
$$
 \lesssim D^2 n^{0.007+0.00011}/P
 \le D^2 n^{-0.0996}
 \tag{2}
$$
strictly crossed $V_{L,h}$ for sufficiently large $n$, since
$\log_n P\ge22/205-t/3-0.0005+o(1)$. The hulls themselves are fixed
before the hyperplane. This is the common convex cover promised above.

On each retained portion take the closed interval between the least and
greatest tested values of the original pairs. Its open interior contains
$z$ only when the corresponding feature hyperplane strictly crosses the
portion hull. For a quotient use $\Delta(F-zG)$ and the positivity of
the denominator. Integrating (2) against $\nu$ and applying Markov's
inequality gives at most $D^2n^{-0.0016}$ exceptional leaves, sufficient
for the statement.

## What this does not prove

A degree-$k$ chamber which supports a unit motion on a gap of length
$g$ must meet the slice $c_1=1/g$. For a fixed gap at most $O(k^3)$
chambers can meet this slice, by the three-dimensional chamber count
on the restriction, also allowing the case that the whole slice is on
the wall. Hence arbitrary freedom to vary a clock parameter in a
particular rectangular example does not by itself ensure a balanced
four-dimensional assignment. Nor does (2) control the number of
chambers that may contain the **same** displacement in their convex
hulls along a given leaf. Such control would require a further idea to
force many blue edges into the few histories used by red edges.
