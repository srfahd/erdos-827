# Finite recovery in both directions for almost every tie

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $P$ be $n$ real planar points, no three collinear and no
four concyclic. Let $\alpha(P)$ be the largest size of a subset
in which all unordered triangles have distinct circumradii.
Use $E=\sum_R m_R^2$ for the sum of squares of the multiplicities
of the radii of triangles. A tie is an ordered pair of different
triangles with equal radius.

**Theorem.** For sufficiently large $n$, if
$\alpha(P)\le n^{1/4+1/10000}$, there is a family $\mathcal A$
of disjoint-triangle ties with no common side length, satisfying
$$
                   |\mathcal A|\ge E-O(n^{4.748}),\qquad
                   E\gg n^{4.7495}.                          \tag{1}
$$
In each tie choose a pivot $x$ in its first triangle and $y$
in its second. Write $e,f$ for their opposite bases.
Simultaneously for **every** tie in $\mathcal A$ and all
nine choices, the following properties hold.

1. With $x,y$ fixed, at least $n^{2.748}$ distinct base pairs
   $(a b,c d)$ occur opposite $x,y$ among ties in $\mathcal A$.
   Prescribing those bases and requiring the radius equalities
   leaves at most $1296$ possible ordered pairs of pivots.
2. With $e,f$ fixed, at least $n^{0.748}$ distinct pivot pairs
   $(X,Y)$ occur opposite $e,f$ among ties in $\mathcal A$.
   Prescribing those pivot pairs and requiring the radius
   equalities leaves at most $10^8$ possible ordered tuples of
   base endpoints with nonzero unequal squared lengths.

Here the counts allow complex candidates, always using squared
circumradii and nonzero triangle determinants. In either
direction there are $\gg n^{0.748}$ certificates for the
actual unknown tuple, using mutually disjoint sets of 16
prescribed points. Each certificate consists of four ties in
the first direction, eight in the second. It puts the true
tuple on the list of **isolated** solutions of those equations,
of size at most $1296$ or $10^8$ respectively, with joint field
degree at most that bound over its 16 prescribed points.
No numerical radii are prescribed.

In particular the pivots in these certificates can belong to
other ties in the same family. The assertion gives no initial
set of known positions. In contrast with [the rank proof](marked-rank.md),
this conclusion is about finite choices and needs no marking
procedure. It remains consistent with a globally rigid configuration
whose coordinates have high degree.

## 1. Removing ties

The lower bound on $E$ follows from [the sampling argument
in §3](../star-rank.md#3-covering-almost-all-labels) applied to
the entire point set. Its six-point term gives
$E\gg n^{6-5(1/4+1/10000)}$.
Equal triangles contribute only $O(n^3)$. A fixed radius and
vertex allow at most $n$ triangles, since a fixed radius and
two vertices allow at most two triangles by general position.
Hence the pairs meeting at a vertex cost $O(n^4)$.

At most $O(n^3)$ ordered pairs of sides have equal lengths,
since fixing a point and a length gives at most three partners.
For disjoint triangles with such sides, choosing the third
vertex of the first triangle leaves at most two choices
for the third vertex of the second. Discard these $O(n^4)$
ties too, as in [product rigidity §10](../rigidity.md#10-the-cost-of-the-other-ties).

Repeatedly remove every tie using an ordered pivot pair of
positive current degree below $n^{2.748}$, or an ordered base
pair of positive current degree below $n^{0.748}$. Here degree
counts ties realizing the specified positions. Each charged
pair disappears permanently. There are at most $n^2$ pivot
pairs and $n^4$ base pairs, so this costs $O(n^{4.748})$ in
all. A prescribed pivot pair and base pair together determine
the tie. Thus the remaining family $\mathcal A$ meets the
two degree requirements.

## 2. Passing from counts to finite recovery

For a fixed pivot pair apply [the one-mark theorem](one-mark-fiber.md)
since $n^{2.748}\gg n^2$. For a fixed base pair the possible
pivot pairs have each vertex at most twice on each side.
Take $D$ from [the two-mark theorem](two-mark-fiber.md).
Every nonzero plane polynomial of degree at most $D$ has at
most $n^{0.746}$ points of $P$ for sufficiently large $n$.
Indeed [the curve threshold](../curve-threshold.md) on $m$
such points gives $\alpha(P)\ge m^{47/140-o(1)}$, while
$$
             0.746\cdot 47/140 > 1/4+1/10000 .
$$
Thus the two polynomial zero sets in that theorem could
account for at most $4n^{0.746}$ pairs, which is too few.
The two asserted bounds follow. The fixed-degree curve
estimate is important here. The earlier exponent $3/10$
used in the marked groups alone would be insufficient.

## 3. Packing certificates

Fix either tuple and consider the incident ties. We may
forbid up to $c n^{0.748}$ other vertices as prescribed data,
for a sufficiently small absolute $c>0$. For fixed $e,f$ each
forbidden point removes at most four records. For fixed $x,y$
it removes $O(n^2)$ records, since we choose one partner to
complete its own triangle, choose one vertex on the other
side and have at most two choices to complete. At least half
of the required lower bound on records therefore remains.

Work in $d=4$ or $8$ scalar unknowns respectively for pivots
or base endpoints, starting with the entire complex affine
space. Successively impose cleared equations of incident
ties with no repeated prescribed vertex. At any step there are
boundedly many irreducible components of the current zero
set by Bézout. For any positive-dimensional component through
the true tuple, the number of records whose equations vanish
identically on it is at most $O(n^2)$ or $4n^{0.746}$,
respectively. Otherwise the proof of §2 on just those records
would give a finite list, even though the nonvanishings hold
on an open part of the component containing the true tuple.

Thus we can choose a record cutting all such components
simultaneously. This drops their maximum dimension by at
least one, ignoring components away from the tuple.
After at most $d$ steps the tuple is isolated. Pad with
arbitrary further allowed records to $d$ if needed.
At every choice we have also forbidden the points used
earlier in this certificate, at an additional constant cost
in the number of forbidden vertices.

The isolated solutions are at most $6^4$ or $10^8$ by
Bézout. They form a finite set invariant under automorphisms
of $\mathbb C$ over the field of the prescribed positions.
Thus all their coordinates are algebraic over that field and
the joint degree for each solution is at most the corresponding
count. Indeed a transcendental coordinate would have infinitely
many images by extending it to a transcendence basis, and
in characteristic zero all embeddings of a finite extension
extend to automorphisms of $\mathbb C$.

Each certificate uses exactly $4\cdot4=8\cdot2=16$ prescribed
vertices. Repeat with all previously used vertices forbidden,
obtaining the claimed packing.

**Scope.** The exceptional cost in (1) is below the energy
needed at exponent four. Bounding the surviving family remains
necessary. The list statements concern algebraic recovery,
and do not imply nonsingularity of the gradient matrix.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
