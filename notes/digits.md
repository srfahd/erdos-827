# A simultaneous obstruction from four digit grids

The three tests here are the global variation test of
[rank partitions](ranks.md), the chart ball bound of
[projection estimates](../tubes.md) and the annulus bound of
[distance scales](../annuli.md). We give examples where none
yields a power saving in its stated form. The last two tests
fail even after restriction to any subset of size $n^{1-o(1)}$.
For the variation test, including the balanced criterion of
[joint partitions](../joint.md) §4, the assertion is only on
the entire sample with one common partition. These examples can have all radii distinct.

Put $l=2^d$, $n=4l^2$, $r=\exp(-n)$ and $\varepsilon=\exp(-n^3)$.
Take the product grid of two binary digit sets

$$
 U=\left\{\sum_{i=1}^d u_i r^{(d+1)i}:u_i\in\{0,1\}\right\},\qquad
 W=\left\{\sum_{j=1}^d v_j r^j:v_j\in\{0,1\}\right\}.
$$

Use the target $T=\varepsilon(U\times W)$ and three other copies
$A,X,Y$ translated to $(1,1),(2,0),(0,2)$ respectively with scale
$\varepsilon^2$. The following properties hold for all sufficiently
small perturbations in general position, for each sufficiently large
$d$. A generic perturbation makes all radii distinct as well, since
each unwanted equality excludes a proper algebraic set, by varying
a vertex belonging to just one of the triangles.

## Variation and annuli

Number the values of each axis in decreasing order. For $b\in T$
with coordinates $\varepsilon(U_i,W_j)$, $a\in A$ and $c\in X$,
the unperturbed squared radius is uniformly

$$
 R(abc)^2=1-\varepsilon U_i+O(\varepsilon^2).
$$

Indeed $R^2=|b-c|^2/(4\sin^2\angle bac)$ and the squared sine is
stationary at the right angle of the limiting triangle. For $c\in Y$
the same formula uses $W_j$. Axis gaps are at least
$r^{d(d+1)}/2\gg\varepsilon$, by the first differing digit.
Thus the strict separations between rows for $X$ and between columns
for $Y$ persist, even allowing the probe $c$ to vary within its copy.

Let $f(a,b,c)$ be the empirical rank at pivot $a$ on all valid pairs,
extended by zero on invalid triples. For two target labels $b,b'$
the uniform mean over $a,c$ satisfies

$$
 \mathbb E_{a,c}|f(a,b,c)-f(a,b',c)|
 \gg (|i-i'|+|j-j'|-2)_+/l .
$$

Indeed each intermediate row contributes all its $l$ labels paired
with all $l^2$ probes from $X$ for every $a\in A,c\in X$.
Columns contribute with $Y$ instead. For any partition into $m$
groups of size $O(n/m)$ at least half the target labels are in
groups with at least $l^2/(2m)$ targets. For each of these labels,
a uniform replacement from the group has probability bounded below
of being a target at index distance at least $c_0l/\sqrt m$,
for a sufficiently small constant $c_0>0$. Indeed at most
$(2c_0l/\sqrt m+1)^2$ indices are closer. Thus whenever $m=o(n)$,
the mean replacement variation over the entire sample satisfies
$V\gg m^{-1/2}$.

From any label, distances to all other labels lie in $O(d)$
factor-two windows, by the first differing digits within a copy
and the separations between copies. This persists under sufficiently
small perturbations. Given any origin $o$ and any subset, choose a
nearest label $p$ in that subset. For all its labels $b$,

$$
 \tfrac12\max(|p-o|,|b-p|)\le |b-o|\le2\max(|p-o|,|b-p|).
$$

So the positive distances occupy $O(d)$ dyadic annuli uniformly.
In particular $N$ labels with $N\ge2$ have annulus maximum
$\gg N/\log n$.

## Bounded projective charts

We prove that on any selection, every chart of the lifts
$(1,x,y,x^2+y^2)^T$ with output in the unit ball puts all but $O(l)$
labels in $O(d^{12})$ balls of radius $O(r^{1/4})$. This prevents
a ball bound with any fixed positive power on $n^{1-o(1)}$ labels,
even allowing subpolynomial losses, by taking the smallest radius
in the bound. Indeed on a selection of $N=n^{1-o(1)}$ labels
some ball of radius $N^{-43/100}$ then has mass $\gg d^{-12}$,
exceeding $n^{o(1)}N^{-43\tau/100}$ for every fixed $\tau>0$.
Translation and scaling act by invertible matrices
on the lift, so first consider the exact grid $U\times W$.

A single matrix row evaluates to
$F(x,y)=a+b x+c y+h(x^2+y^2)$. We claim that the grid splits
into $O(d^3)$ pieces on each of which $F$ is either zero throughout
or a fixed nonzero value times $1+O(r^{1/4})$. No uniform bound on
the coefficients is needed.

First split each axis into $O(d)$ sets with fixed digit prefix and
free remaining digits. On each, the corresponding partial derivative
is constant or within relative error $O(r)$ of a nonzero constant.
Indeed for a nonconstant derivative choose a leaf closest to its
root. Use that singleton and the sibling subtrees along its path.
In a sibling subtree entered at a digit of weight $w$, every leaf
has distance at least $(1-O(r))w/2$ from the root, by nearest choice
and separation from the chosen leaf. The diameter there is $O(rw)$.

Fix a resulting rectangle. Ignore axes that are singleton or have
identically zero derivative. Within either remaining axis, a first
difference at a digit of weight $w$ contributes in absolute value
$(1+O(r))D w$ to the change of $F$, where $D>0$ is a fixed derivative
magnitude for that axis on the rectangle. This follows by the mean
value theorem, since the derivative is affine on the interval between
the extremes. Call $D w$ the size of the digit. Order all active
digits by decreasing size. At most one pair has size ratio in
$[r^{1/4},r^{-1/4}]$. Within each axis the gaps preclude this, and
between axes the integers $(d+1)i-j$ are distinct. If present,
combine this adjacent pair into one step.

Read digits in this order as a tree on the rectangle. At an ordinary
step of size $L$ the two child images under $F$ are separated by
at least $L/2$, and each has diameter $O(r^{1/4}L)$. Indeed changes
in all smaller digits are bounded by the geometric tails in the
two axes. At most one child can contain a value of absolute size
below $L/8$. Stop at each other child, where the claim follows
from the diameter estimate. Continue in the possible small child.
At the combined step continue in all four children. This happens
at most once, so at most four paths are active at each depth.
At the bottom $F$ is constant. Thus $O(d)$ pieces suffice in
the rectangle, proving the claim.

Refine the four row partitions simultaneously. On each of the
$O(d^{12})$ pieces with selected labels and nonzero denominator,
the three quotients differ from their values at any selected
representative by $O(r^{1/4})$, since they are bounded by one.
This argument permits singular matrices.

Finally fix $n$. If the chart conclusion failed with slightly
enlarged constants for arbitrarily small perturbations, pass to
a sequence with fixed selection in each copy. Within each copy with
more than $2l$ selected labels, normalize the chart matrix in local
copy coordinates to Frobenius norm one and take a converging
subsequence. A nonzero row vanishes on at most $2l$ exact grid
labels, by fixing one axis and using degree at most two in the
other, chosen with positive degree, or by constancy. Hence the
limiting denominator row is nonzero, since otherwise boundedness
forces all rows to vanish on the selection. Off at most $2l$
denominator zeros the images converge to the bounded limit images
already covered. Smaller selections can be discarded within the
exception allowance. Summing over the four copies proves the
perturbed claim.

## The separated cluster condition also fails here

Consider any subset of size $n^{1-o(1)}$ after a similarity to
diameter at most one. Inside some copy it uses $n^{1-o(1)}$ labels.
Let $c>0$ be the resulting scale factor on that local grid.
At depth $j$ in the $W$ digits, distinct prefixes are separated by
at least $c r^j/3$, and each prefix has diameter $O(c r^{j+1})$
for $j<d$. The first $U$ weight is $r^{d+1}$. These facts persist
under the allowed sufficiently small perturbations.

For any fixed small $b>0$, depth $\lfloor b d\rfloor$ must have
multiple occupied prefixes, by the bound $l^2/2^{\lfloor b d\rfloor}$
on each. Hence $c\le r^{-o(d)}$ from the diameter bound.
Suppose the hypotheses of [separated clusters](../gaps.md) held
with fixed $0<a<1/100$. There must be at least $n^{a-o(1)}$
clusters meeting this copy, by their size bound. At depth
$j=\lfloor a d\rfloor$ there are only $2^j\le n^{a/2}$
prefixes, so the intercluster separation satisfies
$\rho\ll c r^{j+1}$. Consequently
$$
 \rho^D/c\ll_D c^{D-1}r^{D(j+1)}=o(r^{3ad}).
$$
Each cluster can therefore meet only one prefix at depth
$\lfloor3ad\rfloor$ within the copy. Together they contain at most
$n^{1-a/2+o(1)}$ labels there, a contradiction.

## A fifth test that succeeds on these examples

The failure of all four preceding criteria does not make this
construction close to extremal. We show a power gain even for
perturbations that introduce many exact equalities, provided
general position and the following two conditions hold on one copy.
The result is stated for arbitrary sets satisfying these conditions.

Work in local coordinates after a similarity on $N$ labels.
Let $2\le m\le N^{11/16}$ be an integer and $0<s<1/100$.

* The ordinates belong to $[0,1]$ and every interval of length
  $s$ contains $O(N/m)$ labels.
* Labels have binary words of a common length $d=N^{o(1)}$.
  Each word occurs $O(N/m)$ times. At the first position $k$
  where two words differ, suppose
  $x_i-x_j=(b_{ik}-b_{jk})D_k+O(s^3D_k)$, where $b_{ik}$ is
  digit $k$ of label $i$, and $0<D_k\le s^3$ is common to
  the whole level. For any two labels agreeing through position
  $k$, suppose $|x_i-x_j|=O(s^3 D_k)$.

When $m$ grows as a fixed power of $N$, we have
$$
 E\le N^{1018/205+o(1)}m^{-43/205},\qquad
 \alpha\ge (N^{212/205}m^{43/205})^{1/5}N^{-o(1)} .
$$
Here $E$ is the energy and $\alpha$ the largest subset with all
circumradii distinct on those $N$ labels. The constants in the
hypotheses are uniform. In particular $s=o(1)$ by covering
$[0,1]$.

Discard triangles with two ordinates within $s$ or two words
equal. This costs $O(N^3/m)$ triangles, so their energy obeys the
bound by [shared groups](../shared.md) (1). At the first position
$k$ where the three words are not identical, designate the point
$A$ with the odd digit as pivot, and write $B,C$ for the others.
Then the absolute doubled area is
$$
 D_k |y_B-y_C|(1+O(s^2)).
$$
Indeed expand the determinant relative to $C$. Its main term
comes from $x_A-x_C$, and the absolute error is $O(s^3D_k)$.
Each side length equals its absolute ordinate difference times
$1+O(s^4)$. Thus
$$
 |y_A-y_B|\,|y_A-y_C|=2R D_k(1+O(s^2)).
$$

Partition the labels in order of ordinate into blocks of
$\lceil N/m\rceil$ with a possible shorter last block.
For each fixed $A,R,k$, there are only $O(m)$ supported block
pairs. To verify this, work separately on the two signs of
each difference, splitting blocks at $y_A$ for this count.
The product condition puts the ordinate pair within vertical
distance $O(s)$ of the monotone graph
$|y_A-y_C|=2R D_k/|y_A-y_B|$ on that side. In fact the distance
is only $O(s^2)$ as the second factor is bounded. The intervals
spanned by the blocks, enlarged at either end by $O(s)$, have
bounded overlap. Indeed all intervening full blocks in an overlap
lie in an interval of length $O(s)$, so there are $O(1)$ of them.
Color each list into boundedly many families of disjoint intervals.
By monotonicity each pair of families contributes $O(m)$ products.
There are only $d=N^{o(1)}$ possible levels. Applying
[many distance scales](../annuli.md) (2) to all ordered block
pairs gives $N^{1018/205+o(1)}m^{-83/205}$ for the retained energy.
Use the colorings in §2 there to keep pivots external to anchor
blocks at logarithmic cost.
Combine the two bounds and use the sampling argument there, noting
$(212/205+(11/16)(43/205))/5<1/4$.

Apply this on one copy of the digit grid, after undoing its
translation and scale and translating the ordinates into $[0,1]$.
Take $N=l^2$, $s=r^{d/3}$, $m=2^{\lfloor d/3\rfloor}$ and
$D_k=r^{(d+1)k}$. An interval of length $s$ meets only a bounded
number of depth $\lfloor d/3\rfloor$ prefixes in $W$ by their
separation. The tail after any $U$ digit is $O(r^{d+1}D_k)$.
All bounds persist for perturbations sufficiently small compared
with $s^3D_d$ in the local coordinates. Thus even allowing arbitrary
such perturbations in general position, the full configuration
has $\alpha\ge n^{(212/205+43/(6\cdot205))/5-o(1)}$.

One can instead use weights $r^{(3d+1)k}$ on the horizontal
axis. All the preceding obstruction estimates still hold.
The integers $(3d+1)i-j$ are still distinct, and the altered
minimum gap is at least $r^{(3d+1)d}/2\gg\varepsilon$.
Now take $s=r^d/4$, $m=l$ and $D_k=r^{(3d+1)k}$ in the last
test. The vertical spacing is at least $r^d/2$ before perturbation,
and $D_1=r^{3d+1}\le s^3$ for large $n$. This gives
$\alpha\ge n^{467/2050-o(1)}$ for the variant.
[The exact check](../experiments/digits.py) uses $d=3$,
$r=1/128$ and small integer perturbations after scaling.
It verifies general position of 64 points and the squared product
estimate for the 18,816 retained triples.

This uses the special ordering of the two digit axes. Comparable
horizontal and vertical steps are not covered by this argument.
