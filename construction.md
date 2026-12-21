# A thin lattice shell with small Sidon subsets

**Attribution.** [Ranbaixin, 16 December 2026](https://github.com/Ranbaixin/distinct-circumradii-lower-bound/blob/5fe4bea576d09f87afb7f7a8319f263b048c546f/PAPER.md) already proves this theorem with the same method.
This exposition gives a different choice of parameters. It is included
for context. No novelty is claimed for the lower bound.

**Theorem.** For every sufficiently large integer $k$ there are at least
$c k^2\log\log k/\log k$ points in general position in the plane such that
every $k$ of them contain a nondegenerate parallelogram. Here $c>0$ is absolute.
In particular, two different triangles in each such subset have the same circumradius.

The use of a generic projection and the obstruction by parallelograms come from
[SamKorsky's construction](https://www.erdosproblems.com/forum/thread/827#post-7019).
The change is to count translates of a hypothetical Sidon set, using short shifts
and only the inward half of the pairs. This avoids counting all differences of
the original point set. A lattice with no short nonzero vector allows us to
take a relatively thick shell while excluding collinear triples.

## Parameters and a random lattice coset

Write $N=k^2/100$ and let $m$ be the largest positive integer with $(16m)^m\le N$.
Let $v_m$ be the volume of the Euclidean unit ball in dimension $m$ and choose
$R$ by $v_m R^m=N$. Then

$$
16m\le N^{1/m} < (16(m+1))^{1+1/m}=O(m).
$$

Thus $m\asymp \log k/\log\log k$ and $R\asymp m^{3/2}$ by Stirling's formula
$v_m^{1/m}\sim \sqrt{2\pi e/m}$. Write $B(s)$ for the closed ball of radius
$s$ about the origin. Put $R_\pm=R\sqrt{1\pm1/m}$.

By Bertrand's postulate choose a prime $m^m<p<2m^m$ and put $q=p^{1/m}$.
For a uniform vector $a$ over $\mathbb F_p^m$ and an independent uniform
$b\in\mathbb F_p$, define, for every $j\in\mathbb F_p$,

$$
L_j=\{z/q:z\in\mathbb Z^m,\ a\cdot z=j \pmod p\}.
$$

We claim that one choice has all three properties

$$
|L_b\cap (B(R)\setminus B(R_-))|\ge N/4,\qquad
|L_b\cap B(R_+)|<3N,\qquad
\|y\|\ge\sqrt m/10\quad(0\ne y\in L_0).
$$

Indeed the number of grid points $z/q$ in $B(s)$ divided by $p=q^m$ is
between $v_m(s-\eta)^m$ and $v_m(s+\eta)^m$ for $s>\eta$, by tiling with
cubes of circumradius $\eta=\sqrt m/(2q)$. For $s=R,R_-,R_+$ and
$R/(2\sqrt m)$ we have $m\eta/s=o(1)$, so both bounds are
$(1+o(1))v_m s^m$.

For the first three balls this estimates the expected counts in $L_b$.
The membership events for distinct grid points are pairwise independent.
In fact $2qR_+<p$ for large $m$, so the vectors $(z,-1)$ are pairwise
linearly independent over $\mathbb F_p$. Each count therefore has variance
at most its mean. Chebyshev's inequality gives simultaneous counts
$(1+o(1))N$, $(e^{-1/2}+o(1))N$ and $(e^{1/2}+o(1))N$ with probability
tending to one. For instance one can use absolute errors $N^{2/3}$ around
the respective means.

Each nonzero grid point of norm below $\sqrt m/10$ has nonzero reduction
of its numerator modulo $p$, hence probability $1/p$ of belonging to $L_0$.
The expected number of these points in $L_0$ is at most
$v_m(\sqrt m/10+\eta)^m=o(1)$ since $\sqrt{2\pi e}/10<1$.
This proves the claim without any independence assumption for $L_0$.

## The shell and the shifts

Fix such a choice. Split the shell into intervals of squared norm of length
at most $m/200$, taking $\lceil 200R^2/m^2\rceil=O(m)$ intervals.
Let $X$ be the points of $L_b$ in a most populated interval. Then
$|X|\gg N/m$. No three points of $X$ are collinear. Indeed if
$y=(1-u)x+uz$ with $0<u<1$ and three distinct points in $X$, then

$$
(1-u)\|x\|^2+u\|z\|^2-\|y\|^2
=\|x-y\|\,\|z-y\|\ge m/100
$$

because differences belong to $L_0$. This exceeds the interval length.

Take the full symmetric set $Y=L_0\cap B(R/\sqrt m)$. Among the grid
points in $B(R/(2\sqrt m))$, some residue $j$ occurs at least

$$
(1-o(1))\frac{N}{(4m)^{m/2}}
\ \ge\ (1-o(1))\frac{k}{10}\,2^m
$$

times by averaging and the cube estimate. Subtracting one of the points
in this class embeds it in $Y$. In particular $|Y|\ge k$.

## Counting translates

Suppose $S\subset X$ has size $k$ and is Sidon, meaning that all its ordered
nonzero differences are distinct. At least $k|Y|/2$ pairs $(x,y)\in S\times Y$
satisfy $x\cdot y\le0$, by symmetry. Their sums are in $L_b\cap B(R_+)$.
The total number of ordered collisions $x+y=x'+y'$ over all the pairs is at most

$$
k|Y|+|Y|(|Y|-1)\le 2|Y|^2.
$$

The first term counts $y=y'$. If $y\ne y'$, the ordered pair $(y,y')$
determines at most one pair $(x,x')$ by the Sidon property. Cauchy–Schwarz
on the restricted pairs now gives at least $k^2/8$ distinct sums, contradicting
$3N<k^2/8$.

## Passing to the plane

A linear map to the plane can keep every triple of $X$ noncollinear.
For each triple, the determinant of its two mapped difference vectors is
a nonzero polynomial in the map entries, since the original two vectors
are independent. The finite product is also nonzero.

Next apply an invertible linear change in the plane to avoid every concyclic
quadruple. After translation, write a given quadruple as $0,e,f,ue+vf$,
where $e,f$ form a basis and $uv\ne0$. Under the map sending $e$ to $(1,0)$
and $f$ to $(t,1)$, concyclicity requires

$$
u(u-1)+v(v-1)(1+t^2)+2uvt=0.
$$

Thus the circle determinant for that quadruple is a nonzero polynomial
in the entries of a plane map. Once again use the finite product, including
the determinant of the map.

Every $k$-subset of the original set has a repeated ordered nonzero difference.
The two pairs must have four distinct endpoints, since any overlap would give
identical pairs or three collinear points. Their images form a parallelogram.
The two triangles separated by a diagonal are congruent by a half-turn.
This proves the theorem.
