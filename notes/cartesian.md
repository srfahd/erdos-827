# A two-colour reduction for matched Cartesian blocks

**Unreviewed research notes.** Outside the submitted proofs.

Exploratory and conditional. This is a refinement of the one-sided
reduction, not an unrestricted improvement. Use the notation of
`notes/diffuse.md` and `nested.md`, with $q=n$, $d=66/205-10^{-5}$,
$D=n^d$, $S=D^{1/3}$, $K=\lceil n^{1/1000}\rceil$, $m=n/D^2$.
All point and motion trees are fixed independently of the radius list,
using separators between every pair of consecutive actual radii.

## Classifying pairs and removing vertices

Use one common motion tree for each orientation of the horizontal axis
in both endpoint roles. For a matched ordered pair $(a,c)$ use the
orientation in which $a$ precedes $c$. The outcomes of a single tree
including its stopped failures sum to weight one. Take the two outcomes
independently when comparing two bases, even if the orientation trees
are identical. A depth $j\le J$ is late if $P_j/S>n^{-1/1000}$.

For a motion node $h$ at a late depth define its degree at $a$ as the
sum of the weights reaching $h$ over all ordered pairs incident with $a$,
including either role. Call $h$ heavy at $a$ if this degree is at least
$m n^{-1/40}$. A single anchor has $\lesssim n^{1/40}$ heavy nodes
over the two orientations and all late depths, since its total degree
per depth is $O(m\log^C n)$.

Colour an outcome of $(a,c)$ red if it visits some late node heavy at
**both** $a$ and $c$, and blue otherwise. This gives a pair of
nonnegative weights summing to one on each directed edge of each leaf.
The colour uses only a single endpoint tree and is independent of the
other tree or the pivot. Appending the extra step at depth $J$ as in
`diffuse.md` does not use any new nodes for the colour test.

Repeatedly remove a vertex of current incident red weight at most
$m n^{-1/100}$, placing it in $A$, or of current incident blue weight at most
$m n^{-1/100}$, placing it in $B$. Each test uses only neighbours still
present in its leaf. Stop when neither removal applies, and denote the
remaining set by $C$. Counting each directed edge at the earlier removed
end gives

$$
 w_{\rm red}(A\times A)+w_{\rm blue}(B\times B)\le n m n^{-1/100}.
$$

Every surviving vertex in $C$ has both incident weights exceeding
$m n^{-1/100}$ within the same leaf of $C$. The construction requires
no relation between the two directed orders.

## Estimate away from the remaining set

For any list of $L$ radii, triangles having at least two vertices in
$A$ or at least two in $B$ together satisfy

$$
 T(L)\lesssim n^2D^{3/2}\sqrt L+O(n^{3-0.05}).
$$

To see this, choose the two same-class vertices as base and group
separately for $A$ and $B$. At most a constant factor is lost in group
counts. The two-circle argument handles $L<D$ directly. Shared endpoints,
smaller components, early failures, large $u$ and two successes at the
extra step cost $\lesssim n^3$ in comparisons as in `diffuse.md`.
Discard triangles with an endpoint on a position wall first.

The minority edges inside each class above account for at most
$\lesssim W n^{-1/100}$ total weight of comparison quadruples.
A blue outcome that fails at a late node, counting also the appended
step, must fail at a node light at one of its two anchors. That anchor
is marked there in the sense of `diffuse.md`. The bound on marks,
including all late depths and orientations, is $\lesssim nK^{10}$.
Thus the total one-plane weight of these failed blue outcomes is at most
$\lesssim nm n^{10/1000-1/40}$. Their product with an arbitrary
opposite assignment costs $\lesssim Wn^{-0.015}$ in total weight.
For both exceptional masses the global sextic incidence estimate (3)
of `nested.md` suffices, with no restriction on the pivots. Indeed
$$
 4/9+(17/18)(4-4d-0.01)<2.997.
$$
One may take the most incident sextics first since each ordered
quadruple has weight at most one. This handles all remaining $A$ cases.

For $B$, it suffices to treat two red outcomes. Each has a witnessing
heavy node. At the earlier witnessing depth $j$, the two ancestor
nodes specify a pivot list of size $\lesssim n^{1+1/200+1/1000}/S$
if the prefix has $u\le (\log_2 n)/200$. Products stopping before
that depth do not arise because both assigned paths reached their
witnesses. Suppress larger $u$ as above. For each base $ab$ in $B$,
choose a heavy node at $a$ and one at $b$ in all possible ways, and
remove triangles with pivot on the specified prefix list. This costs
$$
 \lesssim n^{3+2/40+1/200+1/1000}/S\ll n^{3-0.05}.
$$
The lists are determined by the two ancestor paths and the fixed wall
choices. The $O(J)$ exceptions per original quadruple and pair of
outcomes cost $O(JW)$ on summing their product weights. This finishes
the comparison argument. Cauchy and the original group bound give the
claimed estimate.

Every triangle avoiding $C$ and the discarded position points has two
vertices of the same type by pigeonhole. The deleted triangles contribute
$O(n^{5-0.05}+n^{4+2d})$ to energy by the two-circle rule.

For triangles incident with $C$ take a pivot in $C$ and use a **fresh**
application of the original construction at $D_0=n^{66/205}$, now without
colour restrictions. The full comparison estimate is $\lesssim n^3$
even if all $n$ pivots are admitted. The occupied group count, however,
is $\lesssim |C|LD_0^3$ for $L\ge D_0$. Thus the squared list count
after the new position deletions is $\lesssim n^3 |C| LD_0^3$.
For $L<D_0$ the two-circle estimate $O(|C|n L)$ suffices. The fresh
deletions cost $O(n^4 D_0^2)$ in energy. Applying the rank estimate to
each part and adding via the elementary square inequality gives
$$
 \sum_R m_R^2\lesssim n^{4+3d}+n^{3+198/205}|C|.
$$
Consequently $|C|\lesssim n^{1-3/100000}$ would suffice for the proposed
improvement. More generally the same argument works if the input
vertices can be split into two sets with small *internal* minority
weights as above after deleting this many vertices. No such general
splitting or bound on $|C|$ is established here.

## A combinatorial obstruction to pivot switching alone

In three disjoint parts of size $m=s^2$ each, indexed by pairs in
$[s]^2$, use as triples
$$
 ((i,j),(j,k),(k,i)),\qquad i,j,k\in[s].
$$
Colour pairs differing only in the first coordinate red and those
differing only in the second blue. The other colours can be arbitrary.
At every choice of pivot, any comparison of distinct triples at that
pivot has exactly one red and one blue pair. The hypergraph is linear,
has $m^{3/2}$ triples, and every vertex has degree $\sqrt m$. Thus
linearity, large link degrees and the freedom to exchange the pivot
alone do not force a same-colour comparison. This model asserts no
geometric realization or compatibility with the actual heavy-node tests.

## Audit of the Cartesian calculation

I checked the endpoint exponents in (3) and (4) of `notes/cone.md`
and the grouping argument. They give the displayed table. Applying
(2) on $U\times V$ presupposes $|V|\le q$ and general position
of $V\cup X$ as well. At the original degree exponent $66/205$,
the direct sum across Cartesian leaf pairs loses $n^{429/6970}$
against $n^3$ before epsilon losses.
