# A simultaneous obstruction from four digit grids

The three tests here are the global variation test of
[rank partitions](ranks.md), the chart ball bound of
[projection estimates](../tubes.md) and the annulus bound of
[distance scales](../annuli.md). We give examples where none
yields a power saving in its stated form. The last two tests
fail even after restriction to any subset of size $n^{1-o(1)}$.
This includes the balanced two-anchor variation criterion of
[joint partitions](../joint.md) §4. The variation assertion uses the entire sample and one common
partition. These examples can have all radii distinct.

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
