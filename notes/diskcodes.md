# Full circumdisk dimension for every dense triangle sample

This is a limitation of the [random circumdisk criterion](../disks.md)
for [Erdős 827](https://erdosproblemaday.com/problem/827).
The example does not produce a lower bound for the threshold.
In fact the final section gives a better selection estimate for
this family.

Consider the integer digit set

$$
 A=\left\{\sum_{i=1}^d a_i t^i:a_i\in\mathbb Z,\quad
 |a_i|<2^{i^2}\right\},\qquad t=2^{-d^8},\qquad n=|A|^2.
$$

Move each point of $A\times A$ by at most $t^{10d}$ into general
position, obtaining $P$. Fix $0<\tau\le1/2$ and $0<\varepsilon\le1$.
For any nonempty collection $\mathcal T$ of unordered triangles on
$P$, let $d_{\mathcal T}(a,c)$ be the fraction of them whose open
circumdisk contains exactly one of $a,c$. Put

$$
 B_a=\{c\in P:d_{\mathcal T}(a,c)\le n^{-\tau}\},\qquad
 \mathcal H=\{T\in\mathcal T:\exists a\in T,\quad
 |B_a|\ge n^{1-(2-\varepsilon)\tau}\}.
$$

**Claim.** Uniformly in the perturbation and the sample,

$$
 |\mathcal H|=O(n^{3-\kappa}),\qquad
 \eta=\tau\varepsilon/16,\qquad \kappa=(\eta/480)^3/8.           \tag{1}
$$

In particular, at most an $O(n^{-\kappa+o(1)})$ fraction of any
$n^{3-o(1)}$ sample touches a heavy vertex. For the full sample at
most $O(n^{1-\kappa})$ vertices are heavy, by counting incidences.
This obstructs direct use of the heavy-ball test. The perturbation can itself be
chosen with all radii distinct since every equality excludes a proper
algebraic set, by varying a vertex belonging to only one triangle.

## 1. Formal coordinates and exceptional rows

Use the original digit polynomials in a variable $u$ as formal
coordinates. Denote the order at zero by $v$, taking $v(0)=\infty$.
On a vector take the minimum order. For one coordinate there are

$$
 M_j=\prod_{i=1}^j(2^{i^2+1}-1)
 =2^{j^3/3+O(j^2+j)},\qquad M_j^2=n^{(j/d)^3+o(1)}
$$

equally populated prefixes through $j$. The first differing digit
orders the real coordinates before perturbation. Use

$$
 \sigma=\tau-4\eta,\quad m=\lfloor(2\sigma)^{1/3}d\rfloor,
 \quad h=\lfloor\eta d/10\rfloor,\quad L=\lfloor h/48\rfloor.
$$

We use a simple interpolation bound. For a polynomial in $k\le8$
variables of degree at most six with coefficients in $\mathbb Q[[u]]$
and some coefficient a unit, evaluation at independent uniform digit
coordinates gives

$$
 \Pr[v(F)>6kL]\le 6k/M_L.                                      \tag{2}
$$

Induct on $k$, selecting a coefficient in the last variable that
itself has a unit coefficient. Except on the previous exceptional
set it has order at most $6(k-1)L$. If seven values of the last
coordinate with distinct length-$L$ prefixes gave order above $6kL$,
Lagrange interpolation would put every coefficient above $6(k-1)L$.
Indeed each denominator is a product of six differences of order
at most $L$. This proves (2), starting at $k=0$.

For an ordered row $r=(x,b)$ set

$$
 N_r(y)=(y-x)\cdot(y-b),\qquad D_r(y)=2\det(b-x,y-x),
 \qquad \lambda_r(y)=N_r(y)/D_r(y).
$$

Call $y$ regular for $r$ if $v(D_r(y))\le h$. Write

$$
 G_r(y)=D_r(y)\nabla_y N_r(y)-N_r(y)\nabla_y D_r(y),\qquad
 J_{rs}(y)=\det(G_r(y),G_s(y)).
$$

For **each fixed** $y$, all but $O(n^2/M_L)$ rows are regular at $y$,
and all but $O(n^4/M_L)$ ordered row pairs are regular there with
$v(J_{rs}(y))\le h$. Apply (2) to $D_r$ and $J_{rs}$ in the four or
eight endpoint coordinates. Both reduce to nonzero polynomials
modulo $u$, since $y$ reduces to zero and the rows
$((1,0),(0,1))$, $((1,0),(0,-1))$ give nonzero denominators and
independent gradients there. Sampling endpoints with replacement
suffices for these upper bounds. We have $M_L=n^{4\kappa+o(1)}$.

## 2. Counting truncated pencil parameters

For regular $y$ use the first $m$ coefficients of

$$
 q_r(y)=u^h\lambda_r(y)\pmod {u^m}\in\mathbb Q[u]/(u^m)
$$

as a code, ordered lexicographically from the constant term.
Different codes occur in that order in the real pencil of the
perturbed row. Indeed comparisons reduce to signs of the two
denominators and of $N_r(y)D_r(z)-N_r(z)D_r(y)$. Each such nonzero
polynomial has integer coefficients of size $2^{O(d^2)}$
and degree at most $4d$. At $t$ the leading nonzero term in ascending order
determines the sign and the evaluation has magnitude at least $t^{4d}/2$. The perturbation changes it by $O(t^{10d})$. This also
explains why ties inside one code cause no difficulty.

The number $K$ of possible codes is at most $n^{\sigma+\eta}$ for
large $d$. To see this set $e=v(D_r(y))\le h$, and represent the code
as the quotient of the integer polynomials

$$
 U=u^{h-e}N_r(y),\qquad V=u^{-e}D_r(y)\pmod {u^m},\qquad V(0)\ne0.
$$

At index $j$ the coefficients are bounded by
$d^{O(1)}2^{(j+h)^2}$ by convolution. For each distinct code choose
one representing pair. Multiply **both** entries modulo $u^m$ by
every integer polynomial

$$
 W=1+\sum_{i=1}^{m-1} w_i u^i,\qquad 0\le w_i<2^{i^2}.
$$

The resulting pairs are distinct for a fixed representative since
$V$ is invertible over $\mathbb Q[u]/(u^m)$. Pairs from different
codes are disjoint since the quotient is preserved. The same
coefficient bound holds, increasing the polynomial factor, because
$i^2+(j-i+h)^2\le(j+h)^2$. Hence

$$
 \log_2 K\le\sum_{j=0}^{m-1}\big(2(j+h)^2-j^2\big)+O(d\log d).
$$

After division by $\log_2 n$ this is at most
$\sigma+3h/d+3(h/d)^2+o(1)<\sigma+\eta$.
This counting argument avoids any assumption that the rational
coefficients of the quotient have small denominators.

## 3. Sparse samples and gaps in their ranks

Let $Z_r=\{z:xbz\in\mathcal T\}$ for each ordered pair of distinct
endpoints, and let $S_r(a,c)$ count the $z\in Z_r$ whose open
circumdisk through $x,b,z$ separates $a,c$. Then

$$
 \sum_r S_r(a,c)=6|\mathcal T|d_{\mathcal T}(a,c).
$$

Set $H=n^{1-\tau+\eta}$. For a fixed row the number of regular
$a\in Z_r$ admitting **any** regular $c$ of different code with
$S_r(a,c)\le H$ is $O(K(H+1))$.

Indeed work in the actual perturbed pencil. Its finite parameters
on labels other than $x,b$ are distinct by general position. Disk
membership is $D_r(y)(\lambda_r(y)-\lambda_r(z))<0$ in the actual
coordinates. For $a,c$ on the same side of the base, every witness
strictly between their parameters separates them. On opposite sides
use the complementary open arc through infinity. Thus one joining
arc has at most $H+2$ witnesses including the endpoints. Insert a
cut between consecutive occupied codes in the order of all regular
labels, and include infinity. Cuts can avoid all witnesses.
The joining arc meets a cut if the codes differ. Its witness $a$ is
then among the first $\lfloor H\rfloor+2$ witnesses from that cut
in one of the two directions of the circular order. Empty stretches
of the sampled row do not affect this count.

Discard such ordered witnesses $(r,a)$ and also the ones irregular
at $a$. By §§1–2 this costs at most

$$
 O(n^2 K(H+1)+n^3/M_L)=O(n^{3-2\eta}+n^3/M_L).
$$

Let $R_a$ be the surviving rows for $a$. On these rows every regular
$c$ with $S_r(a,c)\le H$ has the code of $a$.

## 4. Two rows and the size of a ball

Suppose $|R_a|\ge n^{2-\kappa}$. For each $c\in B_a$ at most
$n^{2-\eta}$ rows have $S_r(a,c)>H$ by the sum identity. Sample
$r,s$ independently uniformly from $R_a$. For each such $c$,
with probability at least

$$
 1-O\left(n^{\kappa-\eta}+n^{2\kappa}/M_L\right)=1-o(1)
$$

both rows are regular at $c$, both codes match those of $a$, and
$v(J_{rs}(c))\le h$. This uses the exceptional count **at $c$**,
so a ball concentrated near a degenerate locus for a particular
row pair is harmless. By averaging, one pair has these properties
for at least half the ball.

Split the captured labels by their two length-$h$ prefixes.
In any part take $c,c'$ distinct and write $w=c'-c$, $k=v(w)>h$.
Equality of codes gives, for $i=r,s$,

$$
 v\big(D_i(c)N_i(c')-N_i(c)D_i(c')\big)\ge m-h.
$$

The expression inside equals $G_i(c)\cdot w+D_i(c)(w\cdot w)$.
Multiplying the two equations by the adjugate of the matrix with
rows $G_i(c)$ gives

$$
 k+h\ge k+v(J_{rs}(c))\ge\min(m-h,2k).
$$

Since $k>h$, necessarily $k\ge m-2h$. Thus each part is inside
one pair of prefixes through $m-2h-1$. Consequently

$$
 |B_a|\le 2 M_h^2\frac{n}{M_{m-2h-1}^2}
 \le n^{1-2\tau+9\eta+o(1)}
 < n^{1-(2-\varepsilon)\tau}.
$$

For the second inequality use $(m/d-2h/d)^3\ge(m/d)^3-6h/d$
and $6h/d+(h/d)^3<\eta$.
Every heavy $a$ therefore contributes fewer than $n^{2-\kappa}$
surviving witnesses. Sum over $a$ and add the discarded witnesses
to obtain (1). Each triangle touching any heavy vertex occurs in
at least one of the counts.

The same proof counts heavy last vertices for arbitrary sets of
ordered triples with their uniform disk distribution, dropping the
factor six. It also applies on every induced set of $N=n^{1-o(1)}$
points with the thresholds normalized using $N$. Keep $m,h,L,H$
as above and start §4 at $|R_a|\ge N^{2-\kappa}$, computing
the row counts and balls on the restriction. The bound for large
$S_r$ is $O(n^{2-\eta+o(1)})$ since $N^{-\tau}=n^{-\tau+o(1)}$.
Both probability errors stay $o(1)$ and the ball estimate still
has a margin $7\eta+o(1)$ in the exponent. The discarded
witnesses cost $o(N^{3-\kappa})$. Summing over the remaining
labels yields $O(N^{3-\kappa})$.

## 5. Selection despite the obstruction

Uniformly over these perturbations, a subset with all circumradii
different has size at least $c_0 n^{1/3}$ for an absolute $c_0>0$. This is an elementary
application of [integer evaluation](../special.md) §§2 and 4.
The perturbation scale at the start is sufficient because all
coordinates are divisible by $u$. In detail, for two triples
consider the difference $F$ of the products of the three squared
side lengths of one triangle times the squared doubled area of
the other, exchanging the roles in the second product. It has degree
at most $10d$ in $u$ with integer coefficients of size $2^{O(d^2)}$.
A nonzero such polynomial has absolute value at least $t^{10d}/2$
at $t$. As a function of vertex coordinates it is homogeneous of
degree ten, and all unperturbed and perturbed coordinates are
$O(t)$. A perturbation changes its value by $O(t^{10d+9})$.
Thus a tie forces the polynomial to vanish identically.

Evaluate instead at $u=2^{d^2+2}$. The labels are distinct by
reduction modulo this base after removing the initial factor $u$.
The resulting integer grid has coordinates of size $2^{O(d^3)}$,
polynomial in $n$. Every line has at most $\sqrt n$ labels,
so the Szemerédi–Trotter count from the cited §2 gives
$O(n^2\log n)$ collinear triples. Forbid them. A tie among the
remaining triangles gives a tie at the integer evaluation.
For each radius at that evaluation there are $n^{o(1)}$ possible
pairs of displacement vectors from a first vertex by the sum of
two squares argument in the cited §4. Hence there are at most
$n^{4+o(1)}$ pairs of triangles on six labels and $n^{3+o(1)}$
pairs on five labels, choosing the common vertex first when
possible. On four labels there are $O(n^3)$ ties by the two-circle
bound on the **perturbed** set.

Take either the full set or a restriction of size $N=n^{1-o(1)}$.
Sample each label in the restriction with probability $p=cN^{-2/3}$.
For four labels use $O(N^3)$ directly within that restriction.
The expected number of forbidden sets is

$$
 O(n^2 p^3\log n + N^3p^4 + n^{3+o(1)}p^5+n^{4+o(1)}p^6)
 =O(c^4 N^{1/3})+o(N^{1/3}).
$$

Take $c>0$ a sufficiently small absolute constant. Deleting a
label per forbidden set leaves at least $cN^{1/3}/2$ labels in
some outcome.

See [the exact finite checks](../experiments/diskcodes.py) for
the rank and formal-series steps. These checks do not replace
the asymptotic argument.
