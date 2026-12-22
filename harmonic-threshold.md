# A harmonic-number incidence estimate for repeated circumradii

**Fahd Afwallah · 22 December 2026 · Research proof for review**

Let $P$ consist of $n$ points in the real Euclidean plane, with
no three collinear and no four concyclic. Let $m_R$ count unordered
triangles of radius $R$, and $m_{x,R}$ those containing $x$.
Write $\alpha(P)$ for the largest size of a subset with all
circumradii different and $n_k$ for the least $n$ guaranteeing
$\alpha(P)\ge k$.

**Theorem.** For arbitrary such sets,
$$
 \sum_{x,R}m_{x,R}^2\le n^{34350/8747+o(1)},\qquad
 \sum_R m_R^2\le n^{43097/8747+o(1)}.                          \tag{1}
$$
Consequently
$$
 |\{R:m_R>0\}|\ge n^{9385/8747-o(1)},\qquad
 n_k\le k^{8747/1877+o(1)}.
$$
This is a partial result on [Erdős 827](https://erdosproblemaday.com/problem/827)
and [831](https://erdosproblemaday.com/problem/831). The new
upper exponent $8747/1877=4.66009589\ldots$ improves the
[earlier proposed exponent](seven-jet-threshold.md) by
$40474/1113061$. The sharp order remains open. All estimates
are subject to review of the linked inputs.

## 1. Parameters and inputs

Use $\lesssim$ for a bound allowing a factor $n^\epsilon$
for any fixed $\epsilon>0$, with constants depending on it.
Set
$$
    d=2703/8747,\qquad D=\lceil n^d\rceil,\qquad
    S=D^{1/3},\qquad W=n^4/D^4.
$$
We use [the harmonic incidence theorem](harmonic-incidence.md),
based on [jets at prescribed marks](marked-jets.md), for
absolutely irreducible sextics of coefficient dimension at
most eight. With $r,w$ upper bounds for the point and curve
counts, it gives
$$
 I\lesssim r^a w^b,\qquad a=280/761,\qquad b=726/761,
        \qquad r^{980/503}\le w\le r^8.                        \tag{2}
$$
All its uses here have $r,w$ bounded by fixed powers of $n$.
The balance is
$$
         a-7(1-b)=35/761=:\lambda,\qquad
         n^a W^b S^{-\lambda}\asymp n^3.                       \tag{3}
$$
We explain how to apply the geometry in [nested.md §§2–5](nested.md),
called N, at the new scale. We use its partition and motion
statements before N inserts its particular incidence estimate.
In particular its choice of $D$ and the ranges for its old
incidence bound are not needed.

## 2. Grouping by pivot

Use the original points as pivots. For a pivot $x$ and ordered
base $u,v$, put $Q_u(x)=|x-u|^2$ and let $\ell_{uv}(x)$ be
signed distance to the oriented base line. Put
$$
     f_x(u,v)=\frac{\ell_{uv}(x)}{\sqrt{Q_u(x)Q_v(x)}} .
$$
Its absolute value is $1/(2R(xuv))$. Apply the position tree
of N §2 to arbitrarily close generic copies of the anchors,
keeping all equalities, signs of $f_x$ and pivots on the originals.
The open chambers of the successive local partitions have degrees
with product $\asymp D$ along a path. There are $J=O(\log\log n)$
intermediate levels and one final level. The tree loses
$\lesssim D^2$ points on walls by genericity and gives
$\lesssim D^2$ leaves of size $\lesssim n/D^2$. The lost
anchors affect $\lesssim n^2 D^2$ pivoted triangles. Their
contribution to the first sum of (1) is $\lesssim n^3 D^2$
since $m_{x,R}\le n$. Indeed any side and radius permit at most
two triangles, by the two possible circles and general position.

Group the remaining ordered triangles by pivot, exact radius,
sign of $f_x$ and the two ordered leaves of their base.
For each fixed $x,R$ there are $\lesssim D^3$ nonempty groups.
Here is the pointwise justification. There are only finitely
many traces of closed disks and closed half-planes on $P$.
Represent each by a disk with strict tests, by enlargement
and approximation on the finite set. Preserve those tests
on the generic copies as well as all the finite requirements
of N. A split of an original leaf by any of the traces forces
the corresponding witness circle to meet the open chamber at
every step on the path, by connectedness of each local chamber.
At local degree $k$, a circle meets $O(1+k)$ chambers, by
Bézout or containment in the wall. Thus a trace splits
$\lesssim D$ leaves by multiplication through the levels.
Apply [the sweep of the possible centers, §2](center-sweep.md)
to the surviving anchors. For the chosen pivot it only needs
the split counts for these leaves and that no circle through
the pivot contains more than two other points. The resulting
$O(1)$ intervals per leaf have depth $\lesssim D$, so at most
$\lesssim D^3$ ordered pairs of leaves are realized. Adding
the sign costs at most a factor two.

It suffices by Cauchy–Schwarz to bound the sum of squared group
sizes by $\lesssim n^3$. Two ordered triangles in a group
sharing a base vertex cost $O(n^3)$ altogether by the same
two-circle rule. Otherwise there are four distinct anchors
$u,v,y,z$ with $u,y$ in one leaf and $v,z$ in one leaf.
There are $\lesssim W$ such quadruples. The pivot belongs to
$$
            Q_u Q_v\ell_{yz}^2-Q_yQ_z\ell_{uv}^2=0 .            \tag{4}
$$
Add the lost anchors as singleton parts for the following count,
so all original points remain available as pivots.
[The proper-factor estimate](proper-factors.md) with
$M\lesssim n/D^2$ bounds the contribution from comparisons
other than absolutely irreducible sextics by
$$
             O(n^3+n^{5/2}M+n^2M^2)\lesssim n^3
$$
since $d>1/4$. The sextics have bounded multiplicity, since all
four endpoints are singular and Bézout bounds the number of
singular points on an irreducible curve of fixed degree. Use
the Zariski closure of the **universal** family in projective
coefficient space. Clear the two constant squared base lengths
in (4), allow all eight complex anchor coordinates as parameters
and take the image where the coefficient vector is nonzero.
The maps have bounded degree, so this fixed closure has bounded
degree and dimension at most eight.

## 3. Applying the motion estimates

Use the horizontal intervals of the matched pairs $u,y$ and
$v,z$ on copies as in N §3. At most $\lesssim D$ leaves
straddle any fixed horizontal coordinate, by the line crossing
bound through the tree. Each leaf holds at most
$\lesssim n^2/D^4$ ordered pairs. For overlapping intervals
one endpoint lies in the other interval, giving at most
$\lesssim W/D$ quadruples by first taking the pair with that
endpoint. Here $W/D$ has exponent $21473/8747$, in range for
(2) with $r=n$. Thus this contribution is
$\lesssim n^a(W/D)^b\lesssim n^3$ by (3).

For the remaining quadruples take the motion assignments of
N §§3–5 in the two endpoint planes. The following are the
precise quantitative inputs from there.

* Each quadruple has unit total weight among terminal outcomes.
  In each outcome all its relevant pivots apart from at most
  $O(J)$ are on the assigned pivot list. Indeed the signed
  equality of $f_x$ permits the intermediate derivative test
  of N §3. Its nonzero polynomial in the pivot has degree at
  most five, so on an irreducible sextic at most 30 pivots
  can be near zeros in the uniform finite-set test there.
  These exceptions cost $\lesssim JW\lesssim n^3$.
* Fix the stopping depth and loss indices of the completed
  steps, with degree product $P'$ and sum of indices $v'$.
  Put
  $$
           H=P'2^{-v'},\qquad E=2^{-v'/2}(P'/S)^{1/6},
                \qquad 1\le H\le P'\le S.
  $$
  For that schedule there are at most $C^J H^7$ terminal
  labels with at most $C^J n/H$ pivots in each. The total
  weight for this schedule is at most $C^J WE$. This is
  the geometric mean in N §5 of the bounds with factors
  $2^{-v'}$ from pivot wall crossings and $(P'/S)^{1/3}$
  from compatibility of motion and position paths.
  There are $n^{o(1)}$ schedules, since each index is
  $O(\log n)$ and $J=O(\log\log n)$.

For the label weights use upper bounds $w_i$ obtained by
padding each to at least $WE/H^7$. Their sum is at most
$C_1^J WE$ and each is at least $W/S^7$, since
$E\ge (H/S)^7$. With $r_i=C^J n/H$ we have
$$
 \begin{aligned}
  n^{17869/8747+o(1)}&\le w_i\le n^{24176/8747+o(1)},\\
  n^{7846/8747+o(1)}&\le r_i\le n^{1+o(1)} .
 \end{aligned}
$$
In particular (2) applies with room for rounding,
since $17869/8747>980/503$ and $24176<8\cdot7846$.
Any one curve has bounded total weight in a label by bounded
multiplicity. Its label's full weighted incidence cost is thus
at most a constant times the unweighted count on the
$\lceil w_i\rceil$ most incident curves, or all if fewer, by
filling in decreasing order of incidence count.

By (2) and Hölder the cost of the schedule is
$$
 \begin{aligned}
   &\lesssim (n/H)^a (H^7)^{1-b}(WE)^b\\
   &= n^a W^b S^{-\lambda}
          2^{-328v'/761}(P'/S)^{86/761}\lesssim n^3 .
 \end{aligned}
$$
This proves the required bound after summing over schedules.

## 4. Selection

By §2 the first sum in (1) is $\lesssim n^3 D^3$, including
the discarded triangles by the inequality $(u+v)^2\le2u^2+2v^2$.
Since $3m_R=\sum_xm_{x,R}$, Cauchy–Schwarz gives the second
sum at most $n/9$ times the first. Another application to
$\sum_R m_R=\binom n3$ gives the asserted count of radii.

Put $\gamma=2-3d=9385/8747$. Sample the points independently
with probability $p=n^{\gamma/5-1-\delta}$ for fixed
$0<\delta<\gamma/5$. Pairs of distinct equiradial triangles
on four or five vertices number $O(n^3)$ or $O(n^4)$ respectively,
by fixing all but one unshared vertex and applying the two-circle
rule. For six vertices use (1). The expected number of sampled
conflicts is
$$
             O(n^3p^4+n^4p^5)+n^{6-\gamma+o(1)}p^6=o(np)
$$
since $4\gamma/5<1$. Some sample therefore has size minus
conflicts at least $np/2$. Removing one point per remaining
conflict yields a rainbow subset. Letting $\delta$ decrease
and inverting the size bound gives $n_k\le k^{5/\gamma+o(1)}$.

## 5. A shorter route to a slightly weaker exponent

One can omit the entire motion construction. Use
$d_0=(a+4b-3)/(4b)=901/2904$ and $D=\lceil n^{d_0}\rceil$
instead. For clarity, here are the only partition inputs needed
for this version. Make the same finite collection of strict disk
tests as in §2 and perturb the anchors within the resulting open
neighborhood to have algebraically independent coordinates over
$\mathbb Q$. Apply a single [planar polynomial partition](https://arxiv.org/pdf/1410.8871#page=1)
of degree $O(D)$ to these copies. There are $O(D^2)$ connected
open chambers by the usual bound on components of a polynomial
complement, each with $O(n/D^2)$ anchors. There are $O(D^2)$
anchors on the wall as well. Indeed the evaluation determinant
of the monomials through degree $e$ on $\binom{e+2}2$ generic
points is nonzero, since evaluation vectors on the whole plane
span the dual polynomial space. Take $e$ to be the wall degree.
Every disk test splits $O(D)$ chambers by the same circle crossing
argument as in §2. Use chamber labels for the original anchors and
keep the original pivots. This supplies all the inputs to §2.

Simply bound incidences for **all** the irreducible sextics in
§2 at once using $r=n$ and $w\asymp n^{4-4d_0}$ in (2). The
exponent $4-4d_0$ lies strictly between $980/503$ and $8$, and
$a+(4-4d_0)b=3$. The proper factors still cost $O(n^3)$ since
$d_0>1/4$. Thus §4 applies with $\gamma_0=2-3d_0=1035/968$,
giving
$$
                 n_k\le k^{968/207+o(1)} .
$$
This version also improves the previous proposed $2785/593$ and
does not require the motion schedules or weighted labels.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments under Fahd Afwallah's direction. They await external review.
