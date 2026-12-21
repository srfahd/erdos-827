# Distinct circumradii on arbitrary separated trees

**Fahd Afwallah · 21 December 2026 · Research note for review**

Let $P$ consist of $n$ planar points with no three collinear and
no four concyclic. Let $\alpha(P)$ be the largest size of a subset
with all triangle circumradii different. Determining the least
$n_k$ forcing $\alpha(P)\ge k$ is [Erdős 827](https://erdosproblemaday.com/problem/827).
The general question remains open.

**Theorem.** Fix $C\ge1$. There are $r_*,\xi>0$ depending
only on $C$ such that the following holds
for large $n$. Suppose the points are indexed by the leaves of a
finite rooted tree. Give each
internal node $t$ a scale $\rho_t>0$, with
$\rho_s\le r_*\rho_t$ for each internal child $s$ of $t$.
For any two leaves with lowest common ancestor $t$ assume

$$
 \rho_t/C\le |p-p'|\le C\rho_t .
$$

Then $\alpha(P)\ge n^{212/1025+\xi}$.

Different nodes at the same depth need not have comparable
scales. The leaves can have different depths, and even a split
with one child containing all but one of the leaves below the
node is allowed. No direction or angle hypothesis is needed.
We still require uniform distance comparisons and strong
contraction. These imply a branching bound. At each split,
one representative per child gives points at mutual distances
at least $\rho_t/C$ in a disk of radius $C\rho_t$. Packing
open disks of radius $\rho_t/(2C)$ bounds the number of
children by $B=\lceil(2C^2+1)^2\rceil$.

This note supplies the changes to H, [the proof with common
scales](https://github.com/srfahd/erdos-827/blob/c02f74e2e052bfe023dbeb242655506f273d51cc/hierarchy.md), using F, [one dispersed group](https://github.com/srfahd/erdos-827/blob/c02f74e2e052bfe023dbeb242655506f273d51cc/single.md),
and S, [common distance scales](https://github.com/srfahd/erdos-827/blob/c02f74e2e052bfe023dbeb242655506f273d51cc/sync.md). We use T for
[three nonlinear projections](https://github.com/srfahd/erdos-827/blob/c02f74e2e052bfe023dbeb242655506f273d51cc/transverse.md) and A for
[one separated coordinate](https://github.com/srfahd/erdos-827/blob/c02f74e2e052bfe023dbeb242655506f273d51cc/notes/axis.md). Section references
with these letters refer to the linked proofs. We retain the
notation of H except for the choice of resolutions.

## 1. Two local changes

Suppress nodes with one occupied child whenever restricting a
tree. This preserves the scale hypothesis. A word now means
a leaf in a tree of the stated kind, possibly a stopping node
in a larger tree.

### Four-variable count

In the first lemma of A allow the horizontal coordinates $U$
for distinct words to obey the stated tree distance bounds with
individual scales $\rho_t$. Use a lower bound $\Delta_0>0$
on all split scales. For repeated words assume
$|V-V'|\ge\Delta_0$ and $|U-U'|\le\sigma |V-V'|/10$.
The conclusion $L\gg |H'|^{1/2+\eta}$ for a set $H'$ with
the same hypotheses on the three functions and on interval
width $w\le\zeta\sigma^2\Delta_0$ holds with the same
$\eta$ as in T (2).

Indeed the simple rounded graph, its error estimate T (3)
and the two neighborhood comparisons in A use only separation
of distinct points by $\Delta_0/C$ and exclusion of repeated
words from a row or column. The latter follows since the
horizontal difference in a row or column is at least $\sigma/2$
times the point distance. Each neighborhood is thus a tree
with scales multiplied by one fixed positive factor.

For T (4) induct on the sum of remaining heights in the four
current trees. A singleton stays fixed. Sort just the available
next split magnitudes, including the neighborhood multipliers,
in decreasing order. Take the initial block down to the first
ratio exceeding $J$, or all available splits if there is no
such ratio. Let $W$ be the least magnitude in the block. Each
inactive variable has remaining diameter $O(W/J)$ and each
active child has diameter $O(r_* J^3 W)$. Signed representatives
within any active alphabet have gaps $\gg W$. The signed sums
for choices with a counted completion lie in an interval of
length

$$
 O((J^{-1}+r_*J^3+\zeta J^3)W)
$$

by the error estimate T (3). As in T §2 choose $J$ large and
then $r_*,\zeta$ small so the interval is shorter than one
fourth of the minimum gap. Any three coordinates determine
the fourth. On a subproduct with all triple projections full,
the sum of any three coordinate ranges is at most the fourth
plus the interval length. Adding forces every range to vanish.
This gives T (1) with probabilities proportional to child leaf
counts. Each child tuple decreases the induction parameter,
and the all-singleton case has at most one completion. This
proves T (4), so the rectangle sum and conclusion follow unchanged.

### A frame on a shell

In the projective ratio argument of A use $M$ distinct occupied
words with arbitrary positive weights. We may retain a fraction
at least $M^{-\epsilon_0}/2$ of the total weight, for any fixed
$\epsilon_0>0$ with $r_*$ sufficiently small in terms of
$B,C,\epsilon_0$. To see this let $m_t$ count distinct words
under $t$, independently of their weights. Charge an edge from
$t$ to $s$ the cost $\log(m_t/m_s)$. The cost along each path
is $\log M$.

For a uniform frame, a node fails its cross product tests at
threshold $2\lambda$ with probability at most
$2\lambda\binom B2$ as in A. For each word the expected cost
of edges from failing nodes is at most this probability bound
times $\log M$. Choose $\lambda$ small enough that
$4\lambda+2\lambda\binom B2/\epsilon_0<1/2$. By Markov
and the two other tests in A, some frame has at least half the
weight passing both those tests and paying at most
$\epsilon_0\log M$ at failures. For $M=1$ the cost condition is
automatic. Use a finite net as in A, pruning at the original
failures. Independently at each failing node keep only one child,
choosing $s$ with probability $m_s/m_t$. Each qualifying word
survives with probability at least $M^{-\epsilon_0}$. Take an
outcome attaining the expectation or better. The determinant
and inverse bounds of A are local at each split and remain
valid with its own scale, since each child diameter is at most
$C r_*$ times that scale.

## 2. Selecting scales and a common large set

Choose $\eta$ from T (2) using only $B$, then
$\epsilon_0=\eta/100$, then the frame cutoff and horizontal
comparison constant in §1. Finally take $\zeta,r_*$ as in
the first local lemma, with $r_*$ also small enough to preserve projected gaps
when restoring the other points in each word as in §4. If the
theorem fails, take a near-extremal sequence
$\alpha(P)\le n^{212/1025+o(1)}$. As in H a large set has size
$n^{1-o(1)}$ for labels and $n^{3-o(1)}$ for triangles. We can
pass to subsequences throughout. Use F Theorem 2 and rescale once so that its large set has diameter
one and lies in the unit ball. Write $d_v$ for the least radius
about a given point containing $\lceil n^{1-v}\rceil$ labels of
the **original** set in these units. On all further restrictions
we have, for every fixed $0<v,c<1$, some fixed $0<u<v$ with

$$
 d_u(x)\ge d_v(x)^c
$$

eventually at every retained label. This inequality persists when
$u$ is decreased.

On any current large set, for any fixed $0<a\le10^{-6}$ we may
restrict to a further large subset and find

$$
 0<T\le n^{-a/10},\qquad d_a\le T,\qquad d_{a/F_*}\ge T^{G(a)},
 \qquad F_*=10^{16},\quad G(a)=2\cdot10^9/a.                    \qquad (1)
$$

To prove this, let $N,D'$ be the current size and diameter.
The current set is near-extremal relative to $N$. Apply
[common distance scales](https://github.com/srfahd/erdos-827/blob/c02f74e2e052bfe023dbeb242655506f273d51cc/sync.md) to it at $w=a/2$,
$u=w/10^{14}$ and $K=10^7$. Returning to our fixed units,
the current quantiles $\tilde d$, computed with $N$ labels, obey

$$
 \tilde d_w\le V=D'N^{10} R,\qquad
 \tilde d_u\ge D'N^{10} R^K\ge n^{-10(K-1)}V^K
$$

on its large output. Put $T=\min(V,n^{-a/10})$, so that
$n^{-10(K-1)}V^K\ge T^{G(a)}$. The bound $d_a\le V$
follows from $N^{1-w}>n^{1-a}$. In the unit ball a square
mesh of diameter $n^{-a/10}$ shows that only
$O(n^{1-a+a/5})$ retained labels can have $d_a>n^{-a/10}$.
For each center with $d_{a/F_*}<T^{G(a)}$ the open disk of
radius $T^{G(a)}$ contains at least $n^{1-a/F_*}$ original labels
and fewer than $\lceil N^{1-u}\rceil$ current ones. Group
these centers in a square mesh of side $T^{G(a)}/3$.
Each occupied square contains fewer than $\lceil N^{1-u}\rceil$
centers and its enlargement by a constant factor contains
at least $n^{1-a/F_*}$ original labels. By bounded overlap
the total is $O(n^{1+a/F_*-u})$, negligible by a fixed power.
Removing these two exceptions proves (1).

Run the following choice twice. At the start we have fixed
$0<e<a\le10^{-6}$ and $L\ge1$, with $T_0$ bounded above by a
fixed negative power of $n$ and

$$
 d_a\le T_0,\qquad d_e\ge T_0^L.
$$

First take $a_1=10^{-6}$ and use (1) with
$T_{0,1}=T$, $e=a_1/F_*$, $L=G(a_1)$. Choose $0<b<e$ with
$d_b\ge T_0^{1/20}$ by the one-group result. Put
$\mu=\eta b/10^4$, $J=\lceil 10/\mu\rceil$.
Again by that result take a fixed $0<q<\mu/100$ small enough
that $d_q\ge T_0^{1/(100J)}$. Apply (1) at $q$ and denote the
resulting scale by $Q_0$. Put $\theta=Q_0^{1/10^6}$.
Since $d_{q/F_*}\ge Q_0^{G(q)}$, a final use of the one-group
result gives $0<s<q/F_*$ with $d_s\ge\theta$. Decrease $s$
so $\theta\le n^{-s}$. In particular

$$
 T_0^{1/(100J)}\le d_q\le Q_0=\theta^{10^6}
 \le\theta^{10^5},\qquad d_s\ge\theta.
$$

For round two take $a_2=q_1$, $T_{0,2}=\theta_1$,
$e=q_1/F_*$, $L=10^6G(q_1)$. Its starting bounds follow
from round one. Take $b_2<s_1$ as well to ensure $s_2<s_1$.
All the inequalities of both rounds hold on the final large set.

## 3. Partitions and sampling

Replace a prefix at resolution $r$ by the stopping node on
the path of the label, taking the first internal node with
$\rho_t\le r$, or the leaf if none occurs. These partitions
are nested and have diameter at most $Cr$ per cell. Distinct
cells have separation at least $r/C$. In each round there are
$O_C(n^v)$ occupied cells for $(v,r)=(a,T_0),(q,Q_0)$.
Indeed take one retained center per occupied cell. The closed
disks of radius $r$ about them have bounded overlap and contain
at least $n^{1-v}$ original labels each. At each intermediate
resolution $T_0^{2/5}\le r\le T_0^{1/10}$ each occupied cell
has fewer than $\lceil n^{1-b}\rceil$ labels, since
$Cr<T_0^{1/20}\le d_b$ eventually.

Take the $J$ disjoint triples of resolutions in H §3 in each
round, with exponents $1/10+l/(20J)$, $1\le l\le3J$.
Each consecutive ratio of finer to coarser is at most
$\theta^{10^5}$. Before any samples or greedy graph classes,
regularize the current large set on the stopping partitions
for **both** lists of intermediate resolutions. Process all
these levels in decreasing order of fineness, each time
keeping a dyadic class of populations of greatest total mass.
Every processed cell is subsequently kept whole or removed
relative to the stage at which it was processed. This costs
only a fixed power of $\log n$. Write $P_0$ for the resulting
large set. If $M(r)$ counts occupied stopping cells on $P_0$,
then at the listed intermediate resolutions

$$
 n^{b-o(1)}\le M(r)\ll_C n^a,\qquad
 \max_{\text{cell}}|\text{cell}\cap P_0|\le 2n/M(r).
$$

Apply H §2 to $P_0$ with the two sets of parameters.
The area cutoff follows since for each round only
$O(n^{3-s})$ triples contain a pair closer than $\theta$,
by $d_s\ge\theta$ and the open disk count. The other
triples have lifted area $\gg\theta^3$, so the random
rotation estimate follows from $\theta^2\le n^{-2s}$.
All graph fitting, strip estimates and class omissions therefore
apply on $P_0$. Always use the original $n$ in exponents,
in the greedy class size, and in the circumdisk theorem.
The sample property of [the dense sample argument](https://github.com/srfahd/erdos-827/blob/c02f74e2e052bfe023dbeb242655506f273d51cc/boxes.md)
§1 holds on every large restriction. In Case II choose the
sample on $P_0$ before the slow diagonal choice of $h$.
The error on the two earlier graphs is still
$\theta_1=T_{0,2}$.

In Case I use stopping cells at $T_0,Q_0$ with dyadic height
bins in the first chart as in H §3, replacing $R(a),R(q)$
by $T_0,Q_0$ respectively. The vertical rank argument there
uses just the $O_C(n^v)$ count, diameter $O_C(r)$ and
$r^{1/2}\ll\theta^{10}$ at the two scales $(v,r)$ above.
It thus gives a large restriction with at most $n^{10v}$
combined cells for both $v$. Add the dyadic height intervals
of H §3 at the intermediate resolutions. The combined
partition at $T_0$ refines all these, which in turn refine
the one at $Q_0$, since
$T_0^{1/2}\ll r\ll Q_0^{1/2}$ with ratios tending to zero.
Use one common dyadic grid. Regularize the intermediate
combined partitions and the coarse one at $Q_0$ again from
finest to coarsest before choosing the sample. In this case
redefine $M(r)$ to count the occupied intermediate combined
cells on this last large set. The population bound
$2n/M(r)$ remains valid, as does the lower bound on $M(r)$
by the original stopping cell cap. Its upper bound becomes
$n^{10a}$.

In Case II keep $M(r)$ on all of $P_0$, even after choosing
the two earlier classes. Each individual class or test
subset occupies at most that many cells with the same upper
population bound. The chart diameter within a class is $O(r)$
since its graph has bounded slope and error at most $T_0$.
In either case there are $O(n^{10q})$ coarse cells per role
at $Q_0$ with chart diameters $O(Q_0^{1/2})\ll\theta^{50000}$.
As in H §3 nesting gives a triple $r_0>r_1>r_2$ with
$M(r_2)/M(r_0)\le n^\mu$. On a subsequence

$$
 M(r_2)=n^{m+o(1)},\qquad b\le m\le 10a.
$$

No estimate on the depths of the stopping nodes is needed.

## 4. Marked intersections and the final disk test

Apply H §4 unchanged. Its transversality count uses only the
coarse chart diameter, the area cutoff and the two slab or
graph estimates in H §2. Keep all six orders in Case I and both
orders of the earlier labels in Case II. If H (3) fails for
three eligible transverse normals, select one point per occupied
$r_0$ cell of their marked intersection, keeping one parity of
the height bins in Case I. By §3 this gives at least

$$
 n^{m-\eta m/2-\mu-o(1)}
$$

points. Use the stopping nodes at $r_1$ as words. Distinct
points in a word come from the same $r_0$ stopping node,
hence from different height bins separated by at least $r_0$
in Case I. In Case II each word occurs at most once.
The number of occupied words is at most $M(r_2)$ in either
case by refinement.

The shell and linear map $F_0$ of H §5 have the same bounds
since the planar diameter of the coarse cell is $O_C(Q_0)$.
Apply the second local change in §1 with $\epsilon_0=\eta/100$, one representative
per word and weights equal to the numbers selected in the word.
Keep all selected points in the surviving words. At a split
node $t$ of distinct words, the projected horizontal gap
between their representatives is comparable to $\rho_t/D_0$,
where $D_0\gg\theta^5$ is the shell scale in H §5. This
comparison persists on restoring all selected points. Indeed
both words lie in separate children of $t$, each of diameter
at most $Cr_*\rho_t$. The lifts on the shell vary by
$O_C(r_*\rho_t/D_0)$ within either child restricted to the
shell. The denominator is bounded below throughout the
coarse cell by its diameter and the frame choice. Taking
$r_*$ small enough in terms of just $B,C$ preserves the
lower bound. Within a word the lift changes by
$O_C(r_1/D_0)$, so as in H §5 the horizontal variation is
$O(r_1\theta^{-5})$ and the vertical separation is
$\gg r_0$ for distinct selected points. In particular with
$\sigma=\theta^{200}$ the horizontal variation is less than
$\sigma/10$ times each actual vertical gap.

Each splitting scale $\rho_t/D_0$ exceeds a fixed positive
multiple of $r_1$, since $\rho_t>r_1$ and $D_0=O(1)$.
Take $\Delta_0$ to be a sufficiently small fixed multiple
of $r_1$, also if there is just one word. The first local
change in §1 now applies to the three normalized angles
of H §5. The derivative and image length bounds there
use the same chart estimates and
$r_2\theta^{-70}=o(\sigma^2 r_1)$, with no depth dependence.
The number of retained points is at least

$$
 \tfrac12 n^{m-\eta m/2-\mu-o(1)} M(r_2)^{-\epsilon_0}
 \ge n^{m(1-0.6\eta)}
$$

for large $n$, since $\mu\le\eta m/10^4$. Thus the projection
bound contradicts the marked images as in H §5, proving H (3).

Finally H §6 uses only the coarse cell count, $10q<\eta m/2$,
H (3), the prescribed pivot and ordering rules and the
$r_2$ diameter and count on the test set. In its expectation
one can take $x$ uniform over all original labels with empty
marked sets for unused labels. In particular the resulting
large sample $\mathcal V$ gives disk distance at most
$n^{-m(1/2+\eta/4)+o(1)}$ within each of at most $n^{m+o(1)}$
terminal test cells, each triangle touching the test set.
The [circumdisk bound](https://github.com/srfahd/erdos-827/blob/c02f74e2e052bfe023dbeb242655506f273d51cc/disks.md) with $t=n^{m(1/2+\eta/8)}$
and $\epsilon=\eta/8$ contradicts the dense sample property
exactly as there, since $(1/2+\eta/8)(2-\epsilon)>1$.
This proves the theorem.

The script `experiments/asynchronous.py` checks the scale exponents,
the cost of choosing children and the four-variable induction on
small unequal trees. These finite checks are independent of
the asymptotic proof.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed and
wrote these arguments at Fahd Afwallah's request. They await
external review.
