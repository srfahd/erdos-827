# A power saving for distinct circumradii

**Fahd Afwallah · 21 December 2026 · Partial result for review**

For a planar set $P$ of $n$ points, no three collinear and no four
concyclic, let a rainbow subset mean one with pairwise distinct
circumradii of its unordered triples. Write $n_k$ for the least size
guaranteeing a rainbow $k$-set and $h(n)$ for the minimum possible
number of radii on $P$. These are
[Erdős 827](https://www.erdosproblems.com/827) and
[Erdős 831](https://www.erdosproblems.com/831).
Fix any $\kappa\ge1$ valid for degree six in
[Sharir and Zahl, Lemma 3.1](https://arxiv.org/pdf/1604.07877#page=14).
Put

$$
\delta=1/400,\quad \gamma=(70+3\delta)/68=28003/27200,
\quad A=9\kappa/34,\quad \Lambda=\log(2n).
$$

**Theorem.** With $K=k^{5/\gamma}(\log(2k))^{(A-1)/\gamma}$ we have

$$
 n_k=O(K),\qquad h(n)\gg n^\gamma \Lambda^{-A}.
$$

The exact integer $n_k$ can be computed in $\exp(O(K))$ bit operations.
In particular $5/\gamma=136000/28003<34/7$. The sharp order remains open.

The key is to follow both endpoints of a base simultaneously.
The mean-value witness for a radius comparison depends on its pivot.
We keep the whole motion in one chamber of a partition in positions
and velocities, so all these witnesses can be counted together.

## 1. Input estimates

Use the notation of [Counting possible extensions, §§1–3](https://github.com/srfahd/erdos-827/blob/674b9ba343c4b4444e34c4a285b316bf0b583338/filter.md),
called the extension note below. Let $X=P$ or let $X$ be disjoint
from $P$ with each $P\cup\{x\}$ in general position, $x\in X$.
Assume $n\le q=|X|\le n^{1.01}$. For a list of $L$ distinct positive radii
let $T_X(L)$ count ordered triples $xab$ of distinct points with radius
on the list, $x\in X$ and $a,b\in P$. Write $T=T_P$.
All statements about lists are uniform over their entries.

Use $Q_a(x)=\|x-a\|^2$ and
$\ell_{ab}(x)=\det(b-a,x-a)/\|b-a\|$. A comparison
$R(xab)=R(xcd)$ with four distinct anchors puts $x$ on the curve

$$
 F_{abcd}=Q_a Q_b\ell_{cd}^2-Q_c Q_d\ell_{ab}^2=0.
$$

We use the factor analysis in
[the incidence paper, §§1–3](https://github.com/srfahd/erdos-827/blob/674b9ba343c4b4444e34c4a285b316bf0b583338/incidences.md)
and the estimates of §1 of the extension note. Here is the full
list of incidence inputs with the necessary range adjustment.

* Absolutely irreducible sextics occur with bounded multiplicity.
  For any subfamily of at most $w$ distinct such curves, and any
  subset of at most $r$ pivots, we use the incidence bound

$$
 O(r^{4/9}w^{17/18}\Lambda^{\kappa/3}),\qquad
 n^{0.997}\le r\le n^{1.011},\quad n^{2.648}\le w\le n^{2.73}.
 \qquad (1)
$$

* For $O(W)$ ordered quadruples with $n^{2.65}\le W\le n^{2.73}$,
  the other components together cost, in valid comparisons with
  first radius on the list,

$$
 O(Wu_0+n^{2.94}+T_X(L)),\qquad n^{0.29}\le u_0\le n^{0.35}.
 \qquad (2)
$$

Equation (2) is exactly estimate (4) there with the **original**
$q$. To see the slightly wider range in (1), use the proof of (3)
there with upper bounds $r,w$ and partition degree

$$
 E=\lceil w^{5/36}r^{-1/9}\Lambda^{\kappa/6}\rceil .
$$

Specifically, choose one parameter per sextic and replace the
incidences by strict bands preserving the finite incidence matrix
under generic perturbation of those parameters. Wall and singleton
cells cost $O(r+E^8\sqrt r)$ by pairwise Bézout. Bands containing a
whole cell of at least two parameters cost $O(w)$ for the same
reason. Each remaining band crosses $O(E^7)$ cells by Barone and Basu.
Summing the weak incidence bound on original curves in the cells
with at most $O(w/E^8)$ parameters gives

$$
 O(r^{2/3}w^{2/3}E^2+r E^7+w^{3/2}E^{-4}\Lambda^\kappa).
$$

The first and last terms balance at (1), $E\le n^{0.27}$ for
sufficiently large $n$, and all the other terms are $O(n^{2.94})$
while (1) has exponent strictly above $2.94$ throughout the range.
Actual counts may be smaller than the supplied upper bounds.

## 2. Tangent bands

Denote a moving ordered base by $Y=(a,b)$ and set

$$
 f_x(Y)=\frac{\ell_{ab}(x)}{\sqrt{Q_a(x)Q_b(x)}}.
$$

Then $|f_x|=1/(2R(xab))$ on the admissible triples. For base velocity
$\dot Y$ and fixed pivot $x$,

$$
 \dot f_x=-\frac{G(x)}{2(Q_a(x)Q_b(x))^{3/2}},\qquad
 G=\ell_{ab}(\dot Q_a Q_b+Q_a\dot Q_b)-2\dot\ell_{ab}Q_a Q_b.
$$

For distinct base points and nonzero velocity, $G$ is a nonzero
polynomial of degree at most five in $x$. Indeed, if zero identically,
restriction to the base line forces $\dot\ell_{ab}$ proportional to
$\ell_{ab}$, hence zero since the normal has unit length. The
coprime polynomials $Q_a,Q_b$ must then divide their respective
derivatives of degree at most one. This forces both velocities zero.

Rotate axes so all anchor horizontal coordinates are distinct.
Keep this coordinate system for all coefficient norms.
Let $\|G\|$ mean the Euclidean norm of its coefficient vector and
write $g_Y=G/\|G\|$, with velocity understood. Every unit polynomial
of degree at most five vanishes at at most 30 distinct pivots of any
one original absolutely irreducible sextic, by Bézout. Consequently
there is an $\epsilon>0$ such that at most 30 pivots of each such
sextic satisfy $|g_Y(x)|\le\epsilon$, uniformly in the base and
velocity. Indeed, for each choice of 31 pivots on the sextic, the
maximum absolute evaluation has positive minimum on the unit sphere.
There are only finitely many choices.

For each of four horizontal orientations in the [path lemma](https://github.com/srfahd/erdos-827/blob/97423e7edd39a967a91bfcdf571c0a1ad58e0a95/paths.md) (proved below in the combined paper), use
the seven variables there to specify positions and velocities,
undoing the reflections before evaluating $G$. Set
$G_0=\|b-a\|^3 G$, polynomial in all variables by differentiation
of the signed distance. For each $x\in X$ use the band wall

$$
 G_0(x)^2-\epsilon^2\|G_0\|^2=0.
$$

These polynomials have bounded degree. Reduce $\epsilon$ if necessary
so none is identically zero, since the norm squared is a nonzero
polynomial and there is at most one forbidden positive value per test.

Write $S=n^\delta$. Apply the weighted partition of the path lemma,
§1, to these $q$ polynomials with equal weights and parameter $S$,
for sufficiently large $n$. We get a polynomial $H$ of degree
$O(S)$ in each orientation. Its $O(S^7)$ open chambers restricted
to positive speed each meet the walls of at most $O(q/S)$ pivots.

## 3. From near endpoints to incidences

Take $t$ with $n^{0.643}\le t\le n^{0.667}$,
$D=\lceil\sqrt t\rceil$, $W=n^4/t^2$. Make generic copies of
the anchors inside a fixed bounded open rectangle with margin,
leaving pivots unmoved. Use a fine polynomial partition of degree
at most $D$ on these copies, with $O(n/D^2)$ per chamber and
$O(D^2)$ on the wall as in
[the incidence paper, §4](https://github.com/srfahd/erdos-827/blob/674b9ba343c4b4444e34c4a285b316bf0b583338/incidences.md).
The copies preserve the signs of all radius separators between
consecutive list entries for the triples being counted. The extra
accuracy required below is fixed **before** making this partition.

For each pivot group its triples by ordered pair of endpoint cells,
radius and sign of $f_x$ at the original base. As in that paper
the number of groups is $O(t^2+L t^{3/2})$, since adding the sign
at most doubles it. Omit triples with wall endpoints at cost $O(qnt)$.
The double sum of squared group sizes counts comparisons from
$O(W)$ ordered quadruples, plus $O(T_X(L))$ from shared endpoints
by the two-circle bound. In each disjoint comparison the copies of
$a,c$ form a matched pair, as do the copies of $b,d$, after the
appropriate reflections. Moreover $f_x(a,b)=f_x(c,d)$.

We claim that the absolutely irreducible sextics in these comparisons
cost at most

$$
 O\left(q^{4/9}W^{17/18}S^{-1/18}\Lambda^{\kappa/3}\right).
 \qquad (3)
$$


**Exceptional quadruples.** Put $N=n^2/D^2$, so $N^2\asymp W$.
First omit quadruples whose two horizontal intervals on the copies
overlap in the original axes. For a fixed horizontal coordinate, a
matched pair straddling it belongs to a chamber meeting the vertical
line, by connectedness. There are $O(D)$ such chambers, hence
$O(N/D)$ pairs. For overlapping intervals an endpoint of one is
in the other. This costs $O(W/D)$ quadruples. Apply the path lemma
in each orientation with $h$ an upper bound of order $S$ on the
partition degrees in §2. Here $D\ge h^{126}$ for large $n$ since
$0.643/2>126\delta$. This loses another $O(W/S)$ quadruples.
Use (1) with an upper bound of order $W/S$ and $r=q$ for all
exceptional sextics, which fits (3).

**Accuracy and the mean-value step.** Let $\Delta>0$ be the minimum
horizontal anchor gap. Make the copies so close that their order is
preserved and gaps are at least $3\Delta/4$. For each nonexceptional
quadruple use one simultaneous path approximating the copies.
The two horizontal motions are monotone in their respective orientations.
With sufficiently close approximation the positions along the entire
path are separated horizontally by at least $\Delta/2$, and the
first horizontal motion has length at least $\Delta/2$.

On the closed rectangle for both positions with gap at least
$\Delta/2$, the coefficient norm $\|G\|$ is at least $c\|\dot Y\|$
for some $c>0$, by compactness, linearity and §2. Here
$\|\dot Y\|\ge1$. Let $M>0$ bound $2(Q_a(x)Q_b(x))^{3/2}$
on the same compact set for every pivot. By continuity at all
finitely many admissible original triples, make copies and then path
endpoints close enough that each endpoint evaluation of $f_x$
differs from its original value by less than
$c\epsilon\Delta/(8M)$. The constants require no knowledge of the
fine partition or the eventual paths.

Whenever the original signed values agree, the mean-value theorem
along the path gives a point with $|\dot f_x|\le c\epsilon/M$,
hence $|g_Y(x)|\le\epsilon$. If a moving endpoint equals $x$
anywhere along the path, the expression for $G$ gives $G(x)=0$
there directly. Thus every pivot being counted has a witness
inside the assigned velocity chamber. The witness may vary with
the pivot.

**Summation.** Use a single chosen path per nonexceptional quadruple.
In each occupied chamber fix one reference lift point on one such path.
For a pivot whose wall misses the chamber, the sign test for membership
in the band is constant there. If counted, it therefore belongs to
the band at the reference point, which costs at most 30 such pivots
per original sextic by §2. This gives $O(W)$ in all.

The remaining pivots are in a list of size $O(q/S)$ per chamber.
If $w_i$ quadruples are assigned there, use (1) with upper bounds
$r\asymp q/S$ and $w_i^*=\max(w_i,W/S^7)$. These are in range
for large $n$ since $1-\delta>0.997$ and
$4-2(0.667)-7\delta=2.6485>2.648$. Bounded multiplicity permits
counting distinct curves here. We have $\sum_i w_i^*=O(W)$, so
Hölder gives a total of order at most

$$
 (q/S)^{4/9} (S^7)^{1/18} W^{17/18}\Lambda^{\kappa/3}.
$$

This proves (3), including the smaller $O(W)$ term.

## 4. Optimizing and transferring the estimate

Here we give the balances explicitly so the effect of (3) can
be checked independently. For $L\ge\sqrt t$ put

$$
 B_0=q^{4/9}W^{17/18}S^{-1/18}\Lambda^{\kappa/3}.
$$

Cauchy–Schwarz on the groups of §3 with (2) and (3) gives

$$
 T_X(L)\ll qnt+
 \sqrt{q L t^{3/2}(T_X(L)+B_0+Wu_0+n^{2.94})}.
 \qquad (4)
$$

For $q=n$ use the range

$$
 n^{26/27}S^{-1/18}\Lambda^{\kappa/3}\le L\le
 L_0=n^\gamma\Lambda^{-A},
 \qquad t=n^{58/61}L^{-18/61}S^{-1/61}\Lambda^{6\kappa/61}.
$$

Then $B_0=nLt^{3/2}$, so (4) with $u_0=B_0/W$ gives

$$
 T(L)\ll n^{148/61} L^{34/61} S^{-3/122}\Lambda^{9\kappa/61}.
 \qquad (5)
$$

This holds outside the range by $O(n^2L)$ below and $O(n^3)$ above,
which match at the respective endpoints. For general $q$ take

$$
 t=n^{16/17}q^{-5/17} S^{-1/34}\Lambda^{3\kappa/17},\qquad
 J=qnt^{3/4}.
$$

Now $B_0=qn^2$. With $u_0=B_0/W$ use the trivial $T_X(L)\le qn^2$
inside (4), absorbing $qnt$ for $L\ge\sqrt t$. Below that range
use $O(qnL)$ from the two circles through two fixed points. Thus

$$
 T_X(L)\ll J L^{1/2}. \qquad (6)
$$

For both balances the exponents of $t$ and $u_0$ ignoring logarithms
are strictly inside $(0.643,0.667)$ and $(0.29,0.35)$ respectively,
and $B_0\ge n^{2.94}$. This follows by substitution at the two
endpoints in $L$ or $q$, since the exponents are affine. In the first
balance also $L\ge\sqrt t$ and $n^2t\ll B_0$.

Match the two decreasing rearrangements of radius multiplicities
as in the extension note. For ranks $i\le L_0$ multiply (5) and
(6) at $L=i$ and divide by $i^2$. The resulting exponent of $i$
is $-115/122>-1$. Above $L_0$ replace (5) by $n^3$, giving exponent
$-3/2$. Rearrangement therefore bounds the number of ordered pairs
$xab,cde$ of equal radius, with $x\in X$ and all other entries in
$P$, by

$$
 O(Jn^3/\sqrt{L_0})=
 O\left(n^{6-\gamma}\Lambda^A(q/n)^{53/68}\right).
 \qquad (7)
$$

For $q=n$ this yields the claimed bound on $h(n)$ by Cauchy–Schwarz.
For a set without a rainbow $k$-subset and $k\le n^{0.209}$,
the sampling and linear hypergraph argument of the extension note,
§2, gives $\gg(n/k)^5 n\log n$ six-sets supporting equal disjoint
triangles for all sufficiently large $n$. Thus
$n^\gamma\ll k^5\Lambda^{A-1}$, implying $n=O(K)$ by inversion
(or first absorbing the logarithm in a small power).
For $k>n^{0.209}$ this conclusion is immediate since $0.209>\gamma/5$.

Finally use the unchanged exact algorithm of the extension note, §3.
For sizes $j>K/(\log(2k))^2$ its degree test retains $q'$ candidates
at base size $n=\lceil 5j/8\rceil$ only if, for $n\le q'\le n^{1.01}$,

$$
 (q'/n)^{15/68}\ll (K/j)^\gamma
$$

by (7) and the same sampling bound, since $k\le\lfloor(\lfloor j/4\rfloor+1)/2\rfloor^{0.209}$
for large $k$. The inequality holds also for any sublist in range,
so $n^{1.01}$ candidates are impossible for large $k$.
The number retained is $O(j\max(1,K/j)^{(70+3\delta)/15})$.
The exponent is fixed, so the binomial bound, geometric summation
and small-size argument there still give $\exp(O(K))$ bit operations.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed and
checked these arguments at Fahd Afwallah's request. They await
external review.
