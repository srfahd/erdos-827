# Reconstructing the counterexamples to Erdős 827

**Fahd Afwallah · 21 December 2026 · Research note for review**

Let $P$ be a finite planar set with no three collinear and no four
concyclic. Call a subset *rainbow* if its unordered triples have pairwise
different circumradii. Call $P$ *bad* for $k$ if it has no rainbow
$k$-subset. [Erdős 827](https://www.erdosproblems.com/827) asks for $n_k$,
the least size forcing such a subset.

**Reconstruction theorem.** Every bad set is contained in the union of
$O(\log k)$ sets constructed independently from blocks of at most $3k$
of its own points. Within a block we draw circles through pairs at radii
prescribed by triples of the block. We take the block and the intersection
points of distinct circles. This uses only one round of intersections.

**Consequence.** We give an exact integer formula for $n_k$. The
geometric part generates a finite list of tables from $O(k\log k)$ real
coordinates, eliminated by integer arithmetic. The list depends only on
$k$. Every table has $O(k^{10}\log k)$ slots. A hypergraph calculation then
returns the threshold, with no tests of geometric realizability during
that calculation. The total bit cost is at most

$$
\exp\left(n_k\log\frac{Ck^{10}}{n_k}+O(k\log^2 k)\right)
$$

for an absolute $C$. Here $n_k$ describes the running time, not an input.
The formula is expensive. It does not give a sharp asymptotic or a
new evaluated small threshold.

An earlier [arithmetic proposal by asieke](https://github.com/lefttosolve2/open-math-agents/blob/9859f88b188c4fc88ba67d04864e4cc5c1ef2045/proofs/Erdos827.erdos_827.lean)
already encodes real feasibility separately at each size $n$ by a
polynomial in $2n+1$ variables. Computability also follows from real
quantifier elimination and known upper bounds. Our focus is the smaller
number of points needed to generate every obstruction, the common finite
list and the size of the calculation. No mathematical claim here
depends on the correctness of that Lean submission.

## 1. Two circles through a point

We take $k\ge4$. For $0\le k\le3$ the answer is $n_k=k$.
We first record an elementary explicit bound so the formula can be
specified before knowing any $n_k$. Put $U=2k^5+6$. In a set of size $U$
take a uniformly random ordered sample of $2k$ different points.
For any two different triples of indices reveal all the involved points
except one index in the first triple only. The other two points of that
triple and the target radius specify at most two circles. Each can
contain at most one more input point. The conditional probability of an
equal radius is therefore at most $2/(U-5)$. The expected number of
conflicts is bounded by

$$
\frac{\binom{2k}{3}^2}{U-5}<k.
$$

Deleting a point from each conflict proves $n_k\le U$. This is the
usual random deletion bound. All subsets of bad sets are bad.

For $x\notin S$ call a pair $\{a,b\}\subset S$ a witness base if
$R(xab)=R(cde)$ for some triple in $S$. Overlap between the pair and
the triple is allowed. Each base counts once. Two distinct witness
bases give two **different** circles through $x$, since a common
circle would contain $x$ and at least three other points. Hence $x$
is generated from $S$ by the construction in the theorem.

**Scarcity lemma.** In any bad set $Y$, at most $3(k-1)/2$ points
have at most one witness base in $Y\setminus\{x\}$ for the point $x$
in question.

Let $B$ be the set of those points. Group the triangles on $B$ by radius,
retaining only classes of size $j\ge2$. Within each such class write $C$
for the intersection of its triangles. The $j$ sets $T\setminus C$ each
have the same size $h=3-|C|\ge1$. All these sets are pairwise disjoint,
even across different classes. Indeed, if $x\in T\setminus C$, some
triangle of the same radius omits $x$. Hence $T\setminus\{x\}$ is the
unique witness base of $x$ in $Y\setminus\{x\}$. This determines $T$.

It remains to hit all collisions efficiently. On the vertices $B$ form
an auxiliary hypergraph, charging an edge $E$ the cost $6-|E|$.
For each repeated radius class do the following.

* If $h=1$, all triangles use the same pair and radius, so $j=2$ by
  general position. Use the four vertices of their union as one edge.
* If $h=2$ and $j=2$, use any four of the five vertices of the union
  as one edge. If $h=2$ and $j\ge3$, use its common vertex as a
  singleton edge.
* If $h=3$, use all but one of its triangles as edges.

A set meeting every edge destroys all collisions on deletion.
The cost in each case is at most $jh$, so the total cost is at most
$|B|$ by the disjointness just proved. Discard duplicate edges.

Complete each edge to size four by adding private vertices. This leaves
the minimum size $\tau$ of a hitting set unchanged, since a chosen
private vertex can be replaced by an original vertex of its edge.
By the [Chvátal–McDiarmid transversal theorem](https://arxiv.org/pdf/1401.4851#page=2)
a 4-uniform hypergraph with $v$ vertices and $e$ edges has
$6\tau\le v+2e$. Thus here

$$
6\tau\le |B|+\sum_E(6-|E|)\le 2|B|.
$$

At least $2|B|/3$ points survive in a rainbow set, proving the lemma.

**Sampling lemma.** Write $b=3k$. If $Y$ is bad and $|Y|>b$, there exists a $b$-subset
$S$ generating all but at most half the points of $Y$, counting the
members of $S$ themselves as generated.

Choose $S$ uniformly and then $x$ uniformly outside $S$. Equivalently
choose a uniform $(b+1)$-subset and distinguish one random point of it.
The scarcity lemma within that subset bounds the probability of fewer
than two bases by $3(k-1)/(2(b+1))<1/2$. Thus the expected number missed is
at most $(|Y|-b)/2$. Choose a successful block and repeat on the missed
set only. Put the final at most $b$ points in a last block. This proves
the theorem with at most

$$
L=1+\lceil\log_2 U\rceil
$$

blocks. In particular every bad set has a description over the field of
its block coordinates using at most three successive square roots per
additional point, independently of all other additional points.

**A linear bound if successive constructions are allowed.** In any
bad set with more than $a=\lfloor 3(k-1)/2\rfloor$ points the scarcity
argument supplies a point with two bases in the remaining set. Remove it
and record the two witnesses. Repeating and reversing the deletion order
constructs every point from at most $a$ original points. If there are $n>a$
points, the field generated by their coordinates has transcendence degree
at most $2a$ over $\mathbb Q$ and degree at most $8^{n-a}$ over the field
of the final $a$ points. Each reverse step uses two square roots for the
centres and at most one for the intersection.

In fact the transcendence degree is at most $\lfloor 5(k-1)/2\rfloor$. Among the last
$t=\min(n,a)$ points, while a collision remains remove one point
belonging to only one of its triangles. End with a rainbow set of
$r\le k-1$ points. Each reverse step costs at most one additional
transcendental coordinate because the new point lies on a circle with
centre and radius algebraic over the other points. Thus the bound is
$2r+(t-r)\le\lfloor 5(k-1)/2\rfloor$. For the table construction
we use the one-round version to keep individual tests of bounded degree.

## 2. Exact size of the exceptional set

For $k-1=4m+s$ with $0\le s<4$, put
$(c_0,c_1,c_2,c_3)=(0,1,2,4)$. Then

$$
\max_{Y\text{ bad for } k}|B(Y)|=6m+c_s,
$$

where $B(Y)$ consists of the points with at most one witness base in
the rest of $Y$. This counts the possible exceptions to the two-circle
step. The full size of $Y$ can be larger.

Taking integer parts in Section 1 proves the upper bound except at
$s=2$. There equality in the weaker bound would require
$|B|=6m+3$, and a hitting set of size less than $|B|/3$ would leave
more than $k-1$ rainbow points. Thus every inequality in
$6\tau\le |B|+\sum_E(6-|E|)\le2|B|$ must be an equality.
For $h=2,3$ the cost was strictly less than $jh$. Hence only $h=1$
occurs. Every edge then costs two, contradicting the odd value of
$|B|$. This proves the claimed upper bound.

For attainment take the six labelled points

$$
(0,0),\quad (2,2),\quad (6,7),\quad (7,6),\quad (4,3),\quad(9,6)
$$

in order from 0 to 5. Direct substitution gives minimum absolute
double area one and minimum absolute circle determinant 72. In
lexicographic order on triples the values of $4R^2$ are

$$
\begin{aligned}
&6970,\ 6970,\ 250,\ 1690,\ 14450/169,\ 425,\ 11050/81,\\
&4250,\ 1105/4,\ 11050,\ 3362/81,\ 1025/9,\ 26650/361,\\
&410,\ 2665/16,\ 11050,\ 20,\ 20,\ 1700/49,\ 68 .
\end{aligned}
$$

The repeated pairs are $012,013$ and $045,145$ and $234,235$.
Every vertex has one witness base. The three unions are precisely
the unions of two of the pairs $01,23,45$. Any five vertices contain
two full pairs, while $0,1,2,4$ are rainbow. Thus four is the maximum.
The four-point restriction $0,1,2,3$ has maximum three, with at most
one witness base per vertex.

Take $m$ copies of the six-point set, together with an extra block
of size $c_s$ having rainbow maximum $s$, using that restriction for
$s=3$. We can move the blocks by independent direct similarities so
that general position holds and no new equalities occur. Here are the
details. The finitely many unwanted events are polynomial conditions
after clearing denominators, in the translation and complex multiplier
of each similarity. It suffices to show each is avoidable. For a mixed
coincidence, collinearity or concyclicity, a participating block with
at most two points can move one freely while fixing the other if present.
Apply this first for distinctness, then for lines and circles.

Consider two different triangles, excluding the case when both are
internal to one block. If in some block their vertex sets differ and
one uses at most one point of that block, fix the point it uses, if any.
If the other uses at least two there, dilating that block makes a side
and hence the radius unbounded, keeping the first radius fixed. If the
other uses just one different point, move it freely, avoiding the at
most two circles that could give equality. Interchange the triangles
when necessary. The only remaining case consists of two different
pairs in the same block and the same third point outside it. Move the
third point towards a generic point on the first base line. The first
radius diverges while the second stays bounded, since the base lines
are distinct. Thus the unwanted conditions do not hold identically,
and their finite union can be avoided.

Every point remains exceptional. The rainbow maximum is the sum of
the block maxima, $4m+s=k-1$, as desired.


## 3. A single list of tables

Allocate $bL$ labelled positions, in $L$ blocks of $b$. Use two real
variables for each position. We allow unused positions, padded arbitrarily.
The construction is equivariant under translations and positive uniform
scaling. We can therefore require the entire vector of $m=2bL$ coordinates
to lie in the open unit ball, taking padding at the origin if desired.

In each block retain the original positions. For each pair $a,b'$ of
different positions at distinct locations and each noncollinear triple
$c,d,e$, put $v=b'-a$ and $\rho=R(cde)^2$. Insert the two circle records
with squared radius $\rho$ and centres

$$
(a+b')/2 \ \pm\ Jv\sqrt{\rho/\|v\|^2-1/4},
\qquad J(v_1,v_2)=(-v_2,v_1).
$$

A negative radicand disables the corresponding records. We evaluate
$\rho$ by multiplying the three squared side lengths and dividing by
four times the squared double area. The formula for the centres follows
from the perpendicular bisector.

For each pair of enabled circle records in this block, let $u,w$ be
their centres, $\rho,\rho'$ their squared radii and $v=w-u$.
Skip equal centres, which give disjoint or identical circles.
For $d=\|v\|^2>0$ put $\lambda=(d+\rho-\rho')/(2d)$.
The candidate point slots are

$$
u+\lambda v\ \pm\ Jv\sqrt{\rho/d-\lambda^2}.
$$

Again skip negative radicands. These are exactly the real intersections
by subtraction of the two squared-distance equations. Zero radicands
may produce duplicate slots. We retain them and test coincidence.
There are at most $M=2\binom b2\binom b3$ circle records per block.
Thus the total number of point slots is at most

$$
N=L\left(b+2\binom M2\right).
$$

No intersection is taken across different blocks. Subsequent comparisons
use all blocks together.

A table records enabled point slots, coincident pairs, collinear triples,
concyclic quadruples of distinct points with no collinear triple, and
equalities of circumradii for every two noncollinear triangles. Use squared
distances, signed double areas, the determinant with rows
$(x,y,x^2+y^2,1)$, and cross multiplication of the squared-radius
formulas. Every test involves at most six slots. All entries together are
determined by the signs of $s=k^{O(1)}$ integer polynomials in the
$m$ block coordinates of absolute bounded degree and coefficient size.

Here are explicit instructions to produce these polynomials. Expand each
local test including its guards, keeping the two choices of sign and
every branch in the formulas. Clear each denominator by its square on
the branch where it is nonzero. Eliminate square roots in reverse order
of introduction. Reduce powers using $z^2=D$ for $z=\sqrt D$, $D\ge0$.
For the sign of $A+B\sqrt D$ use the signs of $A,B,D$, and, when the
two terms are nonzero and of opposite signs, the sign of $A^2-B^2D$.
If $D=0$ the sign is that of $A$. Apply the same rule to the earlier
roots, clearing denominators as needed. Include the guard tests themselves.
They prevent evaluating a disabled branch. This process has constant
depth per test, even when some of its anchor indices coincide. It gives
the stated bounds because at most a constant number of fixed formulas
enter any one comparison. There are $O(N^6)$ comparisons.

Generate every realizable sign vector in the open ball, using Section 5.
Decode it as above. Write $\mathcal T_k$ for this finite list of tables.
Duplicates may be kept.

## 4. The integer formula

For each table $T$ put a hypergraph on the enabled slots. Include as
edges the coincident pairs, collinear triples and concyclic quadruples.
Also insert every $k$-set on which all triples are defined and have
pairwise different radii. Invalid $k$-sets already containing a smaller
edge need no test. A subset avoids all edges precisely when its points
form a general-position bad set, with no repeated locations.

If $V$ is the slot set and $\mathcal E$ its edge set, define

$$
B_T(z)=\sum_{F\subseteq\mathcal E}(-1)^{|F|}
 z^{|\cup F|}(1+z)^{|V|-|\cup F|},
\qquad \bigcup\varnothing=\varnothing.
$$

The requested integer is given by

$$
\boxed{\displaystyle n_k=1+\deg\left(\sum_{T\in\mathcal T_k}B_T(z)\right).}
$$

Indeed by inclusion–exclusion $[z^j]B_T$ is exactly the number of
edge-free $j$-sets. There is no cancellation between tables. Every
nonzero coefficient gives a real bad set by realizability of the table.
Conversely, choose the generating blocks in any bad set as in Section 1. Place their
members in the block positions and scale into the open unit ball.
Every other point is at an intersection in one of the blocks. Choosing
one slot for each point gives an edge-free set of the required size.
The bad sizes are an initial interval including zero, and $U$ is good.
This proves both directions, including at the threshold.

**Faster evaluation.** Avoid expanding the inclusion–exclusion expression.
Scan subset sizes $j=0,1,\ldots,U$ and for each size enumerate slot
subsets in each table until a witness is found. Return the first size
with no witness. We only need subsets for which the sum of the block
indices of their slots is at most $2j$. Indeed in the construction of
a witness, assign each point to the first block generating it, numbering
from one. At most $j/2^i$ points remain unassigned after step $i$.
The sum of indices is therefore at most $\sum_{i\ge0} j/2^i=2j$.
This speeds up the test for a nonzero coefficient. It does not purport
to count every contribution to that coefficient.

Give slots of block $i$ weight $2^{-i}$. Total weight is at most
$C_0 k^{10}$ since this bounds the number of slots per block.
Any tested $j$-set has product weight at least $4^{-j}$.
The sum of product weights over all $j$-sets is at most
$(C_0 k^{10})^j/j!$ by the multinomial expansion. Hence for $j>0$
there are at most $(4e C_0 k^{10}/j)^j$ candidates.
In block order, branch on whether to include each slot. Discard a
prefix if there are too few remaining slots or if even the cheapest
completion exceeds the index budget. Every retained prefix extends
to a candidate, giving polynomial overhead per candidate plus an
initial polynomial cost. Each candidate takes polynomial work in $N$
times at most $2^j$ checks of $k$-sets.

Section 5 takes $\exp(O(k\log^2 k))$ bit operations and produces at
most this many tables. Enlarge $C_0$ so $C_0 k^{10}\ge U$. The function
$x\log(8e C_0 k^{10}/x)$ increases up to $U$. Since we stop at $n_k$,
this proves the stated bit bound. Even the
table stage alone is far too large for a direct implementation at
most sizes. The formula contains neither a call to $n_k$ nor a test of
a quantified statement about arbitrary real points.

## 5. Integer instructions for the sign list

This section makes the list explicit. One may alternatively use the
standard sign-determination and sampling algorithms of
[Basu, Pollack and Roy, Theorems 13.13–14](https://mariefrancoiseroy.pages.math.cnrs.fr/bpr-ed2-posted3.pdf#page=554)
with the open ball included among the tests. The following construction
uses a single product and ordinary finite-dimensional trace forms.

Let the input polynomials be $p_1,\ldots,p_s$. Adjoin
$p_0=1-\|X\|^2$. Use three positive
parameters with $\sigma$ sufficiently small after $\epsilon$ has been
chosen sufficiently small after $\delta$. Define

$$
W=(p_0-\delta)\prod_{i=1}^s(p_i^2-\epsilon^2)(p_i^2-\delta^2),
\qquad H=W^2-\sigma\sum_{j=1}^m X_j^{2d},
$$

where $d=1+\deg_X W$. Use the finite algebra defined by
$\partial_1H=\cdots=\partial_m H=0$. At each real zero read a sign
vector as follows. For $i\ge1$ record zero for $|p_i|<\epsilon$,
positive for $p_i>\delta$ and negative for $p_i<-\delta$. Discard the
point if any test is undecided. Always require $p_0>\delta$. This extra margin is needed
for the limiting argument. Use $0<\epsilon<\delta$.

To see completeness take any realizable sign vector with positive ball
test and a witness. For sufficiently small $\delta$ and then $\epsilon$
the witness lies in the corresponding open region of strict inequalities.
On the compact closure of that region $W$ vanishes at every boundary
point. At the witness $W^2>0$. Hence for sufficiently small $\sigma$,
$H$ attains a positive maximum in the interior, yielding a critical
point with precisely the required recorded signs. There are finitely many
vectors, so the choices can be simultaneous. For soundness fix $\delta$
and take $\epsilon$ tending to zero. If any spurious vector persisted,
a sequence in the closed unit ball would have a convergent subsequence.
In the limit the zero entries really vanish and every nonzero entry
has the prescribed sign with absolute value at least $\delta$, including
the ball test. This is a contradiction.

No numerical values of the parameters are needed. Write $q=2d-1$. The
equations take the form

$$
X_j^q=\partial_j(W^2)/(2d\sigma).
$$

The right sides have smaller total degree. The leading monomials on
the left are pairwise coprime, so these equations form a Gröbner basis
in graded order by the product criterion. The monomials with each
exponent below $q$ form a basis of dimension $D=q^m$. Multiplication
matrices are obtained by these substitutions. Entries are polynomials
in $\delta,\epsilon,\sigma^{-1}$ with rational coefficients.

For a polynomial $Q$ let $M_Q$ be its multiplication matrix. With
$e_i$ the monomial basis, form the symmetric matrix

$$
K(Q)_{ij}=\operatorname{Tr}(M_Q M_{e_i} M_{e_j}).
$$

Its signature, the number of positive eigenvalues minus the number of
negative ones, is the sum of $\operatorname{sign}Q$ over the distinct
real critical points. This is the multivariate Hermite theorem
([Basu, Pollack and Roy, Theorem 4.102](https://mariefrancoiseroy.pages.math.cnrs.fr/bpr-ed2-posted3.pdf#page=165)).
Indeed the finite real algebra splits into local algebras. On each,
the trace of multiplication factors through the residue field, with
positive weight equal to the local length. A real residue contributes
one sign and a complex conjugate pair contributes signature zero. This
also handles multiple roots.

To compute a signature take the characteristic polynomial $f$ of the
matrix. Its roots are real, so sign variations of coefficients in
descending order, omitting zeros, count the positive roots exactly.
For negative roots use $f(-z)$. This follows from Descartes' rule since
the two variation counts sum to at most the degree after removing
zero roots. For each coefficient clear positive integer denominators.
Choose the largest exponent of $\sigma^{-1}$ present, then the smallest
exponent of $\epsilon$ there, then the smallest exponent of $\delta$.
The corresponding integer sign gives the required successive small
parameter sign. An identically zero coefficient has sign zero. For any fixed input only finitely many trace queries are
possible, even with adaptive choice of the next query. All these signs
stabilize simultaneously in the indicated parameter order.

Recover joint signs on the critical set for the polynomials
$p_i\pm\epsilon,p_i\pm\delta$ for $i\ge1$, together with $p_0-\delta$. Start with the empty prefix and
its count, the signature of $K(1)$. Stop if this is zero. At each step keep a square
invertible evaluation matrix on the realized prefixes, with rows given
by signs of products of previous tests to exponents $0,1,2$ and columns
by prefixes. Initially use the constant one. Extend each column by
each possible sign $-1,0,1$ of the new test, and each row by the three
powers of that test. The resulting matrix is the tensor product with
the invertible three-point Vandermonde matrix, taking zeroth powers as
one. The signatures for these extended products are the matrix times
the column of unknown counts. Solve, discard zero counts, and select
independent rows by elimination. Repeat until all signs are known,
then apply the recording rule. Use the first eligible rows in the
specified order if a choice is needed. This is standard incremental
sign determination. At most $D$ columns survive each step.

Finally $m=O(k\log k)$ and $q=k^{O(1)}$, hence $D=\exp(O(k\log^2 k))$.
Here are bit-cost details. Expand $W$ by successive products. Tabulate
normal forms by total degree up to $m(q-1)+1$ to compute multiplication
by each coordinate. There are $\binom{mq+1}{m}=k^{O(m)}$ monomials
through this degree. Each substitution lowers degree, so the depth is
$O(mq)$ with at most $k^{O(m)}$ terms per step. The three parameter
degrees and coefficient bit lengths, after clearing powers of $2d$,
are polynomial in $k,m,D$. Indeed put $r=m(q-1)+1$,
$A=2d$ and $B=A+\max_j\|\partial_j(W^2)\|_1$ using coefficient
one-norm. For any monomial of degree at most $t\le r$, multiplying its
normal form by $A^t$ clears denominators and bounds the norm by $B^t$,
by induction on $t$. The parameter degree is at most
$t(1+\deg_{\delta,\epsilon}W^2)$. The logarithm of $B$ is polynomial
by submultiplicativity. Form products for the trace queries by
matrix multiplication, avoiding expansion in the original coordinates.
Only $O(s+mq)$ factors are needed per product. Characteristic coefficients
can be computed by traces of powers through $D$ and Newton's identities.
Before doing so, scale each trace matrix by a positive power of $A$ sufficient to
clear denominators. For entries of norm at most $C_1$, the coefficient
at order $h$ in the characteristic polynomial has norm bounded by
$\binom Dh h! C_1^h$ by expansion of principal minors. Newton divisions
are exact. Degrees and bit lengths remain polynomial in $k,m,D$. Dense arithmetic in three parameters and exact rational
linear algebra on matrices of order at most $3D$ thus cost $k^{O(m)}$
bit operations overall. This proves the claimed generation bound.

## 6. How many different tables can the original question see?

Here we count a different object from the auxiliary slot tables.
On $n$ labelled **original points**, record one bit per $r$-set telling
whether it is rainbow. Let $A(n,r)$ count distinct such bit strings.
For every $6\le r=o(n)$,

$$
\log A(n,r)=(10+o(1))n\log n .
$$

If the point labels are forgotten, the corresponding coefficient is
nine. By contrast, on the subclass of configurations bad for $k$, even
the complete labelled pattern of equalities between all pairs of triples
has at most

$$
(C k^{10})^n\exp(O(k\log^2 k))
$$

possibilities. This comparison explains why generating just the bad
configurations helps. It gives no lower bound for computing $n_k$ by
other methods.

**Upper estimates.** On $n$ points all equalities are determined by
$O(n^6)$ polynomials of degree at most ten in $2n$ variables, using the
cross products of the radius numerators and denominators. Include all
differences of first coordinates. The [Alon–Scheinerman sign bound via
Warren, as stated by Sauermann](https://arxiv.org/pdf/1908.11575#page=29)
bounds the number of sign vectors, including zeros, by
$(8eDs/m)^m$ for $s\ge m$ polynomials of degree at most $D$ in $m$
variables. This gives $(C n^{10})^n$ possibilities here. Each unlabelled
bit table gives at least $n!$ distinct augmented sign vectors. Rotate
one realization to make first coordinates different, then permute its
labels. The coordinate order distinguishes all permutations, even for
tables with symmetries.

For a bad set use Section 1. Assign every original point to the first
block in the process that generates it, including as original members
of the block. The number still unassigned at the end of round $i$ is at most $n/2^i$.
The sum of the block indices is at most $2n$ as in Section 4. Writing the indices in unary with terminators
takes at most $2n$ bits (use $i-1$ ones and a zero). Within that block
a slot index costs a choice from at most $Ck^{10}$ possibilities.
Together with the table list of Section 3 these choices determine all
equalities, proving the bound.

**Ten independent choices per point.** Reserve $r-6$ padding labels
and ten disjoint pools of $u=\lfloor n/\log n\rfloor$ anchor labels each.
For large $n$ this leaves $m=n-10u-(r-6)=(1-o(1))n$ new points.
Each new point chooses one label in every pool. No two such ten-tuples
may agree in more than one place. At each step earlier choices exclude
at most $45nu^8=o(u^{10})$ tuples by specifying two matching places.

The pools form two groups of five. In each, call the chosen anchors
$A,B,C,D,E$. Prescribe a circle through $A,B$ of radius $R(CDE)$,
choosing a fixed local branch. The new point $x$ is one of the
intersections of the two prescribed circles. All selections can be
made transverse. For example start with the unit circle centred at
$(1,0)$ and points $A=(1,1)$, $B=(8/5,4/5)$ on it. Take $C,D,E$ to be
the translate of $0,A,B$ by $(10,0)$. Rotate this entire template by a
quarter-turn about zero for the other group. The two circles meet
transversely at zero, neither chord is a diameter and no anchor equals
zero. Take the branches giving the intersection near zero. These choices
persist for all labels in sufficiently small open disks at the respective
template points. In those disks and for the padding points choose all
coordinates jointly algebraically independent over $\mathbb Q$.

**Private anchors.** Leave one chosen anchor from each group free
and let $K$ be the field generated by all remaining anchor and padding
coordinates. The coordinates of $x$ have transcendence degree two over
$K$. Indeed, given $x$, each free anchor is constrained to one of at
most two circles defined over an algebraic extension of $K(x)$.
For a free $A$ use the fixed pair $x,B$ and radius $R(CDE)$. For a
free $C$ use the fixed pair $D,E$ and radius $R(xAB)$. The other cases
are identical. Thus the four free coordinates, independent over $K$,
have transcendence degree at most two over $K(x)$. This proves the
claim.

For any collection of at most four points containing a new point $x$,
each other point uses at most one anchor of its tuple by the overlap
rule. Choose one such unused anchor in each group. All other points in the
collection now have coordinates algebraic over $K$. The claim rules
out coincidence, collinearity and concyclicity, successively.
Collections consisting only of anchors and padding are generic already.

To decode the first five choices for $x$, query the $r$-set consisting
of $x$, one candidate from each of the first five pools and all the
padding points. The true choices give a repeated radius. For any
wrong choice one true anchor from that group and any true anchor from
the other group are free. The private-anchor claim makes all coordinates
of this query algebraically independent. Thus all its radii are
different. Indeed a proposed equality is a nontrivial polynomial
condition, since varying a point of one triangle absent from the other
allows equality on at most two circles with the other points fixed.
The same decoding works for the second group. Hence different choices
of tuples give different bit strings. Their number is at least
$(u^{10}-45nu^8)^m=n^{(10-o(1))n}$. Division by $n!$ gives the lower
estimate when labels are forgotten.


## Implemented checks and limits

The [repository](https://github.com/srfahd/erdos-827) contains reference
code and exact small checks. The expression in Section 4 is independent
of evaluating it. The complete sign list for unrestricted $k\ge4$ has
not been computed here.

* The six points of Section 2 give exactly twelve rainbow four-subsets,
  none of size five and three radius conflicts.
* On [sallerk's projected four-cube](https://www.erdosproblems.com/forum/thread/827#post-9156),
  an exhaustive check found 400 smallest generating subsets, each of
  size seven. We checked both witness circles for every exterior point
  for each of those subsets. In this **single** configuration there
  are 40 subsets of size twelve with no rainbow seven-subset and none
  of size thirteen. This illustrates the difference between one table
  and the sum over all tables.
* The radical tests handle dependent square roots and tangencies.
  The trace tests include a multiple zero, nonreal conjugate solutions
  and a zero on the boundary of the ball. The implementation uses
  symmetric elimination for the signature, an alternative to the
  characteristic-polynomial rule in Section 5.
* A configuration on twenty anchors and two new points realizes the
  prescribed hits in exactly four out of 128 six-point queries. This
  is a check on the construction in Section 6.

The distinction between an exact arithmetic characterization and a
useful growth estimate matters here. The reconstruction reduces the
number of input coordinates considerably for large $k$. The remaining
selection problem on the generated slots is still expensive. Its
extremal size is not estimated sharply by this argument.


**Disclosure.** OpenAI Codex (GPT-6) and its agents developed and checked
the arguments at Fahd Afwallah's request. No formal certification or
independent human review is claimed.
