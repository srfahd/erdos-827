# Distinct circumradii on hierarchies with arbitrary scale gaps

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
Choose an integer $2\le k<B$ satisfying the following finite test.
Put $l_i=1+\lfloor(B-i)/k\rfloor$ for $1\le i\le k$.
For $1\le r\le4$ sum, over $i_1,\ldots,i_r\in[1,k]$, the central
coefficients of the polynomials

$$
 \prod_{j=1}^r (1+X+\cdots+X^{l_{i_j}-1}).
$$

Take either middle coefficient if there are two. Write $C_r$ for
this sum. Require $C_r<B^{7r/8}$ for all four values of $r$.
In particular $(B,k)=(3,2),(4,3)$ work, with respective lists
$(2,5,13,35)$ and $(3,10,35,126)$. All $k\le\sqrt B$ work by §2.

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
that within each depth $j$ node every closed planar strip of width
$s\rho_j$ meets at most $k$ of its children.
Then, for large $n$,

$$
 \alpha(P)\ge n^{(\gamma+\beta h/2)/5}.
$$

The scales can decrease by completely different factors, in any
order. For example the theorem applies to four children forming a
uniformly nondegenerate parallelogram at every step, with arbitrary
orientations from node to node. A fixed $b$ by $b$ square grid also
works with $B=b^2$. No line meets more than $b$ grid points, so
compactness gives a sufficiently small strip width for the finite
grid. In each example, child diameters sufficiently small compared
with their parent scale preserve the strip bound with a smaller
width. The examples describe templates. Perturb all leaves
generically by a sufficiently small amount to obtain general
position, leaving slack in the distance and strip bounds. For
four children even three nearly collinear children are allowed.
This is a restricted selection theorem. It leaves the
unrestricted threshold open.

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

## 1. Angle and gradients

Regard the points as complex numbers. Use four distinct labels and
the real angle

$$
 F(a,x,b,z)=\arg\frac{(x-a)(b-z)}{(x-z)(b-a)} \pmod\pi.
$$

A point $a$ on the circle through $x,b,z$ gives $F=0$ modulo $\pi$
by the inscribed angle theorem. On small neighborhoods use continuous
real branches. For each variable $i$, with the notation $p_i$ for
its location, the gradient has norm

$$
 g_i=\frac{|x-b||a-z|}{\prod_{j\ne i}|p_i-p_j|}.
$$

Indeed the derivative of the logarithm in each variable is,
up to sign, a difference of two reciprocals, with numerator
the opposite difference. The gradient of its imaginary part
has the same norm. When each difference changes by at most
a fraction $u\le 1/10$ of its length, each gradient vector
changes by $O(u g_i)$, by the complex product formula.

Suppose all four labels have distinct prefixes
of length $K+1$. Freeze these prefixes and allow all four
labels to vary in their respective nodes. We use $g_i$
and the gradients at one reference tuple throughout this product.
Distances are $\gg \rho_K$. Each displacement and each straight
interpolation within a node has length $O(\rho_{K+1})$, with zero
for a singleton. Here and below implicit constants may depend on
$B,C,s$. Gradient errors are $O(r_*g_i)$. A common real lift
exists using the logarithm of each difference near its reference
value. Its oscillation is $O(r_*)$ since $g_i\ll1/\rho_K$.
Take $r_*$ small enough that the oscillation is less than $\pi/8$.

Let $c$ share the first $m>K$ digits with $a$, $m<d$.
If the disk of $xbz$ separates $a,c$, the segment from $a$ to $c$
meets its boundary. Thus

$$
 \operatorname{dist}(F(a,x,b,z),\pi\mathbb Z)\ll g_a\rho_m. \qquad (1)
$$

The gradient comparison also holds along that segment.
For sufficiently small $r_*$ the admissible values lie in one
interval of length $O(g_a\rho_m)$, possibly empty.

## 2. Counting active digits

On such a product of nodes, consider the four uniform independent
labels $a,x,b,z$. A digit at depth $j$ means the choice of a child
of a node at depth $j$. Its magnitude in variable $i$ is $g_i\rho_j$.
For a large fixed constant $H$, count as active all the digits
with $j\ge K+1$ and

$$
 g_i\rho_j \ge H^5 g_a\rho_m .
$$

Write $A$ for the total number of active digits in the four
variables. Then conditionally on the frozen prefixes the probability
of (1) is at most

$$
 B^{-\kappa A},\qquad
 \kappa=\min_{1\le r\le4}\frac{-\log_B(C_r/B^r)}r>1/8. \qquad (2)
$$

Here is the proof. Sort all unfrozen digits by decreasing
magnitude, including even the inactive ones. Start a new block whenever
the ratio of adjacent magnitudes exceeds $H$. There are at most four
digits per block, one from each variable, since five consecutive
magnitudes in one block would have two from the same variable with
ratio at most $H^4$, contrary to $1/r_*>H^4$. Two from the same
variable in a shorter block are excluded in the same way.
Use every block containing at least one active digit, including
the other members of that block. Thus the smallest magnitude $w$
in a tested block is at least $H^2g_a\rho_m$.

Fix the choices made in earlier blocks. Before revealing any
current digits, fix one representative per current parent and
choose one representative of each child in each participating
variable. Approximate $F$ by its value at a fixed tuple of
representatives of the current parents plus the sum of the
reference gradients applied to the displacements to the selected
child representatives. The error is

$$
 O((r_* H^3+H^{-1})w).
$$

Indeed the gradient comparison bounds the linearization error by
$O(r_*)$ times the sum of current magnitudes, at most $4H^3w$.
In a variable outside the block the next magnitude is below $w/H$,
and in each tested child the remaining movement contributes at most
$O(r_* H^3w)$. The same bounds hold for all completions. Hence to
allow any completion satisfying (1) the sum of the chosen real
linear values must lie in an interval of length $<sw/4$, by
choosing $H$ large and then $r_*$ small.

In each list of $B$ linear values any interval of length $sw$
contains at most $k$ terms by the strip hypothesis. Sort each list
and split it into $k$ chains according to rank modulo $k$, of
lengths $l_i$. Each step increases the value by more than $sw$.
On a product of $r$ such chains the admissible choices therefore
form an antichain, of size at most the central coefficient in
the finite test.

For completeness a product of finite chains is a disjoint union
of saturated chains with start and end ranks adding to the full
maximum rank. For two chains of lengths $a,b$ use the bottom
row followed by the last column. What remains is an
$(a-1)$ by $(b-1)$ rectangle with rank offset one. Iteration
gives the assertion, and taking the product of each resulting
chain with one more chain proves it by induction. Each chain
meets the middle rank exactly once and contains at most one
member of an antichain. Summing over the rank residues gives at
most $C_r$ choices, proving (2) by multiplication over successive
blocks.

In particular $C_r\le kB^{r-1}$, by fixing all but the last
rank in each product of chains and summing. The inequality is
strict for $r=4$ and $k\le\sqrt B$. Indeed take four chains
all of the same length $l\ge2$ in this sum. The first three
ranks can range in sum from 0 to $3(l-1)$ and the last rank
cannot always bring them to the middle. This proves the claimed
sufficient condition for the finite test.

## 3. Choice of scales

Use $[u]=\lfloor ud\rfloor$ and $R(u)=\rho_{[u]}$ for $0\le u<1$.
Fix $0<\eta<1/10$ with $4\kappa(1-2\eta)>1/2+\eta$.
Put $\delta=10^{-6}$ and $v_j=10^{-3}\delta^j$. Choose an integer
$I$ with $\delta^{1/I}\ge 1-\eta$. Pick $j_0\ge2$ so that
$2^{j_0}>200 I$ and $q=v_{j_0}<\eta v_1/10$. Put
$T=\lceil 100/q\rceil$. Choose $j_1>j_0$ with
$2^{j_1-j_0}>100T$ and put

$$
 p=v_{j_1},\qquad p_0=\delta p,\qquad h=10^{-7}p_0,\qquad
 U(u)=\log(R(h)/R(u))\quad (h\le u<1).
$$

Either for some $0\le j<j_1$ we have

$$
 R(v_{j+1})^2\le R(h)R(v_j), \qquad (3)
$$

or $U(v_{j+1})<U(v_j)/2$ for all such $j$. In the second
case $U(q)>100T U(p)$, and there exist $v_1\le L<M\le v_0$ with

$$
 L\ge(1-\eta)M,\qquad U(M)-U(L)>50U(q),
 \qquad U(M)-U(M-q/16)>20U(p). \qquad (4)
$$

Indeed among $I$ adjacent intervals with endpoints $v_0\delta^{i/I}$
for $0\le i\le I$, some interval $[L,M_0]$ has increment at least
$U(v_0)/(2I)>100U(q)$. Divide it into $T$ equal subintervals.
Take $M$ as the right endpoint of the last one with increment
greater than $20U(p)$. The later ones cost at most $20T U(p)$
in total and each has length less than $q/16$. This proves (4).
The possible exponents form finite sets independent of $d$.
For fixed $0\le u<v<1$ we have
$R(v)/R(u)\le r_*^{[v]-[u]}\to0$.

## 4. Rapid contraction and two directions

Suppose (3) fails at every index, so $U(q)>100T U(p)$.
Fix $L,M$ as in (4). Work in one node $Q$ at depth $[h]$, with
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
$v_{xb}$ at $z_0$ by $O(R(q)/R(p_0))$ by logarithmic
differentiation as in §1. The error is $o(\sigma)$, where

$$
 \sigma=\exp(-4U(p)).
$$

Indeed $U(q)>100T U(p)$ and $U(p_0)<U(p)$. Also
$G_{xb}\ll1/R(p_0)$, so angle differences have magnitude $o(1)$.

**Direction estimate.** For independent uniform $x,b\in Q$,
the probability of eligibility and of $v_{xb}$ lying in any
prescribed interval of length $10\sigma$ modulo sign is at most

$$
 O((k/B)^{[p]-[p_0]}).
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
$k$ choices of child. Iteration proves the estimate.

**Pruning projection bins.** Put $m=[M]$. For each $Z$ and
eligible $x,b$, bin the values of $P_{xb}$ on $Z$ in half-open
intervals of length $R(M)$. Call a bin rich if its population
as a fraction of $Z$ is at least

$$
 \lambda=B^{-d(M/2-3q/4)} .
$$

Let $A_{xb}$ consist of the labels of $Z$ in rich bins, and
use the empty set in case of ineligibility. For two eligible
pairs with $|\det(v_{xb},v_{x'b'})|\ge\sigma$, a bin from
each list can intersect on $Z$ in a set of diameter
$O(R(M)/\sigma)$. Indeed linearize both differences along
each joining segment and invert the matrix of the two unit
rows, absorbing the $o(\sigma)$ error. By (4) this diameter
is $o(R(M-q/16))$, so the set lies in one node of depth
$[M-q/16]$. There are at most $\lambda^{-2}$ bin pairs. Hence

$$
 \frac{|A_{xb}\cap A_{x'b'}|}{|Z|}
 \le \lambda^{-2} B^{[q]-[M-q/16]}\ll B^{-7qd/16}.
$$

With independent pairs, the mean intersection fraction is at
least the square of the mean individual fraction, by Cauchy
on $Z$. Including pairs of directions closer than the cutoff
and using $k/B<B^{-1/8}$ from the finite test, we obtain

$$
 \mathbb E_{x,b}|A_{xb}|/|Z|
 \ll \left(B^{-7qd/16}+B^{-(p-p_0)d/8}\right)^{1/2}
 \ll B^{-pd/20}.
$$

Discard any triangle with $z\in A_{xb}$ in any order. Summing
with weights $|Z|/N$ and using all orders shows that this costs
$O(N^3 B^{-pd/20})$ triangles. Let $\mathcal T$ be the remaining
unordered collection. Its relative size tends to one.

Fix $a\in Q$ and consider separation from **any** $c$ sharing
its $m$-digit prefix. First suppose the triangle has a vertex
$z$ in the same $[q]$ node as $a$. If separation is possible,
the circle meets the segment to some such $c$. At this
intersection $P_{xb}$ equals $P_{xb}(z)$, since the original
angle difference is zero modulo $\pi$ and is $o(1)$. Therefore
$|P_{xb}(z)-P_{xb}(a)|\ll R(M)$, using the gradient bound on
the segment. This leaves a bounded number of bins for $z$,
each surviving bin having relative size below $\lambda$.
On a uniform triangle of $\mathcal T$ the probability of this
case with separation possible is

$$
 \ll B^{[h]-[q]}\lambda
 \ll B^{-d(M/2+q/4-h)} .
$$

Indeed we can count ordered independent draws, sum over
the possible orders and then divide by the probability of
drawing a triangle of $\mathcal T$, bounded below by a constant.

If there is no such vertex, average also over $a$ uniform in
$Q$. Bound the probability from above using independent uniform
draws for all four labels, again paying a bounded factor and
retaining the condition of distinct depth $[q]$ prefixes.
Use §2 with $K=[q]-1$. The distance bounds give
$g_i/g_a\gg\exp(-2U(q))$ by cancellation of the common edge
in the two denominators. By (4) all four digits at every depth
from $[q]$ through $[L]$ are active. Thus the probability
of possible separation in this case is

$$
 \ll B^{-4\kappa([L]-[q]+1)}
 \le B^{-d(M/2+\eta M)}
$$

up to a constant, since $q<\eta M/10$ and $L\ge(1-\eta)M$.

Set

$$
 t=N^{(M/2+q/8)/(1-h)},\qquad \epsilon=q/(8M).
$$

The exponent of $N$ lies in $(0,10^{-3}]$ and
$t\asymp B^{d(M/2+q/8)}$. The first case costs $o(1/t)$ for
every $a$. By Markov's inequality in the second case, all but
$O(N B^{-qd/4})$ labels have probability at most $1/t$ of
possible separation in total. For each of these good labels the
entire depth $m$ node belongs to its closed disk-metric ball of
radius $1/t$. Its size is

$$
 N B^{[h]-[M]}\ge N/t^{2-\epsilon}
$$

for large $d$, since $(M/2+q/8)(2-\epsilon)>M$.
D (1) in the host $Q$ bounds the energy of triangles of
$\mathcal T$ touching good labels by
$\lesssim N^e B^{-\beta qd/1600}$. All other triangles,
including the discarded ones, number $O(N^3 B^{-p_0d/2})$
in total. Apply S (1) to them and combine the two bounds
by the squared triangle inequality. This gives

$$
 E(Q)\lesssim N^e B^{-\beta p_0 d/2}. \qquad (5)
$$

## 5. Slowly varying logarithmic scales

Assume (3). Write $w=v_j$, $u=\delta w$. Discard all triangles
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
contains at most a fraction $(k/B)^{[w]-[u]}$ of $Z$.
Indeed it meets at most $k$ children at every step down through
depth $[w]-1$ by the choice of sufficiently small $r_*$.
One may instead stop a bounded number of levels earlier, losing
only a constant factor. In the ordering of $Z$ by $v\cdot z$,
breaking ties arbitrarily, the disk distance of two entries
therefore satisfies

$$
 d_{\mathcal T}(a,c)
 \le \frac{1+|\operatorname{rank}(a)-\operatorname{rank}(c)|}{|Z|}
      + O(B^{-([w]-[u])/8}).
$$

Take $t=n^{w/16}$, $\epsilon=1/2$. Every $a\in Z$ has at least
$|Z|/(4t)$ entries of $Z$ within distance $1/t$ for large $d$,
which exceeds $n/t^{2-\epsilon}$ since $u<w/32$. Thus all
triangles in this product touch a heavy point. By D (1) the
energy of the product is $\lesssim n^e B^{-\beta wd/3200}$.
Cauchy over at most $B^{3[u]}$ products, followed by summing
their bounds, gives energy $\lesssim n^e B^{(6\delta-\beta/3200)wd}$.
Including the discarded triples this proves

$$
 E(P)\lesssim n^e B^{-\beta hd}. \qquad (6)
$$

## 6. Selection

In (5) we have
$N^6/E(Q)\gtrsim n^{\gamma(1-h)+\beta p_0/2}$
and in (6) we have $n^6/E(P)\gtrsim n^{\gamma+\beta h}$.
Both exponents are at least $\gamma+\beta h$. In a host of
size $N$ equal to $|Q|$ or $n$, sample independently with
expected size $2n^{(\gamma+\beta h/2)/5}$. The expected number
of six-point conflicts is little-oh of that size by the energy
bounds. The four- and five-point conflicts are $O(N^3)$ and
$O(N^4)$ before sampling by N §7. Their expected counts after
sampling are also negligible since the targeted size is
$O(N^{0.21})$. Removing one point per conflict proves the claim.

[Exact arithmetic checks](experiments/gradient.py) illustrate
the finite test and the exponent margins. The proof uses no
numerical approximations.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. They await external review.
