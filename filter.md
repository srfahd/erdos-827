# Counting possible extensions of a point set

**Fahd Afwallah · 21 December 2026 · Research note for review**

Take $P$ of size $n$ in the Euclidean plane, with no three points on
a line and no four on a circle. Call this general position. A rainbow
subset has different circumradii for every two distinct unordered triples.
A set is bad if it has no rainbow subset of size $k$. Write $n_k$ for
the threshold in [Erdős 827](https://www.erdosproblems.com/827)
and $h(n)$ for the minimum number of radii in
[Erdős 831](https://www.erdosproblems.com/831).

Let $\kappa\ge1$ be any fixed exponent valid for degree six in the
weak incidence bound of [Sharir and Zahl, Lemma 3.1](https://arxiv.org/pdf/1604.07877#page=14).
Write $\Lambda=\log(2n)$, $A=9\kappa/34$ and

$$
K=k^{34/7}(\log(2k))^{(9\kappa-34)/35}.
$$

**Results.** We obtain
$n_k=O(K)$ and $h(n)\gg n^{35/34}\Lambda^{-A}$.
The exact integer $n_k$ can be computed in $\exp(O(K))$ bit operations.
In particular the exponent of the running time has no extra factor
$\log k$ from choosing subsets out of polynomially many slots.
We do not know the optimal growth rate of $n_k$.

The main estimate is about possible additions to $P$. Let $X$ consist of
$q$ points, either $X=P$, or disjoint from $P$ with each $P\cup\{x\}$
in general position. **There is no joint general position assumption
on the new points.** Count ordered pairs of ordered triangles $xab,cde$ of equal
circumradius with $x\in X$ and the other five entries in $P$. The two triangles may overlap or coincide. When
$n\le q\le n^{101/100}$ the count is

$$
O\left(n^{169/34}\Lambda^A
             (q/n)^{1-15/68}\right). \qquad (1)
$$

The saving as $q/n$ increases controls the number of candidates that
must be tested even in a table whose full collection of slots has many
collinear and concyclic subsets.

## 1. Two list estimates

For a list of $L$ distinct positive radii write $T_X(L)$ for the number of
ordered triples $xab$ of distinct points, $x\in X$, $a,b\in P$,
whose radii belong to that list. Put $T=T_P$. We prove, uniformly for $n\le q\le n^{101/100}$,

$$
\begin{aligned}
T(L)&\ll n^{148/61} L^{34/61} \Lambda^{9\kappa/61},\\
T_X(L)&\ll q n (n^{16/17}q^{-5/17}\Lambda^{3\kappa/17})^{3/4} L^{1/2}.
\end{aligned} \qquad (2)
$$

We use the comparison polynomial $F$ of
[the incidence paper, §§1–3](https://github.com/srfahd/erdos-827/blob/feat/circumradii/incidences.md). For ordered distinct
anchors $a,b,c,d\in P$ it vanishes at $x$ if $R(xab)=R(xcd)$.
We recall precisely what is needed from the factor analysis there.

* An absolutely irreducible noncircular nonlinear component in a family
  of fibre dimension zero has bounded multiplicity among the quadruples.
  For degrees below six the family dimension is at most seven because
  the homogeneous sextic must be reducible.
* For positive-dimensional fibres the two family dimensions are at
  most six and five, with respective multiplicities $O(r)$ and $O(r^2)$
  when a component has $r$ points in $P\cup X$. For any fixed such
  component and first base there are $O(1)$ partner bases, independently
  of $r$.
* Absolutely irreducible sextics have bounded multiplicity. For these
  we use the original eight endpoint coordinates as parameters.

### A bound for the sextics

For $W$ an upper bound on the number of distinct selected sextics,
in the range $n^{2.65}\le W\le n^{2.73}$, the incidence count with $X$ is

$$
O(q^{4/9}W^{17/18}\Lambda^{\kappa/3}). \qquad (3)
$$

Take one quadruple per curve. Clear denominators in $F$. For each pivot
$x$, replace equality by the open band $|F(x)|<\delta$ in parameter
space, choosing a common $\delta>0$ smaller than every nonzero
absolute value in the finite matrix, or arbitrary if none occur.
Move the parameters slightly into jointly algebraically independent
position, preserving all the strict membership and nonmembership tests.
The original curves are always used for counting incidences.

Partition the moved parameters in $\mathbb R^8$ by a polynomial of
degree at most

$$
D=\lceil W^{5/36} q^{-1/9}\Lambda^{\kappa/6}\rceil.
$$

By [polynomial partitioning](https://arxiv.org/pdf/1410.8871#page=1)
there are $O(D^8)$ cells with $O(W/D^8)$ parameters each. There are
$O(D^8)$ parameters on the wall by algebraic independence and the
evaluation determinant for monomials of degree at most $D$.
Handle these and singleton cells together. Any two distinct original
curves meet at most 36 times, so Cauchy–Schwarz on the degrees at the
$q$ points gives $O(q+D^8\sqrt q)$ incidences here.

In a cell with at least two parameters, bands containing the whole
cell account for at most 36 pivots, by the same intersection bound.
This costs $O(W)$ overall. A band that meets a cell without containing
it has a boundary level in that cell, by connectedness. For each
pivot the two boundary polynomials have bounded degree and zero sets
of dimension at most seven. Indeed the cleared comparison is nonconstant
as a polynomial in the endpoints for every fixed pivot, by translation
and the existence of both equal and unequal radii.
[Barone–Basu, Theorem 1.1](https://arxiv.org/pdf/1104.0636#page=3)
bounds the number of crossed cells by $O(D^7)$ per pivot.

In cell $i$ let $q_i$ count these partial bands and let $W_i$ count
its parameters. Apply the weak bound to the corresponding **original**
points and curves. Summing
$O(q_i^{2/3}W_i^{2/3}+q_i+W_i^{3/2}\Lambda^\kappa)$
by Hölder, with $\sum_i q_i=O(qD^7)$, gives

$$
O(q^{2/3}W^{2/3}D^2+qD^7+W^{3/2}D^{-4}\Lambda^\kappa).
$$

The first and last terms have the order in (3).
The others, including the wall and complete bands, fit with power
to spare. Indeed $D\le n^{0.27}$ for sufficiently large $n$,
so $qD^7\le n^{2.90}$ and $D^8\sqrt q\le n^{2.665}$,
whereas (3) has exponent at least $4/9+2.65(17/18)>2.94$.

### Smaller components, including circles

For the curves from at most $O(W)$ distinct ordered quadruples, set a
richness cutoff $u_0$ with $n^{0.29}\le u_0\le n^{0.35}$.
Count only incidences from valid comparisons with the first triangle's
radius on the list. We claim the cost beyond (3) is

$$
O(Wu_0+n^{2.94}+T_X(L)). \qquad (4)
$$

Here richness counts distinct points of $P\cup X$. Light components
cost $O(Wu_0)$. Components not absolutely irreducible have boundedly
many real points by Bézout. A real line cannot contain an admissible
pivot of a disjoint-base comparison, by the reflection argument in
[the exchange note, §1](https://github.com/srfahd/erdos-827/blob/feat/circumradii/exchange.md).

In fact $F$ has no circular component of positive radius. Suppose it
contains a circle of radius $\rho$. By restriction to the base lines
as in the exchange note, one endpoint $a,c$ from each base lies on
the circle. We can assume $b$ is off it, since four anchors cannot
be concyclic. Let $u,v$ be the respective second intersections of
$ab,cd$ with the circle, allowing a repeated point in case of tangency.
For a generic point $x$ on the circle, the sine rule at $a$ gives
$R(xab)=\rho |x-b|/|x-u|$. Indeed the sine of the angle is
$|x-u|/(2\rho)$, also in the tangent case by continuity.
The analogous formula at $c$ implies
$|x-b||x-v|=|x-d||x-u|$ on the entire circle by continuity.
At $x=u$ we get $v=u$. Cancellation now puts the circle on the
perpendicular bisector of $bd$, a contradiction.

Use [Sharir–Zahl, Theorem 1.3](https://arxiv.org/pdf/1604.07877#page=14)
as in §3 of the incidence paper. In any fixed family of dimension at
most $s$, the number of distinct components with richness in $[u,2u)$,
$u\ge u_0$, is at most

$$
O_\epsilon(q^s n^\epsilon u^{-(5s-4)/2}+q^2u^{-3}+q/u).
$$

Indeed $|P\cup X|\le2q$ and the number of curves is polynomially bounded.
The following table gives upper exponents ignoring $\epsilon$,
using $u\ge n^{0.29}$, $u\ll q\le n^{1.01}$.

| $s$ | cost per curve | first | second | third |
|---:|:---|---:|---:|---:|
| 7 | $u$ | 2.865 | 1.44 | 1.01 |
| 6 | $u^2$ | 2.87 | 1.73 | 2.02 |
| 5 | $u^3$ | 2.875 | 2.02 | see below |

For $s=5$ and $u\le n^{0.95}$ the last exponent is at most $2.91$.
All these terms sum to $O(n^{2.94})$ for small enough $\epsilon$.
For larger $u$ in this family there are $O(q/n^{0.95})$ curves in total,
by summing the three decreasing terms in the count above starting at
$n^{0.95}$. At most $O(n^{0.12})$ pivots lie on two or more of them by
Bézout. These pivots cost $O(n^{0.12}n^{0.06}n^2)$ by boundedly many
partners per first base on each curve. At any remaining pivot the
first base also has boundedly many partners on its one such curve.
Counting only first triangles on the list costs $O(T_X(L))$. This
proves (4).


### Grouping and optimization

Use the endpoint partition and radius separators of
[the incidence paper, §§4–5](https://github.com/srfahd/erdos-827/blob/feat/circumradii/incidences.md), with $t$ cells up to a
constant factor and degree $\lceil\sqrt t\rceil$. Only copies of the
$n$ anchors are perturbed, keeping the signs at the finite set of
original pivots $X$. Each pivot has $O(t^2+Lt^{3/2})$ occupied groups
indexed by its two endpoint cells and the radius. Indeed a separator
between consecutive list entries cuts $O(t^{3/2})$ cell products,
by Barone–Basu in four dimensions applied to the radius comparison
hypersurface. Omitting bases on the partition wall costs $O(qnt)$.
The double sum of squared group sizes counts comparisons from
$O(W)$ quadruples with $W=n^4/t^2$, plus $O(T_X(L))$ from shared
endpoints, since a pivot and one endpoint allow at most two circles at
a given radius and at most one further anchor per circle.
By Cauchy–Schwarz, (3) and (4), for $L\ge\sqrt t$ we obtain

$$
T_X(L)\ll qnt+
\left(q L t^{3/2}
  \left[T_X(L)+q^{4/9}W^{17/18}\Lambda^{\kappa/3}
                   +Wu_0+n^{2.94}\right]\right)^{1/2}.
\qquad (5)
$$

For the first line of (2) take $q=n$. The trivial bounds $O(n^2L)$
and $O(n^3)$ suffice below and above the interval

$$
n^{26/27}\Lambda^{\kappa/3}\le L\le
L_0=n^{35/34}\Lambda^{-A}.
$$

Within that interval set
$t=n^{58/61}L^{-18/61}\Lambda^{6\kappa/61}$,
$B=nLt^{3/2}$ and $u_0=B/W$. Then
$n^{4/9}W^{17/18}\Lambda^{\kappa/3}=B$.
Up to powers of $\Lambda$, the exponent of $t$ is between $11/17$
and $2/3$, that of $W$ between $8/3$ and $46/17$, and that of $u_0$
between $5/17$ and $8/27$. These are within the permitted ranges
for sufficiently large $n$. We have $L\ge\sqrt t$, $B\ge n^{2.94}$
and $n^2t\ll B$. Thus (5) gives $T(L)\ll B$ as claimed.

For the second line of (2) set
$t=n^{16/17}q^{-5/17}\Lambda^{3\kappa/17}$,
$B=qn^2$ and $u_0=B/W$. Now
$q^{4/9}W^{17/18}\Lambda^{\kappa/3}=B$.
Ignoring powers of $\Lambda$, writing $q=n^\theta$ gives the exponents
$(36+10\theta)/17$ for $W$ and $(7\theta-2)/17$ for $u_0$, again
in range. For $L\ge\sqrt t$ use $T_X(L)\ll B$ inside the brackets
of (5). For smaller $L$ use $T_X(L)\ll qnL$ from the two circles
through a pivot and an anchor. This proves (2).

### Matching two distributions

For each radius let $m_i$ denote its multiplicity on ordered triangles
of $P$ and $m'_i$ that on the ordered triples with pivot in $X$.
Include zeros as needed. By rearrangement, the sum of products is
bounded above by pairing the two decreasing rearrangements. Write
$J=qn(n^{16/17}q^{-5/17}\Lambda^{3\kappa/17})^{3/4}$.
At rank $i$, (2) bounds the two decreasing sequences by

$$
O\left(\min(n^3/i,\ n^{148/61}\Lambda^{9\kappa/61}i^{-27/61})\right)
\quad\text{and}\quad O(Ji^{-1/2}).
$$

Below $L_0$ the product involves $i^{-115/122}$, and above $L_0$
it involves $i^{-3/2}$. Summing gives $O(Jn^3/\sqrt{L_0})$, exactly
(1). In particular $X=P$ gives the energy bound without a harmonic
sum. Cauchy–Schwarz with $\sum_i m_i=n(n-1)(n-2)$ yields the stated
lower bound on $h(n)$.

## 2. A necessary density of disjoint conflicts

On any $m$ points in general position define $e$ as the number of
six-element subsets supporting two disjoint triangles of equal radius.
Each support counts only once. We will use the following necessary
condition for a bad set. For all sufficiently large $m$ and
$k\le m^{0.209}$,

$$
e\gg (m/k)^5 m\log m. \qquad (6)
$$

We include the standard sampling argument for clarity. This type of
transfer was already used in the
[Math Not Slop note](https://github.com/alexlegeartis/MathNotSlop/blob/e8c1dbbb814cd9b101cf76857bba8d118df9b6ce/results/geometry/erdos-827-rich-circle-transfer/solution.md).
The six-edges have $i$-degrees $O(m^{5-i})$, $1\le i\le5$, by
choosing up to five points and completing a triangle of prescribed
radius through two points. The numbers of four- and five-element
conflict supports are respectively $O(m^3)$ and $O(m^4)$ by the
same completion applied to a point exclusive to one triangle.

Sample independently with probability $p=m^{-0.79}$. The expected number
of smaller conflicts is $O(m^3p^4+m^4p^5)=o(mp)$. For pairs of
different six-edges intersecting in $i\ge2$ points the expected count
is at most

$$
O\left(\sum_{i=2}^5 m^{10-i}p^{12-i}\right)=o(mp).
$$

Indeed the largest exponent is $0.10$, whereas $mp=m^{0.21}$.
The expected number of sampled six-edges is $ep^6$.
Concentration of sample size and Markov's inequality give a sample
of size $\asymp mp$ with $O(ep^6)$ six-edges and $o(mp)$ of the
unwanted smaller supports and overlapping pairs. Delete one point
per such support or pair. There remain $N\asymp mp$ points on
which all conflicts are represented by a linear six-uniform
hypergraph of average degree $d\ll ep^5/m$.

For $d<m^{0.002}$, elementary sampling and deletion gives an
independent set of size $\gg N/(1+d)^{1/5}$, by retaining points
with probability $(1+d)^{-1/5}$. This exceeds $k$ for large $m$.
Otherwise the [Duke–Lefmann–Rödl bound](https://onlinelibrary.wiley.com/doi/abs/10.1002/rsa.3240060208)
for linear uniform hypergraphs gives an independent set of size

$$
\gg N(\log d/d)^{1/5}
\gg m(m\log m/e)^{1/5}.
$$

See also [Lefmann, Theorem 2](https://www.tu-chemnitz.de/informatik/ThIS/downloads/publications/lefmann_no_three_submitted.pdf#page=5).
Since the set is bad this proves (6).

Taking $m=n$ and comparing (6) with (1) at $q=n$ gives
$n^{35/34}\ll k^5\Lambda^{A-1}$ for bad sets in this range.
If $k>n^{0.209}$ then $n<k^{1/0.209}=o(K)$.
In the remaining case $\log n\asymp\log k$ by the polynomial
upper bound in [the reconstruction paper, §1](https://github.com/srfahd/erdos-827/blob/feat/circumradii/reconstruction.md).
Hence $n_k\ll K$.


## 3. Exact evaluation without a guessed threshold

For $k\le3$ return $k$. For $k\ge4$ use either list of realized tables from [the reconstruction paper](https://github.com/srfahd/erdos-827/blob/feat/circumradii/reconstruction.md)
or [the single exchange](https://github.com/srfahd/erdos-827/blob/feat/circumradii/exchange.md). The first already uses only
$\exp(O(k\log^2 k))$ bit operations to generate. Work separately
in each table. Disable duplicates, leaving one representative per point.
Use **all** the remaining slots, ignoring the earlier block budget.
This preserves the feasible sizes because every test on distinct
locations depends only on the points represented. It can change counts
but preserves the degree in the integer formula.

Here is a recursive enumeration of **all** bad subsets of a specified
size $j$ in this table. It also checks general position. For $j<8$
use direct enumeration. Otherwise put

$$
b=\lfloor j/4\rfloor,\qquad
h=\lfloor(b+1)/2\rfloor,\qquad s=\lceil 5j/8\rceil .
$$

1. Compute all bad $h$-sets and $s$-sets. If either list is empty,
   return the empty list. Let $m_h$ be the minimum six-edge count
   over the first list, using exactly the supports of Section 2.
2. For each bad $s$-set $H$, retain an exterior slot $x$ only if
   $H\cup\{x\}$ is in general position and the number of six-edges
   containing $x$ there is at least $6m_h/h$.
3. For each choice of $j-s$ retained slots, test the union with $H$.
   Output it precisely when in general position and bad. Remove
   duplicate outputs.

**Why no witness is lost.** Let $Y$ be any bad $j$-set.
In any $(b+1)$-subset of $Y$, fewer than $h$ vertices have six-edge
degree strictly less than $6m_h/h$. Otherwise the sum of degrees
restricted to $h$ such vertices would be less than $6m_h$, although
they form a bad $h$-set. Choose a uniform $b$-subset of $Y$ and mark
all exterior points of $Y$ failing the degree test against it.
Distinguishing a uniform point in a uniform $(b+1)$-subset shows
that the expected number marked is at most $(j-b)/2$. For some choice,
the sample together with the marked points has size at most
$(j+b)/2\le s$. Complete it inside $Y$ to an $s$-set $H$. Degrees
cannot decrease, so every remaining member of $Y$ passes.
This proves correctness by induction. In particular the threshold
used by the filter is computed entirely from the table.

**Running time.** Scan sizes $j$ from zero through the first size at
which all tables give empty lists. This size is $n_k$, by the coverage
and realizability of the tables. Thus all visited sizes are $O(K)$.
For $j\le K/(\log(2k))^2$, even enumeration in a universe of
$k^{O(1)}$ slots takes $\exp(O(j\log(2k)))$ operations up to polynomial
factors. Consider a larger size $j$ with nonempty required lists.
Now $k\le h^{0.209}$ for sufficiently large $k$, since
$0.209(34/7)>1$. By (6),

$$
6m_h/h\gg (j/k)^5\log j .
$$

Write $n=s$ and let $q$ be the number of retained points for $H$.
For any $q'$ of them with $n\le q'\le n^{1.01}$, (1) gives

$$
q'(j/k)^5\log j\ll
n^{169/34}\Lambda^{A}(q'/n)^{1-15/68}.
$$

Indeed each support counted at a pivot supplies at least one pair of triangles
in (1). As $n\asymp j$ and $\log j\asymp\log(2k)$, this implies

$$
(q'/n)^{15/68}\ll (K/j)^{35/34}.
$$

The right side is at most polylogarithmic in $k$. Taking
$q'=\lfloor n^{1.01}\rfloor$ if available shows that $q<n^{1.01}$
for large $k$. Thus in all cases
$q\ll j\max(1,K/j)^{14/3}$.

Consequently, per $H$ the number of choices in step 3 is at most
$\exp(O(j(1+\log^+(K/j))))$, by the binomial bound, with
$\log^+ x=\max(0,\log x)$. Here $j-s\ge j/4$ and $s\le3j/4$ for $j\ge8$.
Computing the retained list still costs only polynomial time per $H$
if there are too few points to form a candidate. The sets are represented
by bit masks of polynomial length. Deterministic sorting removes duplicates
with polynomial overhead per candidate. Testing all $k$-subsets
of a candidate costs at most $2^j$ times polynomial overhead.
These same time bounds per $H$ hold for smaller sizes by the
polynomial slot count and $j\log k$ in place of
$j(1+\log^+(K/j))$.

For clarity, cache the result at each size separately in each table.
The count of outputs at $j$ is at most that at $s$ times the maximum
branching factor, since the $h$-list only sets a threshold.
Iterating $j\mapsto\lceil5j/8\rceil$ above the base case decreases
sizes geometrically. The sum of $i(1+\log^+(K/i))$ over those sizes
$i\le O(K)$ is $O(K)$ by geometric summation, and in the small-size
range the sum of $i\log(2k)$ is $O(K)$ as well. This bounds both
the output count and the work of testing unsuccessful extensions by
$\exp(O(K))$. Polynomially many sizes and the entire table generation
still fit within that bound. None of the implicit constants, or even
$\kappa$, are needed as algorithm inputs.

One can even compute every coefficient of the original sum of independence
polynomials within the same bound. Give each representative the weight
of its coincidence class, namely the number of enabled slots in that class.
For every output set of size $j$, add the product of its weights to
coefficient $j$ once after removing duplicates. This counts exactly all
choices of one slot for each location. No coefficient exceeds the number
of tables times $2^N$ for maximum slot count $N$, so all integers have
polynomial bit length. All coefficients from the stopping size on vanish.

The algorithm is exact. Its cost still makes computing new thresholds
a separate challenge. The improvement in the asymptotic upper bound
replaces an arbitrarily small power loss by a fixed power of a logarithm.
The power $34/7$ itself is unchanged.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed and checked
these arguments at Fahd Afwallah's request. They await external review.

