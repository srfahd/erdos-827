# Can radius ranks replace a Euclidean scale?

**Exploratory calculation.** Outside the submitted results.
Use S for [shared groups](../shared.md) and the notation of
[projection estimates](../tubes.md) §7. Here is a sufficient
condition with no chart assumption. The open part is producing
one good partition.

For each pivot $a$ let $F_a$ be the cumulative distribution function
of the radius of $abc$ on the $\binom{n-1}{2}$ valid pairs. Put
$f(a,b,c)=F_a(R(abc))$, extending by zero on invalid triples.
With $a,b,c$ sampled independently and uniformly and $b'$ sampled
uniformly from the group of $b$, let

$$
 V=\mathbb E|f(a,b,c)-f(a,b',c)|.
$$

Suppose the $m$ groups have sizes comparable to $n/m$ and
$2\le m\le n^{11/16}$. For any $0<u\le1$ the following calculation
gives, up to logarithmic factors,

$$
 E(P)\lesssim n^e\left[(V/u+1/m)^{43/205}
                  +m^{122/205}(u+1/n)\right].
$$

In particular a power improvement would follow if $m$ grows as a
power of $n$ and $V\le m^{-122/205-\eta}$ for fixed $\eta>0$.

Indeed replace both $b,c$ independently by $b',c'$ from their
respective groups. Each replacement preserves uniformity, so the
mean absolute change is at most $2V$ by symmetry. Omit triples with
two points in one group. For each other ordered triple omit it
if fewer than half the replacements have rank within $u$ of its
own. These tests fail on a fraction at most $O(1/m+V/u)$ of
all triples by Markov's inequality. Remove a triangle if any
ordering fails and apply S (1) to what was removed.

Fix $a,R$. Every product of two anchor groups supporting an
undeleted occurrence has at least half its mass in the interval
of ranks $[F_a(R)-u,F_a(R)+u]$ before deletions. The mass of valid
pairs in that interval is at most $2u+O(1/n)$. Indeed the first
atom costs $O(1/n)$ by the two-circle rule and each further atom
is paid for by the length of the interval. Disjoint products each
have mass $\gg1/m^2$, so the number is $O(m^2(u+1/n))$. Applying
the calculation of §7 with S (6) to the retained triangles gives
the stated estimate. One can assume $m$ exceeds a fixed constant
to ensure enough external pivots, using S (1) alone otherwise.
For the proposed improvement take $u=m^{-122/205-\eta/2}$.

The script `experiments/ranks.py` evaluates $V$ using exact rational
squared radii and ranks, including zeros for repeated labels. It
compares contiguous groups of indices against residues modulo $m$.
The singleton partition has zero variation as a consistency check,
but falls outside the range of the estimate.

For $n=64$ the entries are contiguous / interleaved, rounded to
five decimals.

| Example | $m=4$ | $m=8$ | $m=16$ |
|---|---|---|---|
| Parabola | 0.07568 / 0.22793 | 0.04821 / 0.22388 | 0.03179 / 0.21097 |
| Rays | 0.10390 / 0.21902 | 0.07499 / 0.21295 | 0.05240 / 0.19674 |
| Copies | 0.05728 / 0.26331 | 0.05506 / 0.25986 | 0.04929 / 0.25521 |

All 41,664 triples have different radii in the first two examples.
For a control with actual repeated radii the last example uses
four translated copies of the 16-point projection in
[cube.py](../experiments/cube.py). They have 16,744 different
radii together. The ordering by index helps in all three tests.
The variation changes little from four to sixteen contiguous
groups in the last one. This single size gives no asymptotic
evidence of a power gain.

## The elementary sampling bound

Write $D(b,b')$ for the expectation over $a,c$ of the absolute
rank difference. An independent cut testing $f(a,b,c)>t$ for
uniform $a,c$ and uniform $t$ in $[0,1]$ separates $b,b'$ with
probability $D(b,b')$. Each nonconstant cut has boundary in at
most two circles through $a,c$ and the exceptional points
$a,c$. Indeed compare with one radius threshold, using
the two possible circles and the polynomial inequality after
clearing the squared area. Collinear points other than $a,c$
are absent by general position and the polynomial has no other
zero on their line. If $a=c$ the cut is constant. Thus $s$ cuts
give $O(s^2)$ occupied sign classes by the planar arrangement
bound, also counting edges and vertices.

Use successive dyadic prefixes of the same sample up to
$s\asymp\sqrt m$. With positive probability all classes at
every such prefix have $D$-diameter $O(\log n/s)$ by a union
bound over label pairs and prefixes, since a pair survives
together with probability $(1-D(b,b'))^s$. Order the points
recursively to make each class contiguous. Split them in this
order into $m$ blocks of nearly equal size. The fraction in
blocks meeting more than one prefix class is $O(s^2/m)$ by
counting boundaries. For a replacement first separated at
this prefix, use the previous diameter bound, or one for the
first prefix. Summing these costs and the final diameter gives
$V\ll(\log n)/\sqrt m$. The exponent $1/2$ falls short of
$122/205$.

## A failure of the global rank test even on concentrated sets

Here is a proposed obstruction to a simple dichotomy between the
chart test and the rank test. It concerns a single global partition.
Subsets and restrictions on which triples are counted can matter.

For $n=4l^2$, put $\xi=\exp(-n/4)$, $t_i=\exp(-ni)$ for
$1\le i\le l$. Use four copies of the grid $(t_i,t_j)$,
$1\le i,j\le l$. Translate and scale them as follows, with
$\varepsilon=\exp(-n^3)$.

* Put the target grid at the origin with scale $\varepsilon$.
* Put the other three grids at $(1,1),(2,0),(0,2)$ with scale
  $\varepsilon^2$. Call them $A,X,Y$.

We may perturb the points generically by sufficiently small amounts
to achieve general position and even all radii distinct. Each
unwanted equality is a proper polynomial condition, as is seen for
two triangles by varying a vertex belonging to just one. We
describe two properties that persist for all sufficiently small
perturbations.

### Large variation for every partition

For each pivot $a\in A$ and $c\in X$, the ordering of radii on
the target grid strictly separates all rows, even allowing $c$
to vary in $X$. Indeed at the centers and $b=0$, differentiating
the squared circumradius in $b$ gives $(-1,0)$. For instance
with $a=(1,1),c=(2,0)$ the circle center is $(1,0)$, and
$R^2=|b-c|^2/(4\sin^2\angle bac)$ with sine squared stationary
at the right angle. Uniform Taylor expansion therefore gives

$$
 R(abc)^2=1-\varepsilon t_i+O(\varepsilon^2)
$$

when $b$ has indices $(i,j)$. Adjacent $t_i$ are separated by
at least $\exp(-nl)$, much greater than $\varepsilon$.
The same reasoning separates columns for $Y$.

For target labels $b,b'$ at $(i,j),(i',j')$, every intermediate
row paired with every member of $X$ contributes to the rank
difference at $a$ for any $c\in X$. Thus

$$
 \mathbb E_{a,c}|f(a,b,c)-f(a,b',c)|
 \gg (|i-i'|+|j-j'|-2)_+/l,
$$

by also using $Y$. This uses the pivot distribution on the
**whole** set. For any balanced partition into $m\le n^{11/16}$
groups, at least half the target points are in groups containing
at least $l^2/(2m)$ target points. For such a point a uniform
replacement in its group has probability bounded below of being a
target at index distance at least $c l/\sqrt m$, for some small
constant $c>0$. Indeed the number of grid indices any closer is
at most $(2cl/\sqrt m+1)^2$ and the group size is $O(n/m)$.
As $l/\sqrt m$ tends to infinity uniformly,

$$
 V\gg m^{-1/2}.
$$

Hence the required gain past $122/205$ cannot be forced on this
whole set.

### Collapse in bounded projective charts

On any selected subset of any one exact copy, any bounded chart
as in [projection estimates](../tubes.md) puts all but $O(l)$
labels in $O(1)$ balls of radius $O(\xi)$. Indeed translation and
nonzero scaling act invertibly on the four lift coordinates, so
work on the original grid. Each numerator and denominator is a
linear combination of $1,t_i,t_j,t_i^2,t_j^2$. Two distinct
nonzero terms with different exponents have magnitude ratio
in $[\xi,1/\xi]$ on at most $l$ grid points. Fix the index in a
coordinate other than one where the exponents differ and use the
exponential gaps. Outside $O(l)$ exceptions each row of the chart
matrix evaluates to its leading term times $1+O(\xi)$, or is
identically zero. Also make these exclusions across numerator
and denominator terms of different exponents. The ratio at each
selected grid point left is then within $O(\xi)$ of zero or a
coefficient ratio, since outputs are bounded by one. This works
even for a singular matrix provided the denominator is nonzero
at the labels being evaluated.

For fixed $n$, if the conclusion failed with slightly enlarged
constants for arbitrarily small perturbations, pass to a sequence
with fixed selection on that copy. If the selection has at most
$2l$ points the exception allowance suffices. Otherwise its limit
lifts span four dimensions since a nonzero combination of the
four coordinates vanishes at at most $2l$ grid points. This follows
by fixing one index and using the quadratic bound in the other,
choosing an index of positive degree to vary. Normalize the matrix
in local copy coordinates to unit Frobenius norm and take a limit.
Its denominator is not identically zero, as otherwise boundedness
forces every row to vanish on the spanning selection. Apart from
at most $2l$ denominator zeros the images converge to the bounded
images in the preceding calculation, proving the perturbed claim
by contradiction. There are only four copies.

In particular no bounded projective chart on any subset of
size $n^{1-o(1)}$ can satisfy the ball hypothesis with any fixed
positive power. This construction already has all radii distinct
under a generic perturbation. It only obstructs these two methods
when used without a further restriction. For instance the rank
lower bound need not survive restricting the sample to the target
grid and recomputing the ranks there.

### Why splitting the probe families helps

On the product $A$ times the target grid times $X$, fix $a\in A$
and recompute the empirical distribution using just this product.
Group the targets by row and partition $X$ into $l$ groups of
size $l$ in any way. The separation proved above puts every
rank on row $i$ into $((i-1)/l,i/l]$. Replacing either anchor
within its group changes this rank by at most $1/l$. More directly,
a fixed radius at $a$ supports at most $l$ group pairs, since
only one row is possible. Applying S (6) to each group pair
and using Cauchy over the pivot and supported pairs gives energy
at most $n^e l^{-83/205}$ up to logarithmic factors for this
product alone. Indeed the prefactor is $O(nl)$, there are $l^2$
anchor products and the pinned energy on each is at most
$n(n/l)^{e-2}l^{-90/205}$ up to constants and logarithms.
The same argument for $Y$ uses columns. This improvement is
specific to the two products. Triangles supported inside one
of the four grids still account for a constant fraction of
all triples.

For a finite check, the script tests all 1,458 probe triples
from the two choices of probe axis and four unperturbed grids
with $l=3$. It uses $t_i=2^{-ni}$ and $\varepsilon=2^{-3nl}$
to keep the integer sizes modest. This checks strict separation
for these finite parameters only. General position is required
after perturbation in the argument above.
