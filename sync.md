# Common distance scales for Erdős 827

**Fahd Afwallah · 21 December 2026 · Research note for review**

For a set $P$ of $n$ planar points in general position let
$\alpha(P)$ be the largest size of a subset with all triangle
circumradii different. General position excludes collinear
triples and concyclic quadruples. The inverse threshold is
[Erdős 827](https://erdosproblemaday.com/problem/827).
The general growth rate remains open.

Call a sequence with $n\to\infty$ near-extremal if
$\alpha(P)\le n^{212/1025+o(1)}$, referring to
[the nested upper bound](https://github.com/srfahd/erdos-827/blob/f13b62cee9f8d591469a2d11ce286ac0b5ad98a6/nested.md). Normalize the diameter
to one and translate into the unit ball. Write $d_t(p)$ for
the least radius of a closed disk about $p$ containing
$\lceil n^{1-t}\rceil$ points, and $r_t(p)=n^{-10}d_t(p)$.
A large set has size $n^{1-o(1)}$.

**Theorem.** Fix $K=10^7$ and $0<u<v<w<10^{-4}$ with
$v=10^7u$ and $w=10^7v$. On every near-extremal sequence there
is a common $0<R\le n^{-10}$ such that

$$
 \#\{p:r_w(p)\le R,\ r_u(p)\ge R^K\}=n^{1-o(1)}. \qquad (1)
$$

The scale can vary with $n$. There is no tree assumption.
Section 5 gives simultaneous bounds at any fixed finite number
of mass levels. The proof tests what happens if most triples
have two vertices in very small groups compared with a local
scale at the third. We approximate those two by fixed
representatives and count errors of disk tests by interpolating
planes. A single order will then capture almost all signs.

Use A for [annuli](https://github.com/srfahd/erdos-827/blob/f13b62cee9f8d591469a2d11ce286ac0b5ad98a6/annuli.md), S for [shared groups](https://github.com/srfahd/erdos-827/blob/f13b62cee9f8d591469a2d11ce286ac0b5ad98a6/shared.md),
D for [the circumdisk bound](https://github.com/srfahd/erdos-827/blob/f13b62cee9f8d591469a2d11ce286ac0b5ad98a6/disks.md) and G for
[separated clusters](https://github.com/srfahd/erdos-827/blob/f13b62cee9f8d591469a2d11ce286ac0b5ad98a6/gaps.md). The energy $E$ sums squared
multiplicities over radii, $e=1018/205$ and $\beta=43/205$.
Any $O(n^{3-c})$ triangles for fixed $c>0$ have energy at most
$n^{e-\beta c+o(1)}$ by S (1). We combine all such omissions
before applying this estimate. A power saving in the total
energy contradicts near-extremality by sampling as in
[the dense sample argument](https://github.com/srfahd/erdos-827/blob/3820415e2cdb071f8c67ad8990e13dba7aceabda/boxes.md) §1.
For any nonempty collection $\mathcal T$ write $d_{\mathcal T}$
for the probability of separation by a uniform open circumdisk
from the collection, as in D.

## 1. Local scales

A §1 implies that for any fixed $0<t<1/2$ and any center, all
but $O(n^{1-t/20})$ labels are covered by $n^t$ dyadic annuli
about that center. Thus for small fixed $h>0$, all but
$O(n^{1-h})$ labels have $d_h$ in at most $n^{42h}$ dyadic
ranges. Indeed take greedily disjoint closed disks of radii
$d_h$ in increasing order of radius. There are at most $n^h$.
For a rejected point $p$ and an intersecting chosen disk of
center $c$, $d_h(p)$ is comparable to
$\max(d_h(c),|p-c|)$ by intersection and the 1-Lipschitz
property of the radius function. Apply A with $t=40h$ at each
chosen center. Within each dyadic range one may further group
labels into $O(n^h)$ cells of diameter at most the lower endpoint
by a square mesh. Each occupied square, enlarged by a fixed
factor, contains at least $n^{1-h}$ labels, and these enlargements
have bounded overlap.

Write $(U,H)$ for a rotated lift of $(p,|p|^2)$ as in G §2,
with planar base $U$ and scalar height $H$. Every absolute
doubled base area is at least a constant times $n^{-5}$ times
the product of the three original distances. For any nonzero
affine form $g$ on the base,

$$
 \#\{p:|g(U_p)|\le \|g\|r_h(p)^{10}\}\ll n^{1-h/40}. \qquad (2)
$$

Here $\|g\|$ is Euclidean coefficient norm. Choose a qualifying
$c$ minimizing $d_h$ if any exists. In each annulus of inner
radius $r$ and outer radius $2r$ around $c$, choose a qualifying
$x$ maximizing $d_h$ there. A second qualifying $y$ with
$|x-y|\ge d_h(x)$ would give area $\gg n^{-5}r^2d_h(x)$ for
$c,x,y$. By the form bound their area is $O(r_h(x)^{10})$,
since the base coordinates are bounded. This is impossible as
$d_h(x)\le4r$. The open disk of radius $d_h(x)$ about $x$
contains fewer than $\lceil n^{1-h}\rceil$ labels. Apply A
with $t=h/2$ and sum, giving (2).

Suppose (1) fails on a subsequence so that the count is at most
$n^{1-\varepsilon}$ for every allowed $R$ and some
$\varepsilon>0$. Choose $0<h<\min(\varepsilon,u)/1000$ and
$l=h/1000$. On each of the above $d_h$ ranges use as $R$ the
upper end of the corresponding $r_h$ range capped at $n^{-10}$.
Since $r_w\le r_h$, after discarding $O(n^{1-h})$ labels we have

$$
 r_u(p)<(2r_h(p))^K .
$$

Use the dyadic ranges and mesh cells for $d_u$ as well, discarding
$O(n^{1-u})$ more labels. There are at most $n^{50u}$ cells.
Write $s$ for the upper endpoint of a cell's $d_u$ range, so
the diameter is at most $s$. Discard triples containing two
labels $p,q$ at distance below $\max(d_h(p),d_h(q))$, costing
$O(n^{3-h})$ triples by open disks. Discard triples with an
ordered pair $p,q$ satisfying

$$
 r_w(p)\le r_w(q)\le r_u(p)^{1/K}.
$$

For each $q$ take $R=r_w(q)$ in the failure hypothesis.
This costs $O(n^{3-\varepsilon})$.

Order each surviving triangle by taking $z$ with largest $r_w$,
then naming the others $x,y$ with $y$ in the cell with larger
upper endpoint $S$. Use a fixed rule for ties throughout. With
$\rho=\min(r_h(y),r_h(z))$ we have

$$
 d_w(z)\ge r_w(z)\ge S^{2/K},\qquad S\le\rho^{K/3}. \qquad (3)
$$

Indeed $S\le 2n^{10}(2r_h(y))^K\le n^{-20}/4$, so
$r_u(y)\ge n^{-10}S/2\ge S^{3/2}$. The pair omission gives
$r_w(z)>r_u(y)^{1/K}$. This also bounds $S$ above by
$r_h(z)^{K/2}$ and the displayed bound on $S$ in terms of
$r_h(y)$ gives the rest.

## 2. Interpolating planes

Greedily form graph classes of size $k=\lceil n^{1-l}\rceil$
by fitting affine functions $p_j$ to the height with least
possible vertical halfwidth $W_j$ among remaining labels,
removing $k$ captured labels at each step as in G §2. Widths
are positive by general position. Discard triples touching the
short remainder or repeating a class, at cost $O(n^{3-l})$.
Choose $j$ to be the earlier of the classes of $y,z$, regardless
of $x$. Put

$$
 H'=H-p_j(U),\qquad D_0=\max(W_j,|H'_x|,|H'_y|,|H'_z|).
$$

For the exact affine interpolant $F$ of $H$ on $x,y,z$,
the area lower bound and (3) give

$$
 \|F-p_j\|\le\rho^{-4}D_0. \qquad (4)
$$

Indeed $|x-y|\ge d_h(y)$ and both distances from $z$ are at
least $d_h(z)$, so the doubled base area is $\gg n^{25}\rho^3$.

### Two planes through the same two labels

Fix roles $x,z$ in two surviving triples with middle labels
$y,y'$. Subscript quantities by that middle label. Outside
$O(n^{4-c})$ ordered quadruples for some fixed $c>0$,

$$
 \|F_y-F_{y'}\|>
 S_y^{1/20}D_y+S_{y'}^{1/20}D_{y'}. \qquad (5)
$$

Here $D_y$ denotes $D_0$ of the first triple. Disregard distances
$|y-y'|<\max(d_h(y),d_h(y'))$ at cost $O(n^{4-h})$.
Name $y$ so the first summand is larger or equal, and use $j,\rho$
from that triple. If (5) fails, the difference is at most
$\rho^{100}D_y$ by (3). Also $F_y$ is within $\rho^{90}D_y$
in coefficient norm of the graph $G_0$ interpolating $x,y,y'$.
Indeed $F_y-F_{y'}$ vanishes at $U_x$, so the residual at $y'$
is $O(\rho^{100}D_y |x-y'|)$ by boundedness of the derivative
of the base map. Inverting on $x,y,y'$ costs
$O(n^5/(|x-y'||x-y||y-y'|))$. The possibly very small
$|x-y'|$ cancels and the last two distances are at least
$n^{10}\rho$.

If $D_y\le\rho^{-20}W_j$ and $j$ is the class of $z$, fix
$x,z,y'$. The fixed plane $F_{y'}$ captures the later $y$ with
error strictly below $W_j$, so there are fewer than $k$
possibilities by greedy minimality. If $j$ is the class of $y$
instead, fix $x,y,y'$ and use $G_0$ to capture the later $z$.

If $D_y>\rho^{-20}W_j$ and $j$ is the class of $y$, fix
$x,z,y'$ and the class $j$. The form $F_{y'}-p_j$ has norm
$\gg D_y$ since $F_y-p_j$ attains magnitude $D_y$ at one
of its three sites. At $U_y$ its absolute value is at most
$W_j+O(\rho^{100}D_y)$, so (2) applies with $p=y$.
If $j$ is the class of $z$, fix $x,y,y',j$ instead, using
$G_0-p_j$ and (2) at $z$. Summing the $O(n^l)$ choices of
class loses less than the saving $h/40$. This proves (5).

### Removing triangles with many nearby labels

For a surviving $x,y,z$ call a label $a$ admissible when

$$
 d_w(a)\ge S^{2/K},\quad |a-x|,|a-y|\ge S^{2/K},\quad
 |F(U_a)-H_a|\le S^{1/8}D_0 .
$$

Delete triples with at least $n^{1-w/4}$ admissible labels.
For fixed $x,y$, the affine graphs through their lifts form
a line in coefficient space. Any admissible $a$ gives an
interpolating graph within $S^{1/10}D_0$ of $F$. Indeed the
base area on $x,y,a$ is
$\gg n^5\rho S^{4/K}\ge n^5 S^{7/K}$ by (3), enough to
absorb the inversion cost. Take a list along the line at rank
spacing $\lfloor n^{1-w/4}\rfloor$, starting at rank one,
among the interpolants from all labels other than $x,y$.
For each deleted triple one of these $O(n^{w/4})$ planes is
within $S^{1/10}D_0$ of $F$. The list is independent of $j,z$.

Count ordered quadruples $x,y,y',z$ for which both triples
were deleted. Outside the exceptional set in (5), fixing
$x,y,y'$ and the two list planes $P,P'$ gives

$$
 \|P-P'\|\ge (S_y^{1/20}D_y+S_{y'}^{1/20}D_{y'})/2,
$$


$$
 |(P-P')(U_z)|\ll \max(S_y,S_{y'})^{1/20}\|P-P'\|.
$$

As $d_w(z)\ge\max(S_y,S_{y'})^{2/K}$, there are at most
$2\lceil n^{1-w}\rceil$ possible labels $z$. Otherwise choose
three successively at mutual distances at least
$\max(S_y,S_{y'})^{2/K}$ using open disks. Their base area
would be $\gg n^{-5}\max(S_y,S_{y'})^{6/K}$, contradicting
the form bound since $\max(S_y,S_{y'})\le 2n^{10}(2n^{-10})^K$.
Summing list pairs costs $O(n^{w/2})$. The resulting number
of quadruples is $O(n^{4-c'})$ for some fixed $c'>0$,
including the earlier exceptions. Cauchy over $x,z$ gives
$O(n^{3-c'/2})$ deleted triples. In particular the cost of the
list pairs is only paid where (5) holds.

## 3. Handling the two small groups

For each fit $j$ and mesh cell $C$ of diameter at most its
dyadic upper scale $s$, put $T_a=\max(W_j,|H'_a|)$.
Partition $\operatorname{arsinh}(H'/W_j)$ into intervals of
length $s^{1/4}$. Differences within a bounded number of
consecutive intervals are $O(s^{1/4}T_a)$ in height $H'$,
by differentiation. Call an interval rich if it contains at
least $n^{1-v}$ points of $C$. For either endpoint $a=x,y$
in its own cell apply the following rule.

* In a rich interval use a fixed representative from that
  cell and interval.
* In a sparse interval with $T_a<s^{1/4}D_0$ use the base
  of a fixed representative of the whole cell and height
  $H'=0$.
* Otherwise count this triangle separately with $a$ as
  marked endpoint. If both endpoints qualify mark $x$.

In the first two alternatives the replacements change $U$
by $O(s)$ and $H'$ by $O(s^{1/4}D_0)$.

**Marked endpoint.** For fixed $j,C$ and endpoint role take
as sampling collection $\mathcal T$ the separately counted
triangles with this designation, counted once. Discard
collections smaller than $n^{3-v/20}$, since there are only
$O(n^{50u+l})$ collections. In any sampled triangle with
marked vertex $b$, the graph $F-p_j$ on bases of $C$ deviates
from $H'_b$ by at most

$$
 O(s\rho^{-4}D_0)=O(s^{1/2}T_b)
$$

by (3), (4), $s\le S$ and the marking rule.
Thus separation of $a,a'\in C$ by its open disk requires
$H'_b$ between their residual heights or within
$O(s^{1/2}T_b)$ of an endpoint. This uses the fact that the
lifted plane residual tests disk membership up to a common
orientation sign for the triangle.
Near an endpoint the inverse hyperbolic sine coordinates differ
by $O(s^{1/2})$, since the corresponding $T$ values are comparable
along the interval. This allows only $O(1)$ relevant sparse
intervals. Sorting $C$ by $H'$ with arbitrary tie-breaking gives

$$
 d_{\mathcal T}(a,a')\ll n^{-1+v/20}
 (|\operatorname{rank}(a)-\operatorname{rank}(a')|+n^{1-v}).
$$

Take $t=n^{v/4}$, $\epsilon=1/2$. Every vertex in $C$ is heavy
since $|C|\ge n^{1-v/20}$ and rank distances up to
$\lceil n^{1-3v/8}\rceil$ give disk distance at most $1/t$.
By D (1) the energy saving in the exponent is $\beta v/800$
per collection, up to logarithmic factors. This exceeds
$2(50u+l)$, so Cauchy over the collections followed by summing
their bounds retains a power gain.

## 4. A common order after both replacements

Specify $j$, the two endpoint cells and either the rich interval
or the zero-height option for each. There are at most
$n^{2v+101u+l}$ collections for large $n$. The replacements
$x_0,y_0$ are fixed lifted points on each collection, including
their heights. For a sampled triangle let $F_0$ interpolate the
replacements and $z$. Its base orientation is unchanged and

$$
 \|F_0-F\|\le S^{1/8}D_0/C_0
$$

for any sufficiently large fixed $C_0$ and all large $n$.
Indeed the $O(S)$ changes in bases preserve the lower bound
$\gg \rho^4$ on absolute area. By (4) the residual errors at
both replacements are $O((S^{1/4}+S\rho^{-4})D_0)$.
Inverting the base system and using (3) gives the bound.

Write $[x,y,z,a]$ for the determinant of the homogeneous lifts.
For any tested $a$ with $d_w(a)\ge S^{2/K}$ its sign agrees
with that of $[x_0,y_0,z,a]$ except on $O(n^{1-w/4})$ labels
per triangle, counting zeros as errors. Indeed a sign change
or zero forces $|F(U_a)-H_a|\le S^{1/8}D_0$ by the choice of
$C_0$. Labels at distance less than $S^{2/K}$ from $x$ or $y$
contribute $O(n^{1-w})$ possibilities in total, by covering
each disk by boundedly many disks of one third its radius and
then using an open disk about a qualifying label in each part.
All other errors count towards the deletion test of §2.

Test on all $z$ occurring in the given collection, so the
$d_w$ condition holds. Every tested label has nonzero image in
the two-dimensional quotient by the span of the homogeneous
representatives $x_0,y_0$, since its replaced base triple has
nonzero area. Fix coordinates on the quotient. The reference
signs are signs of sines of angle differences up to a common
factor. Sort labels by angle modulo $\pi$, with arbitrary
tie-breaking. Also record for each label its half of the full
angle range $[0,2\pi)$. For two labels of the same half,
differing nonzero reference signs require the sampled $z$ to
lie between their ranks. Endpoint ties giving a zero are counted
as errors. The orientation factor for actual disk membership
can depend on the triangle, since only agreement of the signs
for the two test labels is used.

Discard collections smaller than $n^{3-w/1000}$. In any remaining
collection the sum over tested $a$ of the probability of error
is $O(n^{1-w/4})$. All but $O(n^{1-w/8})$ of them therefore
have error probability at most $n^{-w/8}$. For two such good
labels in one half at overall rank distance $M$,

$$
 d_{\mathcal T}(a,a')\le 2n^{-w/8}+(M+1)n^{-1+w/1000}.
$$

Use D with $t=n^{w/20}$ and $\epsilon=1/2$. Partition the
order into blocks of length $\lfloor n^{1-w/16}\rfloor$ with
a possible final remainder, then split each block by the two
halves. Good labels in a piece have disk distance at most
$1/t$. Pieces containing fewer than $n/t^{3/2}$ good labels
cost $O(n^{1-w/80})$ such labels. All remaining good labels
are heavy. The exceptional triangles over all collections,
including the small collections, have a power saving by S since
$2v+101u+l<w/1000$. The other energies save $\beta w/4000$
per collection by D (1), more than twice the exponent in the
collection count. Cauchy over the collections retains a power
gain. Combining with §3 and the omissions gives a power gain
in the total energy. This contradiction proves (1).

## 5. Simultaneous scales for one large host

Fix any finite list of allowed pairs $(u_i,w_i)$ with
$w_i<u_{i+1}$. Apply (1) successively to the retained large sets,
each time rescaling their diameter to one, then return to the
original coordinates. All sizes encountered are $n^{1-o(1)}$
and all hosts are still near-extremal relative to their own
sizes. Write $N_i,D_i$ for the size and diameter before the
$i$th step in original units and put
$U_i=D_i N_i^{10} R_i^K$, $V_i=D_i N_i^{10} R_i$. Then

$$
 0<U_i\le V_i\le1,\qquad U_i\ge n^{-10K}V_i^K.
$$

On the final large host every ball of radius $U_i/3$ contains
at most $n^{1-u_i+o(1)}$ labels, by using a retained label
inside it and the defining lower bound on $d_{u_i}$ at that
step. The host can also be covered by at most $n^{w_i+o(1)}$
balls of radius $2V_i$. Use a maximal disjoint family of radius
$V_i$ balls centered at retained labels. Each such ball contained
at least $N_i^{1-w_i}$ labels at step $i$.
In particular $V_i/U_{i+1}\ge n^{(u_{i+1}-w_i)/2-o(1)}$ by
planar covering.

At all these finitely many scales one can take dyadic squares
of sides comparable to $U_i/10$ or $V_i$ and regularize
populations from fine to coarse, losing a factor $n^{o(1)}$.
At each step retain a dyadic class of populations capturing a
logarithmic fraction of the remaining points. On the resulting
large host one has nested partitions with counts at least
$n^{u_i-o(1)}$ at $U_i$ and at most $n^{w_i+o(1)}$ at $V_i$,
each level with comparable fiber sizes. One may insert any
fixed finite list of additional common scales before regularizing.

These conclusions do not guarantee bounded branching or a selected
regularized level whose count is between $n^{u_i}$ and $n^{w_i}$.

[Exact checks](experiments/sync.py) cover exponent margins,
cancellation and determinant signs in finite examples.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. They await external review.
