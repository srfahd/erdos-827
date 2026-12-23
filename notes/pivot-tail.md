# Large multiplicities on an arbitrary subset of pivots

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $P$ have $n\ge3$ points in the real plane, no three collinear
and no four concyclic. Write $m_{x,R}$ for the number of unordered
triangles through $x$ of circumradius $R$, and let $W(P)$ be
[the count on twelve points](twelve.md). Write $\lesssim$ for
bounds allowing $C_\epsilon n^\epsilon$ for any fixed $\epsilon>0$.
Put
$$
 a=280/761,\qquad b=726/761,\qquad
 \lambda=a-7(1-b)=35/761,\qquad
 \kappa=(4b+\lambda/3)/3=8747/6849.
$$

**Theorem.** For any $X\subset P$ of size $r\ge n^{21/25}$ and
$n^{9/10}\le L\le n$,
$$
 B_X(L)=\sum_{x\in X}\sum_{R:m_{x,R}\ge L} m_{x,R}
                 \ \lesssim\ r^a n^{4b}L^{-\kappa}.           \tag{1}
$$
In particular, writing $T_x=\sum_R m_{x,R}^3$, we get
$$
 \sum_{x\in P} T_x\lesssim n^{33607/6849},\qquad
 W(P)\le\sum_{x\in P}T_x^2\lesssim n^{38323/4329}.              \tag{2}
$$
There is a subset $P_0$ of at least $n/2$ points with
$$
                       W(P_0)\lesssim n^{60365/6849}.           \tag{3}
$$
The last two exponents are approximately $8.852622$ and
$8.813695$ respectively. The previous direct
bound was $8.9270607\ldots$ for both. The smaller exponent in
(3) is the relevant one for selecting a rainbow subset. The
[twelve-point criterion](twelve.md) needs a power below eight.
We do not obtain that power or improve the unrestricted rainbow
threshold in this argument.

## 1. Removing heavy supports

We will count comparisons using a multiplicity-dependent scale.
It matters that the exceptional $n^3$ term in the earlier
[matched comparison bound](../proper-factors.md) is absent.
We first remove some entries rather than charging them on
every coincidence.

Take all real absolutely irreducible curves of degree at most
six other than lines and circles containing more than $10\sqrt n$
points of $P$. Their populations $u_i$ sum to $O(n)$ by Bézout
and Cauchy–Schwarz as in [proper factors §4](../proper-factors.md#4-counting-the-comparisons).
Here $n$ may be taken sufficiently large, so finiteness follows
by Bézout and each such curve has a real arc. At each $x$ remove
all bases whose two endpoints belong to any one such curve.
The vector of the removed counts by radius has Euclidean norm
at most
$$
             O\left(\sum_i u_i^{5/4}\right)=O(n^{5/4})
$$
by the [one-pivot bound](pivot-lists.md) and the triangle
inequality, even if $x$ is off the curve. For those lists
$(x,R)$ of size $m_{x,R}\ge L$ losing at least a quarter of
their entries here, the total original size is $O(rn^{5/2}/L)$.
Indeed for each such list $m_{x,R}\le 16m_{\rm lost}^2/L$.

Fix a small $\xi>0$, say $\xi<1/100$, and use
$$
       D=\lceil L^{1/3}n^{-\xi}\rceil,\quad S=D^{1/3},\quad
       U=n^4/D^4.
$$
Apply the partition tree from [nested partitions §2](../nested.md#2-a-hierarchy-for-the-anchors)
to the full set of anchors, with generic copies as in
[the harmonic threshold §2](../harmonic-threshold.md#2-grouping-by-pivot).
Keep all original pivots in $X$. Omit bases meeting a lost anchor
and set aside any list losing at least another quarter of its
original entries this way. These lists cost $\lesssim rn D^2$
in original entries by the wall bound. In each remaining list
at least half the entries remain.

Group retained bases by their two ordered leaves and by sign
of the signed inverse diameter. Use one order per base. The
disk sweep of the same reference gives at most $D^3 n^{o(1)}$
groups per list, uniformly in $x,R$. Since $D^3=o(L n^{-\xi})$,
Cauchy–Schwarz gives $\gg m_{x,R}$ ordered pairs of disjoint
bases within groups for each remaining list of original size
at least $L$. In fact the sum of squares is at least
$m_{x,R}^2/(4D^3 n^{o(1)})$ and pairs sharing a vertex or
coinciding cost only $O(m_{x,R})$ by the two-circle rule.

## 2. Lower-degree and reducible comparisons

Write $M=n^{1+o(1)}/D^2$ for the leaf size bound. For matching
ordered bases $ab,cd$ in the preceding count the exceptional
comparisons other than absolutely irreducible sextics cost
$$
                      \lesssim n^{5/2}M+n^2M^2.               \tag{4}
$$
We detail the change from [proper factors §4](../proper-factors.md#4-counting-the-comparisons).
Real irreducible factors splitting over the complex numbers
cost $O(1)$ real points per comparison, hence $O(n^2M^2)$
in total. Apart from line cases, the comparisons with degree
drop or real factorization have $O(n^2M)$ possible quadruples,
and each absolutely irreducible real component contains both
endpoints of at least one base by that reference. A component
above our population cutoff is therefore excluded by §1. The
other components cost $O(n^{5/2}M)$ in total.

For a real line factor, after relabeling within the two bases
the four endpoints form two pairs of opposite points about the
same center, one pair on the line and one on its perpendicular
through that center, by [proper factors §1](../proper-factors.md#1-line-components).
If matched pairs are the opposite pairs, one matched pair
gives the bisector of that pair on which the other pair lies.
It allows at most two points of $P$ and hence boundedly many
choices. Otherwise a matched pair is an adjacent pair on this
rhombus. Given this side one may choose the next vertex on a
circle centered at its second endpoint, and the final one is
determined by the parallelogram identity. There are again
boundedly many choices. Thus there are $O(nM)$ such matched
quadruples, costing at most $O(rnM)$ incidences even allowing
all their components. This proves (4).

## 3. Uniform incidence estimate

The absolutely irreducible sextics in the groups cost
$$
                      \lesssim r^a U^b S^{-\lambda}.          \tag{5}
$$
This uses the [harmonic incidence theorem](../harmonic-incidence.md)
for a family of dimension at most eight, as in
[the threshold proof §3](../harmonic-threshold.md#3-applying-the-motion-estimates).
We verify the ranges since the pivot set and the scale both
differ here. The multiplicity of each sextic is bounded by the
singular point argument of the threshold proof. The overlapping
horizontal intervals give at most $U n^{o(1)}/D$ quadruples.
For these, $r^{980/503}\le U/D\le r^8$ for large $n$, since
$D\le 2n^{1/3}$ and $r\ge n^{21/25}$. Thus their cost is
$\lesssim r^a(U/D)^b$, which suffices.

Use [nested partitions §§3–5](../nested.md#3-restricting-pivots-using-motions)
before the numerical incidence bound in that paper.
The initial pivot list has size $r$ in place of its $q$.
The position tree, obstruction count and comparison masses
depend only on $n,D$. The derivative test uses finitely many
pivots and the wall cutting in its seven variables applies to
**any** pivot list. At each successful reduction by scale $h$
the new list has size at most a constant times the parent size
divided by $h$. Thus the upper bound here becomes $r/H$ up to
subpower factors at cumulative scale $H$. The hypothesis
$q\ge n$ of the earlier final numerical estimate is not used
in these geometric inputs.

More explicitly, a schedule has degree product $P'$ and
loss index $v$, with
$$
        H=P'2^{-v},\quad 1\le H\le P'\le S,\quad
        E=2^{-v/2}(P'/S)^{1/6}.
$$
There are $n^{o(1)}$ schedules. Up to subpower factors a
schedule has at most $H^7$ labels, at most $r/H$ pivots per
label, and total weight at most $UE$. Pad each weight to at
least $UE/H^7$. The total remains $\lesssim UE$. We have
$E\ge(H/S)^{1/2}$ and consequently
$$
          \frac{UE/H^7}{(r/H)^{980/503}}
             \ \ge\ \frac{U/S^7}{(r/S)^{980/503}}.
$$
This last ratio is bounded below by
$n^{17/9-(8/9)(980/503)-o(1)}$, using $r\le n$ and the largest
allowed $D$. This exponent is positive. Also
$(r/H)^8\ge n^{8(21/25-1/9)-o(1)}$ exceeds even $n^4$ by
a power. Thus all padded bounds lie in range, with slack for
rounding and subpower factors. Apply the incidence bound to
the most incident curves up to the padded mass, as in the
threshold proof, and use Hölder. The cost is at most
$$
 \begin{aligned}
 &\lesssim (r/H)^a H^{7(1-b)}(UE)^b\\
 &= r^a U^b S^{-\lambda}
        2^{-328v/761}(P'/S)^{86/761}.
 \end{aligned}
$$
The exceptions of the derivative tests cost $\lesssim U$,
which fits (5) since $r^a U^{b-1}S^{-\lambda}$ grows by a
power even using $U\le n^4$ and $S\le 2 n^{1/9}$.

## 4. Checking the exponents and summing

Let $r=n^z,L=n^l$. The exponent of $r^a n^{4b}L^{-\kappa}$ is
$az+4b-\kappa l$. By §§1–3 we need the following upper bounds
for $B_X(L)$, expressed as exponents up to $O(\xi)+o(1)$.

| Source | Exponent |
|---|---|
| Heavy curves | $z+5/2-l$ |
| Wall points | $z+1+2l/3$ |
| Small components and line cases | $7/2-2l/3$ |
| Conjugate intersections | $4-4l/3$ |
| Ordinary sextics | $az+4b-\kappa l$ |

The first four affine exponents are strictly smaller at the
four corners of $21/25\le z\le1,\ 9/10\le l\le1$. The smallest
gap is $1003/68490$ in the third row. Since $\xi$ is arbitrarily
small, (1) follows.

For any $X$ in range, contributions to $\sum_{x\in X}T_x$
from $m_{x,R}<n^{9/10}$ are $O(rn^{19/5})$. Group the remaining
multiplicities in dyadic intervals starting at $n^{9/10}$.
By (1) and $\kappa<2$ this gives
$$
 \sum_{x\in X}T_x\lesssim rn^{19/5}+r^a n^{4b+2-\kappa}
                      \ll r^a n^{4b+2-\kappa}.                \tag{6}
$$
At $r=n$ this proves the first assertion in (2).
Put $\theta=(4b-2-\kappa)/(1-a)=3691/4329>21/25$.
Order the $T_x$ decreasingly. The entry at rank $j$ is
$O(n^4)$ always since $m_{x,R}\le n$ and each pivot has
$O(n^2)$ bases. For $j>n^\theta$ use (6) on the first $j$
points, giving $\lesssim j^{a-1}n^{4b+2-\kappa}$.
Summing squares gives, since $2a<1$,
$$
     \sum_x T_x^2\lesssim n^{8+\theta}
        +n^{2(4b+2-\kappa)+\theta(2a-1)}
        =2 n^{8+\theta}.
$$
Every twelve-point record occurs among these pairs of triples.
Finally keep the $\lceil n/2\rceil$ smallest entries. Each is
$\lesssim n^{26758/6849}$ by the full sum bound. Restricting
the anchors to the same set only reduces the counts. Therefore
(3) follows by summing their squares.

The [rational check](../experiments/pivot_tail.py) verifies the
arithmetic of these ranges and exponents. The geometric inputs
are the linked proofs.
