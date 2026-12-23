# Reconstruction outside a set of size $O(\alpha^3)$

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $P$ consist of $n$ points in general position in the real
plane, with no three collinear and no four concyclic. Write
$\alpha=\alpha(P)$ for the maximum size of a rainbow subset,
one whose triangles have pairwise distinct circumradii.
Use $F_X(a,b)=4R(Xab)^2$, interpreted as a rational function
with bilinear metric, as in [two-pivot energy](two-pivot-energy.md).

**Theorem.** There is an absolute constant $C$ and a sample
$S\subseteq P$ of size at most
$$
                C\alpha\big(1+\log^+(n/\alpha^3)\big),
               \qquad \log^+ z=\max(0,\log z),
$$
with the following property. Apart from at most $C\alpha^3$
exceptions, every point $x$ of $P$ has one of two certificates.

* **Three comparisons** $F_X(a,b)=F_c(d,e)$ on 15 distinct
  points of $S$ have $X=x$ as their only complex solution.
* **Three comparisons** $F_X(a,b)=F_X(c,d)$ on 12 distinct
  points of $S$ have $X=x$ as their only complex solution.

All the displayed equations are cleared of denominators, with
no further conditions on the unknowns. Each certificate uses
inputs different from $x$, and requires no numerical radii.
Thus the coordinates of $x$ are in the field generated over
$\mathbb Q$ by its own inputs. Indeed an automorphism of
$\mathbb C$ over that field fixes the unique solution. Any
transcendental coordinate could be moved using a transcendence
basis and any nontrivial algebraic conjugate could be realized
by an automorphism, by separability and extension of embeddings.

**Reduction.** If $n>C\alpha^3$, a single step gives a sample
of size $O(\alpha)$ and certificates for at least $n/8$ vertices
over that sample. Consequently to obtain $n_k=O(k^3)$ for
[Erdős 827](https://www.erdosproblems.com/827) it would suffice
to prove this for sets where every vertex outside a specified
sample of size $O(k)$ has one of the two certificates over that
sample. Indeed if $\alpha<k$ take the union of the one-step
sample and its recovered vertices. It is still in general
position, has rainbow number less than $k$ and contains at
least $n/8$ points. The bound on this class remains open.

For comparison, [tree reconstruction](../sample-trees.md)
uses fewer inputs in the common sample when $\alpha$ is close
to $n^{1/4}$. It uses deeper expressions with many inputs for
each point. Here the number of inputs per point is at most 15
and the exceptional fraction tends to zero for
$\alpha=o(n^{1/3})$.

## 1. Removing triangles on rich hyperbolas

Work on a set $H\subseteq P$ of size $m>C_1\alpha^3$ for a
sufficiently large absolute $C_1$. Call a triangle unclean
if contained in some nondegenerate rectangular hyperbola
with more than $10\sqrt m$ points of $H$, and clean otherwise.
The sum of the populations $u_i$ of such hyperbolas is $O(m)$.
There are finitely many by Bézout since each contains at least
five points. For $J$ hyperbolas and $I=\sum_i u_i$ incidences,
Cauchy–Schwarz on the point degrees and Bézout give
$$
          I^2\le m(I+4J^2),\qquad J\le I/(10\sqrt m).
$$
The second term on the right can be absorbed.

Take multiplicities of unordered triangles either by their
radius $R$, or by vertex and radius $(x,R)$ counting each
triangle at all three vertices. On $u$ points of one such
hyperbola the squared norm of the first vector is
$O(u^{43/10+1/60})$ by [the hyperbola energy bound](../close.md#5-a-stronger-estimate-on-the-rectangular-hyperbola)
with a fixed loss of $1/60$. The [general curve estimate](../curve-threshold.md)
also suffices with any fixed exponent between $121/28$ and
$13/3$ in place of $43/10+1/60$. The squared norm of the
second vector is $O(u^{7/2})$ by [the pivot list theorem](pivot-lists.md)
summed over the $u$ vertices. By the triangle inequality and
$\sum u_i=O(m)$, for all unclean triangles together these
squared norms are respectively
$$
                  O(m^{259/60}),\qquad O(m^{7/2}).              \tag{1}
$$
Overcounting is harmless because all entries are nonnegative.

## 2. A false location for one point

For any $B\subseteq H$ let $E(B)$ be the sum of squares of
the radius multiplicities of the clean triangles on $B$, always
using cleanliness relative to $H$. For fixed $x\in B$ take as
tests the comparisons $F_X(a,b)=F_c(d,e)$ on two disjoint clean
triangles $xab,cde$ of equal radii in $B$. The notation orders
each side only once, so the pair of triangles specifies the test.

**Claim.** For any $x'\in\mathbb C^2$ different from $x$, at most
$$
                         O(m^{9/8}\sqrt{E(B)})                  \tag{2}
$$
tests hold at $x'$ after clearing.

Indeed a contributing base $ab$ satisfies
$F_x(a,b)=F_{x'}(a,b)$ after clearing. At most $O(m)$ bases
have zero determinant at $x'$ by the line bound of general
position. For the others use [the level classification](two-pivot-energy.md#4-one-changed-pivot-and-a-list-of-levels).
Away from $O(m)$ more bases, both endpoints belong to a common
level of the second function in (9) there, a rectangular
hyperbola containing $x$. These levels have disjoint input
sets on the domain of that function. Only levels of population
$u\le10\sqrt m$ can contribute because $xab$ is clean.
The Euclidean norm of the multiplicities by true radius of
all contributing bases is therefore bounded by
$$
     O\left(m+\sum u^{5/4}\right)=O(m^{9/8})
$$
using [the fixed-pivot list bound](pivot-lists.md) at $x$
and summing norms. Cauchy–Schwarz against the radius vector
of clean triangles gives (2).

## 3. Two ways to find many tests

Write $d_x=\sum_R m_{x,R}^2$ using clean triangles of $H$
containing $x$. Fix a sufficiently small absolute $\delta>0$
and call a point heavy if
$$
                          d_x\ge \delta m^4/\alpha^4 .
$$
Choose $C_1$ sufficiently large after $\delta$ is fixed.
For heavy $x$, take the ordered comparisons of two clean
triangles of equal radius through $x$ sharing only $x$.
Viewed as records with
true pivots $(x,x)$, their number $D_x$ is at least
$d_x-O(m^2)\ge d_x/2$. Indeed a triangle and one of its
sides admit at most two triangles on that side at the same
radius. In these tests we use the same unknown $X$ on both sides. Every $x'\ne x$ in
the complex plane satisfies only $O(m^{8/3})$ of their cleared
equations, by the **two changes** case in [two-pivot energy §5](two-pivot-energy.md#5-counting-alternative-solutions)
applied with true pair $(x,x)$ and alternative $(x',x')$.
By $m>C_1\alpha^3$, we can make $D_x/m^{8/3}$ as large as
required by increasing $C_1$.

If there are at least $m/4$ heavy vertices, keep their lists of
tests. Otherwise start with the set of all light vertices.
We show that we can select at least $m/4$ of them, up to rounding,
each with enough tests of §2. For any current set $B$ of light
vertices with $|B|\ge m/2$ we have
$$
                          E(B)\gg m^6/\alpha^5.                \tag{3}
$$
In detail, sample $B$ at rate $p=4\alpha/m$, giving at least
$2\alpha$ points in expectation. The four-vertex conflicts
cost $O(m^3p^4)$ expected deletions by the two-circle rule.
The five-vertex conflicts cost
$O((\delta m^5/\alpha^4+m^{7/2})p^5)$, using
$\sum_{x\in B}d_x\le\delta m^5/\alpha^4$ and (1), and combining
vectors by $(a+b)^2\le2a^2+2b^2$ to include mixed comparisons.
The six-vertex cost is $O((E(B)+m^{259/60})p^6)$ by the same
argument on the radius vector.

Divide by $\alpha$. Apart from the term with $E(B)$, the
resulting costs sum to
$$
 O\left(\alpha^3/m+\delta+\alpha^4/m^{3/2}
                  +\alpha^5/m^{101/60}\right).
$$
Since $\alpha^3/m<1/C_1$, this is less than $1/2$ by the
choice of constants. Removing a vertex from every sampled
conflict must leave at most $\alpha$ points. This proves (3).

In particular $E(B)\gg m^{13/3}$. At most $O(m^4)$ terms
in this energy come from triangles with a common vertex,
by the two-circle rule. Thus there is an $x\in B$ having
$D_x\gg E(B)/m$ tests of §2 on this set $B$. Fix the list
of all these tests for $x$, remove just $x$ from $B$ and
repeat, recalculating the energy on the new set. This gives
the required number of vertices. For each of them we keep
the $B$ and $D_x$ from its own step. Inputs in the tests
are allowed to be selected later as vertices in their own
right. By (2), any false point passes a fraction at most
$$
                 O(m^{17/8}/\sqrt{E(B)})=O(m^{-1/24})
$$
of its list.

## 4. Finding disjoint inputs using one sample

For each selected $x$ we have a list of $D_x$ tests,
each with $f=4$ prescribed vertices in the heavy case
and $f=5$ in the light case. Write $\Delta_j$ for an upper
bound on the number of tests in this list containing any
$j$ given distinct prescribed vertices. The following
bounds hold with absolute implicit constants.

| Case | $\Delta_1$ | $\Delta_2$ | $\Delta_3$ | $\Delta_4$ | $\Delta_5$ |
|---|---|---|---|---|---|
| Heavy | $O(m^2)$ | $O(m)$ | $O(1)$ | $O(1)$ | |
| Light | $O(\sqrt{mE(B)}+\delta m^4/\alpha^4)$ | $O(m^2)$ | $O(m)$ | $O(1)$ | $O(1)$ |

For the first light entry, if the specified point $a$ is
on the same side as $x$, let $m_{xa,R}$ count the clean
triangles of radius $R$ containing the side $xa$ in $B$.
Then $\sum_R m_{xa,R}^2\le2m$, so Cauchy–Schwarz against
the full clean multiplicities on $B$ gives $O(\sqrt{mE(B)})$.
If $a$ is on the other side, use $\sqrt{d_xd_a}$ by
Cauchy–Schwarz and lightness. All other entries follow
by choosing all but one unspecified point and using the
two-circle rule, or by the bounded number of orders when
all are specified.

Use sampling probability $\pi=K\alpha/m$ with a sufficiently
large absolute $K$ and $C_1$ large enough to have $\pi<1$.
For each list we have
$$
             \frac{\Delta_j}{D_x\pi^j}\ll K^{-j}
                            \qquad(1\le j\le f).                \tag{4}
$$
Indeed in the heavy case substitute $D_x\gg m^4/\alpha^4$.
For the light case with $j\ge2$ use $D_x\gg m^5/\alpha^5$.
After removing $K^{-j}$ the resulting ratios are bounded
by constant multiples of $\alpha^3/m,\alpha^2/m,\alpha/m,1$
in order. In the first light entry the square root term uses
$$
      \frac{\sqrt{mE(B)}}{(E(B)/m)(\alpha/m)}
         \ll\sqrt{\alpha^3/m},
$$
by (3). The other term uses $D_x\gg m^5/\alpha^5$.

For each selected $x$ start with the whole complex affine
plane in the unknown $X$. Impose three tests successively.
After at most two cuts there are at most $6^2$ irreducible
components by Bézout since the cleared tests have degree at
most six. For every component other than the true singleton,
pick one point different from $x$ on it. Avoid all tests
satisfied by any of these points. By §3 and the choice of
$C_1$ this costs at most $D_x/4$ tests in total. Also avoid
all previously used inputs for this certificate. These cost
$O(\Delta_1)=o(D_x)$ by (4). A chosen test cuts every
positive-dimensional component properly and removes all false
isolated solutions. After two cuts only isolated solutions
remain, and after the third only $x$.

At each cut take a fresh independent sample of $H$ with
probability $\pi$, common to all vertices being recovered.
For one such vertex, let $Z$ count the still available tests
whose inputs have all been sampled at that step. Conditional
on previous samples at least $D_x/2$ tests are available, and
$$
          \frac{\operatorname{Var}Z}{(\mathbb E Z)^2}
                         \ll\sum_{j=1}^f
                             \frac{\Delta_j}{D_x\pi^j}.
$$
Indeed disjoint tests give independent events, and two
tests sharing $j$ inputs have joint probability $\pi^{2f-j}$.
At most $\binom fj\Delta_j$ tests have this overlap with a
fixed test. By (4) and Chebyshev the probability of failure
is at most $1/100$ per step. Whenever possible choose one
available test with all inputs sampled. The expected number
of vertices failing in the three steps is at most $3m/100$,
and the expected union size of the three samples is at most
$3K\alpha$. Markov's inequality for both counts gives a
joint outcome recovering at least $m/8$ vertices with
$O(\alpha)$ sampled points. This proves the one-step assertion.

## 5. Iteration

Begin with $H=P$. Remove the recovered vertices and add the
sampled points to $S$. Repeat on the remaining set until its
size is at most $C_1\alpha^3$, keeping the original $\alpha$
as an upper bound throughout. Each step reduces the size by a
factor at most $7/8$, so there are $O(1+\log^+(n/\alpha^3))$
steps. All earlier certificates still use points of $S$.
This proves the theorem.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
