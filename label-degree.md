# Bounded degree for the repeated radii, with unrestricted points

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $P$ consist of $n$ points in the real Euclidean plane, no three
collinear and no four concyclic. Label each unordered triangle by
$u=4R^2$, where $R$ is its circumradius. Let $m_u$ be its multiplicity
and let $\alpha(P)$ be the largest size of a subset with all
triangle labels distinct. The inverse threshold is
[Erdős 827](https://erdosproblemaday.com/problem/827).

We use the genus-five uniformity hypothesis U5 stated in
[the arithmetic paper](arithmetic.md), abbreviated A. The precise
input and verification status are discussed in §1. The proof
is conditional on this input. The geometric extraction in §§2–4
does not use U5.

**Theorem.** Fix an integer $D\ge1$. Suppose $\mathcal L$ is
any set of realized labels, each of degree at most $D$ over
$\mathbb Q$. Different labels can belong to unrelated number
fields. Then under U5,
$$
                 \sum_{u\in\mathcal L} m_u^2
                         \ll_D n^{14/3} .                   \tag{1}
$$
There is **no restriction on the coordinates** of $P$. They can
even be transcendental over the field of the labels.

If just the labels with $m_u\ge n^{5/3}$ satisfy the hypothesis
after a common positive scaling, then
$$
 \sum_u m_u^2\ll_D n^{14/3},\qquad
                  \alpha(P)\gg_D n^{4/15} .                \tag{2}
$$
This gives a threshold exponent at most $15/4$ on such inputs.
We will also allow boundedly many arbitrary real parameters
in the labels. In particular (2) holds if the heavily repeated
squared radii are in a rational vector space of bounded
dimension, with no bound on numerators or denominators.

**Full list hypothesis.** Let $K=\mathbb Q(\mathcal T)$ with
$\mathcal T\subset\mathbb R$ algebraically independent, possibly
empty. Take at most $D$ further real parameters $t$. Allow each
label on the list to be a root of a polynomial in $u,t$ of total
degree at most $D$, nonzero as a polynomial in $u$ at the
chosen parameters. Each coefficient is algebraic over $K$ of degree at most $D$. There
is no assumption on a common extension containing all coefficients.
All bounds above still hold, uniformly in the parameters and
$\mathcal T$. Only finitely many elements of $\mathcal T$ are
needed to define the finitely many algebraic coefficients.

**Local version.** More generally choose any subfamily $\mathcal H$
of triangles. In (1) count just these triangles, summing over
all their labels. For **each** triangle of $\mathcal H$ and
**each** of its three bases $AB$, allow the defining polynomial
for $u$ to use the coordinates of $A,B$ as additional variables.
It must be nonzero in $u$ at the actual $t,A,B$. The polynomial
can change at every incidence. Degree and coefficient bounds
are as above, with the same $K,t$ for the whole family. This
implies (2) if $\mathcal H$ contains every triangle with a
heavy label, where heavy means $m_u\ge n^{5/3}$.

For example, a triangle qualifies if the squared sines $a,b$
of two angles have individually bounded degrees over $K$.
For the third squared sine $c$,
$
          (c-a-b+2ab)^2=4ab(1-a)(1-b).
$
Hence $c$ has degree at most $2D^2$ if the two degrees are at
most $D$, and $u$ times the squared sine opposite each base
equals its squared length. Increase the fixed bound as needed.
This condition can be mixed with the label condition triangle
by triangle. In the proof we work throughout with $\mathcal H$.
The list case takes all triangles with labels on the list.

**Method.** Many triangles per used pair allow three seed
points to generate bounded lists of positions for a large
subcollection in a constant number of steps. A single
specialization preserves compatible choices from all these
lists by considering ordered roots. Although their joint
field may have very large degree, each point individually
then has bounded degree. Keeping track of two different
pools at each pivot makes the counting argument work
even when the generated set of pairs is still growing.

## 1. Inputs

U5 bounds the number of rational points on a smooth proper
geometrically integral curve of genus five over a number field
by a function of the field degree. The only required consequence
is [A §1](arithmetic.md#1-four-lengths). For four distinct nonzero
$d_i$ in a field $E$ of bounded degree over $K$, the system
$$
          u=d_i(1+s_i^2),\qquad i=1,\ldots,4
$$
allows only boundedly many $u\in E$ with $s_i\in E$. The
projective curve and its smoothness, integrality, and genus
are checked in A §1. The specialization argument of A §5
also applies to complex fields. For any finite family of
solutions use a primitive element for the finite extension of
a rational function field in finitely many variables. Specialize
the variables to rationals keeping the defining polynomial
separable of the same degree, all required denominators nonzero
and all required differences nonzero, using their norms. Choose
one root of the specialized polynomial for the whole family.
This gives a number field of at most the original relative degree.

For the status of U5 see the
[separate Lean statement](https://raw.githubusercontent.com/AndrewVSutherland/alpoge-anon-claude/main/statements/UniformMordellCount.lean)
and the [MIT verification report on project 08](https://math.mit.edu/~drew/alpoge-anon-claude/projects/08-uniform-mordell-count/index.html).
The report records passes for the proofs against the statements
including whole-closure replay. The statement file itself has
a placeholder. We have not independently replayed the proof or
formalized the application here.

Our other input from A is the geometric estimate in §3. For an
absolutely irreducible real curve of degree at most six, other
than a line or circle, containing $s$ input points, and any fixed
pivot, the energy of triangles at that pivot with both remaining
vertices among these $s$ points is $O(s^{8/3})$. This estimate
is independent of U5. The final selection step uses the earlier
[harmonic estimate](harmonic-threshold.md) in this project.

## 2. Removing concentrated triples

Call a complex irreducible plane curve of degree at most six
rich if it contains at least $\lceil n^{3/5}\rceil$ points of $P$.
Assume $n$ sufficiently large. Rich curves have real equations by
Bézout with the conjugate curve. Lines and circles are excluded
by general position. The sum of their populations $s$ is $O(n)$.
Indeed there are finitely many by Bézout since 37 points
determine at most one such curve. If there are $J$ curves and
$I$ incidences, then
$$
          I^2\le n(I+36J^2),\qquad J\le I/n^{3/5}.
$$

Delete every triangle with at least two vertices on one rich
curve. The square root of the energy of the deleted triangles
is at most
$$
                 O\left(n\sum_s s^{4/3}\right)=O(n^{7/3})
$$
by the geometric input in §1 and the triangle inequality over
curves and pivots, with the sum indexed by curves. We may
therefore work on the remaining triples. Any pair used by
them is on no rich curve. This last assertion concerns all
original points, even vertices dropped from a later subfamily.

## 3. Reconstruction from three seeds

For any $1\le L\le n^{4/3}$ labels carried by $\mathcal H$, we claim that
the number $T$ of remaining triangles carrying them satisfies
$$
          T\ll_D n^2(n^{2/3}+n^{1/25}L^{18/25}).            \tag{3}
$$
Put $k=\lfloor T/n^2\rfloor$. We may assume $k\ge C n^{2/3}$
for a sufficiently large absolute constant $C$. Repeatedly
delete all triangles on a used pair lying in fewer than $k$
current triangles. This costs at most $\binom n2 k$ in total.
Hence a nonempty family remains with at least $k$ completions
at every used pair.

Fix a vertex $x$ of this family. Its link, with isolated
vertices omitted, has minimum degree $k$. Some two vertices
$y,z$ have at least $k(k-1)/n$ common neighbors, by summing
the number of paths of length two over middle vertices and
averaging over endpoint pairs. Call the common set $V$.
Use $x,y,z$ as seeds. For each $b\in V$, prescribe that
$xyb,xzb$ have their known labels.

Given two distinct pairs of known points and two labels, a
common completion has boundedly many possible positions,
subject to the following rules. Work over $\mathbb C$ with
$Q(X)=X_1^2+X_2^2$. Require nonzero labels, nonzero side squares
and nonzero triangle determinants. Each base and label gives at most two
possible centers by the perpendicular bisector and the equation
of the squared radius. **Require the two centers to differ.**
Subtracting the two circle equations gives a line, and a
circle of nonzero squared radius is an irreducible conic.
Thus there are at most eight possible completions. The genuine
point survives because identical circles would contain at
least four original points. This reasoning also applies
when the pairs share an endpoint.

Start with active pairs $S_0=\{xb:b\in V\}$. In round $i$
take all records $(e,w)$ where $e\in S_i$ and $w$ completes
it in our pruned family. Discard records with $w$ occurring
for just one pair of $S_i$. This costs at most $n$ records
in each round. Add all pairs of all surviving triangles to
$S_i$ to form $S_{i+1}$. Write $p_i=|S_i|$. Each new vertex can
use two witnessing pairs of the previous round for its list
of positions. Keep the old descriptions for old vertices.

There are at least $k|V|-n$ surviving records initially.
Any given $w$ accounts for at most $|V|$ of them. Since
$k|V|\ge k^2(k-1)/n$, at least $k/2$ star pairs $xw$ belong
to $S_1$. These alone give at least $k^2/2-n$ surviving
records next, each opposite pair counted at most twice. Hence
$p_2\gg k^2$. Among $i=2,\ldots,13$ there is a round with
$$
          M=p_i,\qquad M'=p_{i+1},\qquad
          M'/M\ll (n/k)^{1/6},                              \tag{4}
$$
by multiplying the twelve ratios. Retain the surviving
records of this round. There are at least $kM-n\gg kM$.

Every coordinate now used has a description by a formula
of absolutely bounded size for fixed $D$, given the six seed
coordinates and $t$ as parameters. Indeed expand its witness
tree of depth at most 15, using independent copies if necessary.
At each node impose the above polynomial equations and
inequations and quantify over auxiliary positions, centers
and label choices. For each witness use its polynomial for
the base already described, requiring at least one coefficient
in the label variable to be nonzero at the chosen parent
positions and parameters. Thus even a spurious pair of
positions gives at most $D$ label choices. At the true
parameters the result is a finite set containing the desired value. The choices of
witnesses can be made from the original records before any
specialization. No choices depend on solving for later
vertices. Every retained label also has such a finite
description, using its rational formula on any one of its
representing triples with nonzero determinant.

## 4. Simultaneous specialization of finite lists

Here is the transfer argument in detail. Bounded means depending
only on $D$. Write $a$ for the tuple of parameters above, with
actual value $a_0$. We have finitely many marked scalars (every
coordinate of every used vertex and each used label), each in a
finite set at $a_0$ described as above, with boundedly many
coefficients of individually bounded degree over $K$ per formula.
We may prescribe any finite collection of polynomial tests
for zero on these scalars over $K$, each of bounded degree and
arity. We claim we can realize the same answers with each scalar
of bounded individual degree over $K$.

We use only bounded-size elimination over algebraically closed
fields. For clarity, one can eliminate an existential variable
one conjunction at a time by taking the gcd of the nonzero
equality polynomials in that variable. If there are none,
the product of the inequation polynomials must be a nonzero
polynomial. Otherwise the gcd must fail to divide a power of
this product with exponent at least the maximum equality degree
(and at least one). Branch on degrees and zero coefficients
in polynomial division. This gives bounds in terms of the
starting format alone. Negation handles universal quantifiers.

For each marked scalar, eliminate its auxiliary variables.
Some equality in a conjunction true at its actual value must
give a nonzero polynomial in this scalar at $a_0$, since
inequations alone give a cofinite set. Choose such an equality.
Take the monic squarefree part by division by the gcd with
its derivative on the actual branch at $a_0$. This gives a
monic polynomial $f_j(a,X)$ with rational-function coefficients
of bounded complexity defined at $a_0$, having the required
scalar as a root there. We only need the root description
at $a_0$. Preserve nonzero denominators and discriminants.

For each test polynomial $H$ form the monic product
$$
      \prod_{\xi}\bigl(Y-H(\xi)\bigr),
$$
over the Cartesian product of the root lists for its distinct
variables, one choice per variable. By symmetry its coefficients
are rational functions in $a$ of bounded complexity. Impose
all their zero and nonzero conditions at $a_0$, clearing
denominators and retaining every necessary nonvanishing.
Each resulting polynomial involves only boundedly many
coefficients of bounded degree over $K$.

The zero equations span a space of bounded dimension over
$\mathbb C$, by the bound on degrees and number of parameters.
Retain a basis from the equations themselves. Their coefficients
together generate a bounded extension $K_0/K$. Take any complex
irreducible component $Z$ of this zero locus through $a_0$ and
restrict to its nonempty open subset $U$ given by all the
nonvanishings.

Over $U$ adjoin the roots of all $f_j$ in order, by matching
elementary symmetric functions. This is a finite surjective
map onto $U$, since each slot is integral and all polynomials
split in every complex fiber. Some irreducible component maps
onto $U$, by closedness of finite maps and irreducibility.
By permuting slots separately in the lists we can make it pass
through any specified ordering at $a_0$, in particular one
with our marked values first. On this component, for each
test the **number** of index tuples where the test vanishes
is constant, by the multiplicity of zero in the displayed
product. All evaluations which do not vanish identically are
simultaneously nonzero on a dense open. Therefore no extra
evaluation can vanish anywhere on the component. This preserves
the answers for the marked slots simultaneously.

Slice $Z$ by $\dim Z$ general affine linear equations over
$\mathbb Q$. This gives a nonempty finite intersection in
$U$ avoiding all other components of the zero locus. Indeed
in the projective closure a general complementary linear
space meets the component and avoids the smaller-dimensional
exceptional loci, including infinity. Rational coefficients
are Zariski dense. Each point obtained is isolated in the
full sliced zero system over $K_0$, so has bounded degree
over $K_0$ by Bézout, counting its conjugates among the
isolated points. Lift one such point on the chosen component
of ordered roots. Every scalar individually has bounded degree
over $K$, using its own monic equation. This proves the claim.

Apply it to the retained records, writing each as $(A,B,C)$
with its active pair oriented once as $AB$. All three pairs in each such
triangle count as used. Preserve the
distinct vertices, nonzero squared distances, noncollinearity
and nonvanishing four-point circle determinants, distinct
nonzero labels and the identities
$$
 u\det(B-A,C-A)^2=Q(B-A)Q(C-A)Q(C-B).
$$
We must also preserve the absence of an irreducible curve of
degree at most six through a used pair and at least
$\lceil n^{3/5}\rceil$ of these vertices. For each such
subset including the pair take a basis of its evaluation rows
on monomials of degree at most six. There are at most 28 basis
rows. On the basis rows alone the existence of an irreducible
polynomial of positive degree at most six vanishing there is
a bounded formula over $\mathbb C$ (exclude factorizations
into two positive degrees). Use elimination as above. This
gives exactly the required bounded-arity tests, regardless
of their total number. At the original points existence is
excluded by §2, because a polynomial vanishing on those
original basis rows vanishes on the whole original subset.
After transfer any curve containing the whole subset would
still have to contain the marked basis rows. Their continued
independence is immaterial.

## 5. Counting with different pools

All counts now refer to the complex specialization. For fixed
$A$ let $b,c$ be the sizes of the respective pools of second
and third vertices in the records. We have
$\sum_A b\le M$ and $\sum_A c\le2M'$. Let $F_X=K(X)$ for
the two coordinates of $X$. Call a record determined if
$$
                   F_A F_B F_C=F_A(u).
$$
Group these at fixed $A$ by $F_B=F,F_C=G$, writing $b_F,c_G$
for the corresponding pool sizes and $L_{FG}$ for the number
of labels used in the block. Each $F_A(u)$ has bounded degree
over $K$ so has boundedly many intermediate fields, by the
normal closure. Thus $\sum_{F,G} L_{FG}\ll_D L$.

In the block apply §1 over $F_A F G$. For a side from $A$
of squared length $d$, the label is $d(1+s^2)$ where $s$
is the dot product divided by the determinant of the two
vectors at the opposite vertex. The identity holds over
$\mathbb C$. A given length at $A$ occurs at most three times
in either pool. A base and a label allow at most two
completions among the specialized vertices by the two-circle
rule and the four-point determinants. If $r_u$ counts
distinct lengths from the smaller pool used at label $u$,
then
$$
 \sum_{u}\binom{r_u}{4}\ll_D\min(b_F,c_G)^4 .
$$
The number of records in the block is at most $6\sum_u r_u$,
hence $O_D(\min(b_F,c_G)L_{FG}^{3/4}+L_{FG})$.
Use Hölder and
$$
        \sum_{F,G}\min(b_F,c_G)^4
             \le\sum_{F,G} b_F^3 c_G\le b^3 c .
$$
Summing first over blocks and then over $A$ by Hölder again
bounds the determined records by
$$
             O_D\big(M^{3/4}(M')^{1/4}L^{3/4}+nL\big).     \tag{5}
$$

For each other record take an embedding of $F_A F_B F_C$
over $F_A(u)$ moving at least one of $B,C$ to produce $B',C'$.
For each $B,C$ only boundedly many image pairs occur. If
$BC=B'C'$ as lines, a moved endpoint, say $B$, gives the line
$BB'$ with at most two possible $C$. Counting also the other
endpoint case and all $A$ costs $O_D(n^2)$ records.

Otherwise [A §2](arithmetic.md#2-bounded-degree-for-each-point-separately)
puts $A$ on a nonzero comparison sextic, every nonlinear
irreducible component of which contains $B$ or $C$. Its
projective restriction argument applies over $\mathbb C$,
since the base squared lengths are nonzero. Lines contain
at most two vertices. For a nonlinear component with an
incidence, the corresponding pair $AB$ or $AC$ is used.
Hence §4 gives fewer than $\lceil n^{3/5}\rceil$ vertices on
the component. There are at most $2M'$ ordered pairs $B,C$.
This bounds the remaining records by
$$
                     O_D(M' n^{3/5}+n^2).                    \tag{6}
$$

Combine (4)–(6) and divide by $M\gg k^2$ to obtain
$$
 k\ll_D (n/k)^{1/24}L^{3/4}
            +(n/k)^{1/6}n^{3/5}+(nL+n^2)/k^2 .
$$
For $k\ge n^{2/3}$ the second term is at most $n^{59/90}$.
The first term, if dominant, gives $k\ll_D n^{1/25}L^{18/25}$.
The last term gives $k\ll_D n^{2/3}+(nL)^{1/3}$ if dominant.
For $L\le n$ absorb the latter summand in the former, and
above $n$ use $(nL)^{1/3}\le n^{1/25}L^{18/25}$. This proves (3).

## 6. Energy and selection

Sort the remaining counts in decreasing order. For $i\le
n^{2/3}$ use $O(n^2)$ per label by the two-circle rule.
For $n^{2/3}<i\le n^{4/3}$ use (3) divided by $i$.
The sum of squares in this range is bounded by
$$
 O_D\left(n^{16/3}\sum_{i>n^{2/3}}i^{-2}
      +n^{4+2/25}\sum_{i\le n^{4/3}}i^{-14/25}\right)
   = O_D(n^{14/3}).
$$
Beyond it use $n^3/i$. Adding back §2 by the triangle
inequality proves (1). Labels of multiplicity below $n^{5/3}$
cost at most $n^{14/3}$ in energy in total.

For selection even the shorter [harmonic estimate](harmonic-threshold.md#5-a-shorter-route-to-a-slightly-weaker-exponent)
(§§2, 4 and 5, with $3+3(901/2904)=3805/968$)
on the original real points gives
$$
 \sum_{x,u}m_{x,u}^2\le n^{3805/968+o(1)},\qquad
             59/15-3805/968=37/14520>0,
$$
where $m_{x,u}$ counts triangles containing $x$ with label
$u$. Sample vertices independently with probability
$p=c_D n^{-11/15}$. Equal-label pairs of distinct triangles
on four vertices number $O(n^3)$ by the two-circle rule.
Those on five and six vertices are bounded by the pinned
and full energies respectively. Thus the expected number of
sampled vertices less surviving conflicts is at least
$$
 np-O(n^3p^4)-n^{3805/968+o(1)}p^5-O_D(n^{14/3}p^6)
      \gg_D n^{4/15}
$$
for $c_D$ sufficiently small. Deleting one vertex per conflict
gives (2). In fact [the selection lemma in §5 of two.md](two.md)
with exponent $4/15$ and gap $1/400$ supplies a further
factor $(\log(2n))^{1/5}$ under the same hypotheses.

## 7. A consequence for addition

If a nonempty set $U$ of labels satisfies $|U+U|\le H |U|$,
then (1) applies to it with a constant depending on $H$.
Indeed translate and coordinatize its rational affine span
in $\mathbb Q^d$. The affine dimension over $\mathbb R$ of
the resulting rational vectors is still $d$ by matrix rank.
[Freiman's dimension lemma, (1.2)](https://arxiv.org/pdf/2611.04644#page=2)
gives $2H\ge d+1$. Thus the original labels lie in a rational
linear span of dimension at most $2H$. Use the spanning numbers
as the parameters $t$. This argument also works for the radii
themselves, by squaring their linear expressions. There is no
uniform power saving here for a doubling constant growing
like a small power of $n$.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
