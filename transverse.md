# Three nonlinear projections and distinct circumradii

**Fahd Afwallah · 21 December 2026 · Research note for review**

Let $P$ consist of $n$ planar points with no three collinear and no
four concyclic. Write $\alpha(P)$ for the largest size of a subset
with all triangle circumradii distinct. Its inverse threshold is
[Erdős 827](https://erdosproblemaday.com/problem/827).

Use D for [the circumdisk bound](https://github.com/srfahd/erdos-827/blob/fa0a31da0f1ea47fd00363d0746afd0a5c67c800/disks.md), S for [shared groups](https://github.com/srfahd/erdos-827/blob/fa0a31da0f1ea47fd00363d0746afd0a5c67c800/shared.md),
and N for [nested partitions](https://github.com/srfahd/erdos-827/blob/fa0a31da0f1ea47fd00363d0746afd0a5c67c800/nested.md). In their notation put

$$
 \gamma=212/205,\qquad e=6-\gamma,\qquad \beta=43/205.
$$

## Statement

Fix an integer $B\ge3$ and constants $C\ge1,\ s>0$.
**Theorem.**
There are constants $r_*>0$ and $h>0$ depending only on these
parameters with the following property.

Label $n=B^d$ points by the words of length $d$ on $B$ symbols.
A node at depth $j$ consists of the labels with a given prefix
of length $j$. For $0\le j<d$ take scales $\rho_j>0$, with

$$
 \rho_{j+1}\le r_*\rho_j \quad (j+1<d).
$$

Suppose two labels with common prefix of length exactly $j$
have distance between $\rho_j/C$ and $C\rho_j$. Suppose also
that within each depth $j$ node **no** strip of width $s\rho_j$
meets all its children. Then for sufficiently large $n$,

$$
 \alpha(P)\ge n^{(\gamma+\beta h/2)/5}.
$$

In particular, the template sites of $B-1$ children may lie along one
line at **every** split. Their orientations and the successive
contraction factors can vary. For example take $B-1$ equally
spaced sites on a unit segment and one at distance one from its
line. Place a small copy of this template at each site and
iterate, rotating freely, with sufficiently small generic
perturbations of the final leaves to ensure general position.
The result goes beyond the finite test of
[the four-angle argument](https://github.com/srfahd/erdos-827/blob/ae72985e50a77e2d84ac0cb4b561e583f33027b3/gradient.md).
For instance, with $B=6$ and five sites on one line that
test at $k=5$ already fails because $5^8>6^7$. Taking generic
displacements of size $o(\rho_{d-1})$ makes any smaller fixed
cap impossible at the last split, for every fixed positive strip width.
The theorem does not cover arbitrary point sets.

For a nonempty collection $\mathcal T$ of triangles let
$d_{\mathcal T}(a,c)$ denote the probability that a uniformly
chosen open circumdisk from that collection separates $a,c$.
For $t=n^\tau$ with $0<\tau\le 1/1000$ and $0<\epsilon\le1$ fixed,
D (1) bounds the energy of the triangles of $\mathcal T$ touching
a point with at least $n/t^{2-\epsilon}$ labels at distance
$\le 1/t$ in this pseudometric by

$$
 \lesssim n^e t^{-\beta\epsilon/100}.
$$

The energy is the sum of squared radius counts and $\lesssim$
allows logarithmic losses. We will apply this criterion to
a pruned collection in a subtree or to individual products of three
nodes. The second use treats situations where first-order effects
at an early scale are still visible at the very last scale.

The proof builds on the additive-energy idea in [binary hierarchies](https://github.com/srfahd/erdos-827/blob/fa0a31da0f1ea47fd00363d0746afd0a5c67c800/binary.md).
Throughout, constants may depend on the fixed parameters.

## 1. A four-variable inequality

Let $R\subseteq[B]^4$ have the following two properties.

1. Any three coordinates determine at most one tuple of $R$.
2. If $A_i\subseteq[B]$ are nonempty and every triple from any three of the $A_i$ extends to a tuple in $R\cap\prod_i A_i$, then all four $A_i$ are singletons.

There is a $b_*\in[5/8,3/4)$ such that for every such $R$ and every four probability vectors $p_i$ on $[B]$,

$$
 F_s(R,p):=\sum_{a\in R}\prod_{i=1}^4 p_i(a_i)^s\le 1
 \qquad(s=b_*).
 \qquad (1)
$$

Indeed, put $q_i(a)=\prod_{h\ne i} p_h(a_h)$. At $s=3/4$ the arithmetic–geometric mean inequality and property 1 give

$$
 F_{3/4}(R,p)
 =\sum_{a\in R}\Big(\prod_i q_i(a)\Big)^{1/4}
 \le \frac14\sum_i\sum_{a\in R} q_i(a)\le 1 .
$$

Equality requires $\sum_{a\in R}q_i(a)=1$ for each $i$, and $q_1(a)=\cdots=q_4(a)$ at each tuple. Consequently every triple of symbols in the corresponding supports occurs in $R$, and its completion also lies in the remaining support. Property 2 implies that the only equality cases are the point masses at the coordinates of a tuple $b\in R$.

To control a neighborhood of each equality case, set $t=\max_i(1-p_i(b_i))$. Each $a\in R\setminus\{b\}$ differs from $b$ in at least two coordinates by property 1. Thus for $5/8\le s\le 3/4$, since $|R|\le B^3$,

$$
 F_s(R,p)\le (1-t)^s+B^3t^{2s}
 \le 1-\tfrac58t+B^3t^{5/4}\le 1
 \qquad\text{if }t\le (5/(8B^3))^4 .
$$

Outside the open neighborhoods defined by the strict version of this last condition, $F_{3/4}<1$ on a compact set of probability vectors. Joint continuity in $s,p$ preserves the bound $F_s\le 1$ there for all $s$ sufficiently close to $3/4$. There are only finitely many possible relations on $[B]^4$, so a common $b_*<3/4$ works. This proves (1), also for alphabets smaller than $B$ by padding.

An explicit choice is available. Put $t_0=(5/(8B^3))^4$,
$a_0=1-1/(8B)$. Off the above neighborhoods choose
$\tau=t_0 a_0^j/B$, $0\le j\le4B$, with no entry in
$[a_0\tau,\tau)$. This is possible since there are at most $4B$
entries. Also $\tau\ge t_0/(2B)$ by Bernoulli's inequality.
The sets $A_i=\{a:p_i(a)\ge\tau\}$ are nonempty.
If all triples extended inside their product, the singleton
conclusion would give $t\le(B-1)\tau<t_0$, excluded.
For a failing triple omitting coordinate $i$, either there is
no completion at all, costing at least $\tau^3/4$ in the bound
at $3/4$, or its completion has $p_i(a_i)<a_0\tau$. In the latter
case $q_i\ge\tau^3$ and $q_j\le a_0 q_i$ for every $j\ne i$.
Grouping the four terms in pairs, the arithmetic–geometric mean
deficit is at least $(\sqrt{q_i}-\sqrt{q_j})^2/4\ge t_0^3/(8192B^5)$
since $1-\sqrt{a_0}\ge1/(16B)$.
Since $|\partial_s u^s|\le1$ for $0\le u\le1$ and $s\ge5/8$,
one may take

$$
 b_*=3/4-t_0^3/(8192B^8).
$$

## 2. A local projection lemma

Let $H$ be a nonempty finite set in a convex disk, with distinct
words of length $\ell\ge1$ on $B$ symbols as labels. Suppose
distances are between $\rho_j/C$ and $C\rho_j$ at first split
depth $j$, with $\rho_{j+1}\le r_*\rho_j$. Put
$\Delta=\rho_{\ell-1}$. On this disk let three real differentiable
functions $f_i$ satisfy

$$
 |\nabla f_i-v_i|\le \zeta\sigma^2,\quad |v_i|=1,\quad
 |\det(v_i,v_j)|\ge\sigma\quad(i\ne j),\quad 0<\sigma\le1 .
$$

Suppose each image $f_i(H)$ is covered by at most $L$ intervals
of length $0<w\le\zeta\sigma^2\Delta$. For sufficiently small
$\zeta,r_*>0$ depending only on $B,C$,

$$
 L\gg |H|^{1/2+\eta},\qquad
 \frac12+\eta=\frac{3-2b_*}{9/2-2b_*}>\frac12 . \qquad (2)
$$

**Coordinates.** Use signed coefficients of the vector dependence
$A v_1+D v_2=E v_3$, given by the three pairwise determinants
up to sign, so their absolute values are in $[\sigma,1]$.
Set $X=A f_1$, $Y=D f_2$, $Z=E f_3$. Thus $X+Y-Z$ has Lipschitz
constant at most $3\zeta\sigma^2$. For each point record $x,y,z$
by rounding $X,Y,Z$ down to multiples of $w$.
Each list has at most $2L$ values. For distinct points $P,P'$
we have

$$
 \max(|x-x'|,|y-y'|)\gg \sigma^2 |P-P'| .
$$

This follows by inverting the two unit rows before scaling,
using $|P-P'|\ge\Delta/C$ to absorb rounding. Thus $H$
defines a simple bipartite graph of edges $(x,y)$ with a third
label $z$ on each edge. The errors $e(x,y)=x+y-z$ satisfy

$$
 |e(x,y)-e(x',y')|\ll \zeta\max(|x-x'|,|y-y'|). \qquad (3)
$$

For two points in one row (fixed $y$), the $v_2$ component of
their difference is $O(\zeta\sigma)|P-P'|$, by the gradient
and rounding bounds. Thus

$$
 |x-x'|\asymp |A\det(v_1,v_2)|\,|P-P'|.
$$

The same holds in a column with $D$ in place of $A$ for $y$.
Consequently in a given row the neighbors have an inherited
tree, with gaps comparable to $a_X\rho_j$ where
$a_X=|A\det(v_1,v_2)|$. In a column the multiplier is
$a_Y=|D\det(v_1,v_2)|$. Both are at least $\sigma^2$.

**Coincidences on a rectangle.** Take any row neighborhood
$\mathcal X$ and any column neighborhood $\mathcal Y$.
In their product count ordered pairs of edges $(x_1,y_1),(x_2,y_2)$
with equal third label. We claim the count is at most

$$
 (|\mathcal X|\,|\mathcal Y|)^{2b_*}. \qquad (4)
$$

To see this consider the four trees in the four variables, with
two copies each of the row and column trees. Sort all digits by
decreasing magnitude ($a_X\rho_j$ or $a_Y\rho_j$), starting a
new block at each ratio exceeding a large constant $J$. A block
contains at most four digits, one per variable. Indeed five in
succession would repeat a variable with ratio at most $J^4$,
impossible when $1/r_*>J^4$. The same excludes repetitions in
shorter blocks.

Freeze earlier blocks. In a block with least magnitude $W$ let
$R$ consist of the child choices admitting some counted completion,
with singleton alphabets for variables outside the block. Use one
signed real representative per child, with signs $+,+,-,-$ in
the order $x_1,y_1,x_2,y_2$, and a fixed signed representative
for each inactive variable in its current node. Within an alphabet
distinct representatives are separated by $\gg W$.
The sums of representatives over $R$ lie in an interval of length

$$
 O((J^{-1}+r_*J^3+\zeta J^3)W).
$$

Indeed each variable outside the block has remaining diameter
$O(W/J)$, and each chosen child has diameter $O(r_*J^3W)$.
For actual completions the signed sum equals
$e(x_1,y_1)-e(x_2,y_2)$, whose variation across completions is
$O(\zeta J^3 W)$ by (3). Choose $J$ large enough and then
$r_*,\zeta$ small enough to make this interval shorter than
one fourth of the lower bound on separation.

This proves uniqueness from any three coordinates. If on a
product of subsets all triple products occur, write $W_i$ for
the respective ranges of their representatives and $D_0$ for
the interval length. For each $i$, all sums of the other three
coordinates are possible, so $\sum_{j\ne i}W_j\le W_i+D_0$.
Summing gives $\sum W_i\le 2D_0$, forcing all four subsets
to be singletons. This proves the second property in §1.
At each block apply (1) with the probabilities proportional to
the numbers of available leaves under the respective children.
Induction from the last block bounds the count in any product
of current nodes by the product of their leaf counts raised
to $b_*$. The base case has at most one completion.
This proves (4).

**Summation.** Write $m=|H|$ and $d_u$ for a vertex degree.
The rectangle of the neighborhoods of vertices $x,y$ contains
at most $(2L)^{1/2}(d_x d_y)^{b_*}$ edges, by (4) and Cauchy
over the third label. Sum over all vertex pairs. A middle edge
$(u,v)$ lies in $d_u d_v$ rectangles. Consequently

$$
 \frac{m^3}{(2L)^2}\le\sum_{(u,v)\text{ edge}}d_u d_v
 \le (2L)^{5/2-2b_*} m^{2b_*}.
$$

The lower bound follows by Hölder applied to the three factors
$(d_ud_v)^{1/3},d_u^{-1/3},d_v^{-1/3}$. The upper bound uses
concavity on each side. Rearrangement gives (2).

## 3. Scales

Put $\theta=\log_B(B/(B-1))$, $\delta=\min(10^{-7}\theta,\eta/1000)$
and $v_j=10^{-3}\delta^j$. Use $[u]=\lfloor ud\rfloor$,
$R(u)=\rho_{[u]}$ for $0\le u<1$. Set
$q=v_2$, $T=\lceil 1/q\rceil$ and choose $j_1>2$ with
$2^{j_1-2}>200T$. Let

$$
 p=v_{j_1},\quad p_0=\delta p,\quad h=10^{-7}p_0,\qquad
 U(u)=\log(R(h)/R(u))\quad(h\le u<1).
$$

Either for some $0\le j<j_1$ we have

$$
 R(v_{j+1})^2\le R(h)R(v_j), \qquad (5)
$$

or $U(v_j)>2U(v_{j+1})$ for all these indices. In the latter
case $U(q)>200T U(p)$ and there is a $v_1\le M\le v_0$ with

$$
 U(M)-U(M-q)>30U(p). \qquad (6)
$$

Indeed divide $[v_1,v_0]$ into $T$ equal intervals of length
less than $q$ and take the right endpoint of one with maximal
increment. All exponents come from finite sets independent of
$d$. For fixed $u<v$, $R(v)/R(u)$ tends to zero.

## 4. Rapid contraction and three directions

Suppose (5) fails at every index, so $U(q)>200T U(p)$.
Fix $M$ as in (6). Work in one node $Q$ at depth $[h]$, with
$N=B^{d-[h]}$ labels. First omit triangles with two vertices
in the same depth $[p_0]$ node, a fraction $O(B^{-(p_0-h)d})$.
For remaining triangles write $x,b,z$ for any ordering.
Each $z$ belongs to a node $Z$ of depth $[q]$ in $Q$.
Fix its representative $z_0$. Write

$$
 f_{xb}(y)=\arg((x-y)/(b-y)),\qquad
 G_{xb}=|\nabla f_{xb}(z_0)|=\frac{|x-b|}{|x-z_0||b-z_0|},
 \qquad
 P_{xb}(y)=\frac{f_{xb}(y)-f_{xb}(z_0)}{G_{xb}} .
$$

For a fixed $Z$ call $x,b$ eligible if their depth $[p_0]$
nodes and that of $Z$ are pairwise distinct. Use a continuous
angle on the ball of radius $C R(q)$ about $z_0$. Throughout
this ball the gradient of $P_{xb}$ differs from its unit value
$v_{xb}$ at $z_0$ by $O(R(q)/R(p_0))$ since the complex logarithmic
derivative is up to sign $(x-b)/((x-y)(b-y))$ and its
imaginary part as a differential gives the angle differential. The error is $o(\sigma^2)$, where

$$
 \sigma=\exp(-4U(p)).
$$

Indeed $U(q)>100T U(p)$ and $U(p_0)<U(p)$. Also
$G_{xb}\ll1/R(p_0)$, so angle differences have magnitude $o(1)$.

**Direction estimate.** For independent uniform $x,b\in Q$,
the probability of eligibility and of $v_{xb}$ lying in any
prescribed interval of length $10\sigma$ modulo sign is at most

$$
 O(((B-1)/B)^{[p]-[p_0]}).
$$

To see this fix $b$ and the eligible depth $[p_0]$ prefix of $x$.
Up to a constant and a sign the angle of $v_{xb}$ is
$\arg((x-b)/(x-z_0))$. Its gradient in $x$ has norm

$$
 \frac{|b-z_0|}{|x-b||x-z_0|}\gg R(p_0)/R(h)^2.
$$

On this prefix its relative vector variation is $O(r_*)$,
since distances from $x$ to $b,z_0$ are at least
$\rho_{[p_0]-1}/C$. The oscillation of a real branch is
$O(r_*)$. At each step $[p_0]\le j<[p]$, divide the angle
constraint by the local gradient norm. The resulting width
is $O(\sigma R(h)^2/R(p_0))=o(R(p))$, by the definition
of $\sigma$. On the parent the linearization error after the
same division is $O(r_*\rho_j)$. Thus labels satisfying the
constraint fall in a strip of width $s\rho_j$ and have at most
$B-1$ choices of child. Iteration proves the estimate.

**Removing rich bins.** Put $m=[M]$. On each $Z$ and for each
eligible pair partition the values of $P_{xb}$ into half-open
intervals of width $W=R(M)\exp(4U(p))$. Mark labels in bins
containing at least a fraction

$$
 \lambda=B^{-dM(1/2+\eta/4)}
$$

of $Z$. Write $A_{xb}\subseteq Z$ for the marked set, taken
empty in case of ineligibility.

Consider any three eligible pairs for which the three vectors
$v_{xb}$ have pairwise absolute determinants at least $\sigma$.
From the intersection of their three marked sets take one label
per represented depth $[M-q]$ node. For this set $H$ we may
apply (2) to the three normalized functions $P_{xb}$. Indeed
the residual words after the common $[q]$ prefix are truncated
at $[M-q]$, with $\Delta\ge R(M-q)$. We have
$W=o(\sigma^2 R(M-q))$ by (6), and the gradients satisfy the
required bounds. Each image is covered by at most $\lambda^{-1}$
bins. Thus the fraction of $Z$ in the triple intersection is

$$
 \ll \lambda^{-1/(1/2+\eta)}B^{[q]-[M-q]}
 \ll B^{-\eta Md/2},
$$

since $q\le\eta M/1000$ and $0<\eta<1/10$.
For three independent pairs the expected fraction is at least
the cube of the expected individual fraction, by convexity on
$Z$. By the direction estimate the exceptional eligible triples
where some determinant is too small have probability
$O(B^{-\theta(p-p_0)d})$. We obtain

$$
 \mathbb E_{x,b}|A_{xb}|/|Z|
 \ll (B^{-\eta Md/2}+B^{-\theta(p-p_0)d})^{1/3}
 \ll B^{-p_0d}.
$$

Remove any triangle with $z\in A_{xb}$ in any ordering. Summing
with weights $|Z|/N$ shows this costs $O(N^3 B^{-p_0d})$
triangles. Let $\mathcal T$ denote the remaining collection,
of relative size tending to one.

**Disk distance.** Fix any $a\in Q$ and take $c$ sharing its
first $m$ digits. Order a surviving triangle as $x,b,z$ so that
neither $x$ nor $b$ shares a depth $[p_0]$ node with $a$.
This is possible by the first omission. If its disk separates
$a,c$, the circle meets the segment between them at some $y$,
where $f_{xb}(y)=f_{xb}(z)$ modulo $\pi$ by the inscribed angle
theorem. The angle varies by $O(R(M)/R(p_0))$ on the segment,
by the derivative formula. Also $G_{xb}\gg R(p_0)/R(h)^2$
in every eligible $Z$. Thus for each fixed $a,x,b,Z$ the possible
values of $P_{xb}(z)$ lie in an interval of length

$$
 O(R(M)\exp(2U(p_0)))=o(W),
$$

using also that the oscillation of $f_{xb}$ on $Z$ is $o(1)$.
Only a bounded number of bins are possible and each unmarked
bin has fraction below $\lambda$. Sum over $Z$ and the possible
orders, using uniform independent draws and dividing by the
probability of a surviving triangle. This gives
$d_{\mathcal T}(a,c)\ll\lambda$ for every such $a,c$.

Set $t=N^{M(1/2+\eta/8)/(1-h)}$, $\epsilon=\eta/8$. The exponent
lies in $(0,10^{-3}]$. We have $\lambda=o(1/t)$ and each depth
$m$ node has size $N B^{[h]-[M]}\ge N/t^{2-\epsilon}$, since
$(1/2+\eta/8)(2-\epsilon)>1$. Thus every point is heavy in $Q$.
By D (1) the surviving energy is
$\lesssim N^e B^{-\beta\eta Md/1600}$. By S (1) the two omissions
together cost energy $\lesssim N^e B^{-\beta(p_0-h)d}$.
Combining by the triangle inequality gives

$$
 E(Q)\lesssim N^e B^{-\beta p_0d/2}. \qquad (7)
$$

## 5. Slowly varying logarithmic scales

Assume (5). Write $w=v_j$, $u=\delta w$. Discard all triangles
with two labels in one depth $[h]$ node. There are $O(n^3 B^{-[h]})$
of them. By S (1) their energy is $\lesssim n^e B^{-\beta hd}$.
Sort the remaining triangles into products of depth $[u]$ nodes
$X,Y,Z$, with their three depth $[h]$ ancestors distinct.
Fix such a product $\mathcal T$ and use a disk sampled with
$x\in X$, $b\in Y$, $z\in Z$ independently and uniformly.

Fix references $x_0\in X,b_0\in Y,z_0\in Z$. The angle as a
function of $a\in Z$ is governed by

$$
 f_{xb}(a)=\arg((x-a)/(b-a)),\qquad
 G=\frac{|x_0-b_0|}{|x_0-z_0||b_0-z_0|}.
$$

Use a continuous branch on the ball of radius $C R(u)$
about $z_0$. Every relevant distance between distinct groups
is $\gg R(h)$, with relative change $O(R(u)/R(h))$. The
derivative formula shows that $\nabla f_{xb}$ differs from
$\nabla f_{x_0 b_0}(z_0)$ by $O(G R(u)/R(h))$ throughout.
Let $v$ be the unit vector in the direction of this reference
gradient. For any $y,z\in Z$,

$$
 (f_{xb}(y)-f_{xb}(z))/G
   =v\cdot(y-z)+O(R(u)^2/R(h))
   =v\cdot(y-z)+O(R(w)).
$$

If the disk separates $a,c\in Z$, its circle intersects the
segment between them. The same estimate applies at an intersection
point, where the left side vanishes since the angle difference is
zero modulo $\pi$ and $G R(u)\ll R(u)/R(h)=o(1)$. Thus $v\cdot z$
lies between $v\cdot a$ and $v\cdot c$ up to $O(R(w))$.

A strip of width $O(R(w))$ with the constant in this estimate
contains at most a fraction $((B-1)/B)^{[w]-[u]}$ of $Z$.
Indeed it meets at most $B-1$ children at every step down through
depth $[w]-1$ by the choice of sufficiently small $r_*$.
One may instead stop a bounded number of levels earlier, losing
only a constant factor. In the ordering of $Z$ by $v\cdot z$,
breaking ties arbitrarily, the disk distance of two entries
therefore satisfies

$$
 d_{\mathcal T}(a,c)
 \le \frac{1+|\operatorname{rank}(a)-\operatorname{rank}(c)|}{|Z|}
      + O(B^{-\theta([w]-[u])}).
$$

Take $t=n^{\theta w/4}$, $\epsilon=1/2$. Every $a\in Z$ has at least
$|Z|/(4t)$ entries of $Z$ within distance $1/t$ for large $d$,
which exceeds $n/t^{2-\epsilon}$ since $u<\theta w/8$. Thus all
triangles in this product touch a heavy point. By D (1) the
energy of the product is $\lesssim n^e B^{-\beta\theta wd/800}$.
Cauchy over at most $B^{3[u]}$ products, followed by summing
their bounds, gives energy $\lesssim n^e B^{(6\delta-\beta\theta/800)wd}$.
Including the discarded triples this proves

$$
 E(P)\lesssim n^e B^{-\beta hd}. \qquad (8)
$$

## 6. Selection

In (7) we have
$N^6/E(Q)\gtrsim n^{\gamma(1-h)+\beta p_0/2}$
and in (8) we have $n^6/E(P)\gtrsim n^{\gamma+\beta h}$.
Both exponents are at least $\gamma+\beta h$. In a host of
size $N$ equal to $|Q|$ or $n$, sample independently with
expected size $2n^{(\gamma+\beta h/2)/5}$. The expected number
of six-point conflicts is little-oh of that size by the energy
bounds. The four- and five-point conflicts are $O(N^3)$ and
$O(N^4)$ before sampling by N §7. Their expected counts after
sampling are also negligible since the targeted size is
$O(N^{0.21})$. Removing one point per conflict proves the claim.

[Finite checks](experiments/transverse.py) test the counting
argument on small graphs. The gain obtained here is very small.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. They await external review.
