# A planar support restriction after a one-sided failure

**Unreviewed research notes.** Outside the submitted proofs.

This observation is partial. It applies to test partitions in the endpoint plane and leaves open the transfer to a general polynomial cutting in eight variables.

Let $F$ and $G$ be nonzero real bivariate polynomials of degrees at most $R$ and $z$, with $2\le z\le R$. Choose any collection of the open connected chambers $C$ of $F\ne0$. Given a parameter $T\ge1$, remove $O(Rz/T)$ of them. On the remaining chambers suppose an ordered point pair $a,c$ is eligible only when its two endpoints lie in the same remaining chamber $C$. Then the number of ordered pairs of chambers of $G\ne0$ containing some eligible pair is

$$
 O(z^2+z^3\sqrt T+z^2 T^{3/2}).
$$

No estimate on the population of any individual chamber is used. In particular with $T=z^{6/5}$ one loses $O(R z^{-1/5})$ old chambers and has $O(z^{19/5})$ possible pairs of test chambers.

## Proof

Write $b_C$ for the number of connected components inside $C$ of $G\ne0$. Then

$$
 \sum_C (b_C-1)\ll Rz.
$$

Indeed remove repeated factors and factors of $G$ shared by $F$. The smooth open arcs of $G=0$ after cutting at singularities, vertical tangencies and intersections with $F=0$ number $O(z^2+Rz)$ by a generic rotation, Bézout and the planar component bound. Each such arc lies in a single chamber of $F\ne0$ and joins at most one pair of components on its two sides, by continuity along the arc. In each chamber this adjacency graph is connected, as can be seen by joining two interior points by a path transverse to the regular boundary and avoiding the finite exceptional points. Thus remove chambers with $b_C>1+T$. Denote by $V$ the test chambers, with $v=|V|\ll z^2$, and draw the simple graph on them in which distinct $i,j$ are adjacent if some remaining $C$ meets both. Choose one such $C$ for each edge. Write $e$ for the number of edges, $e_C$ for the number using $C$ and $d_i$ for the degrees. Then $e_C\le(1+T)^2$, $d_i\le v$.

Here are details of the drawing. Use the connected open components of the common refinement by $F$ and $G$ as patches. A path within an old chamber can be routed along a tree on its patches using crossings through smooth arcs of $G$ away from $F$, and a path within a test chamber along a tree on its patches using crossings through smooth arcs of $F$ away from $G$. Choose one such spanning tree in each chamber as above, including the patches in removed old chambers for the latter trees. The network on all patches with these adjacencies is planar. For example choose one small transverse crossing per adjacency, then inside each patch join those ports to a single center in a star. This is possible in any connected open plane region by first joining the finitely many ports by a finite embedded tree, then routing the star inside a small disk neighborhood of the tree. Equivalently contract the corresponding connected regions in a triangulation of both zero sets, using one transverse adjacency at a time.

Choose one patch as center in each test chamber. To draw an edge $ij$ assigned to $C$, choose patches in $C\cap i$ and $C\cap j$. Join the centers to those patches along the test trees and the two patches to one another along the old tree. In the planar network fatten each edge into a strip and each patch into a disk. Use parallel lanes in each strip and straight chords in the disks, perturbing for general position. Each of the three legs visits a given patch at most once. The center of a test tree is the graph vertex for that chamber. A pair of legs sharing a disk therefore causes at most an absolute constant number of crossings there. No two test legs need cross. Choose one unused port on the boundary of each patch disk for each join between a test leg and an old leg, so that each join has its own port. The test subnetwork in a chamber is a tree of disks joined by strips. Its regular neighborhood is a disk and the join ports belong to its boundary. Route a fan from the vertex to all join ports without crossings. To ensure that each spoke follows its tree path, work recursively outwards from the root, ordering the lanes entering a child by the boundary order of destinations within its subtree, beginning after the incoming strip. This gives noncrossing chords inside each disk and radial segments at the root. Now draw the old legs along their own strips in any parallel lane order, with their chords inside the same disks. A join can be bent inside its patch in a tiny neighborhood of its port. Old legs belonging to distinct old chambers are disjoint, and the number of old versus old crossings is $O(\sum_C b_C e_C^2)\ll eT^3$. Old versus test crossings cost at most

$$
 O\left(\sum_C e_C b_C\max_i d_i\right)\ll e T v .
$$

Self-intersections and passages through vertices can be removed or avoided by local perturbations. The resulting crossing number is $O(eT^3+eTv)$. For $e>4v$ the crossing lemma gives $e^3/v^2\ll e(T^3+Tv)$, so $e\ll vT^{3/2}+v^{3/2}\sqrt T$. Adding diagonal pairs and orientations proves the claim.

For completeness the crossing inequality used here follows by putting the graph in a drawing with the fewest crossings. Adjacent edges do not cross in such a drawing, by switching their initial pieces up to a crossing and removing loops. Retain vertices independently with probability $p=4v/e$ and use the induced drawing. Dropping one edge per crossing makes it planar, so $p^2e-p^4\operatorname{cr}\le3pv$ by Euler's formula. This gives the stated lower bound.

## Application and limitation

In the nested proof let $S=D^{1/3}$ and $R\asymp S^2$ be the final local degree. At each compatible pair of depth-$J$ position and motion histories choose any test polynomial of degree $z\le R$. Summing the discarded chambers over the $\lesssim S^4$ compatible pairs costs at most

$$
 \lesssim S^4 R z^{-1/5}(n/D^2)^2\asymp N z^{-1/5}
$$

matched-pair mass. Hence even on an obstructed history, and allowing different test polynomials on each compatible pair, the support of a fixed test on the two endpoint positions uses $O(z^{19/5})$ chamber pairs per compatible pair. At the previous late steps one sums over the intervening position descendants as in the one-sided note.

There is also a version per motion history alone. Use the same test for all position nodes at a given motion history. Since the total number of compatible pairs is $\lesssim S^4$, at most $\lesssim S^4 z^{-1/10}$ motion histories have more than $z^{1/10}$ compatible position histories. The whole mass of these heavy histories is $\lesssim Nz^{-1/10}$ by the $\lesssim N/S^4$ bound on the mass of one motion history at depth $J$. Every remaining history now uses $O(z^{39/10})$ test-chamber pairs. A test chosen per history may avoid its finitely many endpoint copies by generic perturbation.

This does not prove a new unrestricted bound. A pivot cutting in the exact eight-dimensional parameter space can have many chambers refining one product of planar test chambers. The argument does not bound that multiplicity.
