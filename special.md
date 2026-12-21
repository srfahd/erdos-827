# Three integer evaluations for distinct circumradii

**Fahd Afwallah · 21 December 2026 · Research note for review**

Let $\alpha(P)$ be the largest size of a subset of a planar point
set whose triangles have pairwise distinct circumradii. General
position means no three collinear and no four concyclic. The
least size guaranteeing $\alpha(P)\ge k$ in general position is
[Erdős 827](https://erdosproblemaday.com/problem/827).
The general threshold remains open.

## 1. Statement

Index $n=4^d$ labels by two binary words $a,b$ of length $d$ and
put

$$
 P_{a,b}(t)=
 \left(\sum_{j=0}^{d-1}a_j t^j,\ \sum_{j=0}^{d-1} b_j t^j\right).
$$

**Theorem.** For all sufficiently large $d$, take any real
$0<r\le d^{-12}$. Move each $P_{a,b}(r)$ by at most $r^{10d}$
in any way that gives general position. The resulting set
$P$ satisfies

$$
 \alpha(P)\ge n^{1/2-o(1)} .
$$

The loss is uniform in $r$ and the perturbations. In this class
it suffices to have $k^{2+o(1)}$ points to force a subset of size
$k$. We do not assert sharpness within the class.

The steps on the two axes have identical weights. We allow
perturbations producing exact equalities among radii, even
though a generic perturbation would eliminate them.
The proof also works for some larger values of $r$ under a
separate finite polynomial test in §2.

An obstruction to direct transfer to one integer grid is that
it has many parallelograms, each forcing an equal-radius pair.
Two different evaluations distinguish genuine digit relations
from carries. A third evaluates the translation multiplicities
of the triangle shapes. Sampling by a random affine image of
a Sidon set handles the remaining digit relations.

## 2. Transfer of equalities

For a triangle $T$ on three labels let $A_T(t)$ be the signed
doubled area of its evaluated vertices, and $B_T(t)$ the product
of their three squared side lengths. Thus $4R_T^2=B_T/A_T^2$
when the area is nonzero. Consider integer polynomials

$$
 F_{T,U}=B_T A_U^2-B_U A_T^2
$$

of degree at most $10(d-1)$, for distinct unordered triples $T,U$.
Their coefficient $\ell^1$ norms are $O(d^{10})$ by
submultiplicativity and the coordinate formula.

When $0<r\le d^{-12}$, any nonzero such polynomial has
$|F_{T,U}(r)|\ge r^{10(d-1)}/2$ for large $d$. Factor out the
lowest power, use integrality of its coefficient and bound the
remaining tail by $O(d^{10}r)$. On the bounded domain in use,
the defining expression in the vertex coordinates is Lipschitz
with an absolute constant. Thus a tie of circumradii after
perturbation forces the polynomial to vanish identically, since
$r^{10d}=o(r^{10(d-1)})$.

More generally, for any real $r$ with pairwise distinct evaluated
points, this implication holds for all sufficiently small
perturbations if **every** $F_{T,U}$ nonzero as a polynomial is
nonzero at $r$. This uses continuity and finiteness. For example
every transcendental $r$ satisfies the condition. The rest of the
proof uses only the implication.

The three evaluations we use are $2,-2,3$. At both $2,-2$ the
labels give, up to translation, the full integer square of side
length $l=2^d$ in number of points. Indeed complement the odd
bits for the negative base. At $3$ the labels give the Cartesian
square of a set of $l$ integers in $[0,3^d]$.

Exclude triples collinear at any of the three evaluations.
There are $O(n^2\log n)$ such triples. Each line in each grid
contains at most $l=\sqrt n$ points. By the
Szemerédi–Trotter bound, the number of lines containing at
least $j\ge2$ of the points is $O(n^2/j^3+n/j)$. Sum dyadically
with weight $O(j^3)$. Any tie between two remaining triples
gives a genuine equal-radius pair at **all three** evaluations.

## 3. Ties on four labels

Regard the labels also as vectors of $2d$ bits over $\mathbb F_2$.
For remaining triples with a tie on four distinct labels
$A,B,C,D$, take $A,B$ to be the common pair. At either evaluation
$2,-2$, two circles of the same radius through $A,B$ coincide or
are exchanged by the half-turn about $(A+B)/2$. Here and below
the same letters denote evaluated points. Thus at this evaluation
one of the following holds.

* $A,B,C,D$ are concyclic.
* $A,B,C,A+B-D$ are four **distinct** concyclic points.
* $A+B=C+D$.

The image $A+B-D$ cannot be $A$ or $B$ by distinctness.
For either of the first two alternatives, the four points lie
in a translated grid of side length $O(l)$, and the original
ordered tuple is recovered from the ordered concyclic tuple.
By [Ghosal, Goenka and Keevash, Theorem 1.3](https://arxiv.org/pdf/2509.06935#page=3)
there are $O(l^5)=O(n^{5/2})$ possibilities in total, allowing
both evaluations and the bounded number of orders.

If the third alternative holds at both evaluations, then the
sums agree digit by digit over the integers. Indeed, in each
coordinate of $A+B-C-D$, adding and subtracting the equalities
gives separate evaluations at $4$ of the even and odd coefficient
lists, both zero. The coefficients have absolute values at most
two, so reduction modulo four followed by division proves the
claim. In particular these four labels have zero sum over
$\mathbb F_2$.

We have thus covered every four-label tie by the binary
zero-sum condition or by a list of $O(n^{5/2})$ four-sets.

## 4. Ties on five and six labels

At the evaluation $3$ record an ordered triangle shape by
the pair of displacement vectors from its first vertex to
the other two. For any one radius the number of such shapes
is $n^{o(1)}$. Here is the integer argument, adapting
[the arithmetic estimate](https://github.com/srfahd/erdos-827/blob/3ffe8a487ee2a21e1f0064e2f65d114a05d88fa6/arithmetic.md) §6 without assuming
general position of this evaluation.

Fix a realized value $4R^2=A/B$ in lowest terms with $A,B$
positive. Both are polynomially bounded in $n$ by the area
formula. For each squared side length $s$ the sine rule gives
$A/B=s(1+x^2)$ where $x$ is the cotangent at the opposite
vertex, rational by the dot and determinant formula. Hence

$$
 (2Bs-A)^2+(2Bsx)^2=A^2 .
$$

The second quantity squared on the left has rational square
root and is integral, so $2Bsx$ is an integer. The number of
integer representations as a sum of two squares of any positive
integer $m$ is at most four times its divisor count, which is
$m^{o(1)}$ as $m$ grows. Thus at most $n^{o(1)}$ different $s$
occur. Applying the same estimate to each $s$ bounds the number
of displacement vectors by $n^{o(1)}$, as claimed.

A five-label tie may be ordered with its shared label first
in both triples. Its first triple has $O(n^3)$ choices. The
shape of its partner then determines that partner. This gives
at most $n^{3+o(1)}$ five-sets.

For each shape $S$ let $w_S$ count ordered triangles of that
shape. By Cauchy–Schwarz over shapes of each radius, the number
of six-sets supporting a tie is bounded by

$$
 n^{o(1)}\sum_S w_S^2
 \le n^{o(1)} 10^{2d}=n^{\log_2 10+o(1)}.
$$

Indeed at base $3$ the digits of a difference in
$\{-1,0,1\}$ are unique, by reduction modulo three.
For one digit of one axis the eight possible ordered triples
of bits give six different nonconstant difference patterns
of multiplicity one, and one constant pattern of multiplicity
two. The sum of squared pattern counts is $6+4=10$.
The $2d$ bits are independent for the count with arbitrary
labels, an upper bound even after deleting degeneracies.

## 5. Sampling without binary parallelograms

Put $q=2^d=\sqrt n$. The additive group of
$\mathbb F_q\times\mathbb F_q$ is the binary vector space of
the labels. Its subset

$$
 S=\{(x,x^3):x\in\mathbb F_q\}
$$

has no four distinct elements summing to zero. Indeed the
sum of two distinct elements specifies $x+y\ne0$ and $x^3+y^3$,
hence $xy$ by the expansion of $(x+y)^3$ in characteristic
two. The unordered pair of roots is then determined. This
is the classical Sidon construction in this group.

Take a uniform invertible affine image of $S$ over $\mathbb F_2$.
A fixed set of $j$ distinct labels, $3\le j\le6$, is contained
in the image with probability $O(n^{-j/2})$, and with probability
zero if it contains a binary zero-sum four-set.

For the probability estimate, an affinely independent ordered
$j$-tuple is uniformly distributed under the inverse map among
$\asymp n^j$ ordered affinely independent tuples, of which at
most $q^j$ lie in $S$. This uses extension of a basis and the
constant size of $j$. For affine dependence in characteristic
two some nonempty even subset sums to zero. Distinctness and
the four-set exclusion leave only $j=6$ with all six summing
to zero. Any five are independent in the affine sense. Their
images determine the sixth. There are $O(q^4)$ admissible ordered
sextuples in $S$, since the first four specify the sum of the
other two, determining them up to order. The probability is
therefore $O(q^4/n^5)=O(n^{-3})$.

Independently thin the image with retention probability $p$.
The expected size is $p\sqrt n$. Count as forbidden the collinear
triples from §2 and the supports of all ties between remaining
triples. By §§2–4 the expected forbidden count is bounded by

$$
 C\sqrt n\left(p^3\log n+p^4+n^{o(1)}p^5
         +n^{\log_2 10-7/2+o(1)}p^6\right).
$$

Since $\log_2 10<7/2$, for every fixed $0<\epsilon<1/2$
we may take $p=n^{-\epsilon}$ and obtain $o(p\sqrt n)$.
Delete one point for each remaining forbidden set. Some outcome
retains at least $p\sqrt n/2$ labels and is rainbow in the
original perturbed configuration. This proves the theorem.

The proof also gives the same conclusion for an arbitrary
positive-density subset of the labels, since the expected
initial size drops by only a constant factor. The counts
use the special digit parametrization. There is no reduction
here of arbitrary point sets to this family.

The script `experiments/special.py` checks the three
evaluations and small cases of the sampling argument.
It is independent of the asymptotic proof.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. They await external review.
