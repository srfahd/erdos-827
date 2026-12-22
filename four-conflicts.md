# Four-point conflicts and distinct circumradii

**Fahd Afwallah · 22 December 2026 · Research note for review**

Let $P$ be a set of $n\ge3$ points in the real plane with no three
collinear and no four concyclic. A conflict is the union of two distinct
unordered triangles of equal circumradius. Write $\mathcal H_j(P)$
for the family of conflicts of size $j$, counted once as sets.
Here $j=4,5,6$. A set avoiding all conflicts is *rainbow*. Its largest
possible size in $P$ is denoted here by $\alpha(P)$. The threshold problem is
[Erdős 827](https://www.erdosproblems.com/827).

**Theorem 1.** Every such $P$ has a subset of size
$\gg (n\log n)^{1/3}$ avoiding $\mathcal H_4(P)$. Thus on this subset,
for every fixed pair of vertices, all triangles containing that pair
have different radii.

**Theorem 2.** Let $m_R$ count triangles of radius $R$ in $P$, and
let $m_{x,R}$ count those containing $x$. Put
$$
 E=\sum_R m_R^2,\qquad E'=\sum_{x\in P,R}m_{x,R}^2.
$$
Suppose for some fixed $0<\varepsilon<1/3$ that
$$
 E'\ll n^{11/3-\varepsilon},\qquad E\ll n^{13/3-\varepsilon}.
 \qquad (1)
$$
Then $\alpha(P)\gg_{\varepsilon}(n\log n)^{1/3}$, with the implied
constant also allowed to depend on those in (1). In particular the
single hypothesis $E'\ll n^{10/3-\varepsilon}$ suffices, since
$3m_R=\sum_x m_{x,R}$ gives $9E\le nE'$ by Cauchy–Schwarz.

Theorem 1 treats only collisions along a common side. The two
bounds in (1) control collisions with one common vertex and with no
common vertex. We do not establish (1) for general $P$.

## 1. The hyperbola through a conflict

A side and a radius admit at most two triangles, since there are at
most two circles of the given radius through the two endpoints and
each contains at most one further point of $P$. Hence
$|\mathcal H_4(P)|=O(n^3)$ by choosing one triangle and a side.

For a conflict $R(abx)=R(aby)$ fix the two unshared vertices $x,y$
and one shared vertex $a$. The other shared vertex $b$ belongs to a
rectangular hyperbola determined by $x,y,a$, possibly a pair of lines.
We recall the calculation in [the exchange note, §1](exchange.md).
Identify the plane with $\mathbb C$. The angles at $x,y$ subtended
by $ab$ have equal absolute sines by the sine rule. Their directed
angles cannot agree modulo $\pi$, since that would imply concyclicity.
Their sum is therefore zero modulo $\pi$. Consequently $b$ satisfies
$$
 \operatorname{Im}\left((z-x)(z-y)\,
                \overline{(a-x)(a-y)}\right)=0.              \qquad (2)
$$
The equation holds at $x,y,a$ as well. Translation by the midpoint
of $x,y$ changes $(z-x)(z-y)$ to $w^2-(x-y)^2/4$.
Since $(a-x)(a-y)\ne0$, the quadratic part is nonzero, nonsingular
and of trace zero. In orthogonal coordinates (2) takes the form
$UV=c$. The case $c=0$ gives two lines holding at most four input
points in total. Otherwise the conic is absolutely irreducible
with centre $(x+y)/2$. In particular $x,y$ are opposite on it.
For fixed $x,y,a$, every further point of $P$ satisfying (2) gives
the same absolute sines, hence a conflict.

## 2. Removing opposite pairs on very rich hyperbolas

For a nondegenerate rectangular hyperbola $H$ put $r_H=|P\cap H|$.
Take all such $H$ with $r_H>10\sqrt n$. The family is finite since
five points on an irreducible conic determine it by Bézout. Write
$w$ for its size and $I$ for the sum of its $r_H$. Cauchy–Schwarz
on the point degrees and the bound of four intersections between
distinct conics give
$$
 I^2\le n(I+4w^2)\le nI+I^2/25.
$$
Thus $I=O(n)$. Join opposite points of $P$ on each of these
hyperbolas. There are at most $I/2$ edges, since each point has a
unique opposite for a given centre. The graph has an independent
set $P_0$ of size $\gg n$. Indeed, retaining those vertices preceding
all their neighbours in a random ordering gives expected size
$\sum_v(1+\deg v)^{-1}\ge n^2/(n+I)$.

Every nondegenerate hyperbola arising from (2) for a conflict
in $P_0$ has $r_H\le10\sqrt n$, where richness is still measured
in $P$. This reduction needs no individual bound on the number of
points of $P$ lying on a conic.

## 3. Counting hyperbolas of intermediate richness

For $5\le u\le10\sqrt n$ we claim
$$
 \#\{H:r_H\ge u\}\ll n^4/u^7.                             \qquad (3)
$$
Here and below $H$ ranges over nondegenerate rectangular hyperbolas.
Their equations are linear combinations of
$$
 X^2-Y^2,\quad 2XY,\quad X,\quad Y,\quad 1.
$$
On any set of at least five distinct points of $H$, the matrix of
evaluations of these five functions has rank four. Indeed the kernel
contains the equation of $H$, and any second independent equation
of degree at most two would contradict Bézout. Each evaluation row
is nonzero, hence extends to a basis of four rows from that same set.
The four points of a basis determine $H$ uniquely in this family.

For bounded $u\ge5$, this already proves (3) by counting four-element
subsets. For $u$ sufficiently large put $D=\lfloor u/100\rfloor$.
Use the [Guth–Katz point partition theorem, as stated by Guth,
Theorem 0.1](https://arxiv.org/pdf/1410.8871#page=1) on $P$ at
degree $D$. Each open chamber has $O(n/D^2)$ points. At most $D/2$
of the hyperbolas divide the partition polynomial, which fits (3)
because $u^8\le10^8 n^4$.

Each other $H$ meets the partition wall at most $2D$ times by
Bézout. Its two real branches therefore occupy at most $2+2D$
open chambers. For $r_H\ge u$ there remain at least
$u-2D-4(2+2D)\ge u/2$ incidences in chambers containing at least
five points of $P\cap H$. In a chamber with $m$ input points
each such incidence is specified by a basis of four points including
the marked one, with that point distinguished. There are $O(m^4)$
possibilities. Summing over chambers gives $O(n^4/D^6)$ incidences
since the populations sum to at most $n$. Division by $u/2$
proves (3).

## 4. Squared degrees of the four-point conflicts

For $S\subset P_0$ of size $j=2,3$ write $d_j(S)$ for the number of
members of $\mathcal H_4(P_0)$ containing $S$. We prove
$$
 \sum_{|S|=3}d_3(S)^2\ll n^{13/4},\qquad
 \sum_{|S|=2}d_2(S)^2\ll n^{17/4}.                          \qquad (4)
$$
For each triple split the count into the boundedly many assignments
of its vertices to the roles in $R(abx)=R(aby)$. We may sum the squares
of these counts up to an absolute factor by Cauchy–Schwarz, allowing
a conflict to have several representations. A missing unshared
vertex costs at most two choices by the circle argument. A missing
shared vertex in the degenerate case of (2) costs at most four.
Their squared counts thus total $O(n^3)$.

It remains to consider the number $q(x,y,a)$ of choices of $b$ for
each ordered triple in $P_0$ with nondegenerate (2). Restrict to
positive counts. Then $r_H\le10\sqrt n$ by §2. For $r_H<5$ the
total squared count is again $O(n^3)$. For $u\le r_H<2u$ with
$u=5\cdot 2^i$, $i\ge0$, there are two estimates.
First, $q(x,y,a)<2u$ and the sum of all the $q$ is $O(n^3)$
by the circle argument. Second, on a fixed $H$ there are fewer
than $2u$ ordered opposite pairs $x,y$, since $x$ determines $y$.
There are fewer than $2u$ choices for $a$. Thus (3) gives
$$
 \sum_{u\le r_H<2u} q(x,y,a)^2
 \ll \min\{n^3u,(n^4/u^7)u^4\}
 =\min\{n^3u,n^4/u^3\}.
$$
Summing the first bound below $n^{1/4}$ and the second above
it gives the first assertion in (4) by two geometric series.
For a pair $S$ we have
$2d_2(S)=\sum_{z\in P_0\setminus S} d_3(S\cup\{z\})$.
Squaring by Cauchy–Schwarz and summing over $S$ gives the second
assertion in (4).

## 5. Sampling and selection

We prove both theorems together. For Theorem 1 we ignore all
five- and six-point conflicts. For Theorem 2 their numbers are
$O(E')$ and $O(E)$, respectively, since each conflict is witnessed
by a pair of equal-radius triangles with the indicated intersection.
We use (1) only here.

For Theorem 1 put $\delta=1/100$. For Theorem 2 put
$\delta=\min(1/100,\varepsilon/10)$. Retain each point of $P_0$
independently with probability $p=n^{-2/3+\delta}$. Two distinct
four-point conflicts that overlap in three vertices have a union
of size five. Those overlapping in two vertices have a union of
size six. By (4) the expected total number of these pairs surviving is
$$
 O(n^{13/4}p^5+n^{17/4}p^6)=o(np).
$$
Indeed, after division by $np$, the exponents are
$-5/12+4\delta$ and $-1/12+5\delta$. For Theorem 2 the additional
expected number of larger conflicts is
$$
 O(n^{11/3-\varepsilon}p^5+n^{13/3-\varepsilon}p^6)=o(np),
$$
with exponents $-\varepsilon+4\delta$ and
$-\varepsilon+5\delta$ after division.

By concentration of the sample size and Markov's inequality, some
sample has $\asymp np$ points, $O(n^3p^4)$ four-point conflicts
and $o(np)$ of the unwanted occurrences just counted. Remove one
vertex from each unwanted occurrence. The remaining four-uniform
hypergraph on $N\asymp np$ vertices is linear, meaning that any two
distinct edges meet in at most one vertex. Its average degree is
$d=O(n^2p^3)=O(n^{3\delta})$.

If $d\ge n^\delta$, the
[Duke–Lefmann–Rödl theorem on uncrowded hypergraphs](https://doi.org/10.1002/rsa.3240060208)
applies with $t=d^{1/3}$ since linearity excludes two-cycles. It gives an independent set of size
$$
 \gg N(\log d/d)^{1/3}\gg_{\delta}(n\log n)^{1/3}.
$$
If $d<n^\delta$, sample again at rate $s=(1+d)^{-1/3}$
and delete one vertex per remaining edge. The expected size left is
at least $Ns-Nds^4/4\ge 3Ns/4\gg n^{1/3+2\delta/3}$, sufficient
as well. The resulting set avoids all four-point conflicts. For
Theorem 2 all larger conflicts were already removed, so it is
rainbow.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed this
argument under Fahd Afwallah's direction. It awaits external review.
