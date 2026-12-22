# Reconstruction from small samples with large pinned distance sets

**Fahd Afwallah · 22 December 2026 · Research note for review**

Does reconstruction by rational maps of boundedly many sampled
points force the squared distances to two pins to lie in progressions
of bounded rank and polynomial length? The following examples show
that the [reconstruction conclusion](sample-trees.md) alone gives
no such implication, even for one pin. Both examples are rainbow.
They leave open what the additional hypothesis of many equal
circumradii in large subsets might force in
[Erdős 827](https://www.erdosproblems.com/827).

For $H$ a finite planar set and $z$ any point of the real plane put
$$
          D_z(H)=\{|p-z|^2:p\in H\}.
$$
The affine rank of a nonempty finite set of reals is the dimension
over $\mathbb Q$ of the span of all its differences.

**Theorem.** For every $n\ge4$ there are two examples of $n$ points
$P$ with no three collinear and no four concyclic, each having distinct
circumradii for all unordered triples. The conclusions below hold simultaneously
for every pin $z$ and every nonempty $H\subseteq P$ of size $m$.

1. In the first example the affine rank of $D_z(H)$ is at least $m-3$.
2. In the second example all coordinates are positive integers of
   logarithmic size $O(n^4)$. Whenever
   $$
       D_z(H)\subseteq
       \left\{t_0+\sum_{i=1}^r k_i t_i:
                      k_i\in\mathbb Z,\ |k_i|\le 2^n\right\},       \tag{1}
   $$
   with arbitrary real $t_i$, one has $r\ge m-3$.

In both examples $|D_z(H)+D_z(H)|\ge\binom{m-1}{2}$ for $m\ge3$.
Moreover for **every** fixed $0<\theta<1$, a uniform sample of
$\lceil n^\theta\rceil$ points from $P$ recovers all of $P$ with
probability tending to one. Each point is the value of the same
rational map over $\mathbb Q$ on an ordered tuple of sampled
points, allowing repetitions. Recovery here means containment in
the image, which can include additional points. The map and its arity depend only on
$\theta$. Section 4 gives a variant for samples from large subsets.
For square $n$, §5 gives both examples with the additional property
that every plane algebraic curve of degree $D$ contains at most
$2D\sqrt n$ of their points.

The bound $2^n$ in (1) covers every polynomial length in the
[two-pin hypothesis](two-pins.md) for all sufficiently large $n$.
The restriction on coefficients matters for integer points. With
the pin at the origin their squared distances have affine rank at
most one, regardless of the size of the integers.

## 1. Four parameters and three relations

For $1\le j\le n$ put
$$
       P_j=(X_j,Y_j),\qquad
       X_j=\frac1{a+bj},\qquad Y_j=\frac1{c+dj}.                 \tag{2}
$$
Initially $a,b,c,d$ are indeterminates. Use $X,Y$ for the two
columns of length $n$ and $X^2,Y^2$ for their entrywise squares.

**Determinant lemma.** For every rational $3\times n$ matrix $M$
of rank three,
$$
            \Delta_M=\det(MX,MY,M(X^2+Y^2))\ne0                \tag{3}
$$
as a rational function of the four parameters.

First $MX,MX^2$ are independent over $\mathbb Q(a,b)$. The entries
of $X$ are linearly independent over $\mathbb Q(b)$ by their
distinct simple poles in $a$. Thus $MX$ has a nonzero component.
Since $\partial_a(MX)=-MX^2$, dependence would make the derivative
of the ratio of each component of $MX$ to that nonzero component
vanish. A rational function in $a$ of derivative zero belongs to
$\mathbb Q(b)$, by the quotient rule and characteristic zero.
Hence $MX$ would be a scalar function times a fixed vector over
$\mathbb Q(b)$. Taking the coefficient of $(a+bj)^{-1}$ at
$a=-bj$ would put the $j$-th column of $M$ on that same line
for every $j$, contradicting the rank.

Consequently $\det(MX,MY,MX^2)$ is nonzero. Indeed the nonzero
linear form on the middle column determined by the other two
columns stays nonzero after multiplication by $M$, by its row
rank. The entries of $Y$ are independent over $\mathbb Q(a,b,d)$
by their distinct simple poles in $c$. Finally, scaling $(a,b)$
by an indeterminate $s$ multiplies $\det(MX,MY,MX^2)$ by $s^{-3}$
and $\det(MX,MY,MY^2)$ by $s^{-1}$. These two terms cannot cancel
identically. This proves (3).

For a pin $z=(u,v)$ its squared distances form the column
$$
      D=X^2+Y^2-2uX-2vY+(u^2+v^2)\mathbf 1 .
$$
Thus any three independent rational relations with $M\mathbf 1=0$
and $MD=0$ would force $\Delta_M=0$. This implication places no
restriction on the pin, which may depend on the entire configuration.

## 2. Real points and distinct radii

Choose $a,b,c,d$ positive and algebraically independent over
$\mathbb Q$. All determinants (3) are then nonzero. On $m$
labels the space of rational coefficient vectors of sum zero
has dimension $m-1$. Its image under pairing with the squared
distance column is the rational span of all differences in
$D_z(H)$. A kernel of dimension at least three would give the
three forbidden relations after extending by zero on the other
labels. This proves the first rank bound. In particular four
points cannot be concyclic, by using their center as pin.

The abscissae are distinct. For any parameters with $b,d\ne0$
and $bc-ad\ne0$, wherever (2) is defined the points lie on
$$
                   Y=\frac{bX}{d+(bc-ad)X}.
$$
Every nonvertical line meets this graph in at most two points,
by substitution and clearing the denominator. The resulting
polynomial of degree at most two cannot vanish identically,
since its constant and quadratic terms would force both intercept
and slope to vanish, leaving the linear term $-bX$. This proves
general position.

For distinct triples $T,T'$ the difference of their squared radii
is a nonzero rational function. Indeed for any genuine triangle
the square of its circumradius is the product of its squared side
lengths divided by four times the square of its doubled area.
Choose $j\in T\setminus T'$ and specialize $b=d=1$, $c=n+1$.
Let $a$ tend to $-j$ through nearby real values where (2) is
defined. All points except $P_j$ have finite limits and every
triple of them stays noncollinear at the limit by the graph
calculation. Thus the radius for $T'$ stays bounded, whereas
the radius for $T$ tends to infinity since it is at least half
a side length incident with $P_j$. This rules out an identity
between the two squared radii. Algebraic independence now gives
the rainbow property.

## 3. Integer points

We specialize (2) again, preserving the nonvanishing in (3)
only for rank-three integer matrices with entries of absolute
value at most $B=2^{2n^2}$. Require also $bc-ad\ne0$ and all
squared-radius differences of §2 to be nonzero. These are finitely
many tests by nonzero integer polynomials after clearing denominators.
For (3) one may multiply by
$$
                   \prod_{j=1}^n (a+bj)^3(c+dj)^3 .
$$
This gives degree $O(n)$ per matrix. The radius tests have bounded
degree since each involves at most six points, with the area
denominators nonzero under the graph condition at positive parameters.

The product of all these polynomials is nonzero of degree
$L\le\exp(O(n^3))$, since there are at most $(2B+1)^{3n}$
matrices and $O(n^6)$ pairs of triples. Some tuple in
$\{1,\ldots,L+1\}^4$ makes the product nonzero. This follows by
induction on the variables using the univariate root bound on
each coordinate line. The resulting points are rational, in
general position and rainbow. Dilate them by
$$
                    q=\prod_{j=1}^n (a+bj)(c+dj).
$$
All coordinates are now positive integers at most $q$, with
$\log q=O(n^4)$. Dilation preserves the geometric properties and
multiplies (3) by $q^4$.

Suppose (1) holds with $r\le m-4$. Choose one representation per
label in $H$. Form the $(r+1)\times m$ integer matrix whose columns
are the corresponding $(1,k_1,\ldots,k_r)^{\mathsf T}$. Its
rank $h$ is at most $m-3$. Select $h$ independent columns and
$h$ rows giving an invertible minor on them. Each other column
is in their span and Cramer's rule on these rows gives an integer
relation after multiplication by the nonzero minor. All coefficients
are minors up to sign, hence at most
$$
                      h!\,2^{nh}\le 2^{2n^2}=B
$$
in absolute value. Take three of these relations. They are
independent since each uses a different extra column with nonzero
coefficient. They annihilate the ones and the squared distances
because these are in the real row span of the representation
matrix. Extending by zero gives a matrix excluded by (3), a
contradiction. This proves the second rank bound.

For either example and any $z,H$, the rational span of all integer
relations on the squared distances with coefficient sum zero and
individual coefficients of absolute value at most two has dimension
at most two by (3). Select at most two labels on which restriction
is injective on this span, using a full-rank minor of a basis.
On deleting those labels every unordered sum of two squared
distances, allowing repetition, is distinct. An equality from
two different unordered pairs of remaining labels would give a
nonzero relation in this span vanishing on the selected labels.
At least $m-2$ labels remain, giving the asserted sumset bound.

## 4. A single rational map for random samples

Fix $0<\theta<1$. Choose an odd $h=2k+1\ge3$ with $1/h<\theta$.
Use signs $\epsilon_i=1$ for $1\le i\le k+1$ and $\epsilon_i=-1$
for the other $k$ slots. Whenever
$$
                  j=\sum_{i=1}^h \epsilon_i s_i,\qquad
                  1\le s_i\le n,                               \tag{4}
$$
the input points of labels $s_i$ recover $P_j$ by applying
$$
            (w_1,\ldots,w_h)\longmapsto
                     \left(\sum_{i=1}^h\frac{\epsilon_i}{w_i}\right)^{-1}
$$
separately in each coordinate. This follows from (2) and
$\sum_i\epsilon_i=1$, and still holds after a common dilation.
The map uses only point coordinates. The labels serve to prove
existence of suitable tuples.

For each $j$ there are $\gg_h n^{h-1}$ solutions to (4).
Write $u=(n+1)/2$ and $v=(j+ku)/(k+1)$. Choose the $k$ negative
slots within $n/(20h)$ of $u$ and the positive slots except
the first within $n/(20h)$ of $v$. Then the first slot is fixed
within $n/20$ of $v$ and lies in $[1,n]$ for all large $n$,
since $n/4\le v\le 3n/4+1$.

Here is a sampling bound also applicable to subsets. Choose
$1/h<\theta_0<\theta$ and
$$
        0<\tau<\min(\theta_0,h\theta_0-1),\qquad p=n^{-1+\theta_0}.
$$
For a set of labels $A\subseteq\{1,\ldots,n\}$ and a target $j$
write $r_A(j)$ for the number of ordered solutions to (4) in
$A^h$. Suppose $r_A(j)\ge n^{h-1-\tau}$. Sample each label of $A$
independently with probability $p$ in each of $h$ independent
samples, one per slot. The number $Z$ of present solutions has
expectation $r_A(j)p^h$. Fixing one solution, agreement in any
$i<h$ specified slots leaves at most $n^{h-1-i}$ possible second
solutions by solving for another slot. Agreement in all slots
leaves one. The independent random variables are indexed by
slot and label, so that coincidences across distinct slots have
no effect. Summing by exact agreement sets of positive size gives
$$
       \frac{\operatorname{Var}Z}{(\mathbb E Z)^2}
       \ll_h n^\tau\sum_{i=1}^{h-1}(np)^{-i}
                 +n^{1-h+\tau}p^{-h}=o(1).
$$
By Chebyshev's inequality the failure probability is below $1/2$
uniformly for large $n$. Repeat independently $\lceil3\log_2 n\rceil$
times. A union bound gives success at once for every target meeting the count
condition with probability $1-o(1)$. The union of the samples
has expected size $O_h(n^{\theta_0}\log n)=o(n^\theta)$.
When $|A|\ge\lceil n^\theta\rceil$, pad the union uniformly to
that size if it fits, taking a fresh uniform sample if it does
not. The result is uniform by permutation symmetry, and the
oversize event has probability $o(1)$ by Markov's inequality.
For the full set of labels all targets meet the count condition,
as required.

For completeness let $A$ be arbitrary of size at least
$\lceil n^\theta\rceil$. Put
$F=\{j\in A:r_A(j)<n^{h-1-\tau}\}$. If $F$ is nonempty then
$$
 |F|n^{h-1-\tau}>
 \sum_{j\in F}r_A(j)\ \ge\ \sum_{j\in F}r_F(j)
       \ \ge\ \frac{|F|^{2k+2}}{(k+1)n}.
$$
Indeed the middle count over $F$ counts equal sums of two ordered
$(k+1)$-tuples in $F$, and Cauchy–Schwarz applies to at most
$(k+1)n$ possible sums. Hence $|F|\ll_h n^{1-\tau/h}$.
In particular, for every subset of size at least $n^{1-\eta}$
with $0<\eta<\min(1-\theta,\tau/h)$, the same sample size and
map recover all but a vanishing fraction with probability tending
to one, uniformly in the subset.

## 5. Examples with few points on each curve

Take $n=m^2$ where $m$ now denotes the side length of a grid.
For $j=(s,t)\in\{1,\ldots,m\}^2$ use
$$
       L_j=a+bs+ct,\qquad K_j=a'+b's+c't,\qquad
       P_j=(1/L_j,1/K_j).
$$
We require six positive parameters and $bc'-b'c\ne0$. All
conclusions of the theorem hold for suitable choices, including
the bound on the integer coordinates after a common dilation.

**Nonvanishing tests.** Index the columns of $M$ by the grid
in the order $j'=s+m(t-1)$. The determinants in (3), the area
determinants of all triples and the differences of squared radii
of distinct triples are again nonzero rational functions. To
verify each assertion, restrict the six parameters to
$$
  (a,b,c)=(\alpha-m\beta,\beta,m\beta),\qquad
  (a',b',c')=(\gamma-m\delta,\delta,m\delta).
$$
This gives $L_j=\alpha+\beta j'$ and $K_j=\gamma+\delta j'$.
All the indicated rational functions have well-defined, nonzero
restrictions by §§1–2. In particular the area denominators in
the radius comparisons remain nonzero as rational functions.
The restriction serves only to show nonvanishing of these tests.
The polynomial $bc'-b'c$ vanishes on the restriction and is
separately nonzero in the six indeterminates.

Positive algebraically independent parameters now give the
first example, using the same argument for all pins as in §2.
For the second, take the product of $bc'-b'c$, the cleared
area and radius tests, and the cleared determinants (3) for
rank-three integer matrices with entries bounded by $B$ of §3.
For the latter use $\prod_j L_j^3K_j^3$ to clear denominators.
The product is nonzero and of degree $L\le\exp(O(n^3))$ since
there are only $O(n^3)$ additional area tests of bounded degree.
Choose a tuple in $\{1,\ldots,L+1\}^6$ where the product is
nonzero and dilate by $q=\prod_j L_j K_j$. This gives positive
integer coordinates with $\log q=O(n^4)$. As in §3 the nonzero
determinants exclude four concyclic points and give the rank
bound for (1) and the sumset bound for every subset and pin.

**Curve count.** Use $q=1$ for the first example. For a nonzero
polynomial $G(X,Y)$ of total degree $D$ the polynomial
$$
        L_j^D K_j^D\, G(q/L_j,q/K_j)
$$
in $s,t$ has degree at most $2D$. It is nonzero since the
affine map to $(L_j,K_j)$ is invertible and the two reciprocal
maps are rationally invertible. If its degree in $t$ is $e$,
the leading coefficient vanishes at at most $2D-e$ values
of $s$. These cost at most $(2D-e)m$ grid points, with at most
$em$ on the other fibers. Thus every such curve contains at
most $2Dm$ points, uniformly over its coefficients.

**Sampling.** Interpret (4) coordinate by coordinate on the
grid. The same rational map works since the two denominators
are affine functions of the label. For the full grid the count
per target is $\gg_h (m^{h-1})^2=n^{h-1}$, by making the
choices in §4 independently in each
coordinate. Fixing $i<h$ slots again leaves at most $n^{h-1-i}$
solutions, since the last label is determined as a vector.
The variance and padding arguments are unchanged. For subsets,
the sums of $k+1$ labels take at most $(k+1)^2n$ values, so
the Cauchy–Schwarz argument gives the same bound on $|F|$.

## 6. Bounded populations on every curve of fixed degree

We can in fact bound the population on **every** curve of degree
$D$ by a constant depending only on $D$, while retaining the
sampling conclusion for the full input set. Let $n=2^d$ and
use the labels $j\in\{0,1\}^d$. Take two affine forms $L,K$ in
these labels with $2(d+1)$ free parameters and put
$P_j=(1/L(j),1/K(j))$. Both examples of the theorem, with the
same rank and height bounds, now admit the further conclusion
$$
          |P\cap\{G=0\}|\le 2^{\binom{D+2}{2}-2}
                    \quad(0\ne G\in\mathbb C[X,Y],\ D=\deg G\ge1).
$$
The sampling assertion also extends to large subsets as below.

**Extra tests.** As in §5, first restrict the two forms to affine
functions of $1+\sum_{i=1}^d2^{i-1}j_i$. This proves that the
previous determinant, noncollinearity and rainbow tests remain
nonzero. For each $D$ with $w=\binom{D+2}2\le d+1$ and each
affinely independent list of $w$ labels, require the square
evaluation matrix of the monomials of degree at most $D$ at
their image points to be invertible. This determinant is not
identically zero. The two forms can take arbitrary prescribed
nonzero values on these labels. There exist $w$ independent
evaluation vectors on points with both coordinates nonzero,
since otherwise a nonzero polynomial would vanish on the
entire positive quadrant. Clearing denominators by multiplying
each row by $(L(j)K(j))^D$ gives a polynomial of degree at most
$2Dw$. All these extra tests together add at most
$\exp(O((\log n)^2))$ to the product degree. Thus both the
algebraically independent specialization and the integer grid
argument of §3 go through, including the $O(n^4)$ bound on the
logarithmic size. Common dilation preserves the new tests by
column scaling.

The labels on the inverse image of a degree-$D$ curve have affine
dimension at most $w-2$, since otherwise a forbidden list exists.
This holds trivially if $w>d+1$. An affine flat of dimension $r$
meets the binary cube in at most $2^r$ points since it projects
injectively onto some $r$ coordinate axes, proving the bound.

**Sampling.** Fix $0<\theta<1$ and put $\gamma=\theta/2$.
Use the same signed reciprocal map as in §4 with a sufficiently
large fixed odd arity $h=2k+1$. For any target label the number
of representations (4) is exactly $B_h^d$ with
$B_j=\binom{j}{\lfloor j/2\rfloor}$. Indeed, in each coordinate
complement the bits in the $k$ negative slots. The required
ordinary sum of $h$ bits is now $k$ or $k+1$. Prescribing any
$i$ slots leaves at most $B_{h-i}^d$ representations.
For all $1\le i\le h$ we have
$$
             B_{h-i}/B_h\le 2^{-(1-\gamma/2)i}.
$$
For $i\le h/2$ use $B_{j-1}/B_j\le(1+1/j)/2$ on the successive
ratios with $j>h/2$. For $i>h/2$ use $B_h\ge2^h/(h+1)$ and
$B_{h-i}\le2^{h-i}$. Both suffice for all large $h$.

Taking $p=n^{-1+\gamma}$, the variance calculation of §4
for the full set gives
$$
 \frac{\operatorname{Var}Z}{(\mathbb E Z)^2}
 \le\sum_{i=1}^h\binom hi p^{-i}(B_{h-i}/B_h)^d
 \le\sum_{i=1}^h\binom hi n^{-\gamma i/2}=o(1).
$$
Repetition, the union bound and uniform padding apply as before
because $n^\gamma\log n=o(n^\theta)$. Thus for every fixed
$\theta>0$ below one, the same sequence of configurations admits
recovery from a uniform sample of size $\lceil n^\theta\rceil$
with probability tending to one.

**Large subsets in the binary example.** Put $C=\{0,1\}^d$
and $A\subseteq C$. Use $r_A(j)$ for the number of ordered
representations of a label and
$E(F)=\sum_{j\in F}r_F(j)$. On the unit torus with normalized
measure put $f_F(t)=\sum_{j\in F}\exp(2\pi i j\cdot t)$.
By orthogonality $E(F)=\int |f_F|^{h+1}$, since both sides
count equal sums of two ordered $(k+1)$-tuples in $F$. Thus
for any $F\subseteq A$, Hölder gives
$$
 |F| B_h^d=\sum_{j\in F}r_C(j)
 =\int \overline{f_F} f_C^{k+1}\overline{f_C}^{\,k}
 \le E(F)^{1/(h+1)}(n B_h^d)^{h/(h+1)}.
$$
In particular $E(F)\ge |F|^{h+1}B_h^d/n^h$. For $0<\tau<\gamma/2$
take $F=\{j\in A:r_A(j)< n^{-\tau}B_h^d\}$. Summing this
inequality for the counts over $F$ and using $r_F\le r_A$ gives
$|F|\le n^{1-\tau/h}$. For the other targets in $A$ the same
relative variance bound loses at most a factor $n^\tau$ since
the number of completions with fixed slots can only decrease.
It is still $o(1)$. Thus the large-subset conclusion of §4
holds here as well with $\eta<\min(1-\theta,\tau/h)$.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments under Fahd Afwallah's direction. They await external review.
