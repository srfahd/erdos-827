# Joint partitions and conditional ranks of circumradii

**Fahd Afwallah · 21 December 2026 · Research note for review**

Let $P$ consist of $n\ge3$ planar points, no three collinear and no
four concyclic. Write $\alpha(P)$ for the maximum size of a subset
with all triangle circumradii distinct. The problem of determining
the least size forcing $\alpha(P)\ge k$ is [Erdős 827](https://erdosproblemaday.com/problem/827).
The general growth rate remains open.

We use N for [nested partitions](https://github.com/srfahd/erdos-827/blob/33e52dce4648730ba56428ef3f1f28161f9d606b/nested.md), S for [shared groups](https://github.com/srfahd/erdos-827/blob/33e52dce4648730ba56428ef3f1f28161f9d606b/shared.md),
and $\lesssim$ for an upper bound allowing a factor $C\log^C(2n)$.
Write $E(\mathcal T)$ for the sum of squared radius multiplicities
of a triangle collection without repetitions and $E(P)$ for the full energy. Put

$$
 \gamma=212/205,\qquad e=6-\gamma=1018/205,\qquad \beta=43/205.
$$

N gives $E(P)\lesssim n^e$. We find a necessary condition for
near equality. At many triangles and for **each** choice of two
vertices, few replacements of the third can have nearby rank
in the distribution at the first vertex. The condition holds
simultaneously over a range of scales. We first prove the estimate
that makes a test with just one partition possible.

## 1. Joint estimate

**Theorem 1.** Take two possibly different partitions of the anchors $P$, with $n$ points, into
$m_A,m_B$ groups of respective sizes at most $Cn/m_A,Cn/m_B$.
Set $M=m_A m_B$. Let $X$ be any subset of $P$ of size
$q=n/p$ where $1\le p\le n^{1/200}$. At $x\in X$, let
$m_{ij,x,R}$ count ordered triples $(x,a,b)$ of distinct points of radius $R$ with $a\in A_i$,
$b\in B_j$, allowing arbitrary restrictions to a subcollection of these
ordered triples. Then

$$
 \sum_{i,j,x,R}m_{ij,x,R}^2\lesssim_C q n^2 D^3,\qquad
 D=\max(1,\lceil n^{66/205} M^{-51/205}p^{30/205}\rceil).        \qquad (1)
$$

In particular at $q=n$, balanced $m_A=m_B=m$ this reaches the diagonal
bound $O(n^3)$ up to logs at $m=n^{11/17}$, before $n^{11/16}$ in S.
Before saturation the factor saved in the right hand side relative to
summing S (6) on separate unions at $q=n$ is $m^{18/205}$.

## 2. Two common motion trees

Use generic anchor copies with the requirements of N §§2–3, preserving
all separator tests for the list of all realized radii. For each of the $m_A$ lists independently take the
entire position tree of N §2 with the same $D$ and the same schedule.
Do likewise independently for the second partition, reusing the generic copy of each
label. Keep all pivots
at their original positions. Use the same axes and tolerances for every
list, choosing the final endpoint tolerance after the finite collection
of position trees is fixed. Each first-plane leaf carries at most
$\lesssim n/(m_A D^2)$ anchors. The analogous second-plane bound uses
$m_B$. A leaf determines its group by construction.

Group all surviving triangles by pivot, leaves in the two planes, sign
and true radius. The total number of ordered matched pairs available
in the first plane is $\lesssim N_A=n^2/(m_A D^2)$, and likewise $N_B$
in the second. There are at most

$$
 \lesssim W=N_A N_B=\frac{n^4}{M D^4}
$$

matched quadruples. We estimate the sum of squared sizes of the new
groups by $\lesssim q n^2$. Comparisons sharing an anchor already cost
$O(qn^2)$.

**One motion tree per plane and orientation.** Run it on all its matched
pairs, across all groups, so one product of a pair of matched pairs
always specifies its two groups.
No ordered quadruple is duplicated for a fixed choice of orientations.
Apply the accuracy and band argument of N §3 with $X$ as pivot set.
The requirement there that $q\ge n$ is only used for numerical
ranges, which we check separately below. The mass
and product-wall estimates of N §§4–5 apply to these very lists.
For clarity we detail the two places where a positional count enters.
First, a fixed vertical line can be straddled in $\lesssim D$ leaves
per first group, so the straddling pair count is at most

$$
 \lesssim m_A D\left(\frac{n}{m_A D^2}\right)^2=N_A/D .
$$

Thus the horizontal overlap cost involves $\lesssim W/D$ quadruples.
Second, the compatibility bound N (5) holds separately for each first
group and the one global first-plane motion tree. In fact for a fixed
group the root has a single compatible pair and the proof comparing
local polynomials $A_0,B$ is unchanged. For prefix $P'=P_{i-1}$, the
number of incidences of current motion histories with position nodes
at depth $J$ is therefore at most
$C_1^J m_A(P')^4(Q/P')^2$ in total. The planar obstruction per history
of degree $O(k_i^{10})$ hits $O(k_i^{10} R_0)$ final local chambers at
each of these nodes. Multiplying by the squared leaf capacity, the
failed mass at this step is at most

$$
 C_2^J m_A(P')^4(Q/P')^2 k_i^{10}R_0
          \left(\frac{n}{m_A D^2}\right)^2
 \le C_3^J N_A (P'/S_0)^{1/3},\qquad S_0=D^{1/3}.
$$

This is exactly N (6) with $N_A$ replacing its N. The analogous
estimate uses $N_B$ in the second plane. In particular no condition
relating the two partitions is required.

In particular the summation of N §5 uses the product of the
two actual mass bounds, even if they differ. For a history of
completed prefix $P'$ with a total of $v$ binary scale reductions,
put $H=P'2^{-v}$ and $Z=2^{-v/2}(P'/S_0)^{1/6}$. The failed mass
bound just proved and the product wall estimate give total mass
$\lesssim W Z$ by taking the geometric mean, also valid at completion.
The $\lesssim H^7$ lists have $\lesssim q/H$ pivots each. Padding
each comparison weight sum to at least $WZ/H^7$ preserves the total
bound, and $WZ/H^7\ge W/S_0^7$. At each list apply N (3) as in
N §5. Hölder gives

$$
 \lesssim q^{4/9}W^{17/18}H^{-1/18}Z^{17/18}
 =q^{4/9}W^{17/18}S_0^{-1/18}
             2^{-5v/12}(P'/S_0)^{11/108}.
$$

Summing the geometric factors over choices of reductions costs
only a fixed power of the logarithm. The bounded exceptions per
step cost $\lesssim W$.

Consequently N §5 gives for absolutely irreducible sextics the total
comparison count, including the horizontal overlaps and bounded
pointwise errors,

$$
 \lesssim q^{4/9}W^{17/18} D^{-1/54}
 \ll q n^2 .                                                   \qquad (2)
$$

Indeed the expression on the left before the final inequality is
$q^{4/9}n^{34/9} M^{-17/18}D^{-205/54}$.
For explicit ranges write $\mu=\log_n M$ and $\theta=\log_n p$.
While $D>1$,

$$
 \log_n W=(556-\mu-120\theta)/205+o(1),\qquad
 0\le\mu\le(66+30\theta)/51,\qquad 0\le\theta\le1/200 .
$$

Thus $W/S_0^7>n^{1.94}$, $W<n^{2.72}$ and $q/S_0>n^{0.88}$
for large $n$, so the original padded ranges of N (3) apply with room.
For $D=1$ use $W\le n^{(138-30\theta)/51}$ as a padded upper bound
in N (3), giving the same estimate, with an empty motion tree.
Indeed $M\le n^2$ for nonempty groups, so $W\ge n^2$.
For the direct estimate on overlaps one can pad to $W$ when
$D$ is bounded, and $W/D>n^{2.38}$ for large $n$ when $D>1$.

**Smaller components.** The same line, circle, and bounded exceptions
as in N §6 apply. Use richness $u$ in $P$ and the multiplicity exponents
$j=7-s$ with dimension bounds $s=7,6,5$. Below $u=n^{0.285}$ the cost
is $\lesssim W n^{0.285}\ll qn^2$, since
$\log_n(qn^2/W)\ge(59-85\theta)/205-o(1)>0.285$.
Above this use the N §6 dyadic estimate with $n$ points. The first exponents
in the bounds for incidences including multiplicities are at most

$$
 s-0.285((5s-4)/2-j-1)+0.01 \le 2.878.
$$

The second terms are $O(n^2)$ and the third terms $O(n^{2.9})$
unless $j=2$ and $u>n^{0.95}$. There are $O(n^{0.05})$ such last
curves and at most $O(n^{0.1})$ pivots on multiple such curves,
costing $O(n^{2.15})$ via the bounded partner estimate. At every
other pivot the same estimate gives $O(n^2)$ comparisons, hence
$O(qn^2)$ over $X$.

**Returning to the given groups.** For each fixed $i,j,x$, the count
of occupied signed leaf products summed over any $L$ radii
(counting a product anew for each radius) is at most
$\lesssim D^4+LD^3$ by the separator proof of N §2, because just
one position tree in each plane is now involved. Except for at most
$D$ radii per $i,j,x$ we can use Cauchy over $\lesssim D^3$ signed leaf
products. At all keys the two-circle rule gives
$m_{ij,x,R}\le 2 C n/\max(m_A,m_B)$. Exceptional keys therefore cost
$O(q M D n^2/\max(m_A,m_B)^2)=O(q n^2 D)$. There are at most
$\lesssim q n (m_A+m_B)D^2$ triangles touching a discarded wall
anchor, so their pinned energy is $\lesssim q n^2 D^2$ by the same
multiplicity bound. This proves (1).

## 3. From supported products to energy

For a partition of $P$ into $p$ pivot classes of sizes comparable to $n/p$ and separately chosen anchor
partitions for each class, using (1) with the actual class size
and fixed $m_A,m_B$, suppose that at each pivot and radius at most
$M w$ group pairs are occupied. Allowing a fixed factor in $p$ by using
$p\le n^{1/201}$, Cauchy at each radius over the pivot and its occupied
pairs gives the global energy estimate

$$
 E\lesssim n^4 M w D^3
 \lesssim n^e M^{52/205} p^{90/205} w+n^4 M w. \qquad (3)
$$

Here each triangle counted globally has a designated pivot, and energies
are for the chosen collection. As in S, deleting a fraction $z$ of all
triangles beforehand costs an additional $\lesssim n^e z^{43/205}$.
For one pivot class this replaces the exponent $122/205$ in the earlier rank criterion
with $104/205$ for balanced groups up to $n^{11/17}$. For example the
criteria $p=t$, $m_A=m_B=t^3$, $w=t^{-2}$ suffice to save $t^{8/205}$
at any sufficiently small fixed power $t$ of $n$. This example presumes a
single partition of the pivots, independent of the anchor products.

In the balanced case with $p=1$ the support fraction
$w$ must improve on $m^{-104/205}$ for a power gain by this method.
Here and below the groups at the two endpoints may coincide, and
we do not discard triangles on that account.

## 4. Sampling ranks at one anchor

For a fixed $x$, let $F_x$ be the cumulative distribution function of
the circumradius on the $\binom{n-1}{2}$ triangles through $x$.
Write $f(x,a,b)=F_x(R(xab))$, extended to zero on triples with
repeated labels. With $a,b$ independently uniform in $P$, for any
interval $I$ we have

$$
 \Pr(f(x,a,b)\in I)\le |I|+O(1/n).
 \qquad (4)
$$

Indeed the first valid atom costs $O(1/n)$ by the two-circle rule
and each subsequent one is paid for by the length of $I$. Invalid
ordered pairs have total mass $O(1/n)$.

For $1\le m\le n$ integer there is a partition of $P$ into $m$
groups of sizes $\lfloor n/m\rfloor$ or $\lceil n/m\rceil$ with

$$
 V=\mathbb E|f(x,a,b)-f(x,a',b)|\lesssim m^{-1/2},
 \qquad (5)
$$

where $x,a,b$ are independently uniform in $P$ and $a'$ is
independently uniform in the group of $a$ given that group.
We include the argument from the
[rank experiment](https://github.com/srfahd/erdos-827/blob/33e52dce4648730ba56428ef3f1f28161f9d606b/notes/ranks.md).

Write $D(a,a')$ for the expectation over $x,b$ of the absolute
rank difference. An independent cut testing $f(x,a,b)>t$ for
uniform $x,b$ and uniform $t$ in $[0,1]$ separates $a,a'$ with
probability $D(a,a')$. Each nonconstant cut has boundary in at
most two circles through $x,b$ and the exceptional points
$x,b$. Indeed compare with one radius threshold, using
the two possible circles and the polynomial inequality after
clearing the squared area. Collinear points other than $x,b$
are absent by general position and the polynomial has no other
zero on their line. If $x=b$ the cut is constant. Thus $s$ cuts
give $O(s^2)$ occupied sign classes by the planar arrangement
bound, also counting edges and vertices.

Use successive dyadic prefixes of the same sample up to
$s\asymp\sqrt m$. With positive probability all classes at
every such prefix have $D$-diameter $O(\log n/s)$ by a union
bound over label pairs and prefixes, since a pair survives
together with probability $(1-D(a,a'))^s$. Order the points
recursively to make each class contiguous. Split them in this
order into $m$ blocks of nearly equal size. The fraction in
blocks meeting more than one prefix class is $O(s^2/m)$ by
counting boundaries. For a replacement first separated at
this prefix, use the previous diameter bound, or one for the
first prefix. Summing these costs and the final diameter gives
$V\ll(\log n)/\sqrt m$.

Replacing both endpoints independently within balanced groups
has mean error at most $2V$, by symmetry and preservation of
uniformity. For any $0<u\le1$ discard ordered triples on which
the probability of error above $u$ exceeds $1/2$, and any
triangle with such an ordering. This costs $O(n^3 V/u)$ triangles
by Markov. For each fixed pivot and radius, each surviving
group product has at least half its mass within $u$ of that rank,
hence by (4) the support fraction is $O(u+1/n)$. For $m\le n^{11/17}$
we obtain by (3) and S (1)

$$
 E(P)\lesssim n^e\big((V/u)^\beta+m^{104/205}(u+1/n)\big).
$$

Thus the gap between the sufficient variation exponent and
(5) has dropped from $39/410$ to $3/410$. The elementary
estimate is still insufficient. Unequal sizes alone do not help
since $m_A^{-1/2}+m_B^{-1/2}\ge 2M^{-1/4}$.

## 5. Conditional concentration

**Theorem 2.** Let $\mathcal T$ be a set of unordered
triangles and let $0<u,\kappa\le1$. Suppose that except for at
most $n^3 z$ members, each triangle admits some ordering $x,a,b$
with

$$
 \Pr_{b'\in P}(|f(x,a,b')-f(x,a,b)|\le u)\ge\kappa.
 \qquad (6)
$$

Then for any $1\le m\le n$ integer,

$$
 E(\mathcal T)\lesssim n^e\left[
 (z+m^{-1/2}/u)^\beta
 +m^{52/205}(u+1/n)/\kappa\right].
 \qquad (7)
$$

In particular for $m$ a fixed positive power of $n$ and
$z\le n^{-\eta}$ with fixed $\eta>0$, one may take
$u=m^{-0.48}$, $\kappa=m^{-0.22}$ to get a power saving.

**Proof.** Take the sample partition of (5) on $a$ alone, with mean
absolute change $\lesssim m^{-1/2}$ when $a$ is replaced in its group.
For each $(x,a)$ put a probability measure $\mu$ on the ranks
$f(x,a,b')$ of uniform $b'$. Put a submeasure $\nu$ on the same ranks
counting only samples with
$|f(x,a,b')-f(x,a',b')|>u$, where $a'$ is independently uniform in the
group of $a$. Then $\mathbb E_{x,a}\nu(\mathbb R)\lesssim m^{-1/2}/u$.
Call $b$ bad at $(x,a)$ if the closed interval $I$ of radius $u$ about its rank
has $\nu(I)>\mu(I)/2$. The total fraction of bad $b$ is bounded by
$4\nu(\mathbb R)$. Indeed take an inclusion-minimal subcover of the
union of all such intervals. Any triple of covering intervals with
a common point would make the middle one redundant by equality of
their lengths, so the multiplicity is at most two. Sum the displayed
measure comparison over this subcover. Designate an ordering witnessing
(6) whenever possible and discard the exceptions and all triangles
where the designated $b$ is bad. The latter number is bounded by
the count of all bad ordered triples. S (1) gives the first term.
For a surviving witness with pivot $x$ and radius $R$ at least $\kappa/2$
of its product $A_i\times P$ has rank within $2u$ of $F_x(R)$.
The total mass of such pairs is $O(u+1/n)$ by (4). Hence at most
$O(m(u+1/n)/\kappa)$ first groups are occupied. Use (1) with
$m_A=m,m_B=1$ and Cauchy over $x$ and the occupied groups to obtain (7).
Here the first term of (3) dominates since $m\le n$.
The condition may hold with a different choice of designated pivot and
first endpoint on each triangle. It avoids any loss for a partition
of the other endpoint, and remains only a sufficient condition.

## 6. A simultaneous necessary condition

**Corollary.** Assume $E(P)\ge n^{e-o(1)}$ along a sequence.
Fix $0<\delta_0<\delta_1<1/2$ and $0<\zeta<101/205$.
There are $n^{3-o(1)}$ triangles such that, for every ordering
$x,a,b$ and **every** $n^{-\delta_1}\le u\le n^{-\delta_0}$,

$$
 \Pr_{b'\in P}(|f(x,a,b')-f(x,a,b)|\le u)<u^\zeta.
$$

This applies also if $\alpha(P)\le n^{\gamma/5+o(1)}$ by the
selection argument of [rich comparisons](https://github.com/srfahd/erdos-827/blob/33e52dce4648730ba56428ef3f1f28161f9d606b/pivots.md) §1.

Indeed choose

$$
 \max\left(\delta_1,\frac{52}{205(1-\zeta)}\right)<r<1/2 .
$$

Assign each violating triangle to a witnessing ordering and
round its witnessing $u$ up to the nearest dyadic $v$, so
$u\le v<2u$. At each $v$ apply (7) to the assigned collection
with width $v$, $\kappa=(v/2)^\zeta$, $z=0$ and
$m=\lceil v^{-1/r}\rceil\le n$. The two terms inside the bounds
are

$$
 O(v^{\beta(1/(2r)-1)}),\qquad O(v^{1-\zeta-52/(205r)}).
$$

Both save a fixed power of $n$ uniformly. Combining the
$O(\log n)$ collections by Cauchy–Schwarz preserves a power
saving. The remaining triangles have energy $\ge n^{e-o(1)}$,
so there must be $n^{3-o(1)}$ of them by S (1).

In particular for any such triangle and ordering and
$n^{-\delta_1}\le u\le n^{-\delta_0}$, in **any**
radius interval containing its radius and having mass at most
$u$ under $F_x$, fewer than $n u^\zeta$ choices of $b'$ give
a valid triangle $xab'$ with radius in that interval.
The absolute rank difference between any two atoms there is
at most $u$. This leaves open whether configurations with so many
simultaneously dispersed conditional distributions can attain the
general energy exponent.

The script `experiments/joint.py` checks the arithmetic and finite
rank examples with ties. It is not needed for the proof.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments at Fahd Afwallah's request. They await external review.
