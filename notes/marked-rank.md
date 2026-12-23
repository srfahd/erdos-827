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

**Theorem.** Put $c=1/320$ and $\delta=\eta=1/10000$.
For all large $n$, if $\alpha(P)\le n^{1/4+\delta}$,
there is $V\subseteq P$ with $|P\setminus V|<n^{1-\eta}$ and
$$
     \operatorname{trdeg}_{\mathbb Q}\mathbb Q(V)
     \le \dim\pi_V(\ker J_P)\le n^{1/8-c}.                      \tag{1}
$$
The exponent $1/8-c=39/320$ improves $1/8$ in [the star argument](../star-rank.md),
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

Set
$$
          \gamma=1/300,\qquad \lambda=1/1200,\qquad \rho=1/310 .
$$
We prove that for $N$ sufficiently large, every set $H$
of $N$ points in general position with
$$
                       E(H)\ge N^{19/4-\lambda}
$$
has a nonempty subset $U$ satisfying
$$
               \dim\pi_U(\ker J_H)\le |U| N^{-7/8-\rho}.       \tag{2}
$$
If not, take a sequence of counterexamples with $N\to\infty$.
We pass to subsequences freely and use limiting exponents in
base $N$. An estimate with saving $\gamma$ beyond $7/8$
and a factor $N^{o(1)}$ contradicts this sequence since
$\gamma>\rho$.

We recall a consequence of S §2. Suppose a multiset of $W$
nonzero rows annihilating the motions has bounded support per
row, in two-dimensional vertex blocks. Suppose each pair of
distinct vertices occurs together in at most $W N^{-15/8-a}$
rows for some fixed $a>\rho$, and at each vertex any prescribed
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
                t+\mu\ge19/4-\lambda,\qquad t\le3,\qquad \mu\le2 .
$$
This is possible since there are $O(\log N)$ classes, and a
side allows at most two triangles at a given radius by general
position. We take limits of the exponents on a subsequence.
The number of radii is $L=N^{t-\mu+o(1)}$. Let $d_e$ be the
number of triangles on side $e$ in this family. Assign each
triangle to its side of maximum degree, resolving ties
arbitrarily. Group by that degree dyadically, retaining a
class of $N^{t+o(1)}$ triangles. Write $a$ for the limiting
exponent of the chosen degree. We have
$$
                 a\le\min(1,t-\mu)
$$
by $d_e\le\min(N,2L)$. Suppose $a\ge t-15/8-\gamma$. Then
$t\le23/8+\gamma$ and $\mu\le15/8+\gamma$. Consequently
$$
        t\ge23/8-\gamma-\lambda,\qquad
        t-a\le15/8+\gamma,\qquad t-\mu\le1+2\gamma+\lambda.
$$
The chosen records have at most $N^{t-a+o(1)}$ bases by
the sum of original degrees. Thus we can invoke the
[dense bases argument](dense-bases-rank.md) with
$\theta=1/128$ since $2\gamma+\lambda=3/400<1/128$.
The relative saving $1/16-7/128=1/128$ exceeds $\rho$,
giving the contradiction.

We are left with $a<t-15/8-\gamma$. Every side among
the retained triangles has the bound
$$
                    d_e\le N^{t-15/8-\gamma}.                \tag{3}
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
$s>7/8+\gamma$, take every chosen star $(z,R)$ represented in
this class and use its **whole** set of $d=d_{zR}$ triangles
before the last grouping. The sum of the star sizes is
$N^{t+o(1)}$ and $d=N^{s+o(1)}$ throughout. Use the rows
of S §1 from four triangles through $z$ with disjoint
opposite sides, eliminating $z$ and the common radius.
The original radius multiplicity before grouping by maximum
degree at a vertex is $N^{\mu+o(1)}\gg 9N$, so the auxiliary
disjoint triangle in S exists even if the last grouping
has removed it.
Give each ordered quadruple weight $1/d^3$. Their total
weight is $N^{t+o(1)}$, with weight $O(1)$ per triangle
over all rows using it.

If $s\le7/8+\gamma$ and $\mu>7/4+2\gamma$, use the retained class only.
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
      t_{xy}\ll N^{t-15/8-\gamma}+(D_x+D_y)N^{-7/8-\gamma}
$$
since (3) bounds same-triangle terms.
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
threshold, where $0<\epsilon<\gamma-\rho$. Their sum
is $N^{t-\epsilon+o(1)}=o(W)$, and each dominates the
one-direction bound. After clearing weights, the first term
of $t_{xy}$ divided by the threshold at $y$ costs at most
$N^{-7/8-\gamma+\epsilon}$ per surviving vertex in the
off-diagonal sum. Divide the $D_x$ term by the threshold
at $x$ and the $D_y$ term by that at $y$, each costing
$O(N^{-7/8-\gamma+\epsilon})$ per vertex exactly as in S.
This gives the contradiction in both cases.

## 3. Comparing triangles with marked positions

It remains that
$$
     t=3-q,\quad \mu=7/4+u,\quad s\le7/8+\gamma,\qquad
     0\le q\le u+\lambda,\quad -\lambda\le u\le2\gamma .
$$
Keep the last chosen maximum-degree class. Remove all right
triangles, of which there are $O(N^2)$ by fixing the hypotenuse.
We now have a family $\mathcal F$ of $N^{t+o(1)}$ triangles with
$$
        L\le N^{t-\mu+o(1)},\quad m_R\le N^{\mu+o(1)},\quad
        d_{xR}\le N^{s+o(1)} .                                \tag{4}
$$
Here $m_R,d_{xR}$ count triangles in $\mathcal F$ at radius
$R$, and at both vertex $x$ and radius $R$, respectively.
Order the three positions in each triangle once and for all.
For vertices $x,y$ put
$$
      b_{xy}=\sum_R d_{xR}d_{yR}\le N^{2+s+o(1)},\qquad
      \sum_y b_{xy}\le N^{2+\mu+o(1)} .                         \tag{5}
$$
Indeed $\sum_R d_{xR}\le N^2$ and $\sum_y d_{yR}=3m_R$.

### An iteration with at most three marks

An individual record $(A,\sigma)$ consists of a triangle
$A\in\mathcal F$ of radius $R$ and a tuple $\sigma=(v_1,\ldots,v_h)$
of witnesses, one vertex per marked position. The $h$ marked
positions are the same throughout the family. Write $e$ for
the ordered tuple of their actual vertices in $A$. At stage
$h$ we impose the following conditions.

* The $i$th witness satisfies $d_{v_iR}=N^{z_i+o(1)}$ for
  some fixed exponent $z_i\le s$. Thus for a fixed radius $R$
  there are at most $N^{\mu-z_i+o(1)}$ choices of that witness,
  since $\sum_y d_{yR}=3m_R$.
* For a given value of $v_i$, its actual partner in $A$ has
  at most $N^{w+o(1)}$ possible values, where
  $w=7/8+q+\gamma$.
* With
  $$
           K=\sum_{i=1}^h(\mu-z_i),                         \tag{6}
  $$
  there are $N^{t+K+o(1)}$ distinct records. This attains the
  upper exponent from the first condition.

All exponent estimates for individual records are uniform.
Initially $h=0$ and all triangles are used. Group the records
by $R,\sigma$. Each group has at most $N^{\mu+o(1)}$ records
and there are at most $N^{t-\mu+K+o(1)}$ groups. Cauchy and
the upper bound per group give
$$
          \sum_{\sigma,R} \#\{A:(A,\sigma)\text{ at }R\}^2
                      =N^{t+\mu+K+o(1)}.                    \tag{7}
$$
Ordered pairs meeting at a vertex are negligible in (7).
For a fixed first record at most $3N$ second triangles meet
it by the two-circle rule. Call the disjoint pairs comparisons.

If $h=3$, for each fixed $\sigma$ all triangles in its records
lie on a set of at most $N^{w+o(1)}$ points by taking the
union of the three allowed vertex sets. There are at most
$N^3$ choices of $\sigma$. By the [harmonic energy bound](../harmonic-threshold.md)
with $\beta=43097/8747$, the exponent in (7) satisfies
$$
          59/8-q+4u-3\gamma
          \le t+\mu+3(\mu-s)\le t+\mu+K\le 3+w\beta .
$$
This is impossible, since
$$
    (1+\beta)q-4u+(\beta+3)\gamma
    \le (1+\beta)\lambda+(3\beta-3)\gamma
    <(7/8)(5-\beta).
$$

For $h<3$, on a comparison $(A,A',\sigma)$ take the maximum
$b_{xy}$ over the unmarked positions $x$ of $A$ and $y$ of
$A'$. If at least half the comparisons satisfy
$$
                b_{xy}\le N^{t+\mu-15/8-\gamma}              \tag{8}
$$
for every such cross pair, keep those comparisons and stop.
Otherwise fix positions attaining a violation on a positive
fraction of comparisons. Mark that position of $A$ with
witness $y$. For a given $y$, by (5) at most
$N^{2+15/8-t+\gamma+o(1)}=N^{w+o(1)}$ vertices $x$ can
occur, as required.

Group the violations with these positions by the dyadic size
of $d_{yR}$, retaining a class of $N^{t+\mu+K+o(1)}$ comparisons.
Let $z$ be the limiting exponent of that degree. Dropping
$A'$ and keeping distinct $(A,\sigma,y)$ loses at most a
factor $N^{z+o(1)}$, the number of possibilities for $A'$
at $R$ through $y$. This is precisely the cost allowed by
(6) with $z_{h+1}=z$. The upper bound on the new count
follows by counting witnesses at a fixed radius. This proves
all conditions at stage $h+1$ and completes the iteration.

## 4. Cancelling the marked vertices

We have stopped with $0\le h\le2$ and $N^{p+o(1)}$ comparisons
satisfying (8), where $p=t+\mu+K$. Group them by
$(\sigma,e,e')$, keeping the actual marked vertices of both
triangles fixed. The number of groups is at most
$N^{h+2hw+o(1)}$. Keep a dyadic class of group sizes containing
the most comparisons. This gives $N^{p+o(1)}$ comparisons in
groups of sizes between $D$ and $2D$, where
$$
          D\ge N^{p-h-2hw-o(1)} .
$$

In a group, let $M_h$ be an upper bound on the number of
comparisons using any one fixed vertex in an unmarked
position. We take
$$
    M_0=O(N^{2+\mu+o(1)}),\qquad M_1=O(N^{1+s+o(1)}),
        \qquad M_2=O(1).
$$
Indeed, the triangle containing the specified vertex has at
most $N^{2-h}$ choices. The other triangle has the same radius
and all its marked vertices prescribed, so the two-circle
bound gives at most two choices when $h=2$. Use (4) otherwise.

Write $\nu=15/16+\gamma/2$. In each case $M_h/D\le N^{-\nu}$
for large $N$. Indeed by $K\ge h(\mu-s)$ the limiting lower
bounds for the exponent of $D/M_h$ are respectively
$$
      1-q,\qquad 1-3q+2u-4\gamma,\qquad 1-5q+3u-6\gamma.
$$
All are at least $1-5\lambda-10\gamma>\nu$.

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
occurs in at most $N^{K+\mu+o(1)}$ comparisons, by counting
its witness tuples and then the second triangle. Completing
a comparison to a tuple costs $O(D^{r-1})$. Thus a prescribed
triangle costs a fraction at most $N^{-t+o(1)}$ of (9).
Each nonzero block has the direction of a single contributing
gradient. For any given vertex and direction there are
$O(N)$ possible triangles by S, so that fraction is
$O(N^{1-t+o(1)})$.

For distinct $x,y$ in unmarked positions there are three
ways the two blocks can appear together.

* In one triangle, there are at most $N$ choices of triangle,
  again costing a fraction at most $N^{1-t+o(1)}$.
* On opposite sides of one comparison, there are at most
  $2b_{xy}$ choices of the two triangles. By (8) the fraction
  is at most
  $$
     N^{t+\mu-15/8-\gamma+K-p+o(1)}=N^{-15/8-\gamma+o(1)}
  $$
  after counting their possible common witnesses.
* In different comparisons of the same tuple, the group
  estimate used in (9) costs $O(D^r N^{-2\nu+o(1)})$ tuples
  per group. This case is empty for $r=1$. The fraction is
  at most $N^{-2\nu+o(1)}$.

Since $t-1\ge 2-2\gamma-\lambda>15/8+\gamma$ and
$2\nu=15/8+\gamma$, §1 gives the required contradiction and proves (2).

## 5. From a local block to almost all vertices

With the stated choices of $\delta,\eta,c$ we have
$$
   136\delta+35\eta<1,\quad
   \frac{5/4+5\delta}{1-\eta}<5/4+\lambda,\quad
   (1-\eta)(7/8+\rho)>7/8+c .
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
