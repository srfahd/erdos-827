# Eliminating a simultaneous failure at the last scale

**Exploratory notes.** The calculations below are unreviewed and
do not establish an improved exponent. See the [research log](../RESEARCH.md).

This is a partial reduction for the argument of `motions.md`. It isolates a
single outstanding case in a possible improvement. Use all the notation
and hypotheses of that note. Take

$$
 K=\lceil n^{1/1000}\rceil,\qquad z_*=(\log_2 n)/400.
$$

After its $J$ rounds, run one further motion assignment at degree $O(K)$
in each endpoint plane for the outcomes with $z\le z_*$. Before applying
Cauchy–Schwarz, one may discard $O(qn^{2-1/20})$ triangles such that
the following conclusions hold on the remaining triangles.

* The contribution of absolutely irreducible sextics in outcomes where
  **both** assignments fail is $O(JW)$.
* The contribution where **both** succeed, together with all histories
  with $z>z_*$, is
  $O(q^{4/9} n^{34/9} t^{-91/48} n^{-1/18000}
     (\log(2n))^C)$, for an absolute $C$.

Thus only the outcomes with **one** failure are missing for this saving
on the leading term. The lower-dimensional comparison components do
not use these assignments.

## A localized failure certificate

In the motion assignment of `motions.md` one can require that all pairs
left unassigned belong to fine cells meeting a single nonzero planar
polynomial of degree $O(K^8)$. Indeed, let the smoothing parameter
$\eta$ in the equivariant balance tend to zero and choose a solution at
each step. Take a convergent subsequence of coefficient parameters and
form the planar obstruction for its limit. Every pair in a fine cell
missing that obstruction has a strictly feasible sign at the limit.
The distance to the complement of the corresponding event is positive
there. By continuity, this distance exceeds $\eta$ along the tail of
the subsequence, simultaneously for all these finitely many pairs.
Use any sufficiently late solution, keeping its actual chambers and
actual motions. Only the failure certificate comes from the limit.
It meets $O(K^8D)$ fine cells.

## Counting triangles rather than pairs of triangles

Fix a history of $l_i,s_i,d_i$ and also a word indicating which of the
two retry descendants is taken at each failed assignment. There are at
most $2^{\sum_i l_i}$ words. Whenever the same one-plane list and degree
are encountered, use the same assignment, independently of the opposite
plane or pivot list. This does not affect the bounds in `motions.md`.
For a fixed word, the degree sequence in each plane is now fixed.
The word prescribes whether to keep the residual list, the whole list
or the sum of assigned lists in each retry. A successful assignment
introduces at most $Ck_i^4$ children per plane. The pivot label is
determined by the two paths down the trees, since the successful
chamber products and the label for each product are fixed. The $s_i,d_i$
tests may delete some pairs of paths.

There are therefore at most $C^J\prod_i k_i^4=O(C^JD)$ choices in each
plane. For the last inequality, telescope the $T_i$ recurrence up to
the last nontrivial step $j$. Then $T_j\ge1$ and
$k_j^4\le\sqrt{T_j}\le T_j$, and all later $k_i$ equal one.
For each terminal path in each plane choose its extra assignment and
its failure certificate once, independently of the opposite plane.

For each pair of terminal paths, discard all triangles $xab$ whose
pivot $x$ belongs to the old list of that pair and whose endpoints
$a,b$ have copies in the respective failure cells. There are
$O(nK^8/D)$ eligible anchors in each plane and $O(C^Jq/P)$ eligible
pivots. Thus a fixed history and word cost

$$
 O(C_1^J qn^2 K^{16}/P).
$$

The number of integer histories with $z\le z_*$ is
$(1+\lfloor z_*\rfloor)^{O(J)}=n^{o(1)}$. Using
$P\gg D^{1/4}2^{-J-z}$ and summing also over words and orientations,
the total number of discarded triangles is at most

$$
 qn^2 n^{16/1000+2/400-.641/8+o(1)}=O(qn^{2-1/20}).
$$

Every remaining signed comparison in a doubly failed product must
therefore be one of the at most $30J$ exceptional pivots of its old
history for that quadruple. The pointwise weight identity sums their
cost to $O(JW)$. The triangle deletions cause no problem with previously
computed weights, since those assignments were constructed before the
restriction to relevant comparisons.

## The other estimates

On the two assigned parts, take $h\asymp K2^{-s}$ successively down to
the trivial scale. On the old history of mass at most
$C^J W2^{-z/2}$ the old product-wall estimate gives total new mass at
scale $s$ at most $C_1^J W2^{-z/2-s}$. No word is specified here.
There are $O(C_1^J(Ph)^7)$ labels with lists of size at most
$C_1^J q/(Ph)$. With the usual padding, the ranges in `motions.md`
still hold since

$$
 1-.667/8-.001>.91,\qquad
 4-2(.667)-7(.667/8+.001)-1/800>2.
$$

Indeed $2^{-s}h^{-7}\gg K^{-7}$, so padding at
$W2^{-z/2-s}/(Ph)^7$ suffices. Summing the resulting bounds gives
the stated saving of $K^{-1/18}$, since the extra series has ratio
$2^{-16/18}$. Complete bands contribute $O((J+1)W)$.

For $z_*<z\le (\log_2 n)/32$ retain the original factor $2^{-5z/12}$
from `motions.md`. Half of that factor is summable as there, and the rest
gives $n^{-5/9600}$. Larger $z$ and the overlapping horizontal intervals
are already negligible by the unfiltered bound there, since
$(17/128-.667/8)/18>1/18000$.

The discarded triangle term is below $n^{2+23/24}$ for $q=n$. For
mixed estimates at small list sizes use the two-circle bound up to the
point where $qnL$ is the target, and then the original mixed estimate
if needed. For the rearrangement a simpler treatment is to add any
discarded $O(qn^{2-1/20})$ triangles directly, at cost
$O(qn^{4-1/20})$ equalities since each single radius has $O(n^2)$
anchor triangles. This last assertion requires one fixed discarded
set for all list sizes, or summation by ranks with an additive counting
error. The latter follows since at rank $i$ the additional multiplicity
upper bound is $O(qn^{2-1/20}/i)$ and the harmonic factor is harmless.

## A restriction on mixing the two planes

Marginal escape from planar obstructions does not suffice for an
arbitrary joint wall. In the first plane take a grid with $D$ columns
and $D$ rows in a rectangle, one row containing $y=0$. In each box
of this row, put half the points strictly above zero and half strictly
below. Select the crossing pairs in the row, of total size
$\asymp N/D$ under balanced box populations. In the second plane keep
all matched pairs of a balanced grid. Choose all second-plane points
in the inner halves of their boxes. Make the first rectangle so small
around the origin that each $U=A+B$ is still in the box of $B$ and
$V=A-B$ is in the reflected box. Thus for either position a planar
obstruction of degree $k\le D$ meets boxes carrying at most
$O(k/D)$ of the product mass. The wall $U_y+V_y=0$ nevertheless separates the
two ends of **every** such comparison. This holds under sufficiently
small endpoint errors and allows generic position by open
perturbations. A further crossing argument cannot rely on arbitrary
joint walls and marginal balance alone.
