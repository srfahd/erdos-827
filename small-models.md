# Reducing the fourth-power question to small algebraic models

**Fahd Afwallah · 22 December 2026 · Research proof for review**

Let $n_k$ be the least $n$ such that every set $P$ of $n$ points
in the real plane with no three collinear and no four concyclic
contains $k$ points whose unordered triples have distinct
circumradii. Call such a subset rainbow and a set without one
of size $k$ bad. This concerns [Erdős 827](https://www.erdosproblems.com/827).

**Theorem.** Fix $\epsilon>0$. There exist $\delta,\eta>0$ such
that for all sufficiently large $k$, whenever $P$ is bad and
$n=|P|\ge k^{4-\delta}$, there are a rainbow $S\subseteq P$
and a set $V$ with $S\subseteq V\subseteq P$ satisfying
$$
          |S|\le k^{2/3+\epsilon},\qquad
          |V|\ge(1-k^{-\eta})n.                                \tag{1}
$$
Every point of $V$ is a rational function of boundedly many
points of $S$, using a finite list of maps over $\mathbb Q$ that
depends only on $\epsilon$. In particular $\mathbb Q(V)=\mathbb Q(S)$.

There is also a realization of $V$ by points in general position
with **exactly the same equalities of circumradii**, in which all
coordinates are algebraic integers in a single real number field.
The degree of the field and the logarithmic heights of the
coordinates are at most
$$
                          \exp(k^{2/3+\epsilon}).                \tag{2}
$$
The field is a subfield of $\mathbb R$. Its other embeddings may
be complex. The point count loss applies only to the selection
of $V$. Realization preserves all labels in $V$.

Thus to establish some power saving below four for general sets,
it suffices to do so under (2) for any one fixed $\epsilon>0$.
Indeed a bound $|V|\le Ck^{4-\xi}$ under (2) would give
$n_k\ll k^{4-\min(\xi,\delta)}$ by (1). We have no such bound
yet. Even a power saving would leave the sharp growth open.

## 1. Sampling from arbitrary sizes

Choose $0<e<\min(1/1000,\epsilon/16)$ and use the theorem of
[sample-trees.md](sample-trees.md) with $e$ as its accuracy
parameter. Denote its two other exponents by $\delta_0,\eta_0$.
Take $0<\delta<1/100$ small enough that
$(4-\delta)(1/4+\delta_0)>1$. Put
$$
       N=\min(n,k^4),\qquad m=\lceil N^{1/6+e}\rceil.
$$
Every $N$-point subset $H$ satisfies the hypothesis of that theorem,
since it is bad and $k<N^{1/4+\delta_0}$.


Call a label reached from a set if it is in that set or if one
of the rational maps in the theorem takes an allowed input from
that set to the label's point. In each $H$, a uniformly random
$m$-subset reaches all of the fixed good set $V_H$ of that proof
except with probability at most
$$
                 N^{-2}+O_e(N^{-e/2}\log N).
$$
Indeed, in [§5 of the proof](sample-trees.md#5-sampling-the-leaves)
the union of the samples misses a successful description for some
good label with probability at most $N^{-2}$, by repetition.
Its expected size is $O_e(N^{1/6+e/2}\log N)$.
When the union fits in $m$ positions, pad it uniformly up to $m$.
On oversize take a fresh uniform sample. The output is uniform by
permutation symmetry of the sampling procedure, which uses no
geometric tests to choose the union or to pad it. The estimate
follows by Markov's inequality.

Choose $H$ uniformly, then a uniform $m$-set $S$ in $H$, then a
uniform label $x$ of $H\setminus S$. Since
$|H\setminus V_H|\le N^{1-\eta_0}$, the probability of failing
to reach $x$ is $O_e(N^{-c})$ for some $c>0$. Reachability uses
only the pair $(S,x)$, whose distribution is uniform over all
such pairs in $P$. The expected fraction of $P$ missed by a
uniform $S$ is therefore $O_e(k^{-c'})$ for some $c'>0$.

This sample is also rainbow with probability tending to one.
Indeed [the list bound](incidences.md) gives
$\sum_R m_R^2\le n^{169/34+o(1)}$ for the counts of triangles at
each radius in $P$. Apply it to the $j$ most frequent radii,
giving the square of the $j$-th multiplicity at most
$n^{169/34+o(1)}/j$, and sum. There are $O(n^3)$ conflicting
pairs on four points and $O(n^4)$ on five points, since
a side and radius allow at most two triangles. Thus the
expected number of conflicts in $S$ is
$$
          O((m^4+m^5)/n)+ m^6 n^{-35/34+o(1)}=o(1),
$$
using $m\le 2k^{2/3+4e}$ and $n\ge k^{3.99}$.
By Markov's inequality we can choose a rainbow sample satisfying
(1) with $V$ the set of all reached points and $\eta=c'/2$.
Include the identity in the list of maps.

## 2. A small real zero

Here is a quantitative lemma for the growing number of parameters.
Let $A,l$ be positive integers. Let $f$ be a polynomial of degree
at most $A$ with integer coefficients of absolute value at most
$2^H$, $H\ge1$. Suppose $f$ is nonnegative on $\mathbb R^l$ and
has a real zero.
Then it has a zero $x$ in a single real number field $K$ with
$$
           [K:\mathbb Q]\le(2A+1)^l.
$$
There is a positive integer $q$ such that $qx_i$ are algebraic
integers and, uniformly over embeddings of $K$,
$$
      \log\max(2,q,|\sigma(qx_i)|)
                   \le(1+H)(A+l+2)^{O(l)}.                    \tag{3}
$$

**Proof.** Put $b=2A+1$. For $t>0$ take a global minimizer $x(t)$ of
$$
                         f(X)+t\sum_i X_i^{b+1}.
$$
The polynomial tends to infinity at infinity. Comparison with
one fixed zero of $f$ and nonnegativity bound the sum of the
even powers uniformly and give $f(x(t))=O(t)$. Take a subsequence
as $t\downarrow0$ with limit $x$, a zero of $f$.

Let $\lambda\in\mathbb Z^l$ and $Z=\lambda\cdot x(t)$. Make a
column of the $R=b^l$ monomials with each exponent below $b$,
evaluated at $x(t)$. To multiply each by $Z$, expand the linear
form and repeatedly substitute at the first overflowing index
$$
                X_i^b=-\frac{\partial_i f(X)}{(b+1)t}.
$$
This is valid at every minimizer by the critical equations. Each
substitution strictly lowers total monomial degree, initially at
most $L=l(b-1)+1$. With $Q=((b+1)t)^L$, multiplication by $QZ$
on this column is therefore represented by an integer polynomial
matrix $M_\lambda(t)$ of degree at most $L$ in $t$, one row per
starting monomial. Only equality after evaluation is needed.

For clarity, the sum of absolute coefficients of each matrix
entry is at most
$$
        (1+\|\lambda\|_1)
        \big(b+1+A(A+1)^l 2^H\big)^L.
$$
At each of $L$ stages a reduced term gets multiplied by $(b+1)t$
if it no longer needs a substitution. Otherwise the replacement
costs at most the coefficient sum of a partial derivative.

The polynomial
$$
            D_\lambda(t,Z)=\det(QZ I-M_\lambda(t))
$$
is nonzero since its leading coefficient in $Z$ is $Q^R$.
It vanishes at every $(t,\lambda\cdot x(t))$, because the column
contains the constant one. Divide by the largest common power
of $t$ and set $t=0$. This gives a nonzero integer polynomial of
degree at most $R$ vanishing at $\lambda\cdot x$ by continuity.
In particular each coordinate is algebraic. The field generated
by all coordinates has degree at most $R$ as well. Choose
$\lambda$ separating its embeddings, possible by avoiding
finitely many proper linear equations on $\mathbb Z^l$. The
corresponding linear combination has at least as many conjugates
as the degree of the field.

For a coordinate form, the determinant expansion and the coefficient
sum bound give bit lengths at most
$$
 O\big(R(\log(2R)+L(H+(l+1)\log(A+2)))\big)
           \le (1+H)(A+l+2)^{O(l)}.
$$
The elementary polynomial root bound controls the logarithms
of all conjugate magnitudes by the same estimate from above.
Multiplication by the leading coefficient makes a root integral,
by substitution in its polynomial. Take the product of the
absolute leading coefficients for all coordinates as $q$.
This proves (3).

## 3. Realizing the labels simultaneously

For each label of $V$ choose one witnessing rational function
and its ordered inputs. Regard the $2m$ coordinates of $S$ as
variables. Evaluate every chosen formula at these variables and
require the denominators to be nonzero. On the resulting labels
require pairwise squared distances, triple area determinants and
the four-point circle determinants with rows $(1,X,Y,X^2+Y^2)$
to be nonzero. For each pair of triangles $T,T'$ let $B_T$ be
the product of squared side lengths and $A_T$ the signed doubled
area. Require
$$
                     B_T A_{T'}^2-B_{T'} A_T^2
$$
to vanish exactly when the original radii agree, since
$4R_T^2=B_T/A_T^2$.

Clear denominators in all tests. All individual polynomials have
integer coefficients, degree and coefficient sum bounded in terms
of $\epsilon$ alone. Indeed each test uses boundedly many maps
from a fixed finite list. Write $F_j$ for the equations and $G$
for the product of all expressions required to be nonzero.
Apply §2 to
$$
                   f=\sum_j F_j^2+(zG-1)^2
$$
with one extra real variable $z$. The original sample supplies a
zero with $z=1/G$. The number of tests is $O(n^6)$, so both $A$
and $H$ can be taken polynomial in $n$ by submultiplicativity of
the coefficient sum. With $l=2m+1$ both the field degree and the
right side of (3) are at most $\exp(O_\epsilon(m\log n))$.

At this new zero write each output coordinate as $U_i/W_i$ with
$U_i,W_i$ algebraic integers in $K$, $W_i\ne0$, by multiplying
the numerator and denominator by the same bounded power of $q$
after clearing constant denominators. All logarithms of conjugate
magnitudes are bounded above by $\exp(O_\epsilon(m\log n))$ by
(3), with zero allowed throughout for numerators. Dilate the
configuration by the same positive integer
$$
                     \prod_i |N_{K/\mathbb Q}(W_i)|.
$$
Each coordinate is now integral since $N(W_i)/W_i$ is a product
of the other conjugates. For every embedding the scaled
coordinate is a product, up to sign, of a numerator and at most
$2n[K:\mathbb Q]$ conjugate denominator factors. Its absolute
logarithmic height, the average of $\log\max(1,|\sigma u|)$ over
embeddings, is at most $\exp(O_\epsilon(m\log n))$.
The common dilation preserves general position and the full
equality relation. Finally $n=O(k^5)$ by the
[elementary deletion bound](reconstruction.md#1-two-circles-through-a-point).
Thus $m\log n=o(k^{2/3+\epsilon})$, giving (2).

The field and height bounds grow too quickly for a direct use
of the [bounded-degree divisor estimate](number-field-angles.md).
No bounded doubling assumption on distances follows from (2) here.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments under Fahd Afwallah's direction. They await external review.
