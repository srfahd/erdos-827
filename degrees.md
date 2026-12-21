# Reducing the possible degrees of exceptional metrics

**Supplement to [the affine theorem](https://github.com/srfahd/erdos-827/blob/ed73cb5427608e957e97381e09d4bd3130ba6e6e/metrics.md) · Fahd Afwallah**

Assume the same hypotheses as the affine theorem. We may enlarge
the absolute constant in $n\ge C_0 k^2$. Let $K$ be the real
field generated over $\mathbb Q$ by **all** the point coordinates.
Normalize a positive definite metric to

$$
 Q(x,y)=(x+\tau y)(x+\overline\tau y),\qquad \Im\tau>0.
$$

Put $m=[K(\tau+\overline\tau,\tau\overline\tau):K]$.
We claim that an admissible metric with no rainbow $k$-set must
have $m\le6$. For the field of the twelve points in the earlier
statement we still use the bound nine. A metric defined over $K$
itself is among the cases this argument leaves open.

## 1. A space of matrices

By the affine theorem we need only consider $7\le m\le9$.
Let $E$ be the $K$-space of homogeneous cubics in the three metric
coefficients vanishing at $Q$. If a nonzero form of degree at most
two vanishes there, take an irreducible such factor through $Q$
over $K$. Every comparison vanishing at $Q$ is divisible by this
factor, by Bézout since $2\cdot3<m$ and the $m$ conjugate metrics
are distinct. Here coprimality over $K$ persists over its algebraic
closure, by taking conjugates of factors. The affine component
argument on a complex factor through $Q$ gives the desired subset.

Assume henceforth there is no such equation. Each nonzero element
of $E$ is irreducible over $K$, since some factor would otherwise
give a smaller equation. Any two independent elements are coprime
even over the algebraic closure.

Substituting $(r\cdot z)(s\cdot z)$ for the metric on $z=(x,y)$
identifies cubic forms in metrics with symmetric biforms of
bidegree $(3,3)$ in $r,s$. Indeed the spaces have the same dimension
ten, and the substitution is injective since all binary quadratics
factor over the algebraic closure. Equivalently these biforms are
symmetric four by four matrices in the basis of binary cubic monomials.
The same reasoning applies to quadratic metric forms and symmetric
biforms of bidegree $(2,2)$.

A comparison has matrix $pp^{\mathsf T}-qq^{\mathsf T}$ where each
of $p,q$ is the product of the three edge linear forms in $r$
divided by the signed determinant of two edges, written as a column
of coefficients. Both evaluate nontrivially at $r=(1,\tau)$.
A nonzero comparison through $Q$ has rank two because a proportional
pair giving a tie would give the zero matrix. Its column space is
the span of $p,q$.

A fixed two-dimensional subspace of binary cubics accounts for
$O(n^2)$ triangles with their cubic in this space. There are at most
two common projective roots, so at least one of the triangle's
three distinct roots is not common to the subspace. Given an edge
with that root, the cubic is determined up to a scalar. Its other
two roots determine the other directions, allowing boundedly many
completions by no three collinear. It suffices to cover all the
rank-two comparison matrices in $E$ by boundedly many such column
spaces. Forbid all triangles so obtained and use §1 of the affine
paper, which also excludes the zero comparisons by gap uniqueness.

Write $d=[K(\tau):K]$. On the $d$ conjugates of $\tau$ put the
$m$ conjugates of $\{\tau,\bar\tau\}$ as edges. This is a simple
regular graph by transitivity. If any nonzero comparison occurs,
the graph is bipartite. Indeed the values of $(p+q)/(p-q)$ at
its ends are negatives along each edge by the equality of products
at the two ends. Neither numerator nor denominator can vanish at
a conjugate since $d\ge5$ by the edge count. Thus for $m=7$ one
must have $d=14$. Regularity gives $d\mid14$ and the other possibility
$d=7$ would be a regular graph of degree two on an odd number of
vertices, containing an odd cycle.

## 2. Dimension and pencils

Let $h_j$ be the dimension over $K$ of the span of the values
of degree-$j$ forms at the normalized metric. Then $h_2=6$ and
the dimension increases strictly until reaching $m$. In fact a
plateau makes that span stable under both coordinate ratios, so
it contains the entire generated field. Thus $\dim E\le3$.

If $\dim E=3$, a basis $F_1,F_2,F_3$ has a linear syzygy
$\sum L_i F_i=0$. The nine linear multiples belong to a space of
dimension $15-h_4\le8$. The $L_i$ must be independent, since
a dependence would reduce the identity by basis change to at
most two terms, contradicting pairwise coprimality. Change basis
over $K$ so the line $L_3=0$ misses the conjugate metrics.
On that line $F_1=L_2 H$ and $F_2=-L_1 H$ for a nonzero binary
quadratic $H$. Its two roots with multiplicity contribute at least
two to the intersection of $F_1,F_2$, since quotienting each local
intersection algebra further by the line equation gives that length
in total. Bézout leaves at most seven other points, so $m=7$.

Consider a projective line in $E$ consisting of matrices of rank at
most two, containing two distinct comparison points defined over
$K$. Choose generators with blocks

$$
 \begin{pmatrix}P&0\\0&0\end{pmatrix},\qquad
 \begin{pmatrix}X&Y\\Y^{\mathsf T}&Z\end{pmatrix},
$$

with $P$ invertible of order two. Taking the Schur complement of
$P+tX$ in the pencil gives $Z=0$ and
$Y^{\mathsf T}(P+tX)^{-1}Y=0$ identically. If $Y=0$ all rank-two members
have the same column space as needed. Otherwise
$Y=uv^{\mathsf T}$ has rank one. After a basis change $u=(1,0)$,
and $u^{\mathsf T}\operatorname{adj}(P+tX)u=0$ forces
$P_{22}=X_{22}=0$. Both generators as quadratic forms in four
variables now have a common linear factor. Write them
$f\odot g,f\odot h$ with $g,h$ independent, using
$f\odot g=(fg^{\mathsf T}+gf^{\mathsf T})/2$.

Evaluating at $Q$ shows that $g(1,\tau)/f(1,\tau)$ and
$h(1,\tau)/f(1,\tau)$ are purely imaginary, since $K$ is real.
Consequently

$$
 \frac{g(r)h(s)-g(s)h(r)}{r_0s_1-r_1s_0}
$$

is a nonzero symmetric biform of bidegree $(2,2)$ vanishing at
$r=(1,\tau)$, $s=(1,\bar\tau)$. This contradicts the absence
of quadratic metric equations.

If $\dim E\le2$ this suffices. Unless the whole projective space
has rank at most two, a nonzero three by three minor permits at most
three projective rank-two points on a line.


## 3. A plane of matrices

It remains to consider $\dim E=3$, $m=7$, $d=14$. Assume at least
one nonzero comparison through $Q$, since otherwise §1 suffices.

First the matrices have no common nonzero kernel vector. Otherwise
linear algebra over $K$ puts their column spaces in a fixed hyperplane
$V$ of binary cubics over $K$. Choose a nonzero binary quadratic
$D$ with $r_0 D,r_1 D\in V$, possible by two linear conditions on
three coefficients. Complete these two to a basis of $V$ by $w$.
Then $D,w$ have no common projective root. Otherwise every biform
would vanish whenever $r$ equals that root, giving an entire common
line of metrics contrary to coprimality.

Consider the linear map $E\to V$ extracting the column at $w$ in
this basis of $V$. If that column is zero, symmetry forces the
biform to be $D(r)D(s)$ times a symmetric bilinear form. Evaluating
at $Q$ would give a linear equation since $D(1,\tau)\ne0$.
Thus the map is an isomorphism. At any root $r_*$ of $D$, the
three binary cubics $F_i(r_*,s)$ therefore form a basis of $V$
over the algebraic closure, since $w(r_*)\ne0$. Their coefficient
determinant as a function of $r$ is a nonzero form of degree nine
over $K$. At $r=(1,\tau)$ all three cubics vanish at
$s=(1,\bar\tau)$, where evaluation on $V$ is nonzero. This gives
a root of degree fourteen in a degree-nine form, impossible.

Write $M$ for the matrix of a variable member of $E$. The rank
at most two locus is cut out by the cubic entries of its adjugate.
If these all vanish identically, the pencil argument applied to
every line from one fixed comparison to another gives a single
common support for all comparisons. Otherwise the locus consists
of boundedly many points and curves of degree at most three.
Indeed, divide out the gcd of the minors and intersect two generic
linear combinations of the remainders. There are only boundedly
many $K$-points on any geometric component not defined over $K$,
since these also lie on a distinct conjugate component. Lines
defined over $K$ have already been handled.

For a remaining geometrically irreducible component $H$ of
degree at least two over $K$, write
$\operatorname{adj}(M)=H N$, where $N$ is symmetric of degree at
most one. If $\det M$ vanishes identically, the generic rank of
$M$ is three and $N$ has rank at most one everywhere. Such a linear
family of symmetric matrices has a fixed one-dimensional image
at all its nonzero members, as a sum of two rank-one symmetric
matrices with independent images has rank two. This gives a common
kernel vector of $M$, excluded above. Otherwise $H^2$ divides
$\det M$ since $H$ divides both the determinant and all its first
derivatives. Thus $H$ is a conic and the determinant is a nonzero
multiple of $H^2$.

Take two distinct $K$-comparison points on this conic, or there
is nothing more to prove. Parametrize the conic over $K$ with
these endpoints as

$$
 M(s,t)=A s^2+Bst+C t^2 .
$$

Since the line joining them meets the conic at just those two
points, $A+C$ is invertible. Hence $A,C$ have complementary
two-dimensional images. By congruence place $A$ in the upper
diagonal block $P$ and $C$ in the lower diagonal block $R$,
with other blocks zero. The first-order Schur complement at
each endpoint forces both diagonal blocks of $B$ to be zero.
Writing its upper right block as $S$, the full Schur complement
at $s=1$ gives $R=S^{\mathsf T}P^{-1}S$.

As $P$ comes from a difference of two squares, it factors as
a symmetric product of two independent linear forms over $K$.
Substitute $sX+tP^{-1}S Y$ in that product, where $X,Y$ are the
two blocks of variables. This shows that the conic matrices
have the form

$$
 (sf_1+tg_1)\odot(sf_2+tg_2)
$$

for a $K$-basis $f_1,f_2,g_1,g_2$ of binary cubics, since $S$ is
invertible. At $(1,\tau)$ denote the four values by $a,b,c,e$
respectively. None vanishes. The two endpoint equations give
$b=i\lambda a$ and $e=i\mu c$ with $\lambda,\mu$ real. The mixed
coefficient gives $(\lambda-\mu)\Im(a\bar c)=0$.
The factor $\Im(a\bar c)$ is nonzero by the quadratic-equation
argument of §2 applied to $f_1,g_1$. Thus $\lambda=\mu$, so
$f_1g_2-g_1f_2$ vanishes at $(1,\tau)$ and is identically zero
by its degree six. The ratio $f_1/f_2$ consequently reduces to
a quotient $U/V$ of coprime forms of equal degree at most two,
as it has a second nonproportional cubic representation.
Its value is purely imaginary. The nonzero symmetric form
$U(r)V(s)+V(r)U(s)$ now gives a forbidden metric equation of
degree at most two. This contradiction proves the claim.

The argument bounds the number of column spaces by an absolute
constant, so the enlargement of $C_0$ is uniform. It gives no
quadratic threshold for all metrics of degree at most six.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments at Fahd Afwallah's request. They await external review.
