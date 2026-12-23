# Two radius equalities with two common anchors

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $P$ have $n\ge3$ points in the real plane with no three
collinear and no four concyclic. Write $m_{x,R}$ for the number
of triangles containing $x$ and having radius $R$, and let
$E'=\sum_{x,R}m_{x,R}^2$. Use the comparison sextic $G_{ab,cd}$
of [the twelve-point criterion](twelve.md) and the gradients
$g_x(ab)=\nabla_x(4R(xab)^2)$ of [the gradient line estimates](gradient-lines.md).

Count the ordered sextuples $(a,c,b,d,h,i)$ of distinct points
of $P$ for which some other $x\in P$ satisfies
$$
          R(xab)=R(xcd)\ne R(xah)=R(xci).                     \tag{1}
$$
Require $G_{ab,cd}$ and $G_{ah,ci}$ to be absolutely irreducible
of degree six and to meet transversely at $x$. Require all four
triangles to be nonright. Call this count $S(P)$, counting each
sextuple just once however many such pivots it has. The radii
and $x$ are not part of the sextuple.

**Theorem.** With $h_0=5257/1452$, the incidence inputs linked
below give, for every $\epsilon>0$,
$$
        E'\le C_\epsilon n^{h_0+\epsilon}
                      + C n^{3/2} S(P)^{1/2}.                 \tag{2}
$$
Thus a uniform bound $S(P)=O(n^{9/2-\delta})$ for some
$0<\delta<94/363$ would imply
$$
                    n_k=O(k^{20/(5+2\delta)}).               \tag{3}
$$
It suffices to find such a bound on an induced subset of size
at least $c n$ for any absolute $c>0$. This reduces the number
of prescribed inputs from twelve to six. It leaves open the
required upper estimate on $S$. We give the current numerical
gap in §4.

## 1. Removing pairs concentrated on a line of gradients

Call an ordered pair of bases at the same pivot and radius a
comparison. As in [the twelve-point proof §1](twelve.md),
diagonal pairs and those sharing endpoints, singular comparisons
and comparisons other than absolutely irreducible sextics cost
$O(n^{7/2})$ in total. Also omit comparisons using a right triangle.
There are $O(n^2)$ right triangles and each of their at most
three pivot choices has at most $n$ partners.

In each list $(x,R)$ of size $m$ take the distinct gradients
of its nonright triangles. Each has multiplicity at most two,
as in [the gradient line proof §2](gradient-lines.md).
For every line $\ell$ containing at least two of these distinct
points put $k_\ell$ equal to the number on it. Let $M_{x,R}$
be the maximum number on any line, allowing multiplicities.
By the first estimate in [the gradient line theorem](gradient-lines.md),
$$
              \sum_{x,R}M_{x,R}^2\lesssim n^{h_0},             \tag{4}
$$
where $\lesssim$ permits an arbitrarily small power loss.

For any fixed small $\xi>0$, the point-line estimate of §5
of that proof bounds the number of lines with $k_\ell\ge K$
by $O_\xi(n^\xi(m^2/K^3+m/K))$ for each $K\ge2$.
Put $K_0=n^{1/5}$. Call a line rich if $k_\ell\ge K_0$.
Summing dyadically from $K_0$ to $M_{x,R}$ gives
$$
      \sum_{\ell\ {\rm rich}} k_\ell^2
             \ll_\xi n^\xi (m^2/K_0+m M_{x,R}).
$$
Remove comparisons whose two gradients span such a line.
Since multiplicities cost a constant factor, the total removed
in this step is at most
$$
 C_\xi n^{\xi-1/5} E'
      +C_\xi n^\xi\Big(E'\sum_{x,R}M_{x,R}^2\Big)^{1/2}
 \le E'/4+C_\epsilon n^{h_0+\epsilon}.                         \tag{5}
$$
Choose $0<\xi<\min(1/5,\epsilon/4)$, then apply Young's
inequality and (4) with loss $\epsilon/2$. Small inputs are
absorbed in the constant.

## 2. A direction on each pair of anchors

At fixed $x$, a surviving comparison of the two bases $ab,cd$
determines the unoriented direction $D$ of
$g_x(ab)-g_x(cd)$, which is nonzero by smoothness. It is
normal to $G_{ab,cd}$ at $x$. Put the comparison into all four
cells indexed by a pair of endpoints on opposite bases,
$$
                       ac,\quad ad,\quad bc,\quad bd.
$$
Here a cell is indexed by $x$ and an unordered pair. Count the
two bases without order in this step, costing a factor two.
In each nonempty cell choose the most frequent direction,
breaking ties once and for all, and color that edge of the
graph on $P\setminus\{x\}$ by the chosen direction.

First consider comparisons for which all four edges have the
comparison direction as their color. They form monochromatic
copies of the complete bipartite graph on two plus two vertices.
Assign each such comparison to any one of its four vertices $v$
and write $T_{xvD}$ for the assigned count in direction $D$.
If $d_{xvD}$ is the degree in that color, then
$$
          T_{xvD}\ll\min(d_{xvD}^2,nK_0),\qquad
          \sum_{x,v,D}d_{xvD}\le n^3 .
$$
Indeed two neighbors of $v$ give the opposite base and fix
the radius at $x$. The two-circle rule leaves at most two
choices for the partner of $v$ on its own base. Alternatively
fix that partner $b$ first, in at most $n$ ways. The opposite
gradient lies on the line in direction $D$ through $g_x(vb)$
in the resulting list. This line is not rich by §1, so at
most $2K_0$ opposite bases occur. Taking the geometric mean,
$$
              \sum_{x,v,D} T_{xvD}\ll n^3\sqrt{nK_0}
                           =n^{18/5}< n^{h_0}.              \tag{6}
$$

## 3. Pairing across directions

All other surviving comparisons occur at least once with a
direction different from the chosen color of their cell. In
a cell let $f_D$ be the counts by direction, $L=\sum_D f_D$,
$M=\max_D f_D$. Using **all** its surviving comparisons,
including those in the chosen direction, the number of ordered
pairs with different directions is
$$
          L^2-\sum_D f_D^2\ge L(L-M)\ge (L-M)^2 .
$$
Order $a,c$ in this cell by a fixed total order of $P$. Write
the two comparisons as $(ab,cd)$ and $(ah,ci)$. For each first
comparison at most $O(1)$ second comparisons have the same radius,
since fixing $x,a,c$ and the radius allows at most two choices
each for $h,i$. Also just $O(1)$ have $h$ or $i$ repeating $b$
or $d$, since fixing either free vertex fixes the radius and
leaves at most two choices for the other. The remaining pairs
give (1) with different normals, hence transversality. Each
sextuple gives at most 18 such pairs. The two absolutely
irreducible sextics cannot be proportional. Of the 36 projective
intersections given by Bézout, the two circular points at infinity
and $a,c$ use at least four each since both equations vanish to
order at least two at each of these points. Indeed $Q_p$ vanishes
at each circular point upon homogenizing, and the two terms
at a common anchor include respectively its squared distance
and a squared line through it. In coordinates $z=X_1+iX_2$,
$w=X_1-iX_2$ we have two more distinct common zeros
$(z_a,\bar z_c)$ and $(z_c,\bar z_a)$, since $Q_a$ and
$Q_c$ both vanish there. They are nonreal. Given
$x$ and the sextuple their cell and ordered pair are determined.

Summing over the cells, $\sum L\ll E'$ since each comparison
uses four cells. Thus
$$
  \sum (L-M)\le n^{3/2}\Big(\sum (L-M)^2\Big)^{1/2}
                      \ll n^{3/2}\sqrt{S(P)+E'} .
$$
Together with §§1–2 and $n^{3/2}\sqrt{E'}\le
\varepsilon_0 E'+C_{\varepsilon_0} n^3$ for a sufficiently
small absolute $\varepsilon_0>0$, this proves (2).

## 4. Threshold and gap

Take $\epsilon<15/4-h_0-\delta/2$, possible exactly in the
stated range. The proposed estimate on $S$ would imply
$E'=O(n^{15/4-\delta/2})$. The global sum of squared radius
multiplicities is at most $nE'/9$ by Cauchy–Schwarz. Thus at
sampling rate $p=c n^{-3/4+\delta/10}$ the expected number of
conflicts on six points is $O(nE'p^6)=O(c^5 np)$. On five
points it is $O(E'p^5)=o(np)$, and on four it is
$O(n^3p^4)=o(np)$ by the two-circle rule. Choosing $c$ small
and deleting a point per conflict proves (3).

For comparison the direct estimate is
$$
           S(P)\ll n E'\lesssim n^{1+34350/8747}.
$$
Indeed at most $2n$ comparisons occur in each cell before
discarding anything, by choosing one free endpoint and using
the two-circle rule. Now use [the harmonic threshold](../harmonic-threshold.md).
The exponent is approximately $4.927061$, against the needed
power below $4.5$. The argument in §2 controls comparisons
that have the chosen direction on all four edges. It gives
no power saving on the remaining pairs of different directions.

## 5. A version with arbitrary groups

For an integer $B\ge1$ partition the comparisons in **each**
cell into at most $B$ groups before the discards in §1 and
restrict these groups to survivors in the proof. Choices may be made
independently, after the points and comparisons are known.
Define $S_B$ as in (1), additionally requiring that at some
eligible witness $x$ the two comparisons lie in the same
group of the cell $x,\{a,c\}$. As before count each sextuple
only once. We have
$$
 E'\le C_\epsilon\big(n^{h_0+\epsilon}+B n^{7/2+\epsilon}\big)
                      + C n^{3/2}\sqrt{B S_B}.                \tag{7}
$$

Take $K_0=n^\epsilon$ in §1 and $\xi<\min(1/5,\epsilon/4)$
so the first term of (5) now has factor $n^{\xi-\epsilon}$.
Give a cell the set of its groups' most frequent directions,
at most $B$ colors. Charge a comparison to §2 if its direction
is a chosen color in the group containing it at **each** of
its four cells. In the graph for direction $D$ keep every edge
whose set includes $D$. The degree sum is now at most $Bn^3$,
and both bounds for $T_{xvD}$ still hold. Thus (6) costs at
most $O(Bn^{7/2+\epsilon/2})$. Apply §3 within the individual
groups, of which there are at most $Bn^3$. For a given sextuple
and pivot the relevant group is unique. The error
$O(n^{3/2}\sqrt{B E'})$ absorbs at cost $O(B n^3)$ as before.
This proves (7).

In particular for $B\le n^\beta$, $0\le\beta<1/4$, it suffices
to find any grouping with
$$
          B S_B=O(n^{9/2-\delta}),\qquad
          0<\delta<\min(94/363,1/2-2\beta).
$$
For example one may first order the common radii within each
cell and group consecutive ranges, or partition according to
the locations of the two free endpoints. Splitting into groups
alone does not supply the saving, because the factor $B$
must be included.

The [finite checks](../experiments/linked_pairs.py) exercise
the counting argument and arithmetic. These results and their
geometric inputs await external review.
