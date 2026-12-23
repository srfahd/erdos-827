# Quantitative tests with logarithmically many conjugates

**Fahd Afwallah · 23 December 2026 · Research proof for review**

[Galois labels](galois-labels.md), abbreviated G, gives qualitative
nonconcentration on a fixed number of conjugate axes. Here we sample
$O(\log n)$ embeddings. There are two ways to get a power estimate
from the same arithmetic hypothesis.

* Project linearly to a fixed dimension. A single hypersurface of
  bounded degree then suffices for the test.
* Keep the original coordinates. Require a positive fraction of
  successful tests on disjoint blocks of fixed size. There is also
  a version in which each test can use the entire earlier history.

In each case **one bounded tuple of anchors describes all the
successful labels**. The assertions about finite sets of algebraic
numbers are unconditional. The application to circumradii in §5
uses U5. Section 6 shows a limitation of orbit estimates alone for
one hypersurface in the original coordinates.

## 1. Setup and a rank test

Let $U$ be a set of at most $n^a$ elements of a finite Galois
extension $K/\mathbb Q$, where $a$ is fixed, $n\ge2$. As in G §2,
a set of values is described with bound $D$ if there is a common
tuple $s$ of at most $D$ anchors from $U$ and for each value $u$
a polynomial $f_u$ of total degree at most $D$ with coefficients
in $K$ individually of degree at most $D$ over $\mathbb Q$ such
that
$$
                f_u(s,u)=0,\qquad f_u(s,Y)\not\equiv0.
$$
All bounds below are independent of $K$. Write $G_K$ for the
Galois group. The samples $\sigma_j$ are independent uniform
elements of $G_K$. We indicate where one can fix the first
embedding to be the identity.

Say a tuple $v=(u_1,\ldots,u_r)$ passes the degree-$B$ test
if no nonzero polynomial in its $r$ entries of total degree at
most $B$, with coefficients in $K$ individually of degree at
most $B$ over $\mathbb Q$, vanishes at $v$.

**One draw.** Fix $r,b\ge1$ and $0<\eta<1$. For a sufficiently
large $B=B(r,b,\eta)$, if $v$ passes the test then for every
nonzero complex polynomial $P$ of degree at most $b$,
$$
                         \Pr[P(\sigma v)=0]<\eta .            \tag{1}
$$
In fact take the vector of all monomials through degree $b$
in $v$. An event of mass at least $\eta$ would put that fraction
of its orbit in the hyperplane of $P$. By G §1 some conjugate
belongs to a subspace of that hyperplane defined by equations
over $K$ with bounded individual coefficient degrees. Choose
one nonzero equation and apply the inverse conjugation. Its
slots are distinct monomials, giving the prohibited polynomial
for $B$ large enough. This includes polynomials chosen using
arbitrary information independent of the current draw.

**Several draws.** For any fixed $h$ and nonzero polynomial
$P$ of total degree at most $b$ in $h$ tuples of $r$ variables,
$$
        \Pr[P(\sigma_1 v,\ldots,\sigma_h v)=0]<h\eta .         \tag{2}
$$
Choose a nonzero coefficient polynomial when expanding in the
last tuple. It vanishes on the earlier draws with probability
at most $(h-1)\eta$ by induction. Otherwise use (1) conditionally.
This also works for a polynomial fixed before the $h$ draws.

**Choosing anchors.** If a subset $A\subseteq U$ contains no
$r$-tuple passing the degree-$B$ test, it is described with bound
$\max(B,r,1)$. Choose a maximal passing tuple in $A$, starting
with the empty tuple. Its length is less than $r$ since every
subtuple passes. For any further value, a polynomial preventing
extension remains nonzero as a polynomial in that last variable
after substituting the preceding tuple. Otherwise a nonzero
coefficient polynomial would have vanished on a passing tuple.
Use these relations over the chosen anchors and the linear
identities for the anchors themselves.

## 2. A generic linear projection

Fix positive integers $h,d$ and set $r=\binom{h+d}{d}$. For
$m=\lceil C\log(2n)\rceil$ use the vectors
$$
                   X_m(u)=(\sigma_1 u,\ldots,\sigma_m u).
$$
For $C$ sufficiently large in terms of $a,h,d$ the following
holds with probability $1-O(n^{-2})$. For a generic linear
projection $\pi:\mathbb C^m\to\mathbb C^h$ and **every**
nonzero polynomial $F$ of degree at most $d$, the set
$$
                 \{u\in U:F(\pi X_m(u))=0\}                    \tag{3}
$$
is described with a bound depending only on $h,d$.

Indeed fix a passing $r$-tuple with $B$ large enough for (1)
at $b=1$ and $\eta=1/4$. The $m$ rows $\sigma_jv$ span
$\mathbb C^r$ except with probability at most
$\sum_{i=0}^{r-1}\binom mi 4^{-(m-i)}$. Until the span is
full, a nonzero linear functional killing it can be chosen
from past information, so each failure to increase rank
has conditional probability at most $1/4$. Sum over the
possible steps of rank increase. A union bound over $n^{ar}$
tuples gives the stated probability, taking $C$ large.

Thus the $r$ vectors $X_m(u_i)$ are independent for every
passing tuple. For each such tuple a linear map can send the
vectors to arbitrary points of $\mathbb C^h$. Some choice of
$r$ points gives independent evaluation rows on all monomials
through degree $d$, since no nonzero polynomial vanishes
everywhere. Hence the corresponding determinant is a nonzero
polynomial in the entries of the linear map. A generic projection
keeps all these determinants nonzero simultaneously. One can
even fix a rational projection before sampling, avoiding the
finitely many proper exceptional sets from all possible samples
and independent tuples for the given data.

No set (3) then contains a passing $r$-tuple. Apply the anchor
observation of §1. The proof also works with the first embedding
fixed at the identity, by using the remaining rows for rank.
Generic linear projection here need not preserve coordinatewise
multiplication.

**A test in the original product space.** On the same event
every algebraic set in $\mathbb C^m$ of dimension less than
$h$ and sum of degrees of all irreducible components at most
$d$ captures only a set of labels described with bounded
parameters. Indeed, the closure of its linear projection to
$\mathbb C^h$ lies on a nonzero polynomial of degree at most
$d$. As in G §4, linear projection does not increase the degree
of each component's image closure. Project each image component
generically to a space of dimension one higher than its own,
pull back the hypersurface equation and multiply the results.
Thus (3) applies even to sets chosen after seeing all the
unprojected entries.

## 3. Unprojected coordinates in disjoint blocks

Fix $h,d\ge1$ and $0<\gamma\le1$. Use $m=hs$ axes in
$s=\lceil C\log(2n)\rceil$ consecutive blocks of $h$.
Write $X^{(j)}(u)$ for the $h$ entries in block $j$.
For $C$ sufficiently large in terms of $a,h,d,\gamma$,
with probability $1-O(n^{-2})$ we have the following
simultaneously for **all** choices of nonzero complex
polynomials $F_j$ of degree at most $d$. The set
$$
          A=\{u:\#\{j:F_j(X^{(j)}(u))=0\}\ge\gamma s\}         \tag{4}
$$
is described with a bound depending only on $h,d,\gamma$.
The polynomials can differ between blocks, can ignore any
coordinates, and can be chosen after all the draws.

Let $r=\binom{h+d}{d}$ and $\rho=(\gamma/2)^r$.
For a fixed passing $r$-tuple the probability that its degree-$d$
evaluation rows in a block are singular is at most $h\eta$ by
(2) with $b=rd$. Indeed the determinant is nonzero as a formal
polynomial by the evaluation argument of §2. Choose $\eta$
so small that $2(h\eta)^\rho<1/2$, and then fix $B$ as in
§1. The probability of singularity in at least $\rho s$
blocks is at most $2^s(h\eta)^{\rho s}$. A union bound over
all tuples shows that with the asserted probability no passing
$r$-tuple can have a common hit in $\rho s$ blocks, for any
choices of the polynomials.

Now let $q=\lceil 2r/\gamma\rceil$. If $A$ contained a
passing $q$-tuple, its $q$ labels would give at least
$\gamma sq$ hits. Writing $a_j$ for their number in block
$j$, discrete convexity gives
$$
     \sum_j\binom{a_j}{r}
        \ge s\binom{\lfloor\gamma q\rfloor}{r}
        \ge s(\gamma/2)^r\binom qr .
$$
Some $r$ of the labels would therefore hit together in at least
$\rho s$ blocks. This is impossible since that subtuple passes
and a common hit forces a singular determinant. Apply the
anchor observation to $A$ with $q$ in place of $r$.
The same proof allows disjoint blocks chosen independently of
the draws. If the first axis is fixed, discard its block and
use $\gamma/2$ on the others for sufficiently large $n$.

One can also use **all** ordered $h$-tuples of distinct axes
among $m\ge C'\log(2n)$, requiring a $\gamma$ fraction of
these tests to succeed, with a different polynomial allowed
on every tuple. To see this, for any passing $r$-tuple of labels
consider the fraction of these blocks having singular determinant.
If it is at least $\rho$, a random permutation of the axes,
split into $\lfloor m/h\rfloor$ disjoint ordered blocks and
an unused remainder, has expected singular fraction at least
$\rho$. Its singular fraction is at least $\rho/2$ with
probability at least $\rho/2$. Apply the independent block
estimate for the singular fraction at $\rho/2$, using smaller
$\eta$ if necessary, and divide by $\rho/2$. This gives the
same exponential bound up to constants. A union bound over
label tuples and the preceding convexity argument finish.
One fixed axis can be omitted since a vanishing fraction
of all blocks contains it.

## 4. Tests using the entire preceding history

The following version allows polynomials in a growing number
of unprojected entries. Fix $r,d\ge1$, $0<\gamma\le1$, and
$m=\lceil C\log(2n)\rceil$. Before drawing $\sigma_j$,
supply a row
$$
       A_j(u,Y)\in\mathbb C[Y]^r,\qquad \deg_Y A_j\le d
$$
for every $u\in U$. Its coefficients may depend on $u$ and
on **all** earlier draws. After the draws choose arbitrary
columns $c_j\in\mathbb C^r$. Count a hit at $j$ when
$$
          A_j(u,\sigma_j u)c_j=0,\qquad
          A_j(u,Y)c_j\not\equiv0 .                            \tag{5}
$$
For each fixed rule for supplying these rows, with probability
$1-O(n^{-2})$ the labels hit at least $\gamma m$ times are
described with a bound depending only on $r,d,\gamma$,
simultaneously for all choices of the columns. Here $C$ may
also depend on $a$. A fixed initial axis can again be ignored.

For example, the rows can consist of fixed lists of polynomials
in the entries $\sigma_i u$ for $i\le j$, using $Y$ for the
last entry. One may use $1,Y,Y^2$ and the running sums
$\sum_{i<j}(\sigma_i u)^b$ for a fixed range of $b$. There
is no degree bound in the earlier entries. Only the number
of templates and the degree in the fresh entry are bounded.
The nonidentity in (5) prevents a hit from testing just
earlier entries.

To prove this, fix a passing $r$-tuple $v=(u_1,\ldots,u_r)$
and condition on the past. Form the square matrix with rows
$A_j(u_i,Y_i)$ in independent variables $Y_i$. If its rank
over the rational function field is zero, simultaneous hits
are impossible. Otherwise choose a nonzero minor of maximal
size $k$. We claim that simultaneous hits require this minor
to vanish at $Y_i=\sigma_j u_i$.

Indeed suppose it remains nonzero. For $k=r$, any column
annihilating the matrix must be zero. For $k<r$ take any row
outside the chosen $k$ rows and allow its own variable to
range freely, holding the chosen rows fixed at their sampled
values. All minors of order $k+1$ vanish identically, so
this entire variable row belongs to the span of the chosen
rows. A column killing those rows would give an identity
on the extra row, contrary to (5).

The minor is fixed before the draw, of total degree at most
$rd$. Hence (1) bounds its conditional vanishing probability
by $\eta$. As in §3 take $\rho=(\gamma/2)^r$ and choose $\eta$
with $2\eta^\rho<1/2$. Successive conditioning and a union
bound over steps give at most $2^m\eta^{\rho m}$ for the
necessary minor failures on at least $\rho m$ steps. Sum
over tuples and use the same convexity and anchor argument.
The columns may be chosen after seeing the draws. The rule
for constructing the rows must be fixed in advance.

## 5. Quantitative application to repeated circumradii

Use a real algebraic realization as in G §4 and take $U$ to
be the set of labels $u=4R^2$ of the triangles of $n$ points
in general position. Thus $a=3$ suffices. Write $m_u$ for
the multiplicity of $u$, $E=\sum_u m_u^2$ and $w_T=m_{u_T}/E$
for the weight of triangle $T$ of label $u_T$. The conclusions
below hold under U5, the input of
[the label-degree theorem](../label-degree.md), called LD.

Use any one of §§2–4 with the same sampled axes throughout.
For each vertex or side, one choice of tests specifies a set
of successful labels. The following restrictions apply to
**every** such choice, also when several are allowed.

* In §2 use (3) with a projection in the simultaneous generic
  open set of that section. The polynomial may be chosen
  after sampling. An arbitrary projection is not allowed.
* In §3 use (4) with the disjoint blocks fixed independently
  of the draws. Alternatively use the stated fraction of
  **all** ordered blocks of distinct axes. In both versions
  the polynomials can be chosen after sampling.
* In §4 require at least $\gamma m$ hits in (5), including
  its nonidentity condition. Fix the rule for supplying the
  rows before sampling. The columns remain free afterwards.

The probability can be made $1-O(n^{-A})$ for any fixed $A$
by increasing $C$ in the proofs. Thus a union bound allows
polynomially many prespecified block schedules and row rules,
including separate ones at each vertex or side. The choices
within this collection may depend on the sample. On this
event every successful set has a description with a bounded
tuple of anchors as in §1.

For the triangles whose label succeeds at one of their vertices,
the [vertex theorem](vertex-scale.md) applies, taking the anchors
from §1 as the common parameters at that vertex. Nonreal
coefficients can be handled by real and imaginary parts as in
G §4. Hence for this family $\mathcal H$,
$$
      \sum_{T\in\mathcal H}w_T
        =\frac{\sum_u m_um_u(\mathcal H)}E
        \ll \sqrt{n^{14/3}/E}.                               \tag{6}
$$
This is a power saving for $E\ge n^{14/3+\delta}$ at fixed
$\delta>0$. More generally allow up to $B$ test choices per
vertex and accept a label successful for any one of them.
The [several-list theorem](several-lists.md) then replaces
$n^{14/3}$ under the square root by
$n^{14/3}+B n^{9/2+\eta}$ for fixed $0<\eta<1/20$.
The constants can depend on the fixed test parameters and
$\eta$, independently of the field and the configuration.

### A different test at every side

Give each **unordered side** up to $B$ choices of tests under
the same rules, and let $\mathcal H$ consist of the triangles
whose label succeeds for at least one choice at one of their
three sides. For each choice use its own anchor tuple as the
parameters of a list at the corresponding side. All anchors
are real labels and the coefficient degrees are bounded as
above. The [side-list theorem](side-lists.md) with base
$\mathbb Q$ and Cauchy–Schwarz give, for every fixed $\eta>0$,
$$
 \sum_{T\in\mathcal H}w_T
 \le \left(\frac{\sum_u m_u(\mathcal H)^2}{E}\right)^{1/2}
 \ll_\eta
       \left(\frac{n^{14/3}+B n^{9/2+\eta}}{E}\right)^{1/2}. \tag{7}
$$
As in (6) constants may depend on the fixed test parameters.
For $E\ge n^{19/4-o(1)}$, $B\le n^{1/4-\delta}$ and
$0<\eta<\delta\le1/4$, this is
$n^{-\min(1/24,(\delta-\eta)/2)+o(1)}$ or smaller.

Here is a separate count of the triangles themselves. Let
$\alpha$ be the largest size of a vertex subset with all
circumradii distinct. For one choice per side we get
$$
          |\mathcal H|\ll n^{5/2}\alpha^{15/8},\qquad
          \sum_{T\in\mathcal H}w_T
                      \ll n^{9/2}\alpha^{15/8}/E .            \tag{8}
$$
To prove it, let $V_e$ contain each vertex $x$ outside side $e$
for which the label of $xe$ succeeds at $e$. For two distinct
sides $e,f$ we claim
$$
                         |V_e\cap V_f|\ll \alpha^{15/4}.
$$
For each common completion fix a polynomial witness separately
at each side. Each specialized polynomial gives a bounded list
of candidate labels. Discard zero candidates. Only the two
anchor tuples need to be common to all these completions.
Adjoin also the coordinates of the endpoints of both sides.
Intersect the two prescribed circles as in LD §3. They are
distinct for the true solution, since otherwise at least four
original points would lie on one circle. Impose distinctness
and the nonzero side-square and determinant conditions also
on hypothetical solutions. The result is a bounded list of
positions for each common completion, even if $e,f$ share an
endpoint. Thus all triangle labels on the set $V_e\cap V_f$
have finite descriptions of bounded size over one common tuple,
by evaluation on candidate positions with nonzero denominators.
Eliminating auxiliary variables as in LD §4 gives the label
hypothesis there. The selection result LD §6 on this real
subset gives $\alpha\gg |V_e\cap V_f|^{4/15}$, with bounded
sizes harmless.

For $d_x=\#\{e:x\in V_e\}$ we get
$\sum_x d_x^2\ll n^3+n^4\alpha^{15/4}$, by summing the
intersection bound over pairs of sides and including the
diagonal. Since $|\mathcal H|\le\sum_x d_x$, Cauchy–Schwarz
proves the first inequality of (8). The second follows from
$m_u\le n^2$ by the two-circle rule. Allowing $B$ test choices
per side costs at most a factor $B$ in (8), by taking a union
over their indices.

In particular put $g=9385/8747$ from the
[general harmonic estimate](../harmonic-threshold.md).
Along a sequence with $\alpha\le n^{g/5+o(1)}$ and
$E\ge n^{6-g-o(1)}$, the right side for the weight in (8)
is at most
$$
                n^{-(3/2-11g/8)+o(1)}
                       = n^{-1729/69976+o(1)} .
$$
Thus the tests have a power saving even when chosen separately
at every side in this regime. These are restrictions on a
possible high-energy configuration. They do not prove an
improvement of the unrestricted exponent.

## 6. Why a single unprojected equation is different

Here is a limitation of arguments using only bounded descriptions.
There exist finite sets $U$ of $n$ positive real algebraic numbers,
for arbitrarily large $n$, with both properties below.

* For every fixed $D$ and all sufficiently large $n$ in the
  sequence, a set described with bound $D$ contains at most $D$
  members.
* Every two embeddings agree on at least $n/\log_2 n$ of
  the numbers.

Thus even the fixed equation $Y_1-Y_2=0$ on two raw axes can
retain a fraction larger than any negative power of $n$.
More sampled axes do not help a test allowed just to ignore
them. The example is an abstract scalar set, with no assertion
of realizability by circumradii.

Put $q=2^k$, $n=2^{q^2}$. We will use $q^2$ subfields
$K_j$ of degree $q$ inside a real multiquadratic field $K$.
Write $M(D)=\binom{2D+1}{D}$, an upper bound on the number
of coefficients in one describing polynomial. Fix integers
$D_k\le k$ tending to infinity sufficiently slowly that
$$
             D_k^{M(D_k)}(D_k+1)^{D_k+1}<q .
$$

Take $l=D_k+1$ and $N=4kl$. In $\mathbb F_2^N$ choose
$q^2$ linear maps $L_j$ to $\mathbb F_2^k$ such that any
$l$ of the maps together are surjective and the union of
their kernels is the whole space. Indeed for independent
uniform matrices the probability that a fixed $l$-tuple
of distinct maps fails the rank test is at most
$2^{kl-N}$ by a union bound over nonzero linear combinations
of rows. The probability that some choice fails is at most
$q^{2l}2^{kl-N}=2^{-kl}$. A fixed nonzero vector misses
all the kernels with probability $(1-1/q)^{q^2}\le e^{-q}$.
The union bound over $2^N$ vectors suffices since $N=O(k^2)$.

Adjoin the square roots of $N$ distinct primes to $\mathbb Q$
to obtain $K$ with Galois group $\mathbb F_2^N$. Indeed on
adjoining each successive square root, the previous products
of roots over subsets form an eigenbasis for independent sign
changes. An element whose square is a new rational prime
would have to be a simultaneous eigenvector, thus a rational
multiple of one of those products, impossible by valuations.
Let $K_j$ be the fixed field of $\ker L_j$. By construction
any $s\le l$ of these fields have compositum of degree $q^s$,
and any two embeddings of $K$ coincide on at least one $K_j$.

Take $n/q^2$ distinct positive numbers from each $K_j$.
For each $j$ and intermediate field $E'\subset K$ with
$[E'K_j:E']>(D_k+1)^{D_k+1}$, require the monomials of total
degree at most $D_k$ in any at most $D_k+1$ distinct chosen
numbers of $K_j$ to be linearly independent over $E'$.

To justify simultaneous choices, use rational coordinates on
a basis of $K_j$ over $\mathbb Q$. For any one requirement
the independence is an open rank test given by finitely many
polynomial minors, expressing the monomials on a basis of
$K$ over $E'$. To satisfy any one test on a tuple of length
$s$, use the powers $\theta^{(D_k+1)^i}$ for
$i=0,\ldots,s-1$, where $\theta$ generates $K_j$ over
$\mathbb Q$. Then $E'(\theta)=E'K_j$.
Different monomials give distinct powers with exponents
below $[E'K_j:E']$. There are finitely many tests, since $K$
has finitely many intermediate fields. A rational choice
avoiding the finitely many nonzero polynomial zero sets is
possible even within the open conditions of positivity and
distinctness of all entries across all groups.

Consider now any description with $D\le D_k$. If it describes
a value $u\in K_j$ from the chosen group outside its list
of anchors, let $E_0$ be generated by the fields of the
other groups represented among these anchors. There are at
most $D$ such groups, so $[E_0K_j:E_0]=q$. Adjoin the
coefficients of the describing polynomial to $E_0$ to
obtain $E'$. Then
$$
              [E'K_j:E']\ge q/D^{M(D)}>(D_k+1)^{D_k+1}.
$$
Substituting the anchors outside the group gives a polynomial
over $E'$ in the remaining anchors and $u$. After identifying
repeated anchors it is nonzero, since it must remain nonzero
in the last variable at the actual anchors. This contradicts
the imposed independence. Thus only the anchors themselves
can be described.

On a group where two embeddings agree, every selected value
passes the fixed equation, giving the second assertion.
There is an obstruction even if a single linear equation
must use all $m\asymp\log n$ sampled axes. With probability
tending to one, every restriction to $K_1$ occurring among
the independent draws occurs at least twice, since
$m(1-1/q)^{m-1}=o(1)$. Choose nonzero coefficients summing
to zero within each group of identical restrictions.
The resulting linear equation vanishes on all $n/q^2$ values
from $K_1$. This last equation can depend on the sample.

The same example explains the restriction on disjoint blocks
in §3. Allow the blocks themselves to be chosen after the
draws, take $h=2$ and let $m\asymp\log n$ be even. Group the
axes by their restrictions to $K_1$. Make disjoint pairs
within each group and pair the leftovers arbitrarily. At most
$q$ axes were left over since there are just $q$ restrictions.
The fixed polynomial $Y_1-Y_2$ therefore vanishes on the
$n/q^2$ labels of $K_1$ in a fraction at least $1-q/m$
of the blocks, for every sample. This tends to one and
contradicts the bounded-description conclusion already at
$\gamma=1/2$ for this adaptive version.

[The accompanying experiment](../experiments/log_embeddings.py)
checks finite instances of the rank and block arguments, a
binary kernel cover, the adaptive pairing and the exponents
in (7)–(8). Run it with Python 3, with or without optimization.
These checks do not establish the asymptotic statements.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
