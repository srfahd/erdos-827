# A power saving in the dimension of motions

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $P$ have $n$ points in general position in the real Euclidean
plane, with no three collinear and no four concyclic. Write
$\alpha(P)$ for the largest size of a subset whose triangles
have pairwise distinct circumradii. For $H\subseteq P$ write
$E(H)=\sum_R m_R(H)^2$, counting unordered triangles by radius.
Write $J_H$ for the Jacobian of the equalities of squared radii
between disjoint triangles in $H$. A motion is a vector in
$\ker J_H$. Write $\pi_U$ for restriction to the velocity
coordinates of vertices in $U$.

**Theorem.** There are absolute constants $c,\delta,\eta>0$
such that for all large $n$, if $\alpha(P)\le n^{1/4+\delta}$,
there is $V\subseteq P$ with $|P\setminus V|<n^{1-\eta}$ and
$$
     \operatorname{trdeg}_{\mathbb Q}\mathbb Q(V)
     \le \dim\pi_V(\ker J_P)\le n^{1/8-c}.                      \tag{1}
$$
This improves the exponent $1/8$ in [the star argument](../star-rank.md),
denoted by S. We use no arithmetic uniformity assumption. The
conclusion is an inverse result for [Erdős 827](https://erdosproblemaday.com/problem/827).
The possibility of configurations of small transcendence degree
remains open, even when all coordinates are algebraic.

At a critical density of sides we retain an independent scalar
for each radius and eliminate the four velocity coordinates at
a side. This is the [dense bases argument](dense-bases-rank.md).
At a different critical density, treating a single repeated radius
at a time loses a power through pairs of vertices with many
common comparisons. We first record witnesses to this
concentration, then compare across several radii at once.
Three concentrated positions would violate a known energy
estimate on small sets.

## 1. A local target and a matrix observation

We prove there exist $\lambda,\rho>0$ such that every set $H$
of $N$ sufficiently many points in general position with
$$
                       E(H)\ge N^{19/4-\lambda}
$$
has a nonempty subset $U$ satisfying
$$
               \dim\pi_U(\ker J_H)\le |U| N^{-7/8-\rho}.       \tag{2}
$$
If not, take a sequence with $N\to\infty$ failing (2) for
$\lambda=\rho\to0$. One may take $\lambda=\rho=1/j$ and
$N\ge j$ at step $j$. We pass to subsequences freely.
An estimate with any fixed positive saving beyond $7/8$
and a factor $N^{o(1)}$ contradicts this sequence.

We recall a consequence of S §2. Suppose a multiset of $W$
nonzero rows annihilating the motions has bounded support per
row, in two-dimensional vertex blocks. Suppose each pair of
distinct vertices occurs together in at most $W N^{-15/8-a}$
rows for some fixed $a>0$, and at each vertex any prescribed
direction of a nonzero block accounts for $o(W/N)$ rows
uniformly. Then (2) holds with a fixed saving. Indeed peel
vertices used by fewer than $W/(4N)$ rows, deleting their
rows at each step. At least $3W/4$ rows survive, supported
on a nonempty set $U$. At each surviving vertex we can choose
$\gg W/N$ disjoint pairs of rows with independent blocks.
Use the same number $k\asymp W/N$ of such pairs at each
vertex, duplicating the multiset first if necessary. A row is
copied at most a bounded number of times in these choices,
one per vertex it uses. The scaling and off-diagonal estimate
of S §2 then give
$$
          \dim \pi_U(\ker J_H)
           \ll |U| W N^{-15/8-a}/k\ll |U|N^{-7/8-a}.
$$
Indeed the normalized Gram matrix has identity diagonal blocks
and the sum of products of squared row-block norms over rows
and second blocks is $2k$ at each first block. The same proof
allows rational row weights after clearing denominators.

## 2. Two critical ranges

Take a dyadic class of radii carrying $T=N^{t+o(1)}$ triangles,
each radius occurring $\asymp m=N^{\mu+o(1)}$ times, with
$$
                t+\mu\ge19/4,\qquad t\le3,\qquad \mu\le2 .
$$
This is possible since there are $O(\log N)$ classes, and a
side allows at most two triangles at a given radius by general
position. We take limits of the exponents on a subsequence.
The number of radii is $L=N^{t-\mu+o(1)}$. Let $d_e$ be the
number of triangles on side $e$ in this family. Then
$$
             d_e\le\min(N,2L)\le N^{t-15/8+o(1)}.
$$
Indeed $t\ge23/8$ or $\mu\ge15/8$. The exponent has fixed
slack except possibly at $(t,\mu)=(23/8,15/8)$.

In this exceptional case assign each triangle to its side
of maximum degree, resolving ties arbitrarily. Group by that
degree dyadically, retaining a class of $N^{t+o(1)}$ triangles.
If the limiting degree exponent is one, we have
$N^{23/8+o(1)}$ records on at most $N^{15/8+o(1)}$ bases
by the sum of the original degrees. With $N^{1+o(1)}$
available radii, the [dense bases argument](dense-bases-rank.md)
gives the contradiction. Otherwise every side in the retained
family has a power saving. Thus in all remaining cases we have
for some fixed $b>0$
$$
                    \max_e d_e\le N^{t-15/8-b}.              \tag{3}
$$
After a restriction to $N^{t+o(1)}$ triangles, a further
dyadic choice by current radius multiplicity retains this
exponent and gives current multiplicities $N^{\mu+o(1)}$,
since the number of radii has not increased. We always
work with the retained family.

### Removing large stars

For each triangle choose its vertex of maximum current
multiplicity at its radius. Group by this multiplicity
dyadically. Retain a class of $N^{t+o(1)}$ triangles and
let $s$ be the limiting exponent of that maximum. If
$s>7/8$, take every chosen star $(z,R)$ represented in
this class and use its **whole** set of $d=d_{zR}$ triangles
before the last grouping. The sum of the star sizes is
$N^{t+o(1)}$ and $d=N^{s+o(1)}$ throughout. Use the rows
of S §1 from four triangles through $z$ with disjoint
opposite sides, eliminating $z$ and the common radius.
Give each ordered quadruple weight $1/d^3$. Their total
weight is $N^{t+o(1)}$, with weight $O(1)$ per triangle
over all rows using it.

If $s\le7/8$ and $\mu>7/4$, use the retained class only.
Group again by its current radius multiplicities to retain
$N^{t+o(1)}$ triangles with each multiplicity $N^{\mu+o(1)}$.
Use all ordered pairs of disjoint triangles at each radius,
giving their gradient difference weight the reciprocal of
that radius multiplicity. Again the total weight is
$W=N^{t+o(1)}$ and the weight per triangle is $O(1)$.
Every vertex degree at a radius in this class is at most
$N^{s+o(1)}$.

For either construction put $D_x$ equal to the vertex degree
in the family used for the rows. The pair weights satisfy
$$
      t_{xy}\ll N^{t-15/8-b}+(D_x+D_y)N^{-7/8-b'}
$$
for a fixed $b'>0$. Indeed (3) bounds same-triangle terms.
With $x$ fixed in one triangle of a quadruple, at most two
triangles through its center and $y$ have that radius. The
cost of the cross terms per triangle is $O(1/d)$, as in S.
For disjoint pairs the cross cost is at most
$N^{s-\mu+o(1)}$. At a given vertex and direction the weight
is $O(N)$ by S §1, since fixing one other vertex determines
at most one circumcenter along the given line. All rows
are nonzero by S and annihilate the motions.

Use the variable thresholds and pair counts of S §2 with
$N^{t-\epsilon-1}+D_xN^{-\epsilon}$ in place of its vertex
threshold, where $0<\epsilon<\min(1/4,b/4,b'/4)$. Their sum
is $N^{t-\epsilon+o(1)}=o(W)$, and each dominates the
one-direction bound. After clearing weights, the first term
of $t_{xy}$ divided by the threshold at $y$ costs at most
$N^{-7/8-b+\epsilon}$ per surviving vertex in the
off-diagonal sum. Divide the $D_x$ term by the threshold
at $x$ and the $D_y$ term by that at $y$, each costing
$O(N^{-7/8-b'+\epsilon})$ per vertex exactly as in S.
This gives the contradiction in both cases.

## 3. Comparing triangles with marked positions

It remains that $\mu=7/4$, $t=3$ and $s\le7/8$. Keep the
last chosen maximum-degree class. Remove all right triangles,
of which there are $O(N^2)$ by fixing the hypotenuse.
We now have a family $\mathcal F$ of $N^{3+o(1)}$ triangles
with
$$
      L\le N^{5/4+o(1)},\qquad m_R\le N^{7/4+o(1)},\qquad
      d_{xR}\le N^{7/8+o(1)}.                                 \tag{4}
$$
Here $m_R,d_{xR}$ count triangles in $\mathcal F$ at radius
$R$, and at both vertex $x$ and radius $R$, respectively.
Order the three positions in each triangle once and for all.
For vertices $x,y$ put
$$
      b_{xy}=\sum_R d_{xR}d_{yR}\le N^{23/8+o(1)},\qquad
      \sum_y b_{xy}\le N^{15/4+o(1)} .                         \tag{5}
$$
Indeed $\sum_R d_{xR}\le N^2$ and $\sum_y d_{yR}=3m_R$.

### An iteration with at most three marks

With $h$ marked positions we maintain $N^{3+7h/8+o(1)}$
distinct records $(A,\sigma)$, where $A\in\mathcal F$ and
$\sigma=(v_1,\ldots,v_h)$ is a tuple of vertices, one per
marked position. The marked positions are the same throughout
the family. Write $e$ for the ordered tuple of their actual
vertices in $A$. For any fixed $\sigma$ at most
$N^{7h/8+o(1)}$ different $e$ are possible, and conversely.
More precisely, for each position either of its two entries
(actual vertex and witness) has at most $N^{7/8+o(1)}$
partners. Initially $h=0$ and all triangles are used.

For each fixed $R,\sigma$ there are at most $N^{7/4+o(1)}$
records, and the number of such groups is at most
$N^{5/4+7h/8+o(1)}$. In fact each witness used below is a
vertex of a triangle of radius $R$ in $\mathcal F$ and
satisfies
$$
                        d_{v_i R}\ge N^{7/8-o(1)} ,           \tag{6}
$$
so there are at most $N^{7/8+o(1)}$ choices by (4).
Cauchy gives
$$
          \sum_{\sigma,R} \#\{A:(A,\sigma)\text{ at }R\}^2
                      =N^{19/4+7h/8+o(1)}.                  \tag{7}
$$
Ordered pairs meeting at a vertex are negligible in (7).
For a fixed first record at most $3N$ second triangles meet
it by the two-circle rule. Call the disjoint pairs comparisons.

If $h=3$, for each fixed $\sigma$ all triangles in its records
lie on a set of at most $N^{7/8+o(1)}$ points, by taking the
union of the three allowed vertex sets. There are at most
$N^3$ choices of $\sigma$. By the [harmonic energy bound](../harmonic-threshold.md),
the sum in (7) is at most
$$
             N^{3+(7/8)(43097/8747)+o(1)} ,
$$
which is impossible since $3+(7/8)5=19/4+21/8$.
Any uniform power saving over the fifth power suffices here.

For $h<3$, on a comparison $(A,A',\sigma)$ take the maximum
$b_{xy}$ over the unmarked positions $x$ of $A$ and $y$ of
$A'$. Keep a largest dyadic class by this maximum and fix a
pair of positions attaining it, still retaining the exponent
in (7). Pass to a subsequence so that the exponent of the
maximum has a limit. If this limit is less than $23/8$, stop.
All retained comparisons then satisfy for a fixed $a>0$
$$
                b_{xy}\le N^{23/8-a}                          \tag{8}
$$
for every such cross pair of unmarked vertices.

Otherwise, mark the selected position of $A$ and use $y$ as
its witness. From (5) there are at most $N^{7/8+o(1)}$
possible partners in either direction for this new position.
Group once more by the dyadic size of $d_{yR}$, retaining
the full exponent in (7). For each $(A,\sigma)$ there are
at most $N^{7/8+o(1)}$ choices of $y$, and for each such
choice at most $d_{yR}$ choices of $A'$. Comparing (7)
with the number of records forces the retained degree to
have exponent $7/8$, proving (6) for the new witness.
Dropping $A'$ and keeping distinct $(A,\sigma,y)$ loses
at most a factor $N^{7/8+o(1)}$. This gives the required
record count at $h+1$ and completes the iteration.

## 4. Cancelling the marked vertices

We have stopped with $0\le h\le2$ and $N^{p+o(1)}$ comparisons
satisfying (8), where $p=19/4+7h/8$. Group them by
$(\sigma,e,e')$, keeping the actual marked vertices of both
triangles fixed. The number of groups is at most
$N^{h+7h/4+o(1)}$. Thus, discarding a negligible portion or
simply keeping a largest dyadic class by group size, we can
use $N^{p+o(1)}$ comparisons in groups of sizes between $D$
and $2D$, where
$$
          D\ge N^{p-11h/4-o(1)}=N^{19/4-15h/8-o(1)} .
$$

Here is a useful uniform estimate in each group. The number
of comparisons using a fixed vertex in any unmarked position
is at most $D N^{-1+o(1)}$. The details are
$$
\begin{array}{c|c|c|c}
 h & \text{lower exponent for }D &
   \text{choices for the triangle containing the vertex}&
   \text{choices for the other triangle}\\ \hline
 0&19/4&N^2& N^{7/4+o(1)}\\
 1&23/8&N& N^{7/8+o(1)}\\
 2&1&1&2
\end{array}
$$
The second triangle has the radius of the first and all its
marked vertices prescribed. The two-circle bound gives the
last entry. Constant factors from ordering are harmless.

Use all ordered tuples of $r=4h+1$ comparisons in a common
group with no repeated unmarked vertex. The preceding
estimate shows that there are
$$
                   W=N^{p+o(1)}D^{r-1}                       \tag{9}
$$
such tuples, by choosing successively. Every unmarked vertex
is also distinct from every marked vertex of the group by
disjointness within a comparison. Take a nontrivial linear
combination of the $r$ rows of gradient differences
annihilating the blocks at the $2h$ marked vertices. This
imposes only $4h$ scalar equations. Each resulting row is
nonzero, since each comparison has unmarked vertices, their
blocks occur only once, and we excluded right triangles.
Every row annihilates $\ker J_H$.

We check the matrix observation in §1. A fixed triangle
occurs in at most $N^{7h/8+7/4+o(1)}$ comparisons, by counting
its witness tuples and then the second triangle. Completing
a comparison to a tuple costs $O(D^{r-1})$. Thus a prescribed
triangle costs a fraction at most $N^{-3+o(1)}$ of (9).
Each nonzero block has the direction of a single contributing
gradient. For any given vertex and direction there are
$O(N)$ possible triangles by S, so that fraction is
$O(N^{-2+o(1)})$.

For distinct $x,y$ in unmarked positions there are three
ways the two blocks can appear together.

* In one triangle, there are at most $N$ choices of triangle,
  again costing a fraction at most $N^{-2+o(1)}$.
* On opposite sides of one comparison, there are at most
  $2b_{xy}$ choices of the two triangles. By (8) the fraction
  is at most
  $$
     N^{23/8-a+7h/8-p+o(1)}=N^{-15/8-a+o(1)}
  $$
  after counting their possible common witnesses.
* In different comparisons of the same tuple, the group
  estimate used in (9) costs $O(D^r N^{-2+o(1)})$ tuples
  per group. This case is empty for $r=1$. The fraction is
  at most $N^{-2+o(1)}$.

Thus §1 gives the required contradiction and proves (2).

## 5. From a local block to almost all vertices

Shrink $\rho,\lambda$ to be less than $1/16$ if necessary.
Choose $\delta,\eta>0$ so small that
$$
   136\delta+35\eta<1,\quad
   \frac{5/4+5\delta}{1-\eta}<5/4+\lambda,\quad
   (1-\eta)(7/8+\rho)>7/8 .
$$
For $\alpha(P)\le n^{1/4+\delta}$, every subset $H$ of
$N\ge n^{1-\eta}$ vertices satisfies
$E(H)\gg N^6 n^{-5/4-5\delta}$ by S §3, and hence satisfies
the hypothesis of (2). Remove the resulting $U$ and repeat
while at least $n^{1-\eta}$ vertices remain. The union $V$
of the disjoint sets removed satisfies
$$
             \dim \pi_V(\ker J_P)
              \le \sum |U| N^{-7/8-\rho}
              \le n^{1-(1-\eta)(7/8+\rho)}.
$$
This gives the second inequality of (1). For the first, extend
a transcendence basis chosen from the coordinates of $V$ to
one for $P$. The corresponding partial derivatives extend to
the coordinate field in characteristic zero. Differentiating
the equalities gives motions independent on $V$ as in S §3.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
