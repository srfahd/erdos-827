# Distinct circumradii across many distance scales

**Fahd Afwallah · 21 December 2026 · Research note for review**

For planar point sets in general position (no three collinear, no four
concyclic), write $\alpha(P)$ for the largest size of a subset whose
triangles have pairwise distinct circumradii. The least input size
forcing $\alpha(P)\ge k$ is the subject of
[Erdős 827](https://erdosproblemaday.com/problem/827).
The general threshold remains open.

We use S for [shared groups](https://github.com/srfahd/erdos-827/blob/33e52dce4648730ba56428ef3f1f28161f9d606b/shared.md), $\lesssim$ for a bound
allowing a factor $C\log^C(2n)$, and $\ll$ for one allowing just
a constant. Write

$$
 \gamma=212/205,\qquad e=6-\gamma,\qquad
 \beta=43/205,\qquad \lambda=90/205,\qquad
 \sigma=\frac{83}{248}\beta=\frac{3569}{50840}.
$$

For a collection of triangles write $E$ for the sum of the squares
of the counts at each radius.

## 1. Statement

**Theorem.** Let $P$ have $n\ge3$ points in general position and
fix any origin $o$. Let $B_0$ be the maximum number of points in
any annulus $r\le |p-o|\le 2r$ with $r>0$. Put

$$
 L=\min(n/B_0,n^{11/16}).
$$

There is a subset of size $\gg n$ with energy $\lesssim n^e L^{-\sigma}$.
In particular

$$
 \alpha(P)\gtrsim (n^\gamma L^\sigma)^{1/5}.
 \qquad (1)
$$

For example if distances to the origin grow by at least a factor
of two, the exponent in (1) is $(\gamma+11\sigma/16)/5=859/3968$.
No condition on angles or distances to circles is needed.
The [ball growth result](https://github.com/srfahd/erdos-827/blob/33e52dce4648730ba56428ef3f1f28161f9d606b/tubes.md) is not automatic here, as
shown by its §8.

A second example is the target grid from the
[rank experiment](https://github.com/srfahd/erdos-827/blob/33e52dce4648730ba56428ef3f1f28161f9d606b/notes/ranks.md).
For $n=4l^2$, even a single copy of the $l$ by $l$ grid with
coordinates $t_i=\exp(-ni)$, $1\le i\le l$, suffices to give
$\alpha(P)\gtrsim n^{(\gamma+\sigma/2)/5}$ after any sufficiently
small perturbation into general position. In local grid coordinates
a label $(i,j)$ has distance between $0.9 t_h$ and $2 t_h$ from
the corner at zero, with $h=\min(i,j)$. Each annulus meets at
most one such range, containing at most $2l$ labels. Apply (1)
to this copy, allowing any similarity and any other points.

Conversely, on any sequence with $\alpha(P)\le n^{\gamma/5+o(1)}$,
for each fixed $0<\tau\le1/2$ and **every** origin, all but
$O(n^{1-\tau/20})$ points can be covered by at most $n^\tau$
dyadic annuli about that origin. Indeed take all half-open dyadic
annuli containing at least $n^{1-\tau}$ points. If the remaining
number $N$ exceeds $n^{1-\tau/20}$ infinitely often, the remainder
has annulus maximum $\le3n^{1-\tau}$, with the origin itself
irrelevant to the bound. Applying (1) there with
$L\gg n^{19\tau/20}$ contradicts the assumed upper bound since
$19\sigma>\gamma$.

## 2. Energy accounting

We recall two consequences of S. Discarding $O(n^3 z)$ triangles
costs $\lesssim n^e z^\beta$ in their own energy by S (1).
The energy of a union of $J$ disjoint collections is at most
$J$ times the sum of their energies by Cauchy–Schwarz.

Consider records each consisting of an ordered pair of anchor
sets of sizes $O(n/T)$, where $1\le T\le n^{11/16}$. A triangle
is assigned to one record and a designated pivot outside both
sets, its other vertices being taken from the designated sets.
Sets may depend on the entire record. Suppose that there are
$\lesssim T^2$ records and that for each pivot and radius there
are $\lesssim H T$ possible records. Then the assigned energy
satisfies

$$
 E\lesssim n^e H T^{-83/205}.
 \qquad (2)
$$

Indeed use Cauchy–Schwarz over pivots and supported records at
each radius at cost $\lesssim nHT$. For each record take the
union of its two sets as anchors, with all external points as
pivots. By S (6) the sum of squared counts over pivots and radii
is $\lesssim n(n/T)^{e-2}T^{-\lambda}$. As in S §4 pad the anchors
to a common size $\asymp n/T$ with generic points, padding also
the pivots to $\asymp n$ if needed so that they are at least as
numerous. Here $T\le(n/T)^{11/5}$. Multiplication gives (2).

To keep pivots external we may restrict each of three roles to
a different color in a family of $O(\log n)$ three-colorings,
charging a triangle to just one coloring separating its roles
in the specified order. Such a family exists by independent random
colorings and a union bound, since the probability for an ordered
triple in one trial is $1/27$. Intersect the sets in the records
with their assigned colors after forming them, and include the
coloring in the record. These logarithmic factors are allowed.
All counts of discarded triangles will be made before coloring.

## 3. Fitting circles in a sector

By S we may assume $L$ is larger than a sufficiently large
absolute constant. Discard the origin and pass to a fixed positive
fraction of the points in a sector

$$
 x>0,\quad |y|\le\varepsilon x
$$

after a rotation about the origin. Here $\varepsilon>0$ is an
absolute small constant. Retain the original $n,L$ for estimates,
padding back to $n$ when applying S. Write $q_i=x_i^2+y_i^2$
at a point $i$. In each window $r\le x_i\le C r$ for fixed
$C\ge1$ there are $O_C(n/L)$ labels by the annulus assumption.
Order triangle vertices $A,B,C$ by decreasing $x$, discarding
those with either adjacent ratio below a large constant $J$.
This costs $O_J(n^3/L)$ triangles.

Set

$$
 m=L^{83/248},\qquad K=\lceil n/m\rceil .
$$

Among remaining points minimize $w$ such that at least $K$ obey

$$
 |h_i|\le w x_i,\qquad h_i=y_i-a-bx_i-cq_i
 \qquad (3)
$$

for some $F=(a,b,c)$. Remove $K$ such points as a class and
repeat, stopping with fewer than $K$. Existence of a minimizer
follows by finite choice and closedness of the linear space of
evaluations on each fixed list. At each step $0<w\le\varepsilon$
by general position and the zero fit. Indeed the zero set for
an exact fit is a line or a circle if it contains four points.
For every fixed $H>0$ and **every** fit, at this same step
the bound with $Hw$ in place of $w$ holds on only $O_H(K)$
remaining points. Cover the interval $[-Hw,Hw]$ by $O_H(1)$
intervals of radius $w/2$, changing $b$ by their centers.
Each new interval captures fewer than $K$ by minimality.

Ignore triples touching the remainder or repeating a class,
at cost $O(n^2 K)$. Otherwise we will use the earlier removed
class of $A$ and $B$. The point $C$ may have been removed at
any stage.

If the class has extreme abscissae $x_-,x_+$, its fit satisfies

$$
 |a|/x_-,\quad |b|,\quad |c|x_+\ \le 10\varepsilon .
 \qquad (4)
$$

There is a third abscissa separated by ratios at least $J$ from
both extremes, since $K$ exceeds the populations of their two
fixed-factor windows. Use the three rows of
$|a/x_i+b+c q_i/x_i|\le 2\varepsilon$ at the smallest,
intermediate and largest scales. In the indicated variables
the matrix is within $O(J^{-1}+\varepsilon^2)$ of

$$
 \begin{pmatrix}1&1&0\\0&1&0\\0&1&1\end{pmatrix}.
$$

This gives (4). The same argument gives the unique actual fit
$F_*=(a_*,b_*,c_*)$ interpolating each retained triple exactly,
with (4) for $x_-=x_C$, $x_+=x_A$.

## 4. A comparison valid under cancellation

Write

$$
 k(F)=c(1+b^2-4ac)^{-1/2}.
$$

For the actual fit $k_*=k(F_*)$ has absolute value $1/(2R)$ by
completing the square. In particular $c_*\ne0$ by noncollinearity.
For a reference fit, which may have $c=0$, assume

$$
 |a|/x_A,\quad |b|,\quad |c|x_A\le100\varepsilon .
$$

Use its residuals in

$$
 T_A=(h_A-h_C)/x_A,\qquad T_B=(h_B-h_C)/x_B,\qquad T_C=h_C/x_A .
$$

Then

$$
 x_A(k_*-k(F))=T_A-T_B+\mathcal E,\qquad
 |\mathcal E|\le 10^{-3}(|T_A|+|T_B|+|T_C|).
 \qquad (5)
$$

Indeed, in coordinates $(a/x_A,b,c x_A)$ the change from $F$
to $F_*$ is sent to $(T_A,T_B,T_C)$ by the matrix

$$
 \begin{pmatrix}
 0&1-x_C/x_A&(q_A-q_C)/x_A^2\\
 0&1-x_C/x_B&(q_B-q_C)/(x_A x_B)\\
 1&x_C/x_A&q_C/x_A^2
 \end{pmatrix}.
$$

This is within $O(\varepsilon^2+J^{-1})$ of the invertible
matrix with rows $(0,1,1),(0,1,0),(1,0,0)$. Its limiting
inverse has last row $(1,-1,0)$. Throughout the segment
between the fits, the gradient of $x_A k$ in these coordinates
is $(0,0,1)+O(\varepsilon^2)$. Integration gives (5) for
sufficiently small fixed $\varepsilon$ and sufficiently large
fixed $J$. All these choices precede the lower cutoff for $L$.
This comparison is relative to the residuals even when the
original circles have almost equal radii.

## 5. Counting products of ordered blocks

In the next two sections a fine block contains
$s=\lceil n/L\rceil$ labels, except for a possible shorter last
block in each sorted list. One anchor will be restricted to
a specified class. Sorting that class by $x$ gives $O(L/m)$
blocks. The other anchor can use $O(L)$ blocks chosen separately
for each class. We may use logarithmically many such choices.
Since there are at most $m$ classes, this gives $\lesssim L^2$
records.

A fixed multiplicative window for $x$ meets $O(1)$ blocks.
Further, with the other anchor sorted by a nonnegative key $z$,
either constraint

$$
 xz\asymp d\quad\text{or}\quad z/x\asymp d,\qquad d>0,
$$

meets $O(L)$ block pairs for fixed $d$ and fixed comparability
constants. To see this, split the $x$-blocks by their indices
modulo a sufficiently large fixed integer. Within each residue
class the allowed closed $z$ intervals obtained from the two
extremes of each $x$-block are disjoint and ordered, possibly
in reverse. Indeed the intervening full blocks exceed the
window bound for the ratio needed to separate these intervals.
Each interval takes consecutive labels in the $z$ list, so
the total number of block hits is at most the sum of the
list length divided by $s$ and twice the number of intervals.
Ties do not affect this argument.

We will get $O(L)$ supported pairs per fit class, pivot, signed
radius and choice of lists. Thus (2) with $T=L$, $H=m$ gives

$$
 E_{\mathrm{fine}}\lesssim n^e m L^{-83/205}.
 \qquad (6)
$$

## 6. The outer point was removed first

Suppose $A$ was removed before $B$. Use the fit of its class,
which satisfies the hypotheses of (5). Put

$$
 U=|h_B-h_C|/x_B,\qquad V=|h_C|/x_A .
$$

Omit $U\le100w$. For fixed $A,C$ these later $B$ number $O(K)$
by §3 applied to the fit with $a$ replaced by $a+h_C$. Thus
the cost is $O(n^2K)$. Omit also positive $U,V$ within a factor
of 100 of one another. For fixed class and $B,C$ this restricts
$x_A$ to a fixed-factor window, at cost $O(mn^3/L)$ overall.
Since $|h_A|\le wx_A$, we now have by (5)

$$
 |k_*-k(F)|\asymp \max(U,V)/x_A .
$$

Use $C$ as pivot. If $V$ is larger, for fixed $k_*,C$ and
class this puts $x_A$ in a fixed-factor window. Use arbitrary
fine blocks for $B$.

If $U$ is larger, sort all labels by $h$ for this class, breaking
ties arbitrarily. Split in halves recursively for $\lfloor\log_2 m\rfloor$
levels. Omit triples where $B,C$ are in the same terminal part.
This costs $O(n^3/m)$ since for each $A$ there are $O(n^2/m)$
such pairs. At the first split separating them let $v$ be a
fixed dividing value between child lists. We have

$$
 |h_B-h_C|=|h_B-v|+|h_C-v|.
$$

At each level, within each child separately, sort its potential
$B$ labels by $|h_B-v|/x_B$ and, for the other choice, by $x_B$.
Here $v$ is its parent's dividing value. Each choice uses
$O(L+m)=O(L)$ blocks in total at that level. For fixed pivot
$C$ and level the opposite child is determined. According to the
larger summand in the last display, we have

$$
 \frac{|h_B-v|}{x_B x_A}\asymp |k_*-k(F)|
 \quad\text{or}\quad
 x_A x_B\asymp\frac{|h_C-v|}{|k_*-k(F)|}.
$$

Both choices have the required count by §5 with $x=x_A$.

## 7. The middle point was removed first

Now use the class of $B$ when $B$ was removed before $A$.
Change $c$ to

$$
 d_A=c+h_A/q_A=(y_A-a-bx_A)/q_A,\qquad D_A=d_A-c.
$$

This modified fit passes through $A$ and satisfies the hypotheses
of (5) since $|a|\le10\varepsilon x_B$ and $|b|\le10\varepsilon$.
Its residuals are $0,h_B-D_A q_B,h_C-D_A q_C$. Put

$$
 U=|D_A| q_B/x_B,\qquad V=|h_C|/x_B,\qquad k_A=k(a,b,d_A).
$$

Omit positive $U,V$ within a factor of 100 of each other.
For fixed $A,C$ and class, $q_B\asymp |h_C|/|D_A|$ gives a
fixed-factor window for $x_B$. The total cost is $O(mn^3/L)$.

If $\max(U,V)>100w$, then

$$
 |k_*-k_A|\asymp \max(U,V)/x_A .
$$

Indeed in (5) the new $-T_B$ is $(D_A q_B+h_C-h_B-D_A q_C)/x_B$,
with $|h_B|/x_B\le w$ and $q_C/q_B=O(J^{-2})$. The new $T_A,T_C$
are $O(J^{-1}(U+V))$. Use $A$ as pivot. For $U$ larger this
restricts $x_B$ to a fixed-factor window at given pivot, class
and $k_*$. Take arbitrary fine blocks for $C$. For $V$ larger
use $|h_C|$ as sorting key for $C$, since
$|h_C|/x_B\asymp x_A|k_*-k_A|$. This completes the count (6).

**Small residuals.** For $\max(U,V)\le100w$, the same calculation
without a lower bound gives $|k_*-k_A|\le H_0w/x_A$ with an
absolute $H_0$. Fix the class of $B$. For all later labels $A$
with $x_A\ge x_-$ form the closed intervals

$$
 I_A=[k_A-H_0w/x_A,\ k_A+H_0w/x_A].
$$

The same bounds on the modified coefficients hold since
$|a|\le10\varepsilon x_-$.

No value belongs to more than $O(K)$ intervals. Among the
covering labels take $A_0$ with largest $x$. Every covering $A$
satisfies

$$
 |k_A-k_{A_0}|\le2H_0 w/x_A,\qquad
 |d_A-d_{A_0}|\le4H_0 w/x_A.
$$

The second bound uses the derivative of $k$ in the last
coefficient, at least $1/2$ throughout the segment by scaling
with $x_A\le x_{A_0}$ as in (5). Thus all covering labels have
$|y_A-a-bx_A-d_{A_0}q_A|\le 10H_0 w x_A$.
The bound of §3 at removal of the fixed class proves the claim.

Place a median of interval midpoints at a root node. Store there
all intervals containing it, and recurse on those strictly to its
left and those strictly to its right. The depth is $O(\log n)$
and each node stores $O(K)$ intervals. List labels in any order
keeping each node's own stored labels consecutive. Split into
blocks of $K$, except possibly the last. A query value can be
covered only by intervals stored along one descending path,
so only $O(\log n)$ blocks can contribute.

Take $C$ as pivot and use the whole class of $B$ as one anchor
set paired with each of these blocks for $A$. This gives
$O(m^2)$ records before coloring, with $\lesssim m$ hits for
fixed pivot and signed radius over all classes. Thus (2) gives

$$
 E_{\mathrm{coarse}}\lesssim n^e m^{-83/205}.
$$

Passing to absolute radii in both counts costs a factor of at
most two in the support estimates.

## 8. Conclusion

In total the omissions cost $O(n^3(1/m+m/L))=O(n^3/m)$
triangles. By §2 and the two counts, the energy on the sector
is at most

$$
 \lesssim n^e\big(m^{-\beta}+mL^{-83/205}+m^{-83/205}\big)
 \lesssim n^e L^{-\sigma}.
$$

For selection, sample independently at probability
$p=(n^\gamma L^\sigma)^{1/5}/(n\log^C(2n))$ with $C$ sufficiently
large. Pairs of distinct equal-radius triangles on four or five
vertices number $O(n^3)$ or $O(n^4)$ respectively by the
two-circle rule. These and the six-vertex pairs have expected
sample count $O(n^3p^4+n^4p^5+E p^6)=o(np)$ since
$(\gamma+11\sigma/16)/5<1/4$. Deleting one point per conflict
gives (1), adjusting the constant for bounded $n$.

The companion script `experiments/annuli.py` checks the scale
arithmetic and finite examples. The estimates above do not use
these computations.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these arguments at Fahd Afwallah's request. They await external review.
