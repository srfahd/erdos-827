# How many groups must share a circumradius?

**Fahd Afwallah · 21 December 2026 · Research note for review**

Let $P$ have $n\ge3$ points in the Euclidean plane, no three collinear
and no four concyclic. Write $\alpha(P)$ for the maximum size of a
subset with all triangle circumradii distinct. The least size forcing
$\alpha(P)\ge k$ is the subject of
[Erdős 827](https://erdosproblemaday.com/problem/827).
The general threshold remains open.

Use N for the [nested partition proof](https://github.com/srfahd/erdos-827/blob/1f4b8a5b42c77a560a4e3acfbd8d451aa5f23e0a/nested.md), R for
[rich comparisons](https://github.com/srfahd/erdos-827/blob/1f4b8a5b42c77a560a4e3acfbd8d451aa5f23e0a/pivots.md) and write $\lesssim$ for a bound
allowing $C\log^C(2n)$, with $\ll$ allowing only a constant.
Write

$$
 \gamma=212/205,\qquad e=6-\gamma=1018/205,\qquad
 \beta=43/205,\qquad \lambda=90/205.
$$

For a set $\mathcal T$ of triangles without repetitions let $m_R$ count its
members of radius $R$, and let $E(\mathcal T)=\sum_R m_R^2$.
Use $E(P)$ for all unordered triangles. N gives
$E(P)\lesssim n^e$ and $\alpha(P)\gtrsim n^{\gamma/5}$.

## 1. Results

**Theorem 1 (arbitrary subcollections).** For any $T$ unordered
triangles on $P$,

$$
 E(\mathcal T)\lesssim n^e(T/n^3)^\beta. \qquad (1)
$$

In particular the number on any list of $L$ radii is

$$
 \lesssim n^3\min(1,(L/n^\gamma)^{205/367}).
$$

For $1<p\le367/162$, including powers strictly greater than two,

$$
 \sum_R m_R^p\lesssim_p n^{3p+\gamma(1-p)}. \qquad (2)
$$

**Theorem 2 (shared groups).** Partition $P$ arbitrarily into
$m$ groups of size $\le Cn/m$ for a fixed $C$. Write $I$ for a
multiset of three group indices. For any collection of triangles
let $\mathcal T_I$ consist of its members of type $I$. Then

$$
 \sum_I E(\mathcal T_I)
 \lesssim_C m^3(n/m)^e \min(m,(n/m)^{11/5})^{-\lambda}.
 \qquad (3)
$$

Thus even if several types can have large energies separately,
they cannot all do so at once. The estimate includes index
repetitions and has no spatial hypothesis.

For a radius $R$ let $d_R$ be the number of types containing a
triangle of that radius in the collection. For $m\le n^{11/16}$,

$$
 E(\mathcal T)\lesssim_C n^e\,\frac{\max_R d_R}{m^{493/205}}.
 \qquad (4)
$$

This follows by Cauchy–Schwarz at each radius and (3), since
$e-3+\lambda=493/205$. In particular (4) uses **actual** common
radii. It also works if $d_R$ is bounded using enclosing intervals
as in [the displacement note](https://github.com/srfahd/erdos-827/blob/1f4b8a5b42c77a560a4e3acfbd8d451aa5f23e0a/displacement.md) §9. Both (1)
and (4) can be used after removing an arbitrary set of triangles.

**Corollary 3 (necessary spread).** Fix $0<\eta<1/100$ and suppose

$$
 E(P)\ge n^{e-\eta}.
$$

In particular this holds for all sufficiently large $n$ if
$\alpha(P)\le n^{(\gamma+\eta)/5}$, by R §1. Consider any at most
$n^\eta$ partitions as in Theorem 2 with $m\le n^{11/16}$, possibly
different values of $m$. In each partition one may also exclude
any at most $n^{3-6\eta}$ triangles when computing its $d_R$.
For all sufficiently large $n$ there are at least
$n^{\gamma-14\eta}$ different radii each satisfying, simultaneously,

$$
 n^{e-3-2\eta}\le m_R\le n^{e-3+6\eta},\qquad
 d_R\ge m^{493/205} n^{-3\eta}
 \quad\text{for every partition}. \qquad (5)
$$

Here $m_R$ is always the full multiplicity. Indeed remove the union
of all exclusions. Its energy by (1) is
$\lesssim n^{e-5\beta\eta}=o(n^{e-\eta})$, so the remaining
multiplicity vector still has squared norm at least $n^{e-\eta}/2$
by the triangle inequality. The full multiplicities below the
displayed range cost $O(n^{e-2\eta})$ in energy. Above it the
number of triangles is at most $\lesssim n^{3-6\eta}$ by N, so
(1) again makes their energy negligible. In any one partition
the remaining triangles on radii below its support threshold
cost $\lesssim_C n^{e-3\eta}$ by (4). Summing over the partitions
still gives a negligible term. Divide the resulting energy lower
bound by the square of the maximum retained multiplicity.
This proves (5), absorbing a constant by the slack of $\eta$.

We prove the estimates using designated first vertices, called
pivots. The key input is an extension of N to many more pivots
than anchors. It permits different lists of radii at different
pivots.

## 2. Pinned counts and many pivots

In this section let $n$ count the anchors. Take $X=P$, or let
$X$ be disjoint from $P$ with each $P\cup\{x\}$ in general position.
For $x\in X$ count ordered triangles $xab$ of distinct points
with $a,b\in P$. Write $m_{x,R}$ for the counts at this pivot
and radius and $q=|X|$. We prove for $q\ge n$ that

$$
 \sum_{x,R}m_{x,R}^2\lesssim
 q n^{e-2}\min(q/n,n^{11/5})^{-\lambda}.
 \qquad (6)
$$

The exponent of $n$ multiplying $q$
in (6) is $e-2$, since at $q=n$ the pinned energy has exponent
$e-1$. For $q>n^{16/5}$ use blocks of at most
$\lfloor n^{16/5}\rfloor$ pivots, padding the last block from
the others to full size, within a constant factor. So put

$$
 q=n^{1+r},\quad 0\le r\le 11/5,\quad
 d_0=(66-30r)/205,\qquad M=qn^2 .
$$

We also prove the sparse version when $r=0$. Let $\mathcal T$
be any subcollection of $T$ ordered triangles when $r=0$. For
$r>0$ take the full collection, using the upper bound $T=M$.
Assume $T>0$, set $\delta=\log_n(M/T)$, and for now assume
$\delta\le7/162$. Use

$$
 d=d_0+54\delta/205,\qquad D=\lceil n^d\rceil,\quad
 S=D^{1/3},\qquad W=n^4/D^4.
$$

In particular $0\le d\le1/3$. With the position tree of N §2,
discarding triangles with a base point lost on a wall, group
by pivot, two ordered leaves, sign and radius. We claim the sum
of squared group sizes is $\lesssim T$.

Shared endpoints of compared bases cost $O(T)$ by the two-circle
rule. For distinct endpoints we use N §§3–5 at this $D$, including
its original schedule for the motion tree. For absolutely
irreducible sextics the resulting count is

$$
 \lesssim q^{4/9}W^{17/18}S^{-1/18}
 \asymp q n^2 n^{-(205/54)(d-d_0)}=T. \qquad (7)
$$

We specify the uniformity needed for this application. The
geometric constructions use no restriction on the relative
sizes of the pivot and anchor sets. The constants controlling
endpoint tolerances may depend on all finite inputs, without
appearing in any count. The exponent restriction for the sextics
enters through N (3). For $n^x$ pivots and $n^y$ sextics its proof
in N §6 works when $4x/5<y<5x$ with fixed margins, by the explicit
four inequalities there. For the padded groups at a scale
$H=n^h$ in N §5 we have

$$
 x=1+r-h+o(1),\qquad
 4-4d-7d/3-o(1)\le y\le4-4d+o(1),\quad 0\le h\le d/3.
$$

Indeed the padding is at least $W/S^7$, and the logarithmic
overheads are uniform. Throughout, the lower bound on $y$
exceeds $4(1+r)/5$ by at least $1-o(1)$, as one checks at
$(r,\delta)=(0,0),(0,7/162),(11/5,0)$. The upper bound
is below $5(1+r-d/3)$ by at least $1-o(1)$. The horizontal
overlap estimate with $x=1+r$, $y=4-5d+o(1)$ fits as well.
The pointwise exceptions cost $\lesssim W$ and $W\ll T$.
When the motion tree has no steps, $S$ is bounded and the
unfiltered estimate suffices. This proves (7) uniformly.

## 3. Multiplicity on smaller components

The remaining estimate needs a change when $q$ is large. We count
**two** richness parameters on the same curve. By N §6 and the
[factor analysis](https://github.com/srfahd/erdos-827/blob/1f4b8a5b42c77a560a4e3acfbd8d451aa5f23e0a/incidences.md) §2, lines and circles do not
contribute to genuine comparisons, and factors that split only
over the complex numbers have $O(1)$ real points. All other
components of degree at most five belong to boundedly many
fixed families of dimensions at most $l=7,6,5$, with respective
multiplicity $O(u^j)$, $j=7-l$, where $u$ measures richness in
the **anchors alone**, with a minimum value of one. Indeed the
quadruples defining these components use only anchors.
Write $v$ for richness in the pivot set and put

$$
 \rho=(59+85r+11\delta)/205=4d-1+r-\delta.
$$

Those with $v<n^\rho$ cost $\lesssim W n^\rho\ll T$.
Use dyadic ranges $[u,2u),[v,2v)$ above this pivot cutoff, with
$v\gtrsim n^\rho$ where the dyadic rounding costs only a constant.
For a family of dimension bound $l$ put
$L=(5l-4)/2$, $b=l/L$. The rich-curve inequality in N §6, from
[Sharir–Zahl Theorem 1.3](https://arxiv.org/pdf/1604.07877#page=14),
gives the following count over $z$ points at richness at least
$w$ for $w$ sufficiently large:

$$
 \ll_\epsilon n^\epsilon z^l w^{-L}+z^2 w^{-3}+z/w.
$$

It suffices to count curves from our finite input, so all family
and point counts are polynomial in $n$. Multiply by $u^j v$ to
bound the comparisons in a range.

* When $u\le v n^{-br}$ use $z=q,w=v$.
* Otherwise use $z=n,w=u$. This is legitimate since
  $\rho-br>0.15$ throughout the range, so $u$ grows by a
  fixed power of $n$ here.

For the first term the two calculations give the same upper
exponent, apart from $\epsilon$, namely

$$
 l+(l-jb)r-(L-j-1)\rho.
$$

For the second term the exponents are at most, respectively,

$$
 2+(2-jb)r-(2-j)\rho,\qquad
 2+(3-j)br-(2-j)\rho .
$$

All three exponents are below $3+r-\delta$ by at least $0.1$,
by checking the three corners in §2 for $l=5,6,7$. Take
$\epsilon=0.01$. The third term is $O(q u^j)$ in the first
case and $O(n^{1+br}u^j)$ in the second. Both are $O(T)$
when $\delta=0$, since $u\le n$. They are also $O(T)$ when
$r=0$ and $u\le n^{0.95}$ or $j<2$.

For the last case $r=0,j=2,u>n^{0.95}$ the number of such
curves is $O(n^{0.05})$ by the same rich-curve estimate on
the anchors. By Bézout at most $O(n^{0.1})$ pivots lie on
two or more of them. At each such pivot we can charge $O(n^2)$
comparisons per curve, still negligible in total. At the other
pivots the first triangle belongs to $\mathcal T$ and its base
has only $O(1)$ partners on the unique relevant component,
by the fixed-base part of the factor analysis. This costs $O(T)$.
Summation proves the claimed squared group bound.

## 4. Energies, tails and groups

Take the separators of N §2 between every two consecutive attained
radii. At each pivot there are $\lesssim D^4+LD^3$ groups on any
list of $L$ radii, even if the list varies with the pivot. This
uses only one preserved separator in each gap of the chosen list.
Apart from at most $D$ exceptional radii per pivot, each
pivot-radius pair therefore has $\lesssim D^3$ groups, by
using the $D$ largest group counts. Cauchy–Schwarz within the
other keys costs $\lesssim D^3 T$ in pinned energy.

The exceptional keys cost $O(qDn^2)$ by the two-circle rule.
Restoring triangles touching a discarded base point costs
$\lesssim q n^2 D^2$, by multiplying the number of such triangles
by the maximum multiplicity at one pivot. Both fit the claimed
estimate since $\delta\le d$. Thus

$$
 \sum_{x,R}m_{x,R}^2\lesssim D^3T
 \asymp q n^{e-2}(q/n)^{-\lambda} n^{-\beta\delta}.
$$

This proves (6). When $r=0$ it also gives (1) by Cauchy–Schwarz
over $n$ pivots, taking all six orderings. If $\delta>7/162$
in this case the two-circle rule alone gives pinned energy
$O(nT)$, which suffices since
$(1-\beta)\delta\ge1-3(66/205)$. This completes (1).

For the asserted list bound use (1) on the selected triangles
and apply Cauchy–Schwarz, so $T^2\lesssim L n^e(T/n^3)^\beta$.
Here $1/(2-\beta)=205/367$. At ranks $i\le B=n^\gamma$ in
decreasing order the multiplicities are consequently at most
$\lesssim(n^3/B)(B/i)^{162/367}$. For $i>B$ use $n^3/i$.
Summing the $p$-th powers gives (2), allowing one logarithm
at the endpoint.

To prove (3), take $s=\max(2,\lceil C n/m\rceil)$ with $C\ge1$.
For each ordered pair of groups use their union as anchors,
and all original points outside that union as pivots. For
each type on three distinct indices, take a fixed order
of its three groups and use the third for the pivot. Squaring
the sum over these pivots costs at most $s$ times the pinned
energy. With two groups fixed in the first slots the third
groups are disjoint, so (6) bounds the sum of those energies
using **one** pivot set. More precisely pad the anchors up
to $2s$ by generic new points and, if necessary, the external
pivots to $\max(n,2s)$, keeping all points in general position.
This is possible since each new point need only avoid a finite
list of lines, circles and points at each stage. The bound is

$$
 \lesssim_C m^2 s n\,s^{e-2}
                \min(m,s^{11/5})^{-\lambda}
 \asymp_C m^3 s^e \min(m,s^{11/5})^{-\lambda}.
$$

Here $\max(n,2s)/(2s)\asymp_C m$. The $O(m^2)$ types with
a repeated index cost $\lesssim_C m^2 s^e$ by N on each
union of at most two groups. This fits (3) since $\lambda<1$.
Restricting to any subcollection only decreases the left side.

## 5. Two consequences for clusters

Suppose $m\le n^{11/16}$ and that off a collection of at most
$n^3 z$ triangles each radius occurs in at most $m^3 w$
types. Then (1), (4) and the elementary square inequality give

$$
 E(P)\lesssim_C n^e (z^\beta+m^{122/205}w). \qquad (8)
$$

For example, if the groups lie in sufficiently small disks at
$m$ fixed markers in general position, a genuine triangle with
three different indices has its radius arbitrarily close to
the marker radius, by continuity. Make the disks small enough
to separate unequal marker radii. By the two-circle rule at
the markers, each radius then has $O(m^2)$ types, including
the types with a repeated index. Hence $E(P)\lesssim_C
n^e m^{-83/205}$ without any assumptions on the internal
configurations or on the marker energy. More generally (3)
gives $E(P)\lesssim_C n^e m^{7/205}\min(m,(n/m)^{11/5})^{-\lambda}$
in this example, so even some $m>n^{11/16}$ give a power gain.
The allowed disk radii in this example depend on the markers.
A separate note treats power scales without assuming any
differences between marker radii.

Second, for arbitrary sets and $1\le D\le\sqrt n$ we can always
partition into $m\asymp D^2$ groups of sizes comparable to $n/D^2$
so that each radius occurs in $O(m^{5/2})$ types. We include
details to show the gap in this approach.

Use generic copies as in N §2. For each attained radius take
an open band about the corresponding polynomial equality in the
six coordinates of a triangle, narrow enough to exclude every
false equality on the original distinct triples. Use copies so
close that band membership is preserved, imposing strict exclusion
on the false triples. Use a polynomial of degree $O(D)$ in the
plane, with no copies on its wall and $O(n/D^2)$ in each chamber.
For this wall-free version use the polynomial ham sandwich theorem
as in [Guth, §1](https://arxiv.org/pdf/1410.8871). At round $i$
bisect $2^i$ sign classes with degree $O(2^{i/2})$. Any points
on the bisector have independent monomial evaluation rows by
genericity, so we may perturb its coefficients to give them
arbitrary strict signs, preserving all other signs. Choose signs
balancing each class within one and multiply through the rounds
until the number of sign classes is comparable to $D^2$.

For a fixed radius each of the two band boundaries meets at most
$O(D^5)$ products of open chambers by the crossing result of N §2
in dimension six. A product meeting the band but missing both
boundaries lies entirely in it by connectedness. For three
distinct occupied chambers this forces even their preselected
representatives in the original set to have that radius. The
two-circle rule on these representatives gives $O(D^4)$ such
types. Repeated indices cost $O(D^4)$ as well. Merge small
occupied chambers greedily into groups of size at least $n/D^2$,
adding the last remainder to an existing group. Sizes are
comparable and merging cannot increase the support count.
This proves the assertion. The gap to the power required for
a gain in (4) is

$$
 5/2-493/205=39/410.
$$

The result does not supply a partition beating that gap.

The script `experiments/shared.py` checks the exponent margins and
72 finite instances of the grouping estimates. These tests are
separate from the proof.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these arguments at Fahd Afwallah's request. They await external review.
