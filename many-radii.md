# What a failure at exponent four would force

**Fahd Afwallah · 22 December 2026 · Proposed reduction for [Erdős 827](https://erdosproblems.com/827)**

Write $\alpha(P)$ for the largest size of a subset with all
circumradii different, in a real planar set $P$ of $n$ points
with no three collinear and no four concyclic. We use only the
$b=11/17$ case of the [center sweep](center-sweep.md), including
its comparison bound from [incidences.md §3](incidences.md).
This avoids reliance on the four-mark estimate.

**Theorem.** Suppose along some sequence $n\to\infty$ that
$$
                        \alpha(P)\le n^{1/4+o(1)}.
$$
Choose any $1\le L=n^{o(1)}$ partitions, each into
$B=\lceil n^{11/17}\rceil$ blocks of size at most $Cn/B$
for a fixed constant $C$. The partitions may be chosen after
examining the entire set. For any fixed $0<\delta<7/68$, at
least $n^{3/4-o(1)}$ distinct radii each have a family of at
least $n^{7/4-\delta}$ triangles of that radius satisfying
all the following conditions simultaneously.

1. Every vertex used occurs at least $n^{3/4-\delta}/4$ times
   in the family.
2. At every used vertex $x$, take the unordered pair of blocks
   of the other two vertices of each triangle containing $x$.
   The pairs are all different, separately in **each** partition.
   A repeated block within a pair is allowed.
3. For every triangle, every vertex $x$ in it and every partition,
   either its closed circumdisk or one of the closed half-planes
   bounded by the line through $x$ and its circumcenter splits
   more than $n^{7/68-\delta}$ blocks.

Here a set splits a block when it contains some but not all of
its points. In strictly convex position one can take consecutive
blocks in boundary order. A half-plane then splits at most two
blocks, so every retained disk itself has to split many blocks.

## 1. Why the six-vertex energy must be large

First, every $P$ admits an auxiliary partition into $O(B)$
blocks of size $O(n/B)$ with $O(\sqrt B)$ splits per disk.
Here are details to handle disks through points. For each of the
finitely many traces of closed disks, keep a witness disk realizing
that trace with strict tests, by a small increase of radius. Perturb
the point copies generically preserving all these tests. Apply
polynomial partitioning of degree $O(\sqrt B)$ in the plane with
no copies on the zero set. For the latter version, take successive
polynomial ham sandwich bisections of $2^i$ sign classes with degree
$O(2^{i/2})$ up to $2^i$ comparable to $B$, as in
[shared.md, final construction](shared.md) and
[Guth, §1](https://arxiv.org/pdf/1410.8871). At each step the
evaluation rows on the points of the bisector are independent by
genericity. Indeed any subset up to the dimension of the polynomial
space has independent rows, and a nonzero polynomial cannot vanish
on that many points. Perturb its coefficients to assign the ties
arbitrarily while preserving all strict tests for this bisection,
balancing within one. Multiply the bisectors. Their open chambers
number $O(B)$ by the planar polynomial component bound. Each
chamber has at most $O(n/B)$ copies. The boundary of a witness
disk either lies in the zero set or meets it at $O(\sqrt B)$
points by Bézout. It therefore visits $O(\sqrt B)$ chambers.
Each split chamber must be visited by connectedness. Pull the
partition back to the original points.

Write $m_R$ for the triangle counts and $m_{x,R}$ for the counts
through $x$. The sweep applied to this auxiliary partition gives
$$
     E'=\sum_{x,R}m_{x,R}^2\le n^{3+33/34+o(1)}.
$$
Only the bound on block size and an upper bound on the number of
blocks are needed there. We claim
$$
                       E=\sum_R m_R^2\ge n^{19/4-o(1)}.          \tag{1}
$$
Otherwise pass to a subsequence with $E\le n^{19/4-\eta}$
for some fixed $\eta>0$. Sample at probability $k/n$ with
$k=n^{1/4+\xi}$ and $0<\xi<\min(1/136,\eta/5)$. The expected
conflicts on four, five and six vertices, divided by $k$, total
at most
$$
       O(k^3/n)+O(E'k^4/n^5)+O(E k^5/n^6)=o(1).
$$
Indeed four-point conflicts cost $O(n^3)$ before sampling by the
two-circle rule. Deleting one vertex per conflict contradicts
the assumed size of the largest rainbow subset. This proves (1).

## 2. Removing triangles and extracting families

Return to the $L$ chosen partitions. Call a triangle cheap if
item 3 fails for some pivot and partition. Assign one such pair
of choices to each cheap triangle. For each fixed partition,
pivot and radius, the assigned triangles occupy at most
$O(B n^{7/68-\delta})=O(n^{3/4-\delta})$ block pairs by the
low-depth part of the sweep. The group square sum in §3 of
that proof is at most $n^{3+o(1)}$ per partition. This also
holds for unordered block pairs by adding the two orders at a
cost of at most two. The estimate applies to the assigned
subcollection by monotonicity.
There are $O(L n^{7/4-\delta})$
groups per radius. By Cauchy–Schwarz the cheap triangle counts
$c_R$ therefore satisfy
$$
                     \sum_R c_R^2\le n^{19/4-\delta+o(1)}.
$$

For each remaining radius class take a maximal subfamily satisfying
item 2. Denote its size by $s_R$. Each selected triangle occupies
$3L$ groups indexed by partition, pivot, radius and unordered block
pair. By maximality all $m_R-c_R$ surviving triangles are covered
by those groups. For each radius with $s_R<2 n^{7/4-\delta}$
apply Cauchy–Schwarz on these at most $3L s_R$ groups. Now sum
using the same group square estimate, this time over **all**
pivot and partition choices. We obtain
$$
         \sum_{R:\,s_R<2n^{7/4-\delta}}(m_R-c_R)^2
                  \le n^{19/4-\delta+o(1)}.
$$
By (1) the remaining radii carry at least $n^{19/4-o(1)}$ in
squared counts. Since $m_R=O(n^2)$ they number at least
$n^{3/4-o(1)}$. In each selected family repeatedly remove a used
vertex of degree below $n^{3/4-\delta}/4$ together with all its
triangles. At most $n^{7/4-\delta}/4$ triangles are lost in this
step. Conditions 2 and 3 persist under deletion, proving the theorem.

## 3. Quantitative use and obstruction

If one can choose such partitions so that at most
$n^{3/4-\kappa}$ radii support the stated families, for fixed
$\kappa>0$, then
$$
 E\le n^{19/4-\min(\delta,\kappa)+o(1)},\qquad
 \alpha(P)\ge n^{1/4+\min(1/136,\delta/5,\kappa/5)-o(1)}.
$$
Indeed the exceptional radii cost $O(n^{19/4-\kappa})$ using
$m_R=O(n^2)$, and the proof bounds all other contributions.
The same sampling calculation gives the second assertion.

The [convex construction](convex-obstruction.md) rules out a
uniform $O(n^{3/4})$ bound on the number of block pairs for one
partition at every
individual pivot and radius. Its three prescribed matchings
provide only $O(n)$ triangles. These prescribed incidences alone do not force
families of the above size across many radii. We have no general
estimate excluding these simultaneous families, even allowing a
choice of partitions depending on the set. This is the gap in
using the reduction to settle the unrestricted problem.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments at Fahd Afwallah's request. They await external review.
