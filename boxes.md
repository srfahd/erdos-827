# A restriction on the scales of near-extremal circumradius sets

**Fahd Afwallah · 21 December 2026 · Research note for review**

For a set $P$ of $n$ planar points in general position (no three
collinear and no four concyclic), let $\alpha(P)$ be the largest size
of a subset whose triangles have pairwise distinct circumradii.
Determining the least $n_k$ forcing $\alpha(P)\ge k$ is
[Erdős 827](https://erdosproblemaday.com/problem/827).
The general question remains open.

Use N for [nested partitions](https://github.com/srfahd/erdos-827/blob/f13b62cee9f8d591469a2d11ce286ac0b5ad98a6/nested.md), S for [shared groups](https://github.com/srfahd/erdos-827/blob/f13b62cee9f8d591469a2d11ce286ac0b5ad98a6/shared.md)
and D for [the circumdisk bound](https://github.com/srfahd/erdos-827/blob/f13b62cee9f8d591469a2d11ce286ac0b5ad98a6/disks.md). Throughout,

$$
 \gamma=212/205,\qquad e=6-\gamma,\qquad \beta=43/205.
$$

Call a sequence with $n\to\infty$ near-extremal if
$\alpha(P)\le n^{\gamma/5+o(1)}$. This refers to the current
estimate N, independently of whether that exponent is optimal.

## 1. Dense samples

On any such sequence, after **any** restriction to
$N_0=n^{1-o(1)}$ points, there exists a collection $\mathcal S$
of $n^{3-o(1)}$ unordered triangles such that every subcollection
$\mathcal V$ of $n^{3-o(1)}$ of them has

$$
 E(\mathcal V)=n^{e+o(1)}, \qquad (1)
$$

where energy sums squared multiplicities over radii. All assertions
hold also along subsequences.

In fact the total energy on the restriction is at least
$n^{e-o(1)}$. Otherwise there would be a fixed power gain by
independent sampling and deletion as in N §7. More explicitly, on
a subsequence of energy $\le n^{e-c}$ sample with expected size
$n^{\gamma/5+\delta}$ for $0<\delta<\min(c/5,1/100)$.
The expected number of conflicts on six labels is smaller by a power
than the expected size. Those on four or five are also negligible by
the $O(N_0^3)$ and $O(N_0^4)$ bounds of N §7. Now choose a dyadic
class of multiplicities $[m,2m)$ carrying energy $n^{e-o(1)}$.
By S (1) any $T$ triangles have energy at most

$$
 n^{e+o(1)}(T/n^3)^\beta .
$$

Thus the chosen class has $n^{3-o(1)}$ triangles, $m=n^{e-3+o(1)}$,
and it uses at most $n^{6-e+o(1)}$ radii. Use this class as
$\mathcal S$. Cauchy gives (1).

We use $d_{\mathcal V}(a,c)$ for the probability that a uniformly
chosen open circumdisk from $\mathcal V$ contains exactly one of
$a,c$. By D (1), for fixed $0<\tau\le1/1000$, $0<\epsilon\le1$,
$t=n^\tau$, the energy of the triangles of $\mathcal V$ touching
a label with at least $n/t^{2-\epsilon}$ points in its closed
$d_{\mathcal V}$-ball of radius $1/t$ is bounded, up to logarithms,
by $n^e t^{-\beta\epsilon/100}$. We can use the original $n$
points as host throughout. In particular **no** $\mathcal V$ as
in (1) can have all its triangles touching such labels.

## 2. Three clusters

Here is a local prohibition, with no tree or nonflatness hypothesis.
In a near-extremal sequence take $\mathcal S$ as above. Suppose
three disjoint groups $X_1,X_2,X_3$ support $n^{3-o(1)}$ triangles
of $\mathcal S$ with one vertex per group. Take centers $c_i\in X_i$,
let $D_0$ be their minimum pairwise distance and assume each
diameter is at most $\delta D_0$ for some $\delta=o(1)$.
Fix an integer $K\ge1$ and $v>0$.

**Proposition.** It is impossible that in **both** groups of
a closest pair of centers, every planar ball of radius
$\delta^K D_0$ contains at most $n^{1-v}$ labels of that group.

We compare the planes of the 27 triangles in a complete product
of three labels from each group. To compare two triangles we
will need a third disjoint reference triangle. All plane estimates
below are relative to the separation of the sampled planes.

### Normalization

Map the complex plane to the unit sphere by a fractional linear
transformation and inverse stereographic projection, sending the
three centers to fixed vertices $e_i$ of a regular triangle on
the equator. For each label use coordinates $(u,z)$, horizontal
and vertical, of the image. Every label of $X_i$ is within
$O(\delta)$ of $e_i$ and for the two closest groups the map
is bi-Lipschitz with distances scaled by $1/D_0$.

Indeed in a coordinate near the image of $c_i$ use the cross ratio

$$
 \frac{(p-c_i)(c_j-c_k)}{(p-c_k)(c_j-c_i)} .
$$

This sends the ordered centers to $0,1,\infty$ in order $i,j,k$.
The remaining map to the sphere is fixed up to finitely many
choices and is bi-Lipschitz near zero. Differences in that
coordinate are comparable to
$|p-p'|\,|c_j-c_k|/(|c_i-c_k||c_i-c_j|)$. The multiplier is
$O(1/D_0)$ and is comparable to $1/D_0$ for either center of
a closest pair, by the triangle inequality.

Write $l(u)=(l_1,l_2,l_3)$ for the affine barycentric coordinates
in the projected equatorial triangle. For each triangle $T$ in
the product the plane through the three images is uniquely

$$
 z=g_T\cdot l(u).
$$

The interpolation matrix is $I+O(\delta)$, so $|g_T|=O(\delta)$.
A circumcircle becomes the intersection with this plane, by the
circle property of fractional linear maps. Its open disk becomes
one of the open caps, since the maps extend to homeomorphisms
of spheres. Thus if the disk separates $a,c$, the two residuals
in the plane equation have product at most zero. We use only
this sign implication. All energies refer to original radii.

## 3. Covering the planes relative to a reference

Use the maximum norm on coefficients. Let $\mathcal T$ be the
sample on the product, and fix any coefficient vector $g$.
For $p\in X_i$ put $h(p)=z_p-g\cdot l(u_p)$. Write
$D_T=|g_T-g|$. At a vertex $p_i$ of $T$, and for any $a\in X_i$,

$$
 |h(p_i)-(g_T-g)_i|\le C\delta D_T,\qquad
 |(g_T-g)\cdot l(u_a)-h(p_i)|\le C\delta D_T .
$$

Here $C$ is an absolute constant which can be enlarged. In
particular, for any $a,c\in X_i$ separated by the disk of $T$,
$h(p_i)$ belongs to the interval between $h(a),h(c)$ enlarged
at both ends by $C\delta D_T$.

**Small populations.** For any fixed $\kappa>0$, all but at
most $n^{3-c(\kappa)}$ triangles of $\mathcal T$ satisfy, for
each $i$,

$$
 \#\{p\in X_i: |h(p)-h(p_i)|\le 4C\delta D_T\}
 \ge n^{1-\kappa}. \qquad (2)
$$

The positive exponent $c(\kappa)$ can be chosen uniformly over
$g$. If false there is a subsequence and a collection
$\mathcal V$ of $n^{3-o(1)}$ failures at one fixed $i$ with
possibly varying $g$. Order $X_i$ by $h$ with arbitrary
tie-breaking. If $a,c$ are $m$ ranks apart, the number of
possible $p_i$ for separating triangles of $\mathcal V$ is at
most $m+1+2n^{1-\kappa}$ for $0<\kappa<1$.
Indeed the vertices between the two ranks are counted directly.
Below the interval, use the lowest possible rank. Its distance
in height to the lower endpoint is at most $C\delta D_T$ for
its own witnessing triangle, so its deficient neighborhood
covers all other candidates below. The upper end works in the
same way. This also covers ties. Larger $\kappa$ follow by
monotonicity.

Each vertex allows at most $n^2$ triangles. For fixed
$0<\tau<\min(10^{-3},\kappa/4)$ take $m=\lfloor n^{1-5\tau/4}\rfloor$.
The disk distance for any pair within $m$ ranks is
$\le n^{-\tau}$ for large $n$. As $|X_i|\ge n^{1-o(1)}$, every
label there has at least $n^{1-3\tau/2}$ neighbors at this
distance. Section 1 with $\epsilon=1/2$ gives the contradiction.

**One step.** For any fixed $\kappa\in(0,1)$, outside
$O(n^{3-c(\kappa)})$ exceptions we can approximate the planes
by a list of $O(n^{4\kappa})$ vectors $g'$ with

$$
 |g_T-g'|\le C_1\delta |g_T-g| . \qquad (3)
$$

To see this take a list in each $X_i$ at rank spacings
$\lfloor n^{1-\kappa}\rfloor$, starting at rank one.
Each interval in (2) meets the corresponding list. For a tuple
of three list values $r_i$ take $g'=g+(r_1,r_2,r_3)$, using
the values of $h$. This costs only $O(n^{3\kappa})$ choices.
It also covers zero discrepancies and arbitrarily many orders
of magnitude of positive discrepancies.

**Iteration.** Starting at any fixed $g$, for each fixed integer
$J\ge1$ and any $\lambda>0$, there is a list of at most
$n^\lambda$ vectors $g'$ such that outside at most $n^{3-c'}$
members of $\mathcal T$,

$$
 |g_T-g'|\le (C_1\delta)^J |g_T-g| \qquad (4)
$$

for some list member. The exponent $c'>0$ is uniform over the
starting vector. Indeed apply induction with $J-1$ and
$\lambda/2$, and choose $\kappa$ for the **first** step so
small that $4\kappa$ is below both $\lambda/2$ and half the
exceptional exponent in that induction statement. Apply the
induction to the entire sample for each first-step vector, and
sum the exceptional bounds. A reduction in $c'$ absorbs constants.
This proves the claim, with the case $J=1$ given by (3).

## 4. A complete product

Draw three labels independently and uniformly with replacement
from each $X_i$, independently across groups. The probability that all 27 triples lie in
$\mathcal T$ is at least $(|\mathcal T|/\prod |X_i|)^{27}=
n^{-o(1)}$. This follows by successively tripling one role,
conditioning on the others and applying Jensen to the cube of
the conditional probability. The chance of any repeated label
within a role is $n^{-1+o(1)}$.

Call triangles adjacent when just one index of the product is
changed. For any adjacent pair, a third triangle using disjoint
**indices** is available. Condition only on its three independent
draws and use its plane as $g$ in (4), with $J=K+1$ and
$0<\lambda<v/4$. The chance either adjacent triangle belongs
to $\mathcal T$ but fails (4) is $O(n^{-c'+o(1)})$.
There are boundedly many choices of indices. No conditioning on
the complete product event is used for these exceptional estimates.

With distinct labels any two different triangles have different
planes, since four original labels cannot be concyclic. Let $D$
be the positive maximum distance between any two of the 27 planes
in coefficient space. Some adjacent pair $T,T'$ has separation
at least $D/3$, by a path of length at most three. For this
pair and its disjoint reference the approximations $g_1,g_2$
given by (4) differ by at least $D/4$, and have errors
$O_K(\delta^{K+1}D)$. Put $b=(g_1-g_2)/|g_1-g_2|$.
The two shared vertices in groups $i,j$ satisfy

$$
 |b\cdot l(u)|\ll_K\delta^{K+1},
 \qquad |z-g_1\cdot l(u)|\ll_K\delta^{K+1} . \qquad (5)
$$

The second estimate uses $D=O(\delta)$. We have
$b_i,b_j=O(\delta)$, so after a possible sign change $b$
tends to the coordinate vector of the third group $k$.
Also $g_1=O(\delta)$.

On either shared group the solution set of (5) has spherical
diameter $O_K(\delta^{K+1})$. Indeed the limiting map on the
sphere has coordinates $l_k(u),z$. Its differential has rank
two at both $e_i,e_j$. The line $l_k=0$ is a chord through
the two distinct vertices and is not tangent to the equator.
In a fixed small smooth chart at either vertex the differentials
are uniformly close to this invertible differential at the center.
Integrating on segments in chart coordinates gives a uniform
lower Lipschitz bound.

At least one shared group is in the closest pair of centers.
Its shared label is now confined to a planar ball of radius
$\delta^K D_0$ for large $n$. Given the reference, the two list
members and roles fix the constraints (5), using implicit
constants depending only on $K$, independently of this label. Disregard list pairs not
satisfying the coefficient restrictions just proved. A union bound
over list pairs costs at most

$$
 n^{2\lambda-v+o(1)}
$$

in probability. Summing over the bounded choices of roles and
combining with the earlier exceptions contradicts the probability
of the complete product. This proves the proposition.

## 5. Consequence for trees

Let $n=B^d$ with $B\ge2$ fixed. Suppose points are labeled by
all words of length $d$ on $B$ symbols, with distances at first
split depth $j$ between $\rho_j/C$ and $C\rho_j$,
$\rho_{j+1}\le r_*\rho_j$, $0<r_*<1$ and $C\ge1$ fixed.
Depth $j$ is the common prefix length starting at zero.
There is no directional assumption. Write $[u]=\lfloor ud\rfloor$,
$R(u)=\rho_{[u]}$ for $0\le u<1$.

**Corollary.** On a near-extremal sequence there is $p=p_n=o(1)$
such that for every $u=u_n\ge p$ tending to zero and every
fixed $0<v<1$,

$$
 \log(R(p)/R(u))=o(\log(R(p)/R(v))). \qquad (6)
$$

Choose $p=o(1)$ slowly enough that triangles with two labels
in one depth $[p]$ node are negligible relative to the sample
in §1 on the full host. This is possible since the count is
$O(n^3 B^{-[p]})$. If (6) fails on a subsequence there is a
constant $c>0$ with

$$
 R(u)/R(p)\le (R(v)/R(p))^c .
$$

Group the remaining sample by products of depth $[u]$ nodes.
There are $n^{o(1)}$ products, so one supports $n^{3-o(1)}$
triangles. For its three groups $D_0\ge R(p)/C$ and
$\delta=C R(u)/D_0=o(1)$ suffices. For fixed $K>1/c+1$,

$$
 \delta^K D_0\ll R(p)(R(u)/R(p))^K=o(R(v)).
$$

Thus every ball in §2 meets at most one depth $[v]$ prefix, giving
the forbidden cap with exponent $v/2$. This proves (6).

In particular, one may restrict to a depth $[p]$ node of size
$n^{1-o(1)}$ and measure all remaining scales relative to $R(p)$.
For every fixed $v>0$ below one and every $\epsilon>0$ there is
a fixed $0<w<v$ with

$$
 \log(R(p)/R(w))\le\epsilon\log(R(p)/R(v))
$$

eventually, by diagonal choice. The same holds in the relabeled
subtree using fractions of its remaining depth, by (6) and
monotonicity. Indeed a vanishing fraction of remaining depth
still gives an absolute depth $o(d)$ and fraction $v$ gives
absolute depth at least $vd/2$ for large $n$.

[Exact checks](experiments/boxes.py) illustrate the finite product
and the interpolation estimates. They do not prove the asymptotic
bounds.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. They await external review.
