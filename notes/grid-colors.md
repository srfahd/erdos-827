# An abstract coloring with simultaneous bounds on matched agreements

**Fahd Afwallah · 22 December 2026 · Research proof for review**

The [block construction](../block-colors.md) violates an incidence
test on matched pairs of bases. We give a different abstract coloring
which satisfies that test at every scale. In fact it satisfies a
bound for **every subfamily of ordered quadruples**, with the
agreement counts taken on the whole vertex set. It still realizes
the two energy exponents and the rainbow exponent of the
[current general estimate](../harmonic-threshold.md).

This is a limitation of several counting arguments for
[Erdős 827](https://erdosproblemaday.com/problem/827).
The vertices have auxiliary grid coordinates used to construct the
colors. **The colors are not circumradii.**

## 1. Statement

Use the constants
$$
 d=\frac{2703}{8747},\quad g=2-3d=\frac{9385}{8747},\quad
 r=\frac12-d,\quad \kappa=g/5,\quad \tau=4d-1,\quad \omega=4-4d .
$$
Thus $r=0.190979\ldots$, $\kappa=0.214587\ldots$,
$g=1/2+3r$, $\tau=1-4r$ and $\omega=2+4r$.
Write $\lesssim$ for a bound allowing any fixed positive power
of $n$ as a loss. Take $n=N^2$ with $N$ a sufficiently large
power of two.

Color the unordered triples of a vertex set $P$ of size $n$.
For a base $e=\{a,b\}$ the entry at $x\notin e$ is the color
of $xab$. Write $m_R$ and $m_{x,R}$ for total and pinned triple
multiplicities of color $R$, and $\alpha$ for the largest size
of a set with no repeated triple color. Let $d(e,f)$ count the
pivots outside both bases where their entries agree.

**Theorem.** There are colorings with all the following properties.

* Each color occurs at most once on any edge. The palette has
  $\Theta(n^g)$ realized colors,
  $\sum_R m_R^2\asymp n^{6-g}$,
  $\sum_{x,R}m_{x,R}^2\asymp n^{5-g}$ and
  $\alpha=n^{\kappa+o(1)}$.
* Any two prescribed entries at distinct pivots occur together on
  $O(n^{5/2-2g})$ bases, and any three on $O(1)$ bases. A single
  order on the colors satisfies the
  [separator property](../paired-pivots.md#1-nearby-pivots-and-ranks)
  on every list, at every scale. Some dyadic class has minimum
  parameter $V\asymp\sqrt n$ in both the
  [row](../row-masses.md) and [rank](../rank-width.md) tests.
* Over disjoint bases,
  $\sum d(e,f)(d(e,f)-1)\lesssim n^{6-2g}$.
  For every family $\mathcal Q$ of $w\ge1$ distinct ordered
  quadruples $(a,b,c,h)$ of four distinct vertices, writing
  $e=\{a,b\}$ and $f=\{c,h\}$, we have
  $$
     \sum_{\mathcal Q}d(e,f)
       \lesssim \min\{w n^\tau,\ w+n^{2-g}w^{3/4}\}.             \tag{1}
  $$
  In particular for every partition of $P$ into parts of size
  at most $M$, take the quadruples with $a,c$ in a common part
  and $b,h$ in a common part. Their off-diagonal count is
  $$
       \lesssim n^3\min\left\{
          (M/n^{2r})^2,\ (M/n^{2r})^{3/2}\right\}.              \tag{2}
  $$

At $M=\sqrt n$ the exponent in (2) is $5-g-3/4<2458/761$,
passing the test in [block colors §6](../block-colors.md#6-a-quantitative-difference-from-the-plane).
The two terms of (1), ignoring the harmless linear term at
the balance, meet at $w=n^\omega$ with value $n^3$.
For comparison, put $a_0=280/761$, $b_0=726/761$ and
$\lambda=35/761$. The right side of (1) is bounded up to
a constant by
$$
           n^{a_0} w^{b_0} (n^4/w)^{-\lambda/12}.               \tag{3}
$$
This follows by comparing at $w=n^\omega$ and using
$3/4<b_0+\lambda/12<1$, with $a_0+4b_0>4$ to cover the
linear term for $w\le n^4$. At $w=n^4/D^4$ this is the scale
of the harmonic incidence estimate after its motion saving.
We only compare numerical bounds. In particular (1) does not
test incidences on arbitrary subsets of **pivots** or supply
the motion assignments of the geometric proof.

## 2. Bins and small squares

Take $P=\{0,\ldots,N-1\}^2$. Distances below are in grid units
in the maximum norm unless stated otherwise. Set
$$
       W=\lceil n^{3r}\rceil,\qquad
       R=2^{\lfloor\log_2(c_0 n^r)\rfloor},
$$
where $c_0>0$ is a sufficiently small absolute constant.
In the construction $R$ denotes a side length. Partition into
axis-parallel squares of side $R$, called boxes. Order the
vertices lexicographically by box index and then lexicographically
within each box. In each unordered triple list its vertices in
this order. Write their normalized complex coordinates, obtained
by dividing by $N$, as $u,v,w$ and their unnormalized vector
offsets from the lower left corners of their boxes as $p_1,p_2,p_3$.

Use the real polynomial
$$
 \Phi(u,v,w)=\operatorname{Re}\big(
       100u+(200+100\mathrm i)v+(300+300\mathrm i)w
        +u^2v+v^2w+w^2u+uv+vw+wu\big).
$$
Independently for every ordered list of three boxes in
nondecreasing order, allowing repetitions, choose four random
parameters $z,\sigma_1,\sigma_2,\sigma_3$. The seven scalar
coordinates are independent uniform on $[-1,1]$, with $z$ scalar
and each $\sigma_i$ a real two-vector. All triples with that box
list use the same parameters. Their bin is
$$
   F=\left\lfloor N\Phi(u,v,w)+Rz+
                       \sum_{j=1}^3\sigma_j\cdot p_j\right\rfloor .
                                                                    \tag{4}
$$
There are $O(N)$ possible bins. The final color will be
$(F,\ell)$, $1\le\ell\le W$, ordered lexicographically.

Here are useful uniform bounds on (4). In each of the three roles
the gradient of $\Phi$ differs from its linear part by a vector
of length at most $4+2+2\sqrt2<9$. For instance the complex
derivative inside the real part for the first role, excluding the
linear term, is $2uv+w^2+v+w$. Thus the horizontal derivative
of the expression before taking the floor in grid units is
greater than one when the boxes and roles are fixed. All
derivatives of first order are bounded. Also any two of the
three gradients at the box corners, after adding the respective
$\sigma_i$, give a two by two matrix with uniformly bounded
inverse. Indeed the three original linear vectors are
$(100,0),(200,-100),(300,-300)$. Their pairwise absolute
determinants are at least $10000$, and perturbing each vector
by less than $11$ changes each determinant by less than
$11(224+425)+121<10000$.

Fix two vertices and a target bin. At each fixed vertical
coordinate of the third vertex there are $O(1)$ choices for
its horizontal coordinate. For any one role the unperturbed
expression must be within $O(R)$ of the target, confining
the horizontal coordinate to an interval of length $O(R)$.
It meets $O(1)$ boxes along that row. In each box and role
the derivative bound gives at most one possibility. Thus there
are $O(N)$ choices in all, and $O(R)$ in any square of side
$O(R)$.

For the separator assertion use dyadic square cells of side
$L\asymp\sqrt h$ at the desired cell capacity $1\le h\le n$.
Fix a base and a separator. For $L\ge R$, cells where the role
of the variable vertex changes cost $O(N/L)$, since the base
vertices' boxes cut the lexicographic order at two places.
More explicitly, a box-index initial segment consists of full
columns followed by part of one column, and changes inside
a base vertex's box can affect only its containing cell.
In a fixed role every split requires the unperturbed expression
to be within $O(L)$ of the separator bin at the cell center,
by the derivative bounds and the $O(R)$ perturbation. Thus
there are $O(1)$ such cells per horizontal row of cells.
For $L<R$ first keep the $O(N/R)$ possibly split boxes.
Within each, the same count gives $O(R/L)$ split cells,
using the perturbed formula in each role, with the within-box
lexicographic order handling the role boundaries. The estimates
include separators inside a bin since the floor then differs
from the separator bin by zero on a possible tie. Restricting
to a list only requires testing a separator between the two
successive selected colors. This proves the claimed $O(N/L)$
bound for any choice of the second coordinates.

## 3. Restricting the possible pivots

For two disjoint bases $e,f$ let $s(e,f)$ be the minimum over
both matchings of the maximum of the two matched distances.
We show that with probability tending to one in (4), for all
$e,f$ with $s=s(e,f)>R$ the number of pivots giving equal bins is
$$
                           O(n\log n/s).                        \tag{5}
$$

First fix the roles of the pivot in the two triples. The order
of the two vertices of either base is already fixed. Write $X$
for its normalized complex coordinate. The unperturbed difference
of the two values of $\Phi$ is
$\operatorname{Re}(A X^2+B X+C)$. For different pivot roles,
the difference of the two linear coefficients has modulus at least
$100$, and $|A|\le 2\sqrt2$. For the same pivot role use cyclic
order, with normalized coordinates $v,w$ in the next two roles.
The quadratic and linear coefficients before subtraction are
$v$ and $c+w^2+v+w$ for the appropriate constant $c$.
Consequently
$$
 |A|+|B|\gg s/N
$$
in both cases. In fact in the same role the differences control
$|v-v'|$ and $|w-w'|$ since $|1+w+w'|\ge1$, and the corresponding
matching has maximum distance at least $s$.

For clarity, on a fixed bounded square the area where
$|\operatorname{Re}(A X^2+B X+C)|\le t$ is
$O(t(1+\log n)/(|A|+|B|))$ for the bounded coefficients here
and $t\ge1/N$. When $|B|$ is a sufficiently large multiple of
$|A|$, a directional derivative is bounded below by a constant
times $|B|$ in a fixed direction, so integration along lines
suffices. Otherwise complete the square and rotate, obtaining
$2|A|YZ$ plus a real constant in bounded translated coordinates.
Integrating the length bound $O(\min(1,t/(|A||Y|)))$ proves
the estimate. The lattice count follows by thickening each
grid point to a square of side $1/N$ and increasing $t$ by
$O(1/N)$ using the derivative bound.

Equal bins require the unperturbed difference to be $O(R/N)$.
Summing over the boundedly many roles, at most
$O(n R\log n/s)$ pivots meet this necessary condition.
For each such pivot outside the boxes of the four endpoints,
its two box lists are different. Otherwise there is a matching
within boxes, contrary to $s>R$. Condition on all parameters
of those lists except the scalar shift $Rz$ of the first list.
That shift makes the probability of equal bins at most $O(1/R)$.
The expected count is $O(n\log n/s)$.
The counts from different pivot boxes outside the endpoint
boxes are independent, because those boxes identify their
respective lists, and each count lies in $[0,R^2]$.
For independent variables $Y_i\in[0,B]$ with total mean at
most $\mu$, convexity gives
$$
       \mathbb E\exp(\textstyle\sum_i Y_i/B)
                         \le\exp((\exp(1)-1)\mu/B).
$$
With $B=R^2$ and $\mu=C n\log n/s$ we have $\mu/B\gg
n^{1/2-2r}\log n$. This gives (5) by the exponential Markov
bound and a union bound over all quadruples, including
the $O(R^2)$ pivots in endpoint boxes in the final estimate.

## 4. The coloring law and the agreement estimates

On the triples make a graph joining two distinct triples of the
same bin in either of the following situations.

* They share a vertex pair.
* They share a vertex $x$, the two remaining pairs of vertices
  can be matched at distances at most $R$, and $x$ is at
  distance greater than $R$ from all four remaining vertices.

The first rule gives maximum degree $O(N)$. For the second,
choose the shared vertex, then one matched vertex in $O(R^2)$
ways, then the remaining one in $O(R)$ ways by the bin bound
in §2. Choose $c_0$ so small that the total degree is at most
$W/16$ for all large $n$. This is possible since $R^3\le c_0^3 W$
and $N=o(W)$. Conditional on the bins choose the second
coordinates uniformly over all proper $W$-colorings of this
graph, a nonempty finite set by greedy coloring.

Given all the other second coordinates, any one vertex of this
graph has at least $W-W/16$ available choices, all equally
likely. The upper probability bound $2/W$ for any specified
choice also holds given any information on the other vertices
by averaging. Thus prescribed choices on $j$ distinct triangles
cost at most $(2/W)^j$ in probability. Equalities in disjoint
pairs of triangles cost at most $2/W$ per pair by first exposing
one triangle per pair.

The multiplicity calculation in
[block colors §2](../block-colors.md#2-multiplicities) now applies.
For a fixed bin and one pivot there are $O(N^3)$ possible bases
by the $O(N)$ bound on the last vertex, and globally $O(N^5)$
triples. At $j$ fixed pivots, $q$ different bases disjoint
from the pivots involve $jq$ distinct triples, so the probability
of $q$ bases on given entries is at most
$\binom{C N^3}{q}(2/W)^{jq}$. Use $CN^5$ and $j=1$ for an
unpinned label. Binomial bounds and a union bound over the
polynomially many choices give, with probability tending to one,
$$
 m_{\text{color}}\ll N^5/W,\qquad
 m_{x,\text{color}}\ll N^3/W,\qquad
 k_{xy}\ll N^3/W^2,\qquad k_{xyz}<40 .
$$
For the last bound $3+3g+40(3-3g)<0$. For the first three take
sufficiently large constant multiples of the displayed bounds,
each growing as a fixed positive power. The energy estimates and
number of colors follow by the total triple count, Cauchy–Schwarz
and the palette size $O(NW)$.

For fixed disjoint bases with $s>R$, condition on bins satisfying
(5). Testing any $j$ pivots for agreement uses $j$ disjoint
pairs of triangles. Thus the probability of at least $j$
agreements is bounded by
$\binom{\lfloor Cn\log n/s\rfloor}{j}(2/W)^j$.
For $s\le R$ the second graph rule leaves at most $O(R^2)$
possible pivots, all near an endpoint. As $R^2/W=O(n^{-r})$,
a sufficiently large fixed $j$ works for the latter case.
Taking a union bound gives simultaneously
$$
       d(e,f)\ll
       \begin{cases}
           1 & s\le R,\\
           (1+n/(Ws))\log n & s>R .
       \end{cases}                                             \tag{6}
$$
There are $O(n^2 z^4)$ ordered quadruples with $s\le z$
for any $1\le z\le N$. Hence $\sum 1/s\ll n^{1/2} w^{3/4}$
over any $w$ quadruples, by ordering them by increasing $s$.
Together with $n/(WR)\asymp n^\tau$ this gives (1).
Substituting $w\le n^2 M^2$ in the first term of (1)
gives the first term of (2). For the second term we will
also control the linear loss in (1) when $w$ is large.

For the second factorial moment the conditional expectation is
$$
       O\left(\frac{n^2\log^2 n}{W^2}
                   \sum_{e,f}\frac1{s(e,f)^2}\right)
                 \ll n^5\log^2 n/W^2 .
$$
Indeed $O(R^2)\ll n/s$ also for $s\le R$ and the sum of
inverse squares is $O(n^2 N^2)$ by dyadic summation.
Markov's inequality gives the claimed bound with one further
logarithm.

To finish (2), fix any partition of capacity $M$. By (5) and
the near-endpoint restriction at $s\le R$, the graph on
triangles testing all possible matched agreements has at most
$C n^3 M^{3/2}\log n$ edges. Here take one test per unordered
pair of triples and restore the bounded ordering multiplicity
afterwards. This count follows from the same inverse-distance
sum with $w\le n^2 M^2$. Reveal the second coordinates in
any fixed order. At a triangle let $d_-$ be its number of
earlier neighbors in the test graph and $Y$ the number of
these tests giving equality. Conditional on the past,
$\mathbb E Y\le 2d_-/W$. Also $Y\le C M$ deterministically.
Indeed choose the common pivot in three ways and one endpoint
of the other base in the prescribed part. The edge of that
endpoint with the pivot admits at most one third vertex with
the given color by properness. Allow both matchings.

The convexity estimate of §3 applies by successive conditioning,
with $B=CM$ and $\mu=C' n^3 M^{3/2}\log n/W$.
Here $\mu/B\gg n^{3-3r}\log n$, so a union over all at most
$n^n$ partitions gives a bound $O(\mu)$ simultaneously.
This supplies the second term of (2) without any linear loss.

## 5. Finding enough permissible tests inside a proposed rainbow set

Put
$$
       k=\left\lceil n^\kappa(\log n)^{100}\right\rceil,\qquad
       \sigma=7/50 .
$$
We will prove that with probability tending to one over the
bin parameters, every $k$-set contains
$\gg k_0^6/N$ unordered pairs of different triples of the same
bin **not** joined by the graph of §4, with
$k_0=k/(\log n)^{25}$. These will be the tests of §6.

Fix a $k$-set. Keep one residue class of box indices modulo
three in each coordinate, retaining at least $k/9$ points.
Distinct retained boxes have mutual distance greater than $R$.
Take dyadic square side lengths
$1=L_0<L_1<\cdots<L_J=R$, with successive ratios at most
$2n^{1/100}$ and $J\le20$. For example take
$L_j=2^{\lceil j\log_2(R)/20\rceil}$ for large $n$.
Starting with $j=1$ and proceeding to $J$, retain a largest
class by point count of occupied squares with population in
one dyadic range $[s_j,2s_j)$. Keep every point in each
retained square. At most $O(\log n)$ is lost as a factor per
level. Since the partitions are nested, finer occupied squares
still have their designated sizes. We obtain a set of size
$K\ge k_0$, with $q$ occupied boxes each of population in
$[s,2s)$, $s=s_J$. Set $s_0=1$.

We use the strict inequalities
$$
  3\sigma/2>r,\qquad 4\sigma+1/2-r>4\kappa,\qquad
  2\kappa>3\sigma,\qquad 2\kappa+r>1/2,\qquad
  (3\kappa-1/2)/3>1/100 .                                    \tag{7}
$$
They follow by substituting the fractions of §1.

### Large box populations

Suppose $s\ge n^\sigma$. If $q=1$, all triples on the
retained points use $O(R)$ bins by bounded derivatives.
Their equal-bin pair count, including diagonal terms, is
$\gg K^6/R$ by Cauchy–Schwarz. The diagonal and shared-edge
terms cost $O(K^4)$, negligible since $K^2\gg R$ with a power
to spare. The second graph rule never applies inside one box.

For $q\ge2$ consider each ordered pair of different occupied
boxes $I,J'$ and triples with two vertices from $I$ and the
third from $J'$. Expand (4) before flooring about the three
box corners. The result is a constant plus three linear forms
in the offsets with error $O(R^2/N)=o(1)$, by the second
derivative bound. Write $A,B$ for the two linear forms in
the roles occupied by $I$. They are fixed throughout this box
list and their matrix has uniformly bounded inverse by §2.

There is a subset of $\gg s$ points of $I$ on which at least
one of $A,B$ takes at most $O(\sqrt s)$ points into any
interval of length one. To see this, for each form call a
unit interval $[j,j+1)$ with integer $j$ heavy if it contains
more than $C\sqrt s$ points in projection. There are at most
$2\sqrt s/C$ heavy intervals per form. The intersection of a
strip from each family contains $O(1)$ grid points by the
inverse bound. For sufficiently large fixed $C$, fewer than
$s/2$ points lie in heavy intervals of both families.
Keep a large subset avoiding the heavy intervals in one
projection. An arbitrary unit interval meets only a bounded
number of the integer intervals.

Restrict both vertices of $I$ to this subset. The
$\gg s^3$ remaining triples use $O(R)$ bins, giving
$\gg s^6/R$ ordered equal-bin pairs including the diagonal.
At a fixed vertex of $J'$ and a fixed bin there are only
$O(s^{3/2})$ possible pairs from $I$, by choosing the other
role first and using the dispersed projection for the last
role. The error in the expansion increases the interval length
by a bounded amount. Thus all pairs with the same vertex in
$J'$ cost $O(s^{9/2})$, negligible by (7). Sharing the two
vertices of $I$ costs $O(s^4)$. A sole shared vertex in $I$
cannot trigger the second graph rule because another endpoint
lies in its box. Hence $\gg s^6/R$ tests are available per
ordered box pair. These use disjoint lists of triples for
different ordered box pairs, so their total is
$$
        \gg q^2 s^6/R\gg K^2 s^4/R\gg K^6/N
$$
by (7). This case is deterministic.

### Small box populations

Now suppose $s<n^\sigma$. Then $q^3\gg k\log n$ with power
to spare by (7) and $q\ge k_0/(2s)$. Use only triples with
three different box indices. Call one choice of three boxes
a class. There are $\asymp q^3$ classes each with $\asymp s^3$
triples. Define
$$
           H=\max_{0\le j\le J} s_j^3/L_j,\qquad Z=K^3/N .
$$

In every class the sum of squared bin populations is
$\gg s^3 H$. Indeed for fixed $j$ split by the three squares
of side $L_j$ containing the vertices. Each such subcollection
has at least $s_j^3$ triples and uses $O(L_j)$ bins, by (4)
with one box list and fixed roles. Its sum of squares is at
least a constant times its size times $s_j^3/L_j$.
Sum and then maximize over $j$.

Within a class, the expected number of equal-bin pairs of
different triples sharing at least one vertex is at most
$$
              C s^3 n^{1/100}H^{2/3}.                         \tag{8}
$$
Fix the first triple and a shared role. For the other two
roles let $t\ge1$ be the larger displacement from the first
triple in grid units. If $L_{j-1}\le t<L_j$, there are
$O(s_j^2)$ choices, since each displacement reaches only
boundedly many squares of side $L_j$ from its starting
position. In the difference of the two expressions before
flooring, one scalar coordinate of a random slope has
coefficient of modulus $t$. Conditioning on the remaining
coordinates bounds the chance of equal bins by $O(1/t)$.
Now $s_j^2/L_{j-1}\ll n^{1/100} s_j^2/L_j
\le n^{1/100}H^{2/3}$, proving (8).

Expose the parameters of the classes in a fixed order.
The conditional expected number of equal-bin pairs from the
current class to earlier classes sharing a **vertex pair**
is $O(s^3 K/R)$. Indeed each current triple has $O(K)$ such
earlier triples and the current independent shift $Rz$ gives
probability $O(1/R)$ per target. The second graph rule cannot
apply between different classes, since distinct occupied
boxes have mutual distance greater than $R$.

Call a class good if both counts are at most ten times
their respective upper bounds. Given the earlier exposures,
the chance of failure is at most $1/5$ by Markov's inequality
and the fresh slopes and shift. The probability that at least
half the classes fail is $\exp(-\Omega(q^3))$. Indeed, with
$m=\binom q3$ classes, a union bound and successive conditioning
give at most $2^m(1/5)^{\lceil m/2\rceil}$.
The pruning and ordering can be fixed
deterministically for each original $k$-set. A union bound over
at most $n^k$ sets therefore leaves, with probability tending
to one, at least half the classes good for every set in this
case.

Retain only good classes. Their $\gg K^3$ triples give a sum
of squared bin populations $\gg K^3 Z$ by the global $O(N)$
bin count. It is also $\gg K^3 H$ by adding the within-class
lower bounds. The diagonal and all costs of forbidden pairs
together are at most
$$
      O\big(K^3(1+n^{1/100}H^{2/3}+K/R)\big)
                   =o\big(K^3\max(H,Z)\big).
$$
Here $Z=n^{3\kappa-1/2+o(1)}$, so
$n^{1/100}H^{2/3}/\max(H,Z)\le n^{1/100}Z^{-1/3}=o(1)$
and $(K/R)/Z=N/(RK^2)=o(1)$ by (7). Converting to unordered
pairs gives the claimed $\gg K^6/N$ tests.

## 6. The rainbow bound and simultaneous choices

Fix bins satisfying (5) and §5. For a $k$-set, if any bin
contains more than $W$ of its triples, the set cannot be
rainbow. Otherwise its graph of permissible tests on triples
has maximum degree at most $W$. As in
[block colors §4](../block-colors.md#4-bounding-the-rainbow-size),
greedily split its edges into at most $2W$ matchings and
take the largest $\lfloor W/4\rfloor$ of them, or all if
fewer. At least a constant fraction remain, with maximum
degree at most $W/4$.

Test their inequalities successively. After any previous
successes, the law is the uniform proper coloring on the
original graph with the previous test edges added.
The next pair is nonadjacent. Given all other colors, its
two choices are independent and uniform, with each palette
missing at most $W/16+W/4$ colors. The overlap has at least
$W/3$ members. Thus the chance of equality is at least
$1/(3W)$ conditionally on all previous successes. The chance
that the $k$-set is rainbow is at most
$$
                   \exp(-\Omega(k_0^6/(NW))).
$$
Since $k_0^6/(NW)\gg k\log n$ with logarithmic room by the
choice of $k$, the union over all $k$-sets costs $o(1)$.
The failures in §4 also cost $o(1)$, uniformly for these bins.
This proves simultaneous existence. The converse lower bound
$\alpha\gg n^{g/5}$ follows by sampling as in
[block colors §4](../block-colors.md#4-bounding-the-rainbow-size).
There are no conflicts on four vertices, and the five- and
six-vertex counts are bounded by the pinned and total energies.

## 7. Row and rank costs

The multiplicity bounds of §4 give a dyadic class with
$L\asymp n^g$ colors and $t=un^3$ records with $u\asymp1$.
Indeed discard the colors below a sufficiently small constant
times $n^{3-g}$ in total population. This costs a small fraction
of the triples and leaves only boundedly many dyadic ranges.
As in [block colors §3](../block-colors.md#3-second-moment-and-ranks),
for every row budget $B$ we have
$$
       S(B)\ll nLB n^{5/2-2g},\qquad \Psi\ll n^{1/2-g}.
$$
The first bound uses $O(1)$ chosen neighbors per pivot and the
two-pivot bound of §4. Hence the row test requires
$V\gg\sqrt n$. The same lower bound holds for the rank test by
[row masses §4](../row-masses.md#4-comparison-with-rank-widths),
where the number of dyadic ranges is $O(1)$ since $u\asymp1$.

Conversely split each vertical grid column inside each box
into consecutive parts of sizes between $20/u$ and $60/u$.
This is possible with integer sizes for large $n$ since $R$
tends to infinity. These are valid rank cells. Give each
pivot the same numerical order. For any base, all but at
most two cells miss its endpoints. Within a cell missing both,
the variable pivot has a fixed role and a fixed box list,
so (4) varies by $O(1)$ bins. The span in the ordered list
is $O(W)$. The total width is thus $O(n^3 W+n^2 L)$.
This gives $V\ll\sqrt n$ for the rank test and hence also
for the row test by the same comparison.

## 8. A refinement through the critical scale

To see what (2) means along a single refinement, take the
dyadic square partition of side $L$ in grid units. For
$L\ge R$, each fixed pivot and pair of squares sees at most
$O(LW)$ colors. In each of the boundedly many roles the
unperturbed expression varies by $O(L)$, and (4) adds $O(R)$.
Take two different squares avoiding the pivot. There are
$L^4$ bases between them. The sum of squared color counts is
$\gg L^7/W$, with diagonal $L^4$. Whenever $N/L\to\infty$
and $L/n^r\to\infty$, multiplication by the $\asymp n^3/L^4$
choices gives
$$
                 \gg n^3 L^3/W
$$
off-diagonal agreements. They use disjoint bases by properness.
This matches (2) up to the allowed loss. On the other hand,
once $L\le R$, every matched comparison has $s(e,f)\le R$,
so **each** such comparison has only $O(1)$ agreeing pivots
by (6). In particular at $L=n^{r-\delta+o(1)}$ for fixed
$0<\delta<r$ the total is $O(n^{3-\tau-4\delta+o(1)})$.
Thus even with the near-critical lower bounds on one side,
a much smaller off-diagonal count on the other side is
compatible with all of these abstract tests.

The [exact calculations](../experiments/grid_colors.py) verify
the bin identities, determinant estimates and exponent comparisons,
including the strict margins in (7).

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
