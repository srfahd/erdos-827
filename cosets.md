# Three disjoint bases and multiplicative groups of radii

**Fahd Afwallah · 22 December 2026 · Research proof for review**

Let $P$ be $n\ge3$ points in the real Euclidean plane with no three
collinear and no four concyclic. For an unordered base $e=\{a,b\}$
and a pivot $x\notin e$, let $R_x(e)$ be the circumradius of $xab$.
For each base choose an arbitrary coset $g_e\Gamma_e$ of a subgroup
of the positive reals of multiplicative rank at most $r$. The group
and shift may change with the base. Let
$$
 t_x=\#\{e\subset P\setminus\{x\}:R_x(e)\in g_e\Gamma_e\}.
$$
Here and below bases have two elements.

**Theorem 1.** There is an absolute constant $C$ such that
$$
 \sum_{x\in P} t_x^3\le e^{C(1+r)}n^6,\qquad
 \sum_{x\in P} t_x\le e^{C(1+r)}n^{8/3}.                       \tag{1}
$$
In particular, a common group of rank $o(\log n)$, translated
by a different factor at every base if desired, captures at most
$n^{8/3+o(1)}$ records. The group may contain arbitrarily many
distinct radii. There are no height or field hypotheses.

**Consequence for [Erdős 827](https://erdosproblemaday.com/problem/827).**
Write $m_R$ for the number of unordered triangles of radius $R$.
Call a radius heavy if $m_R\ge n^{5/3}$. If the heavy radii lie
in $s$ cosets of groups of rank at most $r$, put
$B=1+s e^{C(1+r)}$ with $C$ sufficiently large. Then
$$
 \sum_R m_R^2\ll B n^{14/3},\qquad
 \alpha(P)\gg B^{-1/5}n^{4/15},                              \tag{2}
$$
where $\alpha(P)$ is the largest size of a subset with distinct
triangle radii. In particular $s=n^{o(1)}, r=o(\log n)$ give an
upper threshold exponent $15/4$ on this class of inputs.
More generally $B\le n^{1/12-\delta}$ for fixed $\delta>0$
gives a power improvement on the fourth power.
We do not know that the hypothesis holds for arbitrary sets.

## 1. A uniform unit-equation argument

We use [Evertse, Schlickewei and Schmidt, Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2).
Over $\mathbb C$, for nonzero coefficients, the solutions of
$\sum_{i=1}^k c_i u_i=1$ in a subgroup of $(\mathbb C^*)^k$
of rank $h$ with no nonempty zero subsum on the left number at
most $\exp((6k)^{3k}(1+h))$. Rank means dimension after tensoring
the multiplicative group with $\mathbb Q$. This agrees with the
finite-rank convention in the theorem by choosing a rational basis
from the group. For another use in planar geometry with a
hypothesis on edge directions see
[Schwartz](https://arxiv.org/abs/1211.4948).

Here is the form we need. Let $f_1,\ldots,f_j$ be nonzero
rational functions on an irreducible complex variety, with $j$
bounded. Suppose they satisfy a polynomial relation of bounded
degree. At points where all are regular, nonzero and in prescribed
cosets of groups of rank at most $r$, there is a cover by
$\exp(O(1+r))$ equations
$$
                    f^\nu=c,\quad c\ne0,\quad
                    0\ne\nu\in\mathbb Z^j,                    \tag{3}
$$
with bounded exponents. Indeed, combine identical monomials,
take a minimal vanishing subsum at the point, and divide by one
of its terms. There are at least two terms. After moving the
chosen term to the right, the other monomial ratios, with coset
shifts absorbed into the coefficients, lie in a homomorphic
image of the product of the $j$ groups. Its rank is at most
$jr$. Minimality gives the required nondegeneracy. From each
tuple supplied by the theorem take just one ratio. The number
of possible subsums and monomials is bounded. An equation in
(3) may be an identity, so we will establish multiplicative
independence modulo constants each time the cover is used.

## 2. Three disjoint bases

**Lemma.** For three fixed pairwise disjoint bases $e_i$
the number of eligible pivots in $P$ with
$R_x(e_i)\in g_{e_i}\Gamma_{e_i}$ for all three is at most
$\exp(O(1+r))$, uniformly in the data.

Use complex coordinates $Z=x_1+i x_2,W=x_1-i x_2$ as independent
variables. For a real endpoint write $a$ for its first complex
coordinate and $\bar a$ for the other. Put
$$
 Q_a=(Z-a)(W-\bar a),\qquad
 L_{ab}=\det(x-a,b-a),\qquad
 F_{ab}=\frac{|a-b|^2 Q_a Q_b}{L_{ab}^2}.
$$
The determinant uses the two Cartesian coordinates extended to
$\mathbb C$. Both coefficients of $Z,W$ in each affine form
$L_{ab}$ are nonzero. On the input $F_{ab}=4R_x(ab)^2$, hence
these three functions $F_i$ take values in cosets of groups of
rank at most $r$. Work throughout on the open set where all
numerators and denominators are nonzero.

The $F_i$ are multiplicatively independent modulo constants in
$\mathbb C(Z,W)$, since each has a pole of order two along its
own base line and the others have order zero there. They are
algebraically dependent with uniformly bounded degree. Indeed
consider the monomials with each exponent between 0 and 100.
After clearing common denominators the degrees are at most 1200
and $101^3>\binom{1202}{2}$. Apply (3). Each resulting equation
after clearing denominators is a nonzero polynomial of bounded
degree. This restricts the pivots to $\exp(O(1+r))$ irreducible
plane curves of bounded degree.

Fix any one such curve $D$ meeting the open set. If one $F_i$
is constant on $D$, the real eligible pivots number at most
two. Indeed a prescribed radius admits at most two circles
through its base, each with at most one further input point.
If two $F_i$ on $D$ are multiplicatively independent modulo
constants, they again satisfy a bounded-degree polynomial
relation. For $d=\deg D$ use exponents 0 through $20d$
in each of the two functions. The cleared polynomials have
degree at most $160d$. Their restrictions to $D$ span a space
of dimension at most
$$
              \binom{160d+2}{2}-\binom{159d+2}{2}
                      <(20d+1)^2,
$$
by subtracting multiples of the equation of $D$. Apply (3)
to this pair. No resulting equation holds identically on $D$.
Bézout bounds the number of points by $\exp(O(1+r))$ on
this curve. The product of the two exponential bounds still
has the asserted form.

## 3. Excluding a common multiplicative parameter

Suppose now that all three functions on $D$ are nonconstant
and every pair is multiplicatively dependent modulo constants.
The subgroup they generate in $\mathbb C(D)^*/\mathbb C^*$ is
finitely generated, torsion free and of rank one. Torsion
freeness follows since $\mathbb C$ is algebraically closed.
Thus $F_i=c_i t^{m_i}$ on $D$ for a nonconstant rational function
$t$, nonzero constants $c_i$ and nonzero integers $m_i$.
By inverting $t$ if needed, we may suppose either that all three
exponents are positive or that two are negative and one positive.

Take a zero of $t$ on the normalization of the projective closure
of $D$. Such a zero exists since a nonconstant rational function
on a smooth projective curve maps onto the projective line.
At this place either all three functions vanish, or two have
poles and one vanishes. We check all possibilities for $Z,W$.

* If both are finite, a vanishing $F_{ab}$ requires $Z$ to equal
  one of $a,b$ or $W$ to equal one of $\bar a,\bar b$. This
  accommodates at most two of the three disjoint bases.
  Two poles would require the point to lie on two distinct
  real base lines. A finite intersection is real, so a zero
  for the third base would make this point one of its endpoints.
  That contradicts no three collinear.
* If just $W$ has a pole of order $b_0>0$, each $L_{ab}$ has
  pole order $b_0$. All three functions are finite, and a zero
  requires $Z=a$ or $Z=b$ at the place. This happens for at
  most one base. The other case is symmetric.
* If the pole orders of $Z,W$ are both positive, say $p,q$,
  each numerator has pole order $2p+2q$ and each denominator
  has pole order at most $2\max(p,q)$. All three functions
  have poles.

This is a contradiction in every case. The tests allow for
cancellations in the linear forms and arbitrary ramification.
This proves the lemma.

## 4. Counting and selection

For a fixed pivot form the graph on the other points with
its $t_x$ qualifying bases as edges. When $t_x\ge8n$ there are
at least $t_x(t_x-2n)(t_x-4n)\gg t_x^3$ ordered triples of
pairwise disjoint edges, by choosing them in order. There
are at most $n^6$ ordered triples to consider across all
pivots. Apply the lemma to each. The remaining pivots
contribute $O(n^4)$ to the third moment. This proves the
first inequality of (1). Hölder gives the second.

Let $E=\sum_R m_R^2$ and let $E'$ be the sum of squares of
the triangle counts at each pivot and radius. Each radius
gives $O(n^2)$ triangles, at most $n$ through any given pivot,
by the two-circle argument. The light radii cost at most
$n^{5/3}\binom n3$ in $E$. Use (1) separately on each coset
for the heavy radii. Each triangle there is counted at least
once, so their cost is $O(n^2 s e^{C(1+r)} n^{8/3})$.
This proves the first assertion of (2).

For selection, the five-point conflicts require care. We use
the [harmonic estimate (1)](harmonic-threshold.md) in this project,
$$
 E'\le n^{34350/8747+o(1)},\qquad
 \frac{59}{15}-\frac{34350}{8747}=\frac{823}{131205}>0.
$$
Only the selection assertion uses this input. The group count and
the bound on $E$ above are independent of it.

The numbers of pairs of distinct equal-radius triangles
whose unions have sizes four, five and six are bounded by
$O(n^3)$, $E'$ and $E$, respectively. For the first bound,
choose a triangle and its shared side and use the two-circle
argument. Keep points independently with probability
$p=cB^{-1/5}n^{-11/15}$ for a sufficiently small absolute $c>0$.
After dividing by $pn$ the expected number of surviving pairs is
$$
 \ll p^3 n^2+p^4 E'/n+p^5 B n^{11/3}
 \ll c^3 n^{-1/5}+c^4 n^{-823/131205+o(1)}+c^5.
$$
For large $n$ this is less than $1/2$. Delete a point per
remaining conflict and adjust constants for small $n$.
This proves (2).

An unconditional variant is to ask only that **among the radii
in the prescribed cosets** no radius repeat in the chosen set.
Then take no light radii outside the cosets into account.
Equation (1) bounds the restricted $E'$ by $O(Bn^{11/3})$
using the fixed-pivot multiplicity bound. To keep the dependence
on $B$ in (2), when $B\le n$ the middle term is now
$O(c^4 B^{1/5}n^{-4/15})$. When $B>n$, the trivial $E'\ll n^4$
suffices at the smaller sampling probability. This variant
requires no incidence estimate.

## 5. An unconditional product-set bound

For **each** base $e$ choose a nonempty finite set $A_e$ of
positive reals with $|A_e A_e|\le K|A_e|$ for a common $K\ge1$.
Let $v_x$ count bases with $R_x(e)\in A_e$. There is an absolute
constant $C_0$ such that
$$
 \sum_x v_x^3\ll K^{C_0} n^6,\qquad
 \sum_x v_x\ll K^{C_0} n^{8/3}.                               \tag{4}
$$
Neither the size of the lists nor the rank of the whole group
they generate appears here.

Indeed the subgroup generated by each $A=A_e$ is finitely
generated and torsion free, hence isomorphic to $\mathbb Z^D$
for some $D$. Apply
[Gowers, Green, Manners and Tao, Theorem 1.3](https://arxiv.org/pdf/2311.05762#page=2)
in additive coordinates. There is a subset $A'\subseteq A$
of size $\ge K^{-O(1)}|A|$ whose exponent vectors have affine
dimension $O(\log K)$. Their differences generate a subgroup
of rank at most that dimension, since real and rational matrix
rank agree on integer matrices. Write $H$ for the corresponding
multiplicative subgroup. For $K=1$ the original set is a singleton.

Take a maximal family of pairwise disjoint sets $a A'$ with
$a\in A$. They lie in $AA$, hence there are $K^{O(1)}$ of them.
For each $b\in A$ some such $a$ satisfies $b A'\cap a A'\ne
\varnothing$, so $b\in aH$. Thus every list is covered by
$K^{O(1)}$ cosets of rank $O(\log K)$. Index these cosets
separately at each base and pad by repetitions to a common
length $h$. For each index use (1). Summing the counts and
using $(\sum_{j=1}^h w_j)^3\le h^2\sum_{j=1}^h w_j^3$ proves
(4), enlarging $C_0$ if necessary.

Two consequences follow.

* Any nonempty finite list $A$ capturing at least $u n^3$
  triangles satisfies
  $|AA|/|A|\gg (u n^{1/3})^{1/C_0}$. In particular the set of
  **all** realized radii always has polynomial multiplicative
  growth. This gives no matching assertion for additive growth.
* If the heavy radii are covered by $s$ finite lists, each with
  multiplicative doubling at most $K$, then (2) holds with
  $B=1+s K^{C_0}$ up to absolute constants. More generally, if
  $E\ge n^{19/4-o(1)}$, there is a dyadic class
  $M\le m_R<2M$ of heavy radii such that **any** such cover
  of that class satisfies
  $s K^{C_0}\ge n^{1/12-o(1)}$. Indeed the light cost is
  $O(n^{14/3})$ and there are $O(\log n)$ dyadic classes.
  One has energy at least $n^{19/4-o(1)}$. Apply (4) and
  $m_R=O(n^2)$ to the part inside each covering list.

The exponent $1/C_0$ from this proof is extremely small. The
conclusions concern exact products of radii. They impose no
a priori bound on the multiplicative doubling of a dyadic class.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments under Fahd Afwallah's direction. They await
external review.
