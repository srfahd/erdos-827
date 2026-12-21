# Repeated circumradii and tangent labels

**Fahd Afwallah · 21 December 2026 · Research note for review**

Let $P$ consist of $n$ points in the real Euclidean plane, no three
collinear and no four concyclic. Let $m_R$ be the number of unordered
triangles with circumradius $R$ on $P$. Write $n_k$ for the least
size of $P$ that always guarantees $k$ points whose $\binom{k}{3}$
circumradii are all different, as in
[Erdős 827](https://erdosproblemaday.com/problem/827).
Use $\lesssim$ for a bound allowing a factor $n^\epsilon$ for
every $\epsilon>0$ with its own constant.

**Theorem.** Uniformly over $P$,

$$
 \sum_R m_R^2\lesssim n^{6-79/75},
 \qquad |\{R:m_R>0\}|\gtrsim n^{79/75},
 \qquad n_k\le k^{375/79+o(1)} . \qquad (1)
$$

This proposes a change in the upper exponent from $1045/217$
to $375/79=4.746835\ldots$. The sharp order and exact threshold
are open. The middle estimate also concerns
[Erdős 831](https://www.erdosproblems.com/831).

The new input is Theorem 1 of
[Pairs of points inside triples on algebraic curves](https://github.com/srfahd/erdos-827/blob/addf6a4fd801364db17a49c548e021c883632c5d/neighbors.md),
denoted by I below. It controls the number of triples on short
arcs by separating pairs according to tangent directions. We
combine it with [Nested partitions](https://github.com/srfahd/erdos-827/blob/addf6a4fd801364db17a49c548e021c883632c5d/nested.md), denoted by N.
Compared to the [earlier application](https://github.com/srfahd/erdos-827/blob/addf6a4fd801364db17a49c548e021c883632c5d/curvature.md) §4 we need
a new treatment even for the lower-degree components, since the
old estimates cease to suffice at this scale.

## 1. Grouping and the new balance

Set

$$
 d=71/225,\quad D=\lceil n^d\rceil,\quad
 W=n^4/D^4,\quad S=D^{1/3},\quad u_0=n^{59/225}.
$$

The choices give

$$
 W u_0\asymp n^3,\qquad
 n^{24/59}W^{56/59}S^{-3/59}
   = n^{248/59}D^{-225/59}\asymp n^3 . \qquad (2)
$$

For any list of $L\ge D$ radii use N §§2–5 with the original
$n$ points also serving as pivots. We recall explicitly the inputs
from those sections. They depend on $D$ as a partition scale and
are used before the incidence estimates of N. The final incidence
estimate for horizontal overlaps will also be replaced here.

After omitting at most $\lesssim n^2D^2$ ordered triangles,
group the ordered triangles $xab$ on the list by the pivot $x$,
the two leaves of the ordered base, the true radius, and orientation.
The number of groups is $\lesssim n L D^3$, by the separator
count in N §2. The sum of squared sizes counts ordered comparisons.
Comparisons sharing a base point cost $O(n^3)$, since two points
and a radius prescribe at most two circles and each allows at
most one further point. The remaining comparisons use
$\lesssim W$ ordered quadruples of distinct anchors $a,b,c,e$
from matched pairs $(a,c)$ and $(b,e)$, with each pair in
one leaf of the partition on copies. All equalities are on
the actual original points.

The comparison puts the pivot on the curve

$$
 Q_a Q_b\ell_{ce}^2-Q_cQ_e\ell_{ab}^2=0 ,
$$

where $Q_a(x)=|x-a|^2$ and $\ell_{ab}$ is signed distance to the
oriented base line. We will bound the total cost by $\lesssim n^3$.

## 2. Lower-degree components

We use [the factor classification](https://github.com/srfahd/erdos-827/blob/addf6a4fd801364db17a49c548e021c883632c5d/incidences.md) §2 and N §6.
Lines and circles have bounded population. Irreducible real factors
that split over the complex numbers have bounded real population
by Bézout. All remaining components of degree less than six
come in boundedly many families, with coefficient dimension at
most $s$ and multiplicity $O(u^j)$ per component when it contains
between $u$ and $2u$ pivots, for

$$
 (s,j)=(7,0),(6,1),(5,2).
$$

Here the seven-parameter bound in the bounded-multiplicity case
uses that a proper component makes the comparison sextic reducible.
We take the complex closures and separate degrees as in that proof.

Components with fewer than $u_0$ pivots cost at most $\lesssim W u_0$,
including all multiplicities. For the other components take dyadic
ranges starting at $u_0$. For fixed $s$ and one range let $w$ count
the distinct components. We have $w\lesssim W$ and $uw$ is at
most their total incidence count. Therefore I gives

$$
 w\lesssim n/u+n^2/u^3+n^3/u^{11/2}
                  +n^s/u^{(17s-18)/6}.
$$

Indeed absorb the term linear in $w$ using $u\ge n^{59/225}$
and solve the remaining inequalities separately. Arbitrarily small
power losses stay admissible since the exponents are fixed.

Multiply by $u^{1+j}$ to pay for incidences with multiplicities.
The first three terms cost $\lesssim n^3$ since $1\le u\le n$
and $j\le2$. The fourth has exponent at most

$$
 s-\left((17s-18)/6-1-j\right)\frac{59}{225}
 \in \left\{\frac{769}{270},\frac{214}{75},\frac{3859}{1350}\right\},
$$

all strictly below three. Summing over ranges proves the claim
for the smaller components.

## 3. Absolutely irreducible sextics

These have bounded multiplicity and coefficient dimension at
most eight by the anchor parametrization. The horizontally
overlapping intervals in N §3 contribute $\lesssim W/D$
quadruples. By I their incidence cost is
$\lesssim n^{24/59}(W/D)^{56/59}\lesssim n^3$ using (2),
since $W/D$ has exponent $109/45$ between $18/17$ and eight.

For the other comparisons apply the motion assignments in N.
For precision, at each of the $J=O(\log\log n)$ steps the
partition in seven variables restricts the old list of pivots.
The two endpoint motions are assigned independently and use the
same duration. A tie with the same orientation yields a witness
for a small derivative by the mean value argument in N §3.
For each outcome, all such pivots apart from $O(J)$ exceptions
are on its terminal list. This argument uses a fixed sextic
and the fact that its intersection with a nonzero polynomial
of degree at most five has at most 30 points.

Each quadruple has unit total weight over outcomes. Fix a stop
schedule and loss sequence as in N §5. With $P'$ the completed
prefix product and $u$ the sum of its dyadic loss indices, put

$$
 H=P'2^{-u},\qquad E=2^{-u/2}(P'/S)^{1/6}.
$$

Here $1\le H\le P'\le S$. For this schedule N §5 gives
at most $C^J H^7$ labels, at most $C^J n/H$ pivots per label,
and summed weights of the quadruples over labels at most
$C^J W E$. These counts follow from the crossing bound for pairs
of motion chambers and the failure estimate N (6), both valid
with $S=D^{1/3}$.

Pad the weight at each label to at least $WE/H^7$. The padded
weights still sum to at most $C_1^J WE$. Apply I using these
upper bounds and $C^J n/H$ for the points. Indeed the smallest
padded weight is at least $W/S^7$, whose exponent is $1351/675$.
The largest weight has exponent at most $4-4d+o(1)<3$.
The pivot bound has exponent between $604/675$ and $1+o(1)$.
Thus the two bounds fall within $r^{18/17}\le w\le r^8$ for
large $n$. Constant factors and rounding are harmless. For
fractional weights, every curve has at most constant weight at
any one label. Take the curves in order of decreasing incidence
count up to the rounded mass, with a constant multiplier.

Hölder over labels gives

$$
 \begin{aligned}
 \text{cost}
 &\lesssim n^{24/59}W^{56/59}H^{-3/59}E^{56/59}\\
 &=n^{24/59}W^{56/59}S^{-3/59}
             2^{-25u/59}(P'/S)^{19/177}\lesssim n^3 .
 \end{aligned}
$$

There are only $\exp(O((\log\log n)^2))$ schedules since each
of $J$ steps has $O(\log n)$ loss values. Exceptional pivots
cost $\lesssim JW$ by the unit total weights. This proves the
required bound for the full squared group count.

## 4. Energy and selection

By Cauchy–Schwarz the number of ordered triangles on any list
of $L\ge D$ radii is at most

$$
 \lesssim n^2 D^2+\sqrt{nLD^3\cdot n^3}\lesssim n^2 D^{3/2}\sqrt L.
$$

For $L<D$ the two-circle rule gives $O(n^2 L)$ and hence
the same final bound. Apply the estimate to the $i$ most
frequent radii for each $1\le i\le\binom n3$, padding by
unattained radii if needed. The $i$-th multiplicity is at most
$\lesssim n^2 D^{3/2}/\sqrt i$. Summing squares gives
$\sum_R m_R^2\lesssim n^4 D^3$, with $4+3d=6-79/75$.
The bound for the number of distinct radii follows by
Cauchy–Schwarz since the multiplicities sum to $\binom n3$.

Put $\gamma=79/75$. Choose each point independently with
probability $p=n^{\gamma/5-1-\delta}$ for arbitrarily small
fixed $\delta>0$. Unions of two distinct triangles of equal radii
on four or five points number $O(n^3)$ and $O(n^4)$ respectively.
In either case fix one triangle, the shared vertices and all but
the last new vertex of the other triangle and use the two-circle
rule. Six-point unions are bounded in number by the energy.
The expected number of surviving conflicts is

$$
 O(n^3p^4+n^4p^5+n^{6-\gamma+o(1)}p^6)=o(np)
$$

since $\gamma/5<1/4$. Deleting at most one point per conflict
therefore gives some subset with distinct radii of size at least
$np/2$ for large $n$. Invert and let $\delta$ decrease to zero
to obtain (1).

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments at Fahd Afwallah's request. They await external review.
