# Changing the circumdisk metric by restricting the sample

For a finite set $P$ in general position let $d_P(a,c)$ be the
probability that a uniformly random unordered triangle of $P$
has exactly one of $a,c$ inside its open circumdisk. We give
examples with at most $O(n/t^2)$ points in each ball of radius
$1/t$ on the full sample at small polynomial scales. In each of 16
equal parts, the recomputed balls contain at least a constant
times $nt^{-3/2}$ points at the same scales. In both
directions the estimates hold under arbitrary sufficiently small
perturbations into general position. The estimates concern the
full triangle collection of the indicated set. This working note
is outside the submitted [circumdisk paper](../disks.md).

## Construction

Let $l=2^d$, $n=16l^2$, $r=\exp(-n)$ and $\varepsilon=\exp(-n^6)$.
For $1\le h\le2d$ put

$$
 M=10(2d)^4,\qquad E_h=1+Mh+M^2h^2+M^3h^3+M^4h^4.
$$

Sums of at most four of the $E_h$ determine the multiset of
indices. There are no carries in base $M$, so the number of
summands and their first four power sums can be recovered.
Newton's identities give the multiset. The $E_h$ are increasing
positive integers, with $E_{2d}=O(d^{20})$.

Let $P$ consist of one copy at each $p\in\{0,1,2,3\}^2$ of

$$
 p+\varepsilon(X\times Y),\qquad
 X=\left\{\sum_{i=1}^d u_i r^{E_{2i}}:u_i\in\{0,1\}\right\},
 \qquad
 Y=\left\{\sum_{i=1}^d v_i r^{E_{2i-1}}:v_i\in\{0,1\}\right\}.
$$

Perturb into general position. For each sufficiently large $d$
all results hold for every such perturbation below a positive
tolerance depending on $d$. It suffices to preserve a finite
list of strict inequalities on the original labels, unless the
compactness argument for projective charts is also desired.
Generic perturbations can make all radii distinct.

## Full metric

Index the ordered axis values in each copy by $i,j$ from 1 to $l$.
For labels $a,c$ in the same copy,

$$
 d_P(a,c)\gg \frac{(|i_a-i_c|-1)_++(|j_a-j_c|-1)_+}{l}.
$$

Choose signs $\sigma,\tau\in\{-1,1\}$ with $p+(2\sigma,0)$ and
$p+(0,2\tau)$ still in the grid. For the first coordinate use
one vertex from the copy at $p+(2\sigma,0)$ and one from that
at $p+(\sigma,\tau)$, together with a vertex $z$ in the copy
at $p$ with strictly intermediate first index. The circumcenter
is $p+(\sigma,0)+O(\varepsilon)$ by smoothness at the limiting
noncollinear triple. For $b=a,c$ the signed disk test at $b$
is the difference between the squared distances of $b$ and
$z$ to that same center. Before perturbation this equals

$$
 -2\sigma\varepsilon(X_{i_b}-X_{i_z})+O(\varepsilon^2).
$$

A nonzero axis gap is at least $r^{E_{2d}}/2\gg\varepsilon$.
Thus the signs are opposite, and each intermediate index gives
$l^5$ distinct separating triangles. Use the other axial center
and second index for the other term.

For any $1\ll t\le l$ and any $a\in P$, the ball of radius $1/t$
in $d_P$ has size $O(n/t^2)$. In each copy containing a member,
apply the preceding estimate to that member and the others
using the triangle inequality. Hence no point is heavy at any
fixed dimension deficit for $t\to\infty$ in this range.

## Recomputing inside one copy

Let $Q$ be one of the copies and $N=|Q|=4^d$. For large $L$
with $m=\lceil 3L/2\rceil\le d$ we claim

$$
 d_Q(a,c)\ll4^{-L}
$$

whenever the first $m$ bits in each axis of $a,c$ agree.

Work in the local copy, undoing the similarity. With $x,b,z$
the three sampled labels, consider the two determinants with
rows $(1,u,v,u^2+v^2)$ at $x,b,z$ and respectively at $a,c$,
where $u,v$ denote the actual planar coordinates. Opposite
sides of the disk require opposite signs or a zero, by the
common nonzero signed area of $xbz$ after perturbation.

Before perturbation, regard the digit weights as $2d$ independent
variables. Each determinant is an integer polynomial of total
degree at most four with sum of absolute coefficients $O(d^4)$.
If its truncation to the first $L$ bits of each axis is nonzero
as a polynomial, some term with exponent at most $4E_{2L}$
survives specialization at the powers of $r$, even with the
remaining digits present. Indeed distinct monomials have distinct
exponents. Since $E_{2m+1}>4E_{2L}$ when $m<d$ and $L$ is large,
all terms up to $4E_{2L}$ are identical in both determinants.
Their first nonzero term determines the same strict sign since
$d^4r=o(1)$. This persists under sufficiently small perturbations.
For $m=d$ the claim is immediate.

It remains to bound the probability that the truncated polynomial
is zero. Among the four labels $x,b,z,a$ write $j_x,j_y$ for the
numbers of distinct $L$-bit words in the two axes. We claim an
identity requires $(4-j_x)+(4-j_y)\ge2$. The vectors of the four
first or second coordinates vary independently in linear spaces
$U,V\subset\mathbb R^4$ as the weights vary. An identity implies

$$
 \det(1,u,v,u^2)=\det(1,u,v,v^2)=0\qquad (u\in U,\ v\in V)
$$

by scaling one axis, with vector powers taken coordinatewise.
If $j_x=3,j_y=4$, choose $u$ with three distinct entries, so
$1,u,u^2$ span all vectors equal on the repeated pair. Some
$v$ separates that pair, impossible. The reversed case is the same.

If $j_x=j_y=4$, both spaces enlarged by constants have dimension
at least three, since four distinct binary words cannot lie on
an affine line. For every $u$ with four distinct entries,
$V+\mathbb R1$ lies in the span of $1,u,u^2$, hence equals it.
Thus $U+\mathbb R1=V+\mathbb R1$ by density and the dimension
bounds. This common three-dimensional space contains $u^2$
for every $u\in U$ by continuity, hence is closed under squaring
even after adding constants. By polarization it is closed under
multiplication. It would contain $1,u,u^2,u^3$ for a vector with
four distinct entries, a contradiction.

For fixed $a$ and independent uniform $x,b,z$, two such losses
of distinctness cost $O(2^{-2L})$ by exposing the words in each
axis and counting repetitions. Conditioning the three sampled
labels to be distinct changes the bound by at most a constant.
This proves the claim uniformly for every $a$.

Consequently for any $t=N^\tau$, $0<\tau\le1/1000$ fixed, choose
$L=\lceil\log_4(Ct)\rceil$ with $C$ sufficiently large. Every
ball of radius $1/t$ in $d_Q$ contains at least $N4^{-m}\gg
Nt^{-3/2}$ points. In particular every point is heavy for any
fixed deficit less than $1/2$. This gives the selection gain
by the circumdisk theorem on $Q$ itself. Thus an obstruction on
the full sample need not persist on a positive fraction.

## Other criteria

These examples can also be taken to miss the following three
geometric criteria on every subset of size $n^{1-o(1)}$.

* The annulus bound misses them. From any one label the distances
  lie in $O(d)$ factor-two windows by the first differing bit or
  the distance between centers, even after small perturbations.
  For an arbitrary origin choose a nearest label as in the
  annulus argument of [the digit example](digits.md).
* No bounded projective lift chart gives polynomial ball growth.
  The proof under “Bounded projective charts” in the digit example
  applies verbatim to each copy with the following changes. The
  exponent gaps on each axis are at least one, and all differences
  $E_{2i}-E_{2j-1}$ are distinct by the two-summand property.
  Thus in each derivative rectangle at most one pair of digit
  sizes can have ratio in $[r^{1/4},r^{-1/4}]$. The proof uses
  only these two spacing properties of the weights. Each axis
  still has $l$ distinct values, so the perturbation argument
  discards at most $O(l)$ exceptional labels per copy. There
  are only 16 copies.
* The separated cluster criterion in [G §1](../gaps.md) fails. After rescaling
  the subset to diameter at most one, let $c$ be the resulting
  local scale in a copy used on $n^{1-o(1)}$ labels. A prefix of
  length $j$ in the interleaved bits has population at most
  $4^d/2^j$. Two labels first differing at $h$ have distance
  between $c r^{E_h}/2$ and $2c r^{E_h}$, with these margins
  valid after small perturbations. Fix $0<a<1/100$ and put
  $j=\lfloor ad\rfloor$. At least two prefixes of length $j$
  occur, so $c\le2r^{-E_j}$. For a stronger bound use
  $i=\lfloor j/2\rfloor$ in place of $j$, giving
  $c\le2r^{-E_i}$. There must be $n^{a-o(1)}$ or more clusters
  meeting the copy, but only $2^j\le n^{a/2}$ prefixes of length
  $j$. Their minimum separation therefore satisfies
  $\rho\le 2c r^{E_{j+1}}$. For each fixed $D\ge 100$,

  $$
   \rho^D/c\le 2^{2D}r^{D E_{j+1}-(D-1)E_i}=o(r^{E_{3j}}),
  $$

  since $E_i/E_j\to1/16$ and $E_{3j}/E_j\to81$.
  Each cluster of diameter at most $\rho^D$ can then meet only
  one depth $3j$ prefix, giving at most $n^{1-a/2+o(1)}$
  labels in the copy, impossible.

Finally the precise [constant-ratio binary hierarchy](../binary.md) hypothesis
also fails on sets of size $n^{1-o(1)}$. Such a full tree of
depth $2d-o(d)$ would realize a sequence of distances comparable
to $s r_0^k$ for every $0\le k<2d-o(d)$, with constants fixed
and $0<r_0\le n^{-90}$. Distances between copies account for
at most a bounded initial segment. The remaining log-distances,
divided by $\log r$, give distinct increasing integers from the
list $E_1,\ldots,E_{2d}$ up to a common translation and $o(1)$
errors. Since they are within $o(1)$ of an arithmetic progression,
their integer second differences vanish. They omit only $o(d)$
entries, so include three consecutive entries of this strictly
convex list, impossible.

These obstructions concern the indicated hypotheses only. Neither
the restricted metric calculation nor the full-sample obstruction
proves an unrestricted gain.

The [exact experiment](../experiments/restriction.py) uses a smaller
two-digit example with exponents 1, 5, 25 and 125 which also give
distinct monomials up to degree four. It checks all four-label
determinants, a sample of probes at the exterior centers, and larger
exponent lists from the construction. The [variable scale argument](variable.md)
also applies to each single copy.

OpenAI Codex (GPT-6) and its agents developed these research notes at
Fahd Afwallah's request. They have not been independently verified by a human.
