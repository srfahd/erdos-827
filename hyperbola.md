# Repeated circumradii on a rectangular hyperbola

**Fahd Afwallah · 21 December 2026 · Partial result for Erdős 827**

A planar set is in general position if no three points are collinear and no
four are concyclic. Call a subset rainbow if all its triangles have distinct
circumradii. Let $n_k$ be the least size forcing a rainbow $k$-set in general
position, and let $H_k$ be the corresponding threshold on $xy=1$.

**Theorem.** For every integer $k\ge5$, put $m=\lfloor12(k-1)/7\rfloor$.
There are $m$ points on an arbitrarily short arc around $(1,1)$ which,
together with their negatives, are in general position and have no rainbow
$k$-set. Consequently

$$
n_k\ \ge\ H_k\ \ge\ 2\lfloor12(k-1)/7\rfloor+1 .
$$

| $k$ | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $m$ | 6 | 8 | 10 | 12 | 13 | 15 | 17 |
| Lower bound | 13 | 17 | 21 | 25 | 27 | 31 | 35 |

The same thresholds on the curve apply to every nondegenerate rectangular
hyperbola by similarity. Keeping just the positive branch gives obstructions
of size $m$ in convex position. Section 4 gives a second bound
$H_k\ge 2\lfloor11(k-2)/6\rfloor+1$ for $k\ge6$ using a radius
shared by arbitrarily many blocks. Section 5 settles the six-point
question with a fixed radius on one branch.

**Context.** [Atreides-coder](https://github.com/Atreides-coder/erdos827-hyperbola)
gives the sharp curve result $H_5=13$ and records the work of evstki.
[Ye and Tao, §6](https://zenodo.org/records/25382661/files/Ye_Tao_Erdos827_EN.pdf#page=14)
give the hyperbolic cosine formula and an implicit function argument
for the twelve-point example. We use that method. Our contribution is
a collection of larger systems of equalities, their rigorous realization
and the construction for general $k$. The $k=5$ case is included to
make the proof self-contained. In the unrestricted plane
[Ranbaixin's lattice construction](https://github.com/Ranbaixin/distinct-circumradii-lower-bound/blob/5fe4bea576d09f87afb7f7a8319f263b048c546f/PAPER.md)
gives a stronger asymptotic lower bound. We do not determine the sharp
growth in [Erdős 827](https://www.erdosproblems.com/827).

## 1. Prescribing one radius

For nonzero real $a,b,c$ write $P(a)=(a,1/a)$. If they are distinct,
twice the area of their triangle is
$|(a-b)(b-c)(c-a)/(abc)|$, by the coordinate determinant. Since
$|P(a)-P(b)|^2=(a-b)^2(1+(ab)^{-2})$, its circumradius satisfies

$$
R^2=\frac{(1+a^2b^2)(1+a^2c^2)(1+b^2c^2)}{4a^2b^2c^2}.
$$

Place two points with label $i$ at $\pm(e^{tZ_i},e^{-tZ_i})$.
For any three different points, $R^2/2$ equals the product of the
three factors $\cosh(t(Z_i+Z_j))$, one per pair of positions in
the triple. This is independent of every sign, including when a
label occurs twice. A rainbow set of size at least four therefore has
distinct labels. Indeed, given both signs and two other points, the
two triangles obtained by choosing either sign have the same radius.

For a triple $T$ of distinct labels let $C_T(t,Z)$ denote that product.
The function $(C_T(t,Z)-1)/t^2$ extends real analytically to $t=0$,
where it is

$$
Q_T(Z)=\tfrac12\sum_{\{i,j\}\subset T}(Z_i+Z_j)^2
=\tfrac12\left(\sum_{i\in T}Z_i^2+\left(\sum_{i\in T}Z_i\right)^2\right).
$$

Take a list of triples with first entry $T_0$. Let $F$ have the
components $Q_T-Q_{T_0}$ for all remaining entries. Suppose $F(z)=0$
and a square minor of its Jacobian using every row is invertible.
Freeze all coordinates outside this minor. Apply the implicit function
theorem at $(0,z)$ to the differences $(C_T-C_{T_0})/t^2$.
There are analytic $Z(t)$ with $Z(0)=z$ making all the listed radii
exactly equal for sufficiently small $t>0$.

We require the coordinates of $z$ to be distinct and nonzero, and
every sum of four of them, using each at most twice, to be nonzero.
These strict conditions persist. A line meets the curve in at most two
points. Substituting $y=1/x$ into a circle equation and multiplying by
$x^2$ gives a monic quartic of constant term one. Four concyclic
points would have product of abscissae one, impossible even in absolute
value by the four-sum condition. Thus the points are in general position.

## 2. Seven lists of triples

Use zero-based indices. A word such as $047$ denotes the set
$\{0,4,7\}$. In a cyclic list, add the indicated shifts to every
index modulo $m$. In each row **all** listed triples must have one
common radius. Write $r$ for the desired upper bound on the size of
a rainbow subset of that block.

| $r$ | $m$ | Triples | Frozen indices |
|---:|---:|:---|:---|
| 4 | 6 | $024,035,125,134$ | $3,4,5$ |
| 5 | 8 | $012,034,056,135,147,237,246$ | $0,1$ |
| 6 | 10 | $047,058,069,129,136,178,238,257,349,456$ | $0$ |
| 7 | 12 | $012,035$ with all even shifts | $8$ |
| 8 | 13 | $013$ with all shifts | $9$ |
| 9 | 15 | $013$ with all shifts | $13$ |
| 10 | 17 | $013$ with all shifts | $2$ |

We check that every $r+1$ labels contain at least two listed triples.

* For $m=6$, each label occurs twice, so deleting one leaves two
  triples. For $m=8$, each label occurs at most three times. Any two
  of the five labels of degree three occur together. Deleting two
  labels therefore destroys at most five of the seven triples.
* For $m=10,12$, every label occurs three times. Join two labels
  if they **never** occur together. For $m=10$ this graph has
  no triangles, as is seen from the list. Thus deleting three
  labels destroys at most eight triples. For $m=12$, each edge has
  at most one common neighbour of its endpoints. To check this,
  the neighbours of $0,1$ are respectively $\{4,6,7,8,9\}$ and
  $\{4,5,6,7,9\}$, with the other lists obtained by even shifts.
  Four deleted labels therefore include at least two pairs occurring
  in triples. Otherwise the graph on the four contains a complete
  graph minus one edge. The twelve deleted incidences destroy at
  most ten triples, even if both pairs belong to the same triple.
* For $m=13,15,17$ delete $d=4,5,6$ labels respectively. A clockwise
  gap of at most three between successive deleted labels places
  them in a common triple. At least $1,2,3$ such gaps occur,
  respectively. Indeed with $s$ short gaps the circumference is at
  least $s+4(d-s)$. Each short gap saves one from the crude count
  $3d$ of destroyed triples. If two gaps use one triple then all
  three of its labels were deleted, saving two. A triple cannot
  account for three gaps since $d>3$. At most $m-2$ triples are lost.

These arguments use only the prescribed equalities. We never need to
exclude additional coincidences of circumradii.

## 3. Exact realization and union of blocks

Here are the rational centres $y$ for §2 in label order. Use the first
row as written. Divide the other rows by $10^{10}$. Continuation
lines belong to the same row.

~~~
 4   -67 -75 33 5 53 -3
 5   3158986698 -4783747585 -3554446988 369122047
     3526621473 -2239977089 4874477847 -3626448256
 6   4508566105 2881793552 -4128511944 -3324397885 771500453
     -2443052463 -4147633683 733953449 2788280905 -3345457205
 7   1420667158 -2796704243 -3224269912 4372264005
     -2943283492 -1576507762 -905229949 -514535211
     5143083254 -1910642232 -3358689185 -2651868565
 8   6202839018 3281943624 -7397765817 656194100 -4208997097
     -2737996402 -6225439351 -3708902766 -1266849603
     10000000000 -5410745288 -6894172868 -4815497427
 9   -6722771106 -5407112183 3724637592 3689285495 8416258232
     3515231741 -6938973744 -4397856473 8528021551 1957978864
     -7482166957 -1518211828 -3726827337 10000000000 -5419171938
10   4584900168 9223852196 -10000000000 -4004294972 4442816175
     8445754910 -9768956346 -1746653268 -4369492937 586993279
     -6360409617 -7898332399 -6079812397 9753127353
     3731735879 4465258441 -3718162464
~~~

Take $T_0$ to be the first displayed triple (shift zero). In free
coordinates let $A=(DF(y))^{-1}$. Use the maximum norm on vectors
and maximum absolute row sum on matrices. In all seven cases,

$$
\|F(y)\|_\infty<5\cdot10^{-10},\qquad \|A\|_\infty<80.
$$

All absolute coordinates, pairwise separations and admissible absolute
four-sums exceed $10^{-4}$. These finite tests use rational arithmetic.
For reproducibility, for each triple take derivative entry
$y_i+\sum_{j\in T}y_j$ if $i\in T$ and zero otherwise. Subtract the
first row from the others, remove the first row and frozen columns,
invert by elimination and check by multiplication. For the sums,
enumerate four positions in the concatenation of two copies of $y$.
[The exact verifier](https://github.com/srfahd/erdos-827/blob/ca51f8ff49edbdaa3c054e6f7688e7b84762784a/experiments/witnesses.py)
also checks all 16,743 selections of labels in §2.

Each $Q_T$ has Hessian of total absolute entry sum twelve. On the
closed ball of radius $\rho=10^{-7}$ about $y$ with frozen entries fixed,
the map $x\mapsto x-AF(x)$ has derivative norm at most
$L=80\cdot24\rho<0.0002$. It moves the centre by less than
$4\cdot10^{-8}$. Since this plus $L\rho$ is less than $\rho$, the ball
maps into itself. The contraction theorem gives a zero $z$. The Jacobian
there is invertible since $\|I-A DF(z)\|_\infty<1$. The strict separation
conditions survive the move, so §1 applies.

**Combining the rows.** Write $k-1=7q+r$ with $4\le r\le10$ and
$q\ge0$. Use $q$ blocks of capacity seven and one of capacity $r$.
In block $b$ use the parameter $\lambda_b t$ throughout, so the
exponents are $\lambda_b t Z_{bi}(\lambda_b t)$. Choose the positive
scales to avoid equal limiting labels $\lambda_b z_{bi}$ across blocks
and all vanishing mixed four-sums. These conditions exclude finitely
many proper hyperplanes. Indeed every mixed four-sum has a block
represented once or is split two and two. No coordinate is zero and
no pair sums to zero, since doubling such a pair would violate the
four-sum test. This proves general position for small $t>0$. The
capacities add and the number of labels is
$12q+\lfloor12r/7\rfloor$. This proves the theorem.

## 4. A single prescribed radius for arbitrarily many points

**Second theorem.** For $k\ge6$ there are $\lfloor11(k-2)/6\rfloor$
points on an arbitrarily short arc around $(1,1)$, in general position,
and **one fixed radius** such that every $k$ points contain at least
two different triangles of that radius. The points can again be doubled
by signs without a rainbow $k$-set. Thus
$H_k\ge 2\lfloor11(k-2)/6\rfloor+1$.
The common-radius assertion concerns the positive branch.

We need multiple copies with identical prescribed radius and distinct
coordinates. Use eleven labels, with $a$ denoting index ten. Mark the
following ten triples and use $09a$ as an auxiliary eleventh triple.

$$
012,\ 034,\ 056,\ 135,\ 246,\ 789,\ 14a,\ 25a,\ 37a,\ 68a .
$$

Set $G_T=Q_T-1$ on all eleven triples and let $B=DG(y)^{-1}$.
The following centre has denominator $10^{12}$.

~~~
 891908240713 -503311385014 467393940905 -93618231990
 263086770690 -584640732339 484914694793 1141479358895
 -589623996971 -589851433784 -787799876956
~~~

Using the rational tests of §3 with no row subtraction or freezing gives

$$
\|G(y)\|_\infty<2\cdot10^{-12},\qquad
\|B\|_\infty<8,\qquad
\min_i |B_{i,10}|>1/50.
$$

All pairwise separations and absolute four-sums exceed $2\cdot10^{-4}$,
now allowing **arbitrary repetitions** in the sums. The same contraction
proof on the ball of radius $10^{-10}$ has Lipschitz bound
$L=8\cdot12\cdot10^{-10}$ and displacement at the centre at most
$16\cdot10^{-12}$. At the resulting zero $z$,
$\|DG(z)^{-1}-B\|_\infty\le8L/(1-L)<10^{-6}$ by the geometric series.

Apply the implicit function theorem with parameters $t,s$ to
$(C_T-1)/t^2=1$ on the marked triples and $(C_{09a}-1)/t^2=1+s$.
At $(0,0)$ the derivative of the solution $Z(t,s)$ with respect to
$s$ is the last column of $DG(z)^{-1}$. Every entry is nonzero.
In one sufficiently small rectangle each coordinate is therefore
strictly monotone in $s$ at fixed $t$, and different indices stay
in disjoint intervals. Shrink the rectangle so that every four-sum
remains nonzero even when the four terms use different parameter
values. This is possible by the unrestricted test at the centre.

Fix small $t>0$. Arbitrarily many copies with distinct nearby $s$ are
now compatible in general position. All their marked triples have
$R^2=2(1+t^2)$.

**Counting.** In one copy restrict to one of the following sets of
labels. The second row bounds the number one can take while avoiding
all marked triples.

| Labels | $0$ | $012$ | $0123456$ | $01234567a$ | All eleven |
|:---|---:|---:|---:|---:|---:|
| Bound | 1 | 2 | 4 | 5 | 6 |

In the seven-label core at least three deletions are necessary to
hit the first five triples. Deleting label zero leaves two disjoint triples,
and without deleting zero each deletion hits at most two. In the nine-label
restriction, three deletions would all have to be in the core. They
must meet $14,25,37$ and $12,34,56$, forcing $135$ or $246$, each
missing the other. On all eleven labels four deletions would require
three in the core and one in $789$. They must meet $14,25$ and
at least one of $3,6$ to hit $37a,68a$. The same contradiction
results.

For $d=k-2$ use copies with bounds summing to $d$. For $d=4,\ldots,9$
take respectively $(4),(5),(6),(6,1),(6,2),(5,4)$. Adding a copy of
bound six adds eleven labels, giving $\lfloor11d/6\rfloor$ for every
$d\ge4$. Any $d+1$ labels contain a marked triple. Any $d+2$ contain
at least two, since deleting one member of a unique marked triple
would leave none. This proves the second theorem.

## 5. How far can one radius go?

**Proposition.** On the positive branch in general position, eight is
the maximum size for which one fixed radius occurs twice or more
in every six-set. On fourteen such points, a list of triples of a
single radius meeting every nine-set twice or more has size at least sixteen.

Row $r=5$ of §2 gives the lower example. For squared abscissa
$x>0$ and $S=4R^2$ associate the point

$$
\left(1/x-x,\quad x^2+x^{-2}-S/x\right).
$$

Three such points are collinear exactly when the three original points
have circumradius $R$. In fact the first coordinate is strictly decreasing,
and the line $Y=A X+B$ cuts out

$$
x^4+A x^3-B x^2-(S+A)x+1=0.
$$

Given three distinct positive roots $x,y,z$, the fourth is $1/(xyz)$.
The sum of the four roots and their reciprocals is $S$, precisely the
formula of §1 after expansion. Conversely that formula gives a quartic
of this form by taking those four roots. No four associated points are
collinear. Otherwise the four original positive abscissae have product
one. The monic quartic with those abscissae as roots has constant
term one, so dividing by the square of the variable gives a circle
equation on $xy=1$, contrary to general position.

Thus the triples of a given radius form a linear system, meaning each
pair occurs at most once. On any subset of at least four labels some
pair occurs in no triple **within that subset**, by the
[Sylvester–Gallai theorem](https://mathworld.wolfram.com/SylvestersLineProblem.html).

**Nine labels.** Write $b$ for the number of triples. On eight labels,
five linear triples cannot leave two after every pair of deletions.
If one label has degree three, delete it with another of degree at least
two. If all degrees are at most two, at least seven have degree two,
and some two of these do not occur together since
$\binom72>15$. With at most four triples,
at most $3\binom42=18$ six-sets can contain two, since each pair
uses at least five labels.

On nine labels degrees are at most four, and $b\le11$ by the ordinary
pair. If $b\le8$, delete a maximum-degree vertex. At most five triples
remain. If $b=9$ and a degree is four the same applies. Otherwise all
degrees are three. The graph of pairs occurring in no triple is then
two-regular. Delete the three labels in a path of length two in that
graph. Of nine incidences at most one is redundant. If $b=10$ at
least three vertices have degree four. Deleting three of them hits at
least $12-3=9$ triples. If $b=11$ at most three vertices have degree
less than four. They meet at most nine triples in all, so delete the
vertices of a triple of degree-four vertices. This hits ten triples.
Every case leaves a six-set with at most one triple. The obstruction
persists on restricting any larger example to nine labels.

**Fourteen labels.** Suppose each nine-set contains two or more of
the specified triples. Every eleven labels must contain at least six.
Indeed, four or fewer can be reduced to at most one by deleting two
vertices (for four, some degree is at least two). With five triples,
a vertex of degree at least three would also suffice together with
one more deletion. Otherwise at least four vertices have degree two.
Form a graph on the five triples, joining two at a common vertex.
It is simple with maximum degree three and at least four edges.
It has two disjoint edges, since pairwise intersecting edges form a
star or triangle. Deleting the two corresponding vertices hits four
triples.

Double counting triples in eleven-subsets gives at least
$\lceil12\cdot6/9\rceil=8$ triples on any twelve labels. Equality
forces all degrees two since deletion of any vertex must leave six.
On thirteen labels there are at least $\lceil13\cdot8/10\rceil=11$.
Equality would give maximum degree three. Deleting any degree-three
vertex leaves every remaining degree equal to two. Hence all degrees
were two or three and exactly seven were three. Each degree-three
vertex was paired with the other six of degree three, using all
its incidences inside those seven labels. This contradicts the ordinary
pair on those seven. Therefore twelve triples are needed on thirteen
labels and $\lceil14\cdot12/11\rceil=16$ on fourteen.

## 6. A limitation of the independent equations

The eight-label construction for $k=6$ also reaches a limit of the
method of §§1–3 even if many radius classes are prescribed. On nine
labels a class of $b$ triples costs $b-1$ equations to connect it.
Independent gradient differences have total cost at most eight
since all annihilate the nonzero vector $z$ by homogeneity. We count
only ties forced by taking the transitive closure of those equations.

Let $C(b)$ be the largest number of six-sets containing at least two
triples from a single linear class of size $b$. For $b=2,\ldots,5$ use $4\binom b2$, since a pair of
triples uses at least five labels. On eight labels let $h(s)$ be the
corresponding maximum for $s$ linear triples. Then $h(s)\le5s-1$
for $s\ge1$. For $s\le4$ use $3\binom s2$. For $s\ge6$ use 28.
For $s=5$ at least four deletion pairs fail. Indeed in the degree-two
case of §5 there are at least $21-15=6$ such pairs. In the degree-three
case there are at least three other labels of degree at least two
by the degree sum. If there are exactly three, the four high
degrees sum to at least eleven, so at least three equal three.
Each of the six pairs among the four then hits at least four triples.

For $6\le b\le8$ count each six-set after deleting one outside
label. With degrees $d_i$ this gives
$3C(b)\le\sum_i h(b-d_i)\le30b-9$ for the maximum.
Thus for $b=2,\ldots,8$ the respective bounds are
$4,12,24,40,57,67,77$. Under budget eight the sum is at most 81.
For classes of size at most five use ten per unit cost. With a larger
class the possibilities give at most $57+24,67+12,77+4$.
A class of size nine would use the whole budget and fails by §5.
Hence these certificates cannot cover all 84 six-sets. The
[enumeration](https://github.com/srfahd/erdos-827/blob/feat/circumradii/experiments/nine.py)
independently checks the bound of 81 including size nine.

Dependent equalities or other geometric arguments might go further.
Neither obstruction proves that nine positive-branch points always
contain a rainbow six-set.

**Reproduction and scope.** The [project](https://github.com/srfahd/erdos-827)
contains the exact verifiers, search programs, prior-work checks and
research log. Use Python 3.10 or later to run the three files
in the experiments directory named witnesses.py, common.py and nine.py.
The finite inequalities above can be checked without a GPU. The
research, writing and internal adversarial checks were performed by
OpenAI Codex and its subagents at Fahd Afwallah's request. The results
are submitted for external assessment.
