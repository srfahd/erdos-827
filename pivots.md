# Rich comparisons and distinct circumradii

**Fahd Afwallah · 21 December 2026 · Research note for review**

Let $P$ consist of $n\ge3$ planar points with no three collinear and no
four concyclic. Write $R(xab)$ for the circumradius of a triangle and
$\alpha(P)$ for the largest size of a subset whose unordered triples
have distinct radii. The least $n$ guaranteeing $\alpha(P)\ge k$ is
the subject of [Erdős 827](https://erdosproblemaday.com/problem/827).

We study which point sets could make the general bound in
[the nested partition note](https://github.com/srfahd/erdos-827/blob/720d31c24930ec0ee867d8a8f26ab8f0c9a6e3be/nested.md), denoted by N, sharp up to
subpolynomial factors. Put

$$
 d_0=66/205,\quad \gamma=2-3d_0=212/205,\quad
 \rho=4d_0-1=59/205,\quad \omega=4-4d_0=556/205.
$$

N gives $\alpha(P)\ge n^{\gamma/5}/\log^{O(1)}n$ up to an absolute
constant. Our results sharpen this in terms of repeated comparisons
and give necessary conditions near that exponent. The unrestricted
threshold remains open. Throughout, $\lesssim$ allows a factor
$C\log^C(2n)$, while $\ll$ allows only a constant.

For an ordered quadruple $Q=(a,b,c,d)$ of distinct points of $P$
let $r_Q$ be the number of **pivots** $x\in P$ outside those four
points for which $R(xab)=R(xcd)$. In particular these counts refer
to actual equalities, with no orientation condition.

**Theorem 1 (excess above a cutoff).** For $1\le u\le n$ put

$$
 B=1+n^{-3}\sum_Q(r_Q-u)_+,\qquad V=(u^3 B)^{1/4}.
$$

With $m_R$ counting unordered triangles of radius $R$ and $m_{x,R}$
such triangles through $x$, we have

$$
 \begin{aligned}
 E=\sum_R m_R^2&\ll n^{19/4}V,\qquad
 E'=\sum_{x,R}m_{x,R}^2\ll n^{15/4}V,\\
 |\{R:m_R>0\}|&\gg n^{5/4}/V,\qquad
 \alpha(P)\gg n^{1/4}(\log(2n)/V)^{1/5}.
 \end{aligned} \qquad (1)
$$

For example if the excess above a constant is $O(n^3)$ then
$O(k^4/(\log(2k))^{4/5})$ points suffice in this class. More
generally the power of $n$ in the selection bound improves on N
if $u^3 B\le n^{3\rho-\epsilon}$ for some fixed $\epsilon>0$.

**Theorem 2 (a necessary configuration).** Fix $0<\eta\le10^{-4}$.
For sufficiently large $n$ depending on $\eta$, suppose

$$
 E\ge n^{4+3d_0-\eta}. \qquad (2)
$$

This holds in particular if $\alpha(P)\le n^{(\gamma+\eta)/5}$,
as shown in §1. Then at least $n^{\omega+\eta}$ distinct absolutely
irreducible comparison sextics each have at least $n^{\rho-4\eta}$
pivots. They may be required to have at most $n^{\rho+2\eta}$ pivots,
and to arise from pairs matched in a common partition as in §2.
The conclusion survives exclusion of any prescribed set of at most $n^{1-5\eta}$
points from use as pivots.

There is also a single pivot $x$ and a single radius $R$ with at
least $n^{9\eta/5}$ pairwise disjoint two-element bases giving that
radius at $x$. Every two of those bases define a different absolutely
irreducible sextic within the same two pivot bounds. The other
witnesses can be taken disjoint across these comparisons, retaining
at least half the lower bound for each curve. Here too, the pivot
and all witnesses may be taken outside the prescribed set. In
particular there are more than $n^{1-5\eta}$ possible common
pivots, since otherwise we could exclude them all.

We give a moment bound for matched quadruples in §2, prove Theorem 2
and two further constraints in §3, and explain in §4 why
estimates for abstract colorings alone face a limitation.

## 1. Energy from a single partition

Here and below we use the elementary grouping argument of N §2.
For clarity we detail how one partition works at all ranks. For an
integer $1\le D\ll\sqrt n$ partition generic copies of $P$ by one
polynomial of degree at most $D$. There are $O(D^2)$ open chambers
with $O(n/D^2)$ points each and $O(D^2)$ points on the wall. The
latter bound follows from the evaluation determinant on generic
copies. Put one separator between every consecutive pair in the
full sorted list of attained radii. Take the copies so close that
all strict comparisons with these finitely many separators are
preserved, with each pivot left at its original location.

Discard ordered triangles $xab$ whose base touches a wall point in
the copy. Group the others by pivot, the two ordered chambers and
the true radius. For any one pivot the total number of nonempty
groups at any $L$ selected radii is $O(D^4+LD^3)$. Indeed one gets
one initial group per chamber pair. For each gap in the selected
list take just one of the preserved separators in it. A pair
realizing values on both sides forces the separator wall to meet
the connected chamber product. That bounded-degree hypersurface
meets $O(D^3)$ products, by the four-dimensional crossing bound in
N §2. This works also after selecting the list from the data.

Let $C_P$ denote the sum of squared group sizes over all pivots.
Shared endpoints cost $O(n^3)$ by the two-circle rule. There are
$O(n^4/D^4)$ matched quadruples, meaning that $a,c$ share a chamber
and $b,d$ share one. Each costs at most $u+(r_Q-u)_+$, so

$$
 C_P\ll n^3 B+u n^4/D^4.
$$

Take $D=\lceil(nu/B)^{1/4}\rceil$. This is comparable to the
unrounded value since $\sum r_Q\le2n^4$ by choosing $x,a,b,c$
and completing at most twice. Then $C_P\ll n^3 B$.

Fewer than $D$ radii have more than $C nD^3$ groups for a sufficiently
large absolute $C$, by applying the group count to any $D$ of them.
These exceptional radii cost $O(D n^4)$ in energy by the two-circle
rule. For every other radius apply Cauchy–Schwarz within that radius
and sum once, obtaining $O(nD^3 C_P)$ in total. The same argument
for each pivot separately has at most $D$ exceptions per pivot at
cost $O(D n^2)$ per pivot, and all other contributions sum to
$O(D^3 C_P)$. Restoring discarded triangles costs $O(n^4D^2)$ and
$O(n^3D^2)$ respectively by multiplying their total number by the
respective maximum multiplicities. This proves both estimates in
(1) since $D^3 B\asymp n^{3/4}V$. Cauchy–Schwarz applied to
$\sum_R m_R=\binom n3$ gives the radius count for $n\ge3$.

**Selection.** We recall the transfer of [the two-metric note](https://github.com/srfahd/erdos-827/blob/720d31c24930ec0ee867d8a8f26ab8f0c9a6e3be/two.md)
§5 to specify the uniformity. Whenever

$$
 E\ll n^{6-5a},\qquad E'\ll n^{5-4a-0.03},\qquad
 0.04\le a\le1/4,
$$

one has $\alpha(P)\gg n^a(\log(2n))^{1/5}$ uniformly. The edges
are unions of two distinct triangles of the same radius. There are
$O(n^3),O(E'),O(E)$ edges of sizes four, five and six respectively.
Retain at least half the points by excluding vertices with
$\sum_R m_{x,R}^2>2E'/n$. For the six-edges left, let $\Delta_j$
be the largest number containing $j$ specified vertices.
For $3\le j\le5$ one has $\Delta_j\ll n^{5-j}$ by completion.
For two vertices in a single triangle use that the vector of counts
by radius through their pair has squared norm $O(n)$. For separate
triangles use the retained vertex bounds. Cauchy–Schwarz gives
$\Delta_2\ll\sqrt{nE}+E'/n$. Thus

$$
 \Delta_j\ll n^{(6-j)(1-a)-0.03}\qquad(2\le j\le5).
$$

Sample independently at rate $p=n^{a-1+0.002}$. The expected number
of smaller edges and pairs of distinct six-edges sharing at least
two points is

$$
 O(n^3p^4+E'p^5+E\sum_{j=2}^5\Delta_j p^{12-j})=o(np).
$$

Indeed after division by $np$ the last exponents are at most
$-0.03+0.002(11-j)$. Concentration and Markov's inequality give
a sample of size $\asymp np$ with these bounds and $O(Ep^6)$
six-edges. Remove a point per unwanted smaller edge and overlapping
pair. The linear six-uniform hypergraph left has $m\asymp np$
vertices and average degree $z\ll n^{0.01}$. For $z<n^{0.002}$
elementary sampling at a small constant times $(1+z)^{-1/5}$ and
deletion suffice. Otherwise use the
[Duke–Lefmann–Rödl theorem](https://onlinelibrary.wiley.com/doi/abs/10.1002/rsa.3240060208),
giving $\gg m(\log z/z)^{1/5}$ independent vertices as required.

In (1) set $a=1/4-\log_n(V)/5$. For sufficiently large $n$ this
lies in the indicated interval since $V\le 3^{1/4}n$, and the
second energy has exponent $5-5a$. This proves Theorem 1.
For the implication in Theorem 2 use $a=(\gamma+\eta)/5$.
If (2) fails, the first energy bound for the transfer holds and
$E'\ll n^4$ by the two-circle rule. This suffices since $4a+0.03<1$. The logarithmic gain then
contradicts $\alpha(P)\le n^a$ for large $n$.

## 2. A moment estimate on comparison sextics

Use the partition in N §§2–5, including its endpoint accuracies,
with $q=n$ and

$$
 \begin{aligned}
 &0\le\eta\le10^{-4},\quad d=d_0-\eta,\quad
 D=\lceil n^d\rceil,\quad S=D^{1/3},\quad W=n^4/D^4,\\
 &B_0=n^{4/9}W^{17/18}S^{-1/18}
 \asymp n^{3+(205/54)\eta},\qquad W\asymp n^{\omega+4\eta}.
 \end{aligned}
$$

There is one change of schedule. At prefix scale $P'$ take
$k_i=2^{\lfloor\log_2(S/P')/10\rfloor}$ and stop when $S/P'<2^{10}$.
Thus $J=O(\log\log n)$ steps suffice, by the same geometric
decrease of the logarithm down to a bounded range. All factors of
the form $C^J$ are polylogarithmic. Preserve separators between
every consecutive pair of attained radii as in §1.

For base $ab$ write $\ell_{ab}$ for its signed line distance and
$Q_a(X)=|X-a|^2$. The comparison polynomial is

$$
 F_{abcd}=Q_a Q_b\ell_{cd}^2-Q_c Q_d\ell_{ab}^2 .
$$

Write $\mathcal Q$ for the ordered quadruples of distinct anchors
with $a,c$ and $b,d$ respectively in the same leaves of this
partition and with $F_{abcd}$ an absolutely irreducible sextic.
In particular $\lvert\mathcal Q\rvert\lesssim W$ and each curve
occurs a bounded number of times by [the incidence note](https://github.com/srfahd/erdos-827/blob/720d31c24930ec0ee867d8a8f26ab8f0c9a6e3be/incidences.md)
§2. Put $p=278/73$, $\beta=1-1/p=205/278$.

**Proposition.** The following bounds hold simultaneously for
all sublists $\mathcal A\subseteq\mathcal Q$, $w=|\mathcal A|$.

$$
 \sum_{Q\in\mathcal A}r_Q\lesssim B_0(w/W)^\beta,\qquad
 \sum_{Q\in\mathcal Q}r_Q^p\lesssim B_0^p/W^{p-1}. \qquad (3)
$$

In particular at $\eta=0$ the right side for the moment is
$\lesssim n^p$, since $3-\omega\beta=1$. The sum includes all
valid comparison pivots, even those with opposite orientations.
For a prescribed subset $Y$ of at most $n^{1-5\eta}$ pivots,
counting only pivots in $Y$ gives

$$
 \sum_{Q\in\mathcal Q} r_Q(Y)\lesssim B_0 n^{-20\eta/9}. \qquad (4)
$$

**Proof.** We give the changes to N in detail. Its argument moves
the endpoints of $ab$ simultaneously to those of $cd$. In addition
to the band wall N (4) for each pivot include the wall
$\det(a-x,b-x)=0$ for the moving base, by multiplying the two
polynomials. Work in the original axes after the specified reflections.
This is still a nonzero polynomial of bounded degree per pivot.
Preserve the finitely many original nonzero orientation signs at
the endpoints when choosing copies and motion tolerances. An equality
with opposite signs forces the lift to meet the new wall by continuity.
For equal signs the mean-value and Bézout argument of N §3 is
unchanged. Thus the loss of at most 30 exceptional pivots per
quadruple per round still suffices.

Suppose first $w=\delta W$ with $n^{-1/8}\le\delta\le1$. For
larger lists use the same argument with $\delta=1$, allowing
polylogarithmic factors in the mass bound. Use the full motion
trees, counting only the weights for the selected quadruples.
At a stop with completed prefix $P'$ and total dyadic loss $u$
(the $u$ of N §5), put $H=P'2^{-u}$. For a fixed sequence of
losses there are at most $C^J H^7$ pivot labels, each with at most
$C^J n/H$ pivots. The total selected weight at the stop is bounded by

$$
 C^J W\min(\delta,2^{-u},P'/S).
$$

The first estimate holds because the weights of each quadruple
sum to at most one. The second is the chamber product crossing
estimate of N §5 on the full trees. For the third, at a failure
the fraction bound in N (6) is

$$
 C^J (P')^2 P_J k_{i}^{10}/D
 \le C^J (P')^2 S(S/P')/D=C^J P'/S .
$$

This also holds at the end since $P_J\asymp S$. The degree
condition in that argument holds as $k_i^{10}\le S/P'\le S$,
while the final local degree is comparable to $S^2$.

Interpolate these three bounds with powers $14/17,2/17,1/17$.
Writing $F_*=\delta^{14/17}2^{-2u/17}(P'/S)^{1/17}$, pad
each label weight up to at least $WF_*/H^7$. As in N §5 one
may apply N (3) to fractional weights by rounding the total up
and charging the most incident curves, using bounded multiplicity.
The padded sum is at most $C_1^J W F_*$. The smallest padding is
at least $W n^{-1/8}/S^7>n^{1.75}$. The largest label weight is
at most $C_1^J W<n^{2.8}$. The pivot bound lies between
$n^{0.87}$ and $n^{1.02}$ even if we replace $n$ by $n^{1-5\eta}$
in that bound. These checks only concern upper bounds on the
two inputs of N (3).

Hölder over the labels gives a cost bounded up to $C_2^J$ and
fixed powers of logarithms by

$$
 n^{4/9}W^{17/18}H^{-1/18}F_*^{17/18}
 =B_0\delta^{7/9}2^{-u/18}.
$$

The geometric sums for the losses cost at most an absolute
factor per step. The $O(J)$ exceptions per quadruple and the
horizontally overlapping intervals of N §3 fit into this bound
after summation. Indeed there are $\lesssim W/D$ overlapping
quadruples, costing $\lesssim B_0 D^{-25/27}$ by N (3) directly,
and $D^{-25/27}\ll n^{-7/72}$. This proves the claimed sum estimate
in this range since $7/9>\beta$. For (4), use $\delta=1$ and
perform the pivot cuts with the smaller initial list, starting
from the same position partition. This gives the stated factor
from the exponent $4/9$ and leaves the exceptions negligible.

For $n^{1.75}\le w<W n^{-1/8}$ apply N (3) without the motion
filter. The ratio to the desired bound, apart from logarithms, is

$$
 S^{1/18}\delta^{17/18-\beta}\ll1
$$

since $d_0/54<(17/18-\beta)/8$. Below this range the ordinary
Bézout estimate $O(n+w\sqrt n)$ suffices. Indeed for distinct
curves the sum of the squares of the degrees at pivots is bounded
by the incidence count plus $O(w^2)$, and multiplicities are
bounded. The desired bound starts at $B_0 W^{-\beta}\gg n$ at
$w=1$ since $205/54>4\beta$. At $w=n^{1.75}$ its exponent is at
least $1+1.75\beta>2.25$. This proves the first assertion.

In decreasing order of $r_Q$ the $j$-th term is now bounded by
$\lesssim B_0 W^{-\beta} j^{-1/p}$. Summing the $p$-th powers
costs at most another logarithm and gives (3).

## 3. What high energy forces

Assume (2) and use the same leaves as in §2. Let $Y$ be any set
of at most $n^{1-5\eta}$ pivots to exclude. For each quadruple put
$r'_Q=r_Q(P\setminus Y)$. We will call a comparison good when its
pivot is outside $Y$, its four anchors form a member of $\mathcal Q$,
and

$$
 n^{\rho-4\eta}\le r'_Q\le r_Q\le n^{\rho+2\eta}. \qquad (5)
$$

Group all ordered triangles as in §1, without a sign condition.
For nested leaves the number of groups on any $L$ radii is
$\lesssim n(D^4+LD^3)$ by N §2. The single-partition argument
for exceptional radii now gives

$$
 E\lesssim n^4D^2+nD^3 C_P,\qquad
 C_P\gtrsim n^{3+2\eta}.
$$

In fact $4+2d<4+3d_0-\eta$, and the extra factors in wall
population and group counts are polylogarithmic.

Most of the ordered comparisons counted by $C_P$ are good.
Here are the exclusions.

* Shared anchors, including the diagonal, cost $O(n^3)$.
  Other components than the absolutely irreducible sextics cost
  $\lesssim n^3$ by N §6. The same proof applies at our degree,
  since $Wn^{0.287}\ll n^3$ even at $\eta=10^{-4}$. Here
  lines and circles meet $P$ at most three times. For the other
  families of N §6 the cost at dyadic richness $u\ge n^{0.287}$
  for $(s,j)=(7,1),(6,2),(5,3)$ is bounded by a constant times
  $n^{s+0.01}u^{j-(5s-4)/2}+n^2u^{j-3}+nu^{j-1}$. The first
  exponent is at most $2.8575$ and the others at most three.
* Comparisons of the sextics with pivot in $Y$ cost
  $\lesssim n^{3+(205/54-20/9)\eta}$ by (4), strictly below
  the required exponent. Those outside $Y$ falling below the
  lower cutoff cost $\lesssim W n^{\rho-4\eta}\ll n^3$ up to
  the logarithms.
* Above the upper cutoff the cost by (3) is at most, up to
  logarithmic factors,

$$
 \frac{B_0^p}{W^{p-1}n^{(p-1)(\rho+2\eta)}}
 \asymp n^{3+(205p/54-6(p-1))\eta}.
$$

The coefficient of $\eta$ is negative. Thus even the total bad
fraction is at most $\lesssim n^{-23\eta/54}$. Discard all groups
indexed by pivots in $Y$. The remaining sum of squares is still
$\gtrsim n^{3+2\eta}$ and the bad fraction in it is now
$\lesssim n^{-2\eta}$.

A sublist of size at most $W n^{-3\eta}$ contributes by (3)
only $\lesssim n^{3+(205/54-3\beta)\eta}$, whose exponent is
strictly below $3+2\eta$. In fact the same is true with any fixed
constant multiple of this size. Since each sextic occurs with
bounded multiplicity, at least $n^{\omega+\eta}$ distinct sextics
are required. This proves the first assertion of Theorem 2.

**A single group.** Some remaining group of size $g$
has at most $g^2 n^{-9\eta/5}$ bad ordered pairs for large $n$,
including all $g$ diagonal pairs. The good relation is symmetric
under exchanging the bases. Regard two different bases as adjacent
when their comparison is bad. The elementary independent set
bound $g^2/(g+2e)$ for a graph with $e$ edges gives at least
$n^{9\eta/5}$ pairwise good bases. For instance retain vertices
preceding their neighbors in a random ordering and use
Cauchy–Schwarz. These bases are disjoint since shared anchors are
bad.

Keep $\lceil n^{9\eta/5}\rceil$ bases. Their comparison curves
are automatically distinct. Indeed, if two edges between bases
share the base $ab$, use coordinates in which its line is $y=0$.
Write $\ell_{cd}=ux+vy+w$ with $u^2+v^2=1$. The homogeneous
degree-six part is

$$
 (x^2+y^2)^2\big(u^2(x^2-y^2)+2uvxy\big).
$$

Thus $u\ne0$, and the curve determines $v/u$ from this part
up to overall scaling. Restricting the polynomial to $y=0$
and dividing out $Q_a Q_b$ recovers the intersection of the
two lines. Hence it determines the line of $cd$, and therefore
the pair by general position.

If two edges have disjoint bases and define the same sextic,
the eight anchors are all singular points. So is the intersection
of the first two base lines, distinct from all eight by general
position. The two circular points $[1:\pm i:0]$ are singular as
well, since every homogenized $Q_a$ vanishes there. A nonzero homogeneous
quartic over $\mathbb C$ (15 coefficients) passes through those eleven points and any three further
points of the curve by linear algebra. This gives intersection
number at least $22+3>24$, impossible by Bézout and absolute
irreducibility. Finally for each sextic remove all base vertices,
the common pivot and every intersection with another sextic.
This costs $O(n^{18\eta/5})$ points per curve by Bézout,
less than half the lower cutoff in (5) for large $n$. This proves
the single-pivot assertion.

**Many partners for every pair across two fixed sets.**
There is another consequence for fixed integers $t\ge1$ with
$4\eta t^2<1-2d$. One can find disjoint $t$-sets $A,C$ in a
single leaf and at least

$$
 (n^2/D^2)n^{-4\eta t^2}
$$

ordered pairs $(b,d')$ matched in the other endpoint role such
that every choice $a\in A,c\in C$ gives a quadruple
$(a,b,c,d')$ satisfying (5). All these sextics can be required
distinct over all choices together. The same exclusion set $Y$
as in the first assertion is allowed.

Indeed take one representative of each of the distinct sextics
from the first assertion of Theorem 2. Color vertices independently with four role colors
and keep representatives respecting those colors, retaining a
constant fraction in some outcome. Write $M=n^2/D^2$ and $l=n/D^2$.
There are $\lesssim M$ second-role matched pairs and $\lesssim D^2$
first-role leaves. For some first-role leaf the retained relation
on the two individual vertices and the second-role pair has density
at least $n^{-7\eta/2}$ after padding those three sets, respectively,
to capacities $l\log^{O(1)}n,l\log^{O(1)}n,M\log^{O(1)}n$
rounded up. Use fixed sufficiently large logarithmic factors here.
This follows by averaging since $D^2 l^2 M=W$ and the total retained
is $\gg Wn^{-3\eta}$.

Take $t$ independent samples from each of the first two parts.
For each fixed third coordinate, a bipartite graph of density $b$
contains the resulting complete sampled product with probability
at least $b^{t^2}$. Condition on the first $t$ samples, apply
Jensen to the common-neighbor proportion raised to $t$, and use
Jensen again on the degrees. Averaging over the last coordinate
gives expected common proportion at least $n^{-7\eta t^2/2}$.
The probability of repetitions within a part is $O_t(1/l)$,
negligible under the displayed hypothesis. This gives the stated
bound with distinct choices, since padded points on either side
have no neighbors. The four role colors ensure disjointness.
This conclusion involves a common pool of pivots in the original
$n$-set. No assertion that the same pivot serves every comparison
is needed.

**Two simultaneous cuts.** One can also test the same rich family
with two different motion constructions. Keep the position tree
of §2. Fix one matched representative satisfying (5) for each
of the distinct sextics from the first assertion. Use any two
choices of motion assignments and pivot cuts allowed in §2,
starting both from the full list $P$ and including the orientation
wall. Use one fixed cut per pivot list, scale and orientation
in each construction.
For every nonoverlapping quadruple choose any positive terminal
outcome from each construction. A label specifies the orientation,
the successive scales and the pivot chambers, ending just before a
failure or at completion. Write $L_i,L'_j$ for the final pivot lists.

For all but $o(n^{\omega+\eta})$ **distinct** sextics from the
first assertion of Theorem 2, the representative quadruple is
nonoverlapping and every such pair of outcomes satisfies

$$
 |L_i\cap L'_j|\ge M_*:=n S^{-13/7} n^{-11\eta}. \qquad (6)
$$

Thus these sextics use at most $S^{97/7} n^{11\eta+o(1)}$ pairs
of labels, a power saving over $S^{14}$ even at $\eta=10^{-4}$.
Here $o(1)$ concerns the limit at fixed $\eta$. The exceptional
family can depend on the two constructions. Even choosing a
separate second construction for each first label $i$ is allowed.
In that case interpret $L'_j$ for the given $i$ and use the same
horizontal axes.

Indeed each pivot belongs to at most $S^6 n^{o(1)}$ labels per
construction. At one scale $h$ its wall meets $O(h^6)$ chambers
by the crossing estimate of N §3. Multiply over steps, and sum
over $O(\log n)^{O(J)}=n^{o(1)}$ scale histories. At the trivial
scale there is just one list. Writing $m_{ij}=|L_i\cap L'_j|$
we sum first over $j$ for each fixed $i$, paying at most
$|L_i| S^6 n^{o(1)}$. Thus

$$
 \sum_{i,j}m_{ij}\le n S^{12}n^{o(1)}.
$$

This immediately bounds the number of large pairs. Omit the
$\lesssim W/D$ horizontally overlapping quadruples, and for each
remaining violating sextic assign it to one violating pair.
At least $r=n^{\rho-4\eta}/2$ pivots remain on its curve inside
the intersection, since only $O(J)$ may be lost from either list.
The rich-curve bound in N §6 with $s=8$ applies. Indeed the
coefficients of the comparison polynomial are rational functions
of eight real parameters, so the family lies in an algebraic
family of bounded complexity and dimension at most eight. In fact
the projective closure has dimension eight by the irreducible
example of the incidence note and the finite fibers there.
Irreducibility is open on the parameter domain and a sextic
in this open set has only finitely many singular points from
which to choose the four anchors.
In [Sharir–Zahl, Theorem 1.3](https://arxiv.org/pdf/1604.07877#page=5)
take the loss $\eta/72$. There are at most $n^4$ assigned curves
at each pair of labels, so the loss costs at most $n^\eta$ after
raising to the eighteenth power. The estimate holds even for
small intersections, outside the range of N (3).
Summing the rich-curve estimate over $m_{ij}<M_*$ gives at most

$$
 O_\eta\big(n^{1+o(1)} S^{12}
      (n^\eta M_*^7/r^{18}+M_*/r^3+1/r)\big)
$$

distinct curves. The first exponent ignoring $o(1)$ is
$8-d/3-18\rho-4\eta=\omega-11\eta/3$. The second is bounded
by $2+4d-3(\rho-4\eta)<2.43$ and the third is smaller still.
This proves (6). The estimate does not supply two choices of
cuts with small intersections on many of the required sextics.

**An individual rich comparison.** A constant bound for every
$r_Q$ would be false. Take the four anchors of the irreducible
example in [the incidence note](https://github.com/srfahd/erdos-827/blob/720d31c24930ec0ee867d8a8f26ab8f0c9a6e3be/incidences.md) §2. They are
in general position (the determinant with columns $1,x,y,x^2+y^2$
is $-104$). The sextic's smooth
real point gives a real arc. Successively choose new pivots on
that arc avoiding the previously chosen points and every line
through two or circle through three points already chosen,
including the original anchors from the start. Only finitely
many points are forbidden at each step by Bézout. Off the two
base lines the equation gives genuine equal radii. Hence
$r_Q=n-4$ is possible at every size $n\ge4$. For an exact
finite example the companion code takes both real roots in $y$
above each integer $x$ from 6 to 25 except 20. It checks signs
and all triple and quadruple determinants by rational intervals.
The smooth point $(20,1)$ used as an irreducibility witness lies
on the line through two anchors and is excluded from the example.

## 4. A limitation of extraction from numerical bounds alone

The powers in the list and energy bounds of N, the two-circle
rule and even a constant cap on pivot counts do not by themselves
give a better selection exponent in an abstract coloring. The
geometric grouping in §1 is essential to the distinction below.

**Proposition.** For all sufficiently large $N$ there is a coloring
of all unordered triples on $N$ vertices in $M=\lceil N^\gamma\rceil$
colors with the following simultaneous properties.

* Two triples sharing a pair have distinct colors. Every quadruple
  has fewer than 150 comparison pivots, with color playing the role
  of radius. Two different comparisons, identified up to swapping
  the two unordered bases, have fewer than eight common pivots.
* For **all** vertex subsets $P,X$ of sizes $n,q$ with
  $n\le q\le n^{1.01}$, even overlapping, and every list of $L$
  colors, the number of ordered triples $xab$ of distinct vertices
  with $x\in X$, $a,b\in P$ on this list is
  $O(n^{349/205}q^{160/205}\sqrt L)$, as in N (1).
* The largest rainbow subset has size
  $\asymp(M\log N)^{1/5}$. In fact every subset of size
  $s\ge A(M\log N)^{1/5}$, for a sufficiently large absolute $A$,
  contains $\gg s^6/M$ pairs of disjoint triples of equal color.

**Proof.** Choose uniformly among proper colorings, imposing only
that triples sharing a pair receive different colors. These exist
by the greedy algorithm since each triple has fewer than $3N$
neighbors and eventually $M>3N$. Given all other colors the color
of one triple is uniform on at least $M-3N$ choices. By averaging
the conditional chance of any specified color after exposing any
subcollection of other triples is at most $2/M$.

For a fixed quadruple and 150 specified other vertices, expose
the 150 triples $xab$ and then the 150 triples $xcd$. The chance
of all 150 equalities is at most $(2/M)^{150}$. Thus the failure
probability is at most $N^{154}(2/M)^{150}=o(1)$. For two distinct
comparisons and eight common pivots, each pivot imposes two
different edges of equality on the involved triples, forming
a forest even if a base is shared. Different pivots use disjoint
sets of triples since all avoid all the anchors. Exposing roots
before children gives total failure probability at most
$N^{16}(2/M)^{16}=o(1)$.

For the list assertion put $R=n^\gamma(q/n)^{90/205}$, so
$R\le N^\gamma$ and $qn^2/\sqrt R=n^{349/205}q^{160/205}$.
For fixed $X,P$ and a fixed color, at most $qn^2$ unordered
triples can contribute. The chance of at least
$r=\lceil Cqn^2/R\rceil$ of this color is at most

$$
 \binom{qn^2}{r}(2/M)^r\le(2eR/(CM))^r.
$$

This beats the union bound for sufficiently large absolute $C$.
Indeed $R\le n^{1.04}$, so $r\ge Cqn^{0.96}$. If $n\le N^{1/2}$
the base is at most $N^{-1/2}$ for large $N$, and otherwise
the exponent is at least $Cq N^{0.48}$ with base bounded away
from one. This suffices for $N^{2q}M$ choices at each of at
most $N^2$ pairs of sizes. Hence each color contributes
$O(qn^2/R)$ even counting the six orderings. Take the smaller of
the resulting $L$-color bound and $qn^2$. The full-set energy
is $O(N^6/M)$ by the single-color estimate, and the pinned
energy is $O(N^4)$ by properness. The transfer in §1 gives
the stated rainbow lower bound.

For the upper bound put $k=\lceil A(M\log N)^{1/5}\rceil$.
Fix a $k$-set and condition on the complete exterior coloring,
meaning all triples not wholly in the set. Each internal triple
now has a list of at least $M-3N$ allowed colors. The conditional
law is independent uniform choices from these lists conditioned on
a proper internal coloring. The latter event has probability
$1-O(k^4/M)=1-o(1)$ by the union bound on pairs sharing two vertices.

In the independent experiment split the set into two disjoint
blocks of $\lfloor k/2\rfloor$ points, dropping the spare point
if necessary. Let $v=\binom{\lfloor k/2\rfloor}{3}$. Reveal the
$v$ triples in the first block. Fix any triple in the other block.
Each reveal has conditional probability at most
$(3N+v)/(M-3N)=o(1)$ of either being outside that triple's list
or repeating a previous color. The probability that any such list
receives fewer than $v/2$ distinct first-block colors is at most

$$
 v 2^v ((3N+v)/(M-3N))^{v/2}\le e^{-v}.
$$

Outside this exception each second-block triple independently has
probability at least $v/(2M)$ of colliding with a first-block color.
Each hit gives a distinct disjoint tie. A binomial lower tail bound
followed by conditioning on internal properness bounds the probability
of fewer than $v^2/(4M)$ hits by $2(e^{-v}+e^{-v^2/(16M)})$.
Since $v^2/(16M)\ge c A^5 k\log N$ for an absolute $c>0$, a union
bound over $N^k$ sets works. Averaging over the $k$-subsets of any
larger $s$-set proves the claim there since each disjoint tie survives
in a uniform $k$-subset with probability $\binom{k}{6}/\binom{s}{6}$.

The model cannot be realized by planar point sets in general
position for large $N$. Theorem 1 would force $\gg N^{5/4}$
different radii from its constant comparison cap. The example
separates the numerical inputs from the geometric grouping and
does not give a new lower bound on $n_k$.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. They await external review.
