# Equal circumradii on nine points of a rectangular hyperbola

**Fahd Afwallah · 21 December 2026 · Research supplement for review**

This supplement to [Repeated circumradii on a rectangular hyperbola](hyperbola.md)
concerns nine distinct points on the **positive branch** of $xy=1$.
Assume general position throughout, so no three points are collinear and
no four are concyclic. A triple is a set of three point labels. A class
is a nonempty collection of triples with a common circumradius.

**Theorem 1 (cost of covering the six-sets).** Take pairwise disjoint
classes of triples, charging a class of size $b$ the cost $b-1$. If every
six-set of labels contains at least two triples from a common class, then
the total cost is at least eleven.

**Theorem 2 (multiplicity of one radius).** The largest possible number
of triangles with the same circumradius is nine. This maximum can be
attained on an arbitrarily short arc around $(1,1)$.

Partition the $84$ triples by their actual radii. If there
is no six-set with all its radii distinct, Theorem 1 gives at most $84-11=73$ distinct
radii. The cost counts equalities needed to connect the classes, with
no independence assumption. Neither theorem decides whether nine points
on one branch must contain a rainbow six-set.

The finite parts of the proofs use
[cover10.py](experiments/cover10.py) and
[multiplicity.py](experiments/multiplicity.py), with routines from
[nine.py](experiments/nine.py) and [witnesses.py](experiments/witnesses.py).
Run the following from the repository root with Python 3.10 or later,
with assertions enabled. Only the standard library is needed.

```sh
python3 experiments/cover10.py
python3 experiments/multiplicity.py
```

## 1. Geometric and order constraints

Write the points as $(e^{a_i},e^{-a_i})$ for $0\le i\le8$. When an
order is specified we use $a_0<\cdots<a_8$. A word such as $047$
denotes a set of indices. In a sign or an inequality between sums,
the same word abbreviates the sum of the corresponding $a_i$.

No sum of four distinct entries is zero. Indeed, otherwise the four
abscissae have product one. The monic quartic with these abscissae as
roots has constant term one, so dividing its equation by the square of
the variable gives a circle equation on $xy=1$, as in §5 of the main
paper. That section also gives a collinearity model for a fixed radius.
Its associated points are distinct, no four are collinear, and each
triple of the prescribed radius is collinear in the model. In particular
each class is **linear**, meaning that no pair of labels occurs twice.

Set

$$
f(u)=\log\cosh u,\qquad w_{ij}=f(a_i+a_j),\qquad
F_{ijk}=w_{ij}+w_{ik}+w_{jk}.
$$

By §1 of the main paper, $F_T=\log(R_T^2/2)$ for the radius $R_T$ of
a triple $T$. Two elementary inequalities will be used repeatedly.

* **One exchange.** For $D=\{i,j,k,l\}$ with $i<j$, the sign of
  $F_{jkl}-F_{ikl}$ is exactly the sign of the sum on $D$. After
  cancelling the common factor in the products of hyperbolic cosines,
  the difference is

  $$
  \cosh(a_j+a_k)\cosh(a_j+a_l)-
  \cosh(a_i+a_k)\cosh(a_i+a_l)
  =\sinh(a_j-a_i)\sinh(a_i+a_j+a_k+a_l).
  $$

* **Two ordered pairs.** For $i<j$, $k<l$ and four distinct indices,

  $$
  B(ij,kl)=w_{ik}+w_{jl}-w_{il}-w_{jk}>0.
  $$

  The increment of $f$ of length $a_j-a_i$ strictly increases when its
  starting point moves from $a_i+a_k$ to $a_i+a_l$, since $f'=\tanh$
  is strictly increasing.

### Finite sign test

For a fixed ordering, assign a Boolean variable $p_D$ to each of the
$126$ four-sets, true for positive sum. Raising one index by one without
creating a repeated index preserves positivity. These implications give
monotonicity under componentwise comparison of sorted four-sets.

For each class $A$ separately, consider any triple $u$ obtained from
$t\in A$ by exchanging $i\in t$ for $j\notin t$. Its score differs
strictly from the common score of $A$. The Boolean assertion $q_A(u)$
that it is greater is precisely $p_{t\cup\{j\}}$ if $i<j$ and its
negation otherwise. Every way of reaching the same $u$ from $A$ must
therefore give the same truth value. We call monotonicity and these
equivalences the **first test**.

For the **second test**, retain all the preceding constraints. If
$u=D\setminus\{j\}$ and $v=D\setminus\{i\}$ with $i<j$ both have
comparisons with $A$, then

$$
(p_D\land q_A(u))\Longrightarrow q_A(v),\qquad
(\neg p_D\land q_A(v))\Longrightarrow q_A(u).
$$

Indeed, the one-exchange rule determines which of $u,v$ has greater
score.

The routine `conditions` forms these clauses, adding the second test
when `strong=True`. The routine `possible_signs` repeatedly assigns a
literal forced by a clause with only one option left. An empty clause
means failure. If unresolved clauses remain and none forces a literal,
it tries both truth values for one unassigned variable. A sign is forced
when prescribing its opposite gives failure. These are necessary tests
only. We never infer geometric realizability from a successful assignment.

In both theorems we can identify an order with its reversal. Replacing
$a_i$ by $-a_{8-i}$ preserves increasing order and reverses the labels
without changing scores, by evenness of $f$.

## 2. Reducing the cover problem to three patterns

Assume a cover of total cost at most ten and omit singleton classes.
To generate all individual linear classes up to relabelling, start
with $012$ and adjoin any triple using no previously used pair.
After each addition apply the permutation in `nine.relabel` and discard
identical lists. This keeps at least one representative of every type
by induction, since every extension before a permutation corresponds
to an extension after it. Isomorphic duplicates are harmless.

Represent a six-set by its omitted triple. A class covers it if at
least two members avoid that omitted triple. Scanning the $84$ omitted
triples gives the following maxima, computed separately for each size.

| Class size $b$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Maximum covered | 4 | 12 | 24 | 31 | 43 | 56 | 67 | 81 | 83 | 82 |

Enumerate nonincreasing size lists with $\sum(b-1)\le10$ and sum of
the corresponding maxima at least $84$. The complete list is

$$
(9,2),\ (9,2,2),\ (7,4,2),\ (10,2),\ (9,3),\ (8,4),\ (7,5),\ (6,6).
$$

For a class $A$ let $M(A)$ be the set of omitted triples whose
complements are not covered by $A$. To test
whether a permutation carries a triple family $U$ into $V$, assign
the images of the nine labels successively, without repetition.
For every subset of one, two or three assigned labels, at least as
many triples of $V$ must contain its image as triples of $U$ contain
that subset. This necessary condition prunes the search. For a full
assignment the three-label tests guarantee inclusion. If $|U|=|V|$
this also tests isomorphism. The routine `embeddings` implements this
search.

The routine `double_tests` performs the following finite checks.

1. Two triples of a linear class use at least five labels. Thus all
   omitted triples covered by a size-two class lie in a single four-set.
   For every size-nine class, no two four-sets together contain all its
   misses as triples. This eliminates $(9,2)$ and $(9,2,2)$.
2. For $(7,4,2)$ all three separate maxima are necessary. For each
   maximal-coverage size-seven class, remove from its misses all triples
   in any one four-set. In no case do the remaining misses embed into
   the covered triples of any maximal-coverage size-four class.
3. For $(10,2)$ the misses of the ten must all lie in one four-set.
   The only possible ten up to relabelling is

   $$
   012,035,047,068,137,146,158,234,256,278.
   $$

4. For the last four lists, let $A,B$ run through all pairs of
   individual types of the indicated sizes, omitting choices with insufficient
   combined coverage. For every permutation $p$ embedding $M(A)$ into
   the complement of $M(B)$, retain $(p(A),B)$ only if the two classes
   share no triple. To compare with a displayed pair $(X,Y)$, try every
   isomorphism $p(A)\to X$ and check whether it takes $B$ to $Y$.
   Up to simultaneous relabelling only the following pairs remain.

```text
038 046 057 137 148 156 236 247 258   | 012 345 678
025 037 124 136 478 568               | 018 046 157 238 267 345
```

### The size-ten class

Use the collinearity model of §1 and take the line through $0,1,2$ as
the line at infinity by a projective change of coordinates. The other
six points are finite. Points $3,7,4$ are noncollinear, since the line
through $3,7$ already contains $1$. Choose affine coordinates
$3=(0,0)$, $7=(1,0)$ and $4=(0,1)$. By $047,137,234$ the directions
$0,1,2$ have slopes $-1,0,\infty$, respectively. From $035,278,146$
we get $5=(-r,r)$, $8=(1,s)$ and $6=(t,1)$. The triples $158,256,068$
give $r=s$, $t=-r$ and $t=s$. This forces $5=3$, a contradiction.

### The two pairs of classes

The routine `order_tests` applies all $9!$ permutations to each pair,
discarding exact duplicates and identifying reversal. It keeps the
classes in their given order. The counts are

| Sizes | Orders | After first test | After second test |
|---|---:|---:|---:|
| $(9,3)$ | 1,696 | 1 | 1 |
| $(6,6)$ | 2,544 | 2 | 0 |

For clarity, the two surviving orders after the first test for $(6,6)$
are the following pair and its interchange.

```text
014 078 123 257 368 456   | 026 035 158 167 248 347
```

Here the first test forces $2357>0$. By monotonicity $3578,3568>0$
as well, so $F_{257}<F_{357}<F_{358}<F_{368}$ contradicts the first
displayed class. This is one of the obstructions detected by the
second test.

For $(9,3)$ the surviving order is

```text
015 024 078 123 168 267 348 357 456   | 036 147 258
```

The tests force $0168,0267,0348,0357,0456>0$ and $1258<0$.
For the last sign, $0456>0$ already gives $1457,1578>0$ and thus
$F_{147}<F_{157}<F_{158}$. If $1258>0$ then $F_{158}<F_{258}=F_{147}$.
We obtain $27>0$ since $06+27>0$ and $06<27$. Also
$25+18<0<06+18$ gives $25<06<18$. Thus $25<0$.

## 3. Excluding the last order

### An additional positive pair sum

Write $D(u,v)=F_u-F_v$. Expanding in the $w_{ij}$ gives

$$
\begin{aligned}
2(w_{34}-w_{08})={}& D(057,047)+D(128,127)+D(157,147)+2D(258,248)\\
 &+ B(01,78)+B(04,12)+B(12,68)+B(36,78)+B(37,58)\\
 &+D(024,357)+D(267,168)+D(348,015)+D(348,078)+2D(147,258).
\end{aligned}
$$

The routine `certificate` checks the coefficients. The four differences
on the first line are positive by $0457,1278,1457,2458>0$, consequences
of the forced signs by monotonicity. Each $B$ is positive by §1 and
the last line vanishes by the two classes. Thus $|34|>|08|$, since
$f$ is even and strictly increasing on the positive half-line.
Together with $34+08>0$ this gives $34>0$.

### Three increments

Write $L_i=a_i$, $M_i=a_{i+3}$ and $H_i=a_{i+6}$ for $i=0,1,2$.
Put

$$
y=L_2-L_1,\qquad z=M_2-M_1,\qquad x=H_2-H_1.
$$

For $h>0$ let $\Delta_h(u)=f(u+h)-f(u)$. This strictly increases
with $u$.

First, **$z>y$**. Otherwise

$$
F_{024}-F_{015}
=\Delta_y(L_0+L_1)-\Delta_z(L_0+M_1)
 +f(L_2+M_1)-f(L_1+M_2).
$$

All arguments lie to the left of zero since $25<0$.
With $y\ge z$, the first increment is at most
$\Delta_z(L_0+L_1)$, strictly smaller than $\Delta_z(L_0+M_1)$.
Also $L_2+M_1\ge L_1+M_2$, so the last difference is nonpositive.
This contradicts equality.

Second, **$2x>z$**. If $z\ge2x$, then

$$
F_{357}-F_{348}
=\Delta_z(M_0+M_1)-\Delta_x(M_0+H_1)
 +\Delta_{z-x}(M_1+H_2).
$$

Every argument is positive by $34>0$. The last increment exceeds
$\Delta_x(M_0+H_1)$ by its later start and length at least $x$.
The first increment is positive, again contradicting equality.

Third, we claim

$$
\Delta_x(H_0+H_1)<f(H_2+L_2)-f(H_1+L_1).
$$

By $F_{168}=F_{267}$ the left side equals

$$
\Delta_y(H_0+L_1)+f(H_1+L_2)-f(H_2+L_1).
$$

Consequently the claim is equivalent to

$$
\Delta_y(H_0+L_1)<\Delta_x(H_1+L_1)+\Delta_x(H_1+L_2).
$$

Compare integrals of $f'$. Match the first $\min(x,y)$ units on the
left with the first $\min(x,y)$ units of the first interval on the
right. If $y>x$, match the remaining $y-x<x$ units with the beginning
of the second interval, using $2x>z>y$. Both matches strictly increase
the argument of $f'$. In the second match this follows from
$H_1+L_2>H_0+L_1+x$ when $y>x$. Every unused piece on the right
starts at or after $H_1+L_2=27>0$, so contributes positively. This
proves the claim.

### Contradiction for the smaller class

Let $S,R,P$ be the average values of $f'$ on the respective intervals

$$
[-L_2-M_2,-L_1-M_1],\qquad [H_1+M_1,H_2+M_2],\qquad
[H_0+H_1,H_0+H_2].
$$

We have $S>0$ since $25<0$. Both endpoints of the second interval
exceed the corresponding endpoints of the first by $2457,1458>0$.
Comparing at equal fractions of the two lengths gives $R>S$. The third
interval lies entirely to the right of the first by $1467>0$, so
$P>S$. All three four-set signs follow from $0456>0$.

By evenness of $f$ we have $w_{25}-w_{14}=-(y+z)S$. Also
$w_{58}-w_{47}=(x+z)R$ and the claim just proved gives
$w_{28}-w_{17}>xP$. Therefore

$$
F_{258}-F_{147}>-(y+z)S+(x+z)R+xP>(2x-y)S>0.
$$

This contradicts the second class and proves Theorem 1.

## 4. No ten triangles can have a common radius

Suppose ten triples have a common radius. This also covers higher
multiplicities, by choosing any ten. Generating linear classes as in
§2 and testing isomorphism by `embeddings` gives four types.
We describe the additional pruning in `multiplicity.py` before the
first sign test.

### A parity constraint on orders

Let $p$ map the original labels of a type to their ranks in a proposed
ordering. For each comparison of a triple $u$ with a member $t$ of the
class, write $i$ for the removed label, $j$ for the inserted label and
$D=t\cup\{j\}$. In the original labels let $s_D$ be the bit giving
positivity of the sum on $D$. The comparison bit for $u$ is

$$
s_D\mathbin{\oplus}[p(i)>p(j)],
$$

where $\oplus$ is addition modulo two. For two ways to obtain the
same $u$, the bits agree. Thus each such equation joins two four-sets
$D,D'$ by an edge labelled with two ordered pairs $(i,j),(i',j')$
and requires

$$
s_D\mathbin{\oplus}s_{D'}=
[p(i)>p(j)]\mathbin{\oplus}[p(i')>p(j')].
$$

It suffices to compare each way with the first one for that $u$.

Summing around any closed walk cancels all four-set bits. The two
ordered pairs on each edge are distinct, since the target triple and
the ordered pair uniquely determine the original triple. On a walk,
repetitions of a pair cancel modulo two. The routine `cycles`
records paths from a root in each component and closes each edge
using the two paths to its endpoints. The ordered pairs occurring an
odd number of times form a parity check. For each of the $9!$ orders
of each type, failure of even one check rules out that order.

After the parity checks, discarding duplicates and identifying reversal, $63$
orders remain. Applying the first sign test of §1 leaves just

$$
015,024,078,123,168,258,267,348,357,456.
$$

The same test forces the following signs.

$$
\begin{aligned}
0168,0258,0267,0348,0357,0456&>0,\\
0158,0248,1238&<0.
\end{aligned}
$$

### Eight identities with positive summands

Split into the eight possible sign choices for $0347,1256,2345$.
For each choice a short integer combination of score equalities and
strict inequalities gives a contradiction. All eight lists of summands
are in the string `proofs` in [multiplicity.py](experiments/multiplicity.py),
in lexicographic order with $+$ before $-$, beginning with $(+,+,+)$
and ending with $(-,-,-)$. The routine `certificates` checks each row
as follows.

* `Mijkl` means $B(ij,kl)$ with $i<j$ and $k<l$. It is strictly positive.
* `Euv` means $D(u,v)$ for two members of the displayed ten, each
  written as three digits. This contribution is zero.
* `Fuv` also means $D(u,v)$, now for triples differing by one exchange.
  This contribution is strictly positive. To check it, write $W$ for
  their four-set union. If the exchanged index in $u$ is larger, the
  sorted indices of $W$ dominate some known positive four-set
  componentwise. If smaller, they are dominated by a known negative
  four-set. Here the known signs include the three branch choices.
* A digit before a term gives its positive integer coefficient.
  Expand each term as a sum of the $w_{ij}$ and collect coefficients
  of unordered pairs.

For instance the row for $(+,+,-)$ is

$$
\begin{aligned}
0={}&B(01,34)+B(01,45)+B(45,67)+B(47,56)+B(56,78)+B(58,67)\\
 &+D(258,078)+D(058,158)+D(047,037)+D(037,034)\\
 &+D(138,238)+D(235,245)+D(234,235).
\end{aligned}
$$

In this row $D(258,078)=0$. The six remaining differences use
$0158<0$, $0347>0$, $0347>0$, $1238<0$, $2345<0$ and $2345<0$,
respectively. Every row has at least one strictly positive contribution
and every coefficient of every $w_{ij}$ cancels. This rules out all
eight cases and proves the upper bound in Theorem 2.

## 5. Realizing nine equal radii

Use the following nine triples.

$$
026,035,047,124,136,157,238,458,678.
$$

For each of them put

$$
Q_T(Z)=\tfrac12\sum_{\{i,j\}\subset T}(Z_i+Z_j)^2,\qquad
G_T(Z)=Q_T(Z)-1.
$$

In label order take the following centre $c$, dividing each integer by
$10^{12}$.

```text
-838848363253   283552245822   -31420234263
 943582121453   845228392728   395127044594
-241867354280   536208740919 -1044573039859
```

With the maximum vector norm and maximum absolute row sum matrix norm,
the routine `lower` checks by rational arithmetic that $A=DG(c)^{-1}$
exists and

$$
\|A\|_\infty<14,\qquad \|G(c)\|_\infty<2\cdot10^{-12}.
$$

Every pairwise separation and every absolute four-sum at $c$ exceeds
$3\cdot10^{-3}$, even allowing arbitrary repetitions in the sums.
The only floating-point conversions format the results for printing.

Each Hessian of $G_T$ has total absolute entry sum twelve. On the
closed ball of radius $\rho=10^{-10}$ about $c$, the derivative of
$Z\mapsto Z-AG(Z)$ has norm at most $L=12\|A\|_\infty\rho<1$.
Since $\|A\|_\infty\|G(c)\|_\infty+L\rho<\rho$, this map preserves
the ball. The contraction theorem gives a zero $z$ of $G$ there.
The bound $\|I-A DG(z)\|_\infty<1$ implies invertibility of $DG(z)$.
All separations and four-sum conditions persist since each sum changes
by at most $4\rho$.

Finally set

$$
C_T(t,Z)=\prod_{\{i,j\}\subset T}\cosh(t(Z_i+Z_j)).
$$

As in §1 of the main paper, $(C_T(t,Z)-1)/t^2-1$ extends analytically
to $t=0$ with value $G_T(Z)$. Apply the implicit function theorem at
$(0,z)$ to these nine equations. For sufficiently small $t>0$ their
solution $Z(t)$ gives the nine points
$(e^{tZ_i(t)},e^{-tZ_i(t)})$ in general position, with all nine
specified triangles satisfying $R^2=2(1+t^2)$. The points approach
$(1,1)$ as $t\to0$. This proves Theorem 2.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed and checked these arguments at Fahd Afwallah’s request. They await external review.
