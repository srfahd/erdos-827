# Repeated labels on pairs and distinct circumradii

**Fahd Afwallah · 22 December 2026 · Partial result for [Erdős 827](https://erdosproblemaday.com/problem/827)**

Given $n$ points $P$ of the real plane with no three collinear and no
four concyclic, call a set rainbow when all its triangle circumradii
are distinct. Let $n_k$ be the least $n$ forcing a rainbow $k$-set.
The [binary cube](orbit/README.md) suggests assigning a label to each
unordered pair. Equal pair sums force a parallelogram and thus a tie
between two triangle radii. What if labels could enforce **any** tie
on their four endpoints?

A class is a matching of edges of $P$ in which any two distinct edges
have four endpoints supporting two distinct triangles of equal radius.
Their common side may be chosen separately for every comparison.
Suppose one has classes $M_i$ and nonnegative real weights $w_i$ with
$$
 \sum_{i:e\in M_i} w_i\ge1
$$
for every edge $e$ of the complete graph. Call the minimum of $\sum_i w_i$
over all such covers $\tau(P)$. There are finitely many possible classes.
A proper coloring of the pairs with the indicated property is a special
case. The weights may also be chosen for an overlapping collection.

**Theorem 1.** There are absolute constants $c,C>0$ such that, for
all sufficiently large $n$,
$$
 n\exp(c(\log n)^{1/9})\ \le\
 \min_{|P|=n}\tau(P)\ \le\ n\exp(C\sqrt{\log n}).                 \tag{1}
$$
In the minimum we impose the general-position hypotheses above.

A rainbow $k$-set uses at most one edge in each class. Consequently
$\binom{k}{2}>\tau(P)$ suffices to certify a bad example. By (1),
**every such certificate** has
$$
 |P|\le k^2\exp(-c'(\log k)^{1/9}).
$$
Indeed, one can assume $n\ge k$. This is asymptotically smaller than
the [lattice shell examples](construction.md) of order
$k^2\log\log k/\log k$. Those arguments count weighted short
differences with a lower bound that depends on the geometry of the
selected set. The obstruction here concerns covering every pair at
unit cost in the displayed constraints. It gives no upper bound for
$n_k$ itself. Determining $n_k$ remains open.

## 1. A structural lemma for one class

**Lemma.** Each class splits into a bounded number of parts of three
kinds. The bounds on the number of parts and the degrees are absolute.

1. All edges have the same midpoint.
2. After orientation all edges have the same displacement.
3. After orientation each edge $ab$ starts at a smooth point $a$ of
   one fixed irreducible plane algebraic curve of bounded degree,
   and $b$ belongs to its tangent at $a$.

Singletons can always be assigned to the first kind.

**Proof.** Orient the edges arbitrarily to get pairs $(a,b)$. Write
$[u,v]$ for the direction angle of the unoriented line $uv$, taken
modulo $\pi$. On four distinct vertices of $P$, a tie with common
base $ab$ is equivalent to
$$
 [a,c]+[a,d]=[b,c]+[b,d]\pmod\pi.                              \tag{2}
$$
Indeed equality of the absolute sines of the two directed angles
subtended by the base means equality or opposite signs modulo $\pi$
for the angles. Equality would give concyclicity by the inscribed
angle theorem. The second possibility is (2).

The identity (2) is polynomial after taking the imaginary part of
$(a-c)(a-d)\overline{(b-c)(b-d)}$ in complex point coordinates.
Multiply the six polynomials corresponding to the six bases, obtaining
$F((a,b),(c,d))$. This product vanishes for all ordered pairs of
members of our matching, including a member paired with itself.
If $v$ lists the monomials through degree 24 in four real coordinates,
then $F(X,Y)=v(X)^t H v(Y)$ for a fixed real matrix $H$.
Let $V$ be the span of $v(a,b)$ on the class. By bilinearity,
$F$ vanishes on $U\times U$, where
$$
 U=\{(a,b):a\ne b,\ v(a,b)\in V\}.
$$
The number and degrees of its defining conditions are bounded
absolutely. This use of a monomial span also appears in the
[earlier product argument](rigidity.md).

Split $U$ into a bounded number of connected real analytic
semialgebraic cells of bounded format. Write $V=\ker T$ with $T$ square
of a fixed size, padding with zero rows. Apply a single cylindrical
[Nash cell decomposition](https://perso.univ-rennes1.fr/michel.coste/polyens/RASroot.pdf#page=6)
to $Tv(a,b)=0$, $a\ne b$, with all entries of $T$ first. Fixing those
entries gives the required cells with uniform bounds.
On a cell $L$ containing at least two matching edges, some fixed base
polynomial vanishes identically on $L\times L$, by the identity
principle for analytic functions. Either projection of $L$ is
nonconstant because the edges are disjoint.

Away from repeated endpoints, put
$$
 A=[a,b]-[c,d],\qquad B=[a,c]-[b,d],\qquad C=[a,d]-[b,c].
$$
The directions are taken modulo $\pi$. The polynomial identities also
hold when the roles of the two edges are swapped. There are three cases.

* For base $ab$ or $cd$, both $B+C=0$ and $B-C=0$. Thus $2C=0$.
  Near the diagonal of $L\times L$, $C$ is continuous and zero on
  the diagonal, so $C=0$ locally for distinct endpoints. These
  comparisons form a nonempty open set, since coincident endpoints
  form proper analytic subsets. The polynomial for parallelism of
  $ad$ and $bc$ therefore vanishes throughout $L\times L$. It follows
  that $B=C=0$ at every comparison in the matching. The two
  parallelisms make the quadrilateral in order $a,c,b,d$ a
  parallelogram. Hence $a+b=c+d$.
* For base $ad$ or $bc$, the relations are $A+B=0$ and $B-A=0$.
  This time $A$ is continuous and zero on the diagonal. The same
  argument gives $A=B=0$. The quadrilateral $a,b,d,c$ is a
  parallelogram, so $a-b=c-d$.
* For base $ac$ we have $A+C=0$. This equation involves only
  directions well defined near the diagonal, including on it.
  Fix $(a,b)$ and differentiate in a second pair $(c,d)$ along
  any differentiable path in $L$ through $(a,b)$. Locally choose
  real lifts of the angles. The derivative of the angle of a vector
  $v$ is $\det(v,v')/|v|^2$. The terms in $d'$ cancel, leaving
  $2\det(b-a,c')/|b-a|^2=0$. Thus the first projection has rank at
  most one everywhere. The case of base $bd$ exchanges the endpoints.

In the last case the projection has empty interior by the rank bound
(or Sard's theorem) and is semialgebraic of uniformly bounded format
by real quantifier elimination. It therefore lies on a nonzero
polynomial of bounded degree. Indeed at any point at least one of the
nontrivial polynomials in a defining Boolean formula must vanish, or
membership would be locally constant. By analyticity on $L$, one
irreducible factor $G$ vanishes on the whole projection. One may take
a complex irreducible factor. Infinitely many real projected points
force it to agree with its conjugate up to scale by Bézout, so take
real coefficients. At rank-one points the vector $b-a$ is parallel
to the image of the differential. It follows that
$\nabla G(a)\cdot(b-a)=0$, which extends to all of $L$ by analyticity
since rank one occurs on a nonempty open set. Singular points cost
only a bounded number of singleton edges by Bézout and disjointness.
This proves the lemma.

**A check on the tangent case.** For $t=2,3,\ldots,11$ put
$z=(t+t^{-1})/2+i(t-t^{-1})/2$ and use the matching edges
$(z,1/z)$ in the complex plane. The second point lies on the tangent
to $x^2-y^2=1$ at the first one. [Exact rational arithmetic](experiments/matching_labels.py)
checks general position of all twenty points, all 45 ties with common
base joining the first entries, and the absence of equal edge sums
or equal displacements up to sign. Thus an individual class can exhibit
the third behavior. Run `python3 -B experiments/matching_labels.py`.

## 2. A large set of edges that are expensive to cover

Write $E(P)=\sum_v r_-(v)^2=\sum_v r_+(v)^2$ for the additive energy,
where $r_\pm(v)$ counts **ordered** pairs $(a,b)$ with $a\pm b=v$.
The equality follows by rearrangement. Fix $s\ge C_0\sqrt n$ with
$C_0$ a sufficiently large absolute constant.

Mark all edges with a sum or an oriented difference of multiplicity
at least $s$. This marks at most $2E(P)/s$ edges. Also mark every
edge tangent at a smooth endpoint to any of the curves allowed by
the degree bound of the lemma that contain at least $s$ points of $P$.

Here is a bound uniform over this potentially infinite choice of curves.
For any finite family of $m$ distinct such curves, their incidence
count $I$ satisfies
$$
 sm\le I\le n+C_1m\sqrt n.
$$
Indeed, if $r_p$ curves contain $p$, then
$\sum_p r_p(r_p-1)\le C_1^2m^2$ by Bézout. Apply Cauchy–Schwarz
to $(r_p-1)_+$. For $C_0>2C_1$ we get $m\le 2n/s$. Thus the whole
family is finite and has $O(n)$ incidences. At most one other point
of $P$ can lie on each tangent by general position. This marks only
$O(n)$ additional edges.

Every unmarked portion of a class has $O(s)$ edges. Indeed each
of its boundedly many parts is either wholly marked or has size
below $s$ by the lemma. Take
$$
 s=C_0\sqrt n+100 E(P)/n^2.
$$
For large $n$ we have $\gg n^2$ unmarked edges. Summing the covering
inequalities over just these edges proves the more precise estimate
$$
 \tau(P)\gg \frac{n^4}{E(P)+n^{5/2}} .                         \tag{3}
$$

## 3. Additive energy without three collinear points

For completeness the standard additive inputs give
$$
 E(P)\le n^3\exp(-c(\log n)^{1/9})                              \tag{4}
$$
for large $n$. The only geometric fact used here is that no three
distinct members form an arithmetic progression.

Put $K=n^3/E(P)$. By [Reiher and Schoen](https://arxiv.org/abs/2308.10245)
there is $B\subset P$ of size $b\ge n/(2\sqrt K)$ with
$|B-B|\le D b$ for $D=O(K^4)$. If $K\ge\sqrt n$ we are done.
Otherwise $b\ge n^{3/4}/2$.

We include the compression details. One has
$|2B-2B|\le D^4 b$, with $2B=B+B$. To see this, take a nonempty
$X\subset -B$ minimizing $q=|X+B|/|X|\le D$ among such subsets.
Then $|X+B+C|\le q|X+C|$ for finite $C$. Add translates $X+c$
in order. If $Y\subset X$ consists of points already covered after
translation by $c$, the new contribution on the sumset side is at
most $|X+B|-|Y+B|\le q(|X|-|Y|)$. Thus $|X+2B|\le q^2|X|$.
For each difference $u-v\in2B-2B$ fix a representation. The
pairs $(u+x,v+x)$ for $x\in X$ are all distinct across these
choices. This proves the claimed bound.

Choose an integer $N>4|2B-2B|$ with $N=O(D^4 b)$. There is an
additive map $\phi$ of the generated subgroup to $\mathbb R/\mathbb Z$
with $\|\phi(z)\|_{\mathbb R/\mathbb Z}>1/N$ for all nonzero
$z\in2B-2B$. Assign independent uniform images to a free basis of
the finitely generated torsion-free group. For each such $z$ the
image is uniform, and the union bound suffices. By a common random
translation on the circle, keep at least $b/4$ points whose translated
images are in the first quarter of an interval $[j/N,(j+1)/N)$.
Record the indices $j$. They are distinct since $B-B\subseteq 2B-2B$.
A three-term progression of distinct indices would have underlying
second difference with image of norm below $1/N$, so would lift to
a forbidden progression in $B$. Therefore
[Bloom and Sisask](https://arxiv.org/abs/2309.02353) give
$$
 b/4\le N\exp(-c_1(\log N)^{1/9}).
$$
Since $b<N=O(K^{16}b)$ and $\log b\gg\log n$, this proves (4)
after decreasing the constant. Substitution into (3) proves the
lower bound in (1).

## 4. A construction and the role of the cube

The reverse estimate in (1) is the standard sphere construction.
Let $d=\lceil\sqrt{\log n}\rceil+3$ and
$q=\lceil(2dn)^{1/(d-2)}\rceil$. Among the $q^d$ integer points
in $\{0,\ldots,q-1\}^d$ at most $dq^2$ squared norms occur.
Take $n$ points on one sphere. There are no collinear triples.
A generic linear projection to the plane gives general position,
as proved in [the shell note](construction.md#passing-to-the-plane).
The original sums on distinct pairs give matching classes since
each endpoint determines its partner. A repeated sum gives a
nondegenerate parallelogram after projection and the half-turn about
its center gives the tied triangles. The number of labels is at most
$(2q)^d\le n\exp(O(\sqrt{\log n}))$. This method of transferring
parallelograms to the plane is due to
[SamKorsky](https://www.erdosproblems.com/forum/thread/827#post-7019).

For $Q_7$ the full sum coloring has $3^7-2^7=2059$ labels on
distinct pairs. The 25-point test has only $\binom{25}2=300$
pairs. The [verified result](https://erdosproblemaday.com/submission/ame9zv)
uses the incompatibility of simultaneous choices of differences.
Theorem 1 shows a limitation of replacing those constraints by a
single count of labels, even if labels can be chosen after projection.

**Scope and disclosure.** This is a restriction on one kind of lower
bound certificate. It leaves unrestricted weighted difference arguments
and ties involving five or six vertices untreated. OpenAI Codex (GPT-6)
and its subagents developed the argument and checks under Fahd Afwallah's
direction. No independent human review is claimed.
