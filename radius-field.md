# Recovering a dense family of triangles from its radii

**Fahd Afwallah · 22 December 2026 · Research note for review**

Let $P$ be $n$ points in the real plane with no three collinear and
no four concyclic. For a finite list $\mathcal R$ of positive radii set
$$
       F=\mathbb Q(4R^2:R\in\mathcal R).
$$
For $S\subset P$ write $F(S)$ for the field obtained by adjoining
both coordinates of every point of $S$. We study the simultaneous
incidences of triples of $P$ with circles of the listed radii.

**Theorem.** Fix $A\ge1$. Suppose
$$
  0\le \sigma\le 1/4,\qquad
  |\mathcal R|\le A n^{3/4+2\sigma},\qquad
  n^{-1/100}\le t\le1.
$$
Let $\mathcal T$ be any family of $T\ge t n^{11/4+\sigma}$
distinct unordered triangles of $P$ with radii in $\mathcal R$.
For all sufficiently large $n$ there are $S\subset V\subset P$
and $S_0\subset P$ such that
$$
  |\{\triangle\in\mathcal T:\triangle\subset V\}|\ge T/2,\qquad
  |S|\ll_A t^{-1}n^{1/8}\log n,\qquad F(V)=F(S).                  \tag{1}
$$
Without any radius data we have
$$
       |S_0|\ll_A t^{-1}n^{1/4}\log n,\qquad
       \mathbb Q(V)\subseteq\mathbb Q(S_0).                  \tag{2}
$$
For each $x\in V$, both its coordinates lie in $F(S_x)$ for
some $S_x\subset S$ of size at most 18. They also lie in
$\mathbb Q(S_{0,x})$ for some $S_{0,x}\subset S_0$ of size at most 45.
In fact, one can specify a subfamily of at least $T/2$ triangles
on $V$ for which every vertex has degree $\gg t n^{7/4+\sigma}$
and every used side belongs to $\gg t n^{3/4+\sigma}$ triangles.

The estimates apply without degree or height assumptions. They
leave open whether large families of this kind can occur, for
instance on points whose coordinates already lie in $F$.

## 1. Removing triangles on rich conics

The incidence input is [the center sweep, §1](center-sweep.md)
at $b=11/17$, which uses
[the weighted comparison bound](incidences.md).
Take all real absolutely irreducible noncircular conics $\Gamma$
with
$$
                      r_\Gamma=|\Gamma\cap P|>n^{7/10}.
$$
There are finitely many, since more than four common points force
two such conics to coincide by Bézout. If $w$ counts these conics
and $I=\sum_\Gamma r_\Gamma$, Cauchy–Schwarz and Bézout give
$$
       I^2\le n(I+4w^2),\qquad w\le I/n^{7/10}.
$$
Substituting the second bound into the first gives $I=O(n)$.

For each conic, split its real locus into $O(1)$ continuous
injective arcs and exceptional points. For example, take a generic
vertical direction and split the horizontal axis at the roots of
the discriminant in the vertical variable. The leading coefficient
is a nonzero constant, the discriminant has degree at most two and
is nonzero as a polynomial, and the exceptional vertical lines
meet the conic in at most two points each. Within each arc take
consecutive blocks of size at most $\lceil r_\Gamma^{1-b}\rceil$,
taking all but the last of full size. Keep exceptional points in
singleton blocks. This gives $O(r_\Gamma^b)$ blocks, as allowed in
the center sweep. Each disk or half-plane splits only $O(1)$ of
these blocks by continuity and Bézout.

Write $m_R(\Gamma)$ for the number of triangles of radius $R$
on the points of $P\cap\Gamma$. The sweep yields
$\sum_R m_R(\Gamma)^2\le r_\Gamma^{4+b+o(1)}$, uniformly since
the split bound is absolute. Remove all triangles of $\mathcal T$
lying entirely on any of the rich conics. The number removed is at
most
$$
 \sum_\Gamma\sum_{R\in\mathcal R}m_R(\Gamma)
   \le |\mathcal R|^{1/2}\sum_\Gamma r_\Gamma^{2+b/2+o(1)}
   \le n^{11/4+\sigma-7/136+o(1)}=o(T)
$$
by Cauchy–Schwarz, $I=O(n)$ and $t\ge n^{-1/100}$.

For (2) we also remove all triangles of radii occurring fewer than
$m=\lfloor t n^{2-\sigma}/(20A)\rfloor$ times in the original
$\mathcal T$. This costs at most $|\mathcal R|m\le T/20$.
For each remaining radius reserve any $m$ distinct triangles of
that radius from the original $\mathcal T$ as witnesses. They may
use vertices outside the eventual $V$.

Now put
$$
     d=t n^{7/4+\sigma}/10,\qquad
     k=\lfloor t n^{3/4+\sigma}/10\rfloor .
$$
Repeatedly delete the triangles at a used vertex of degree below
$d$ or a used side of degree below $k$. Each vertex or side
is charged at most once, so this costs at most
$nd+\binom n2 k\le 3T/20$. Keep the resulting family and let
$V$ consist of its used vertices. At least $T/2$ triangles remain.

## 2. Testing possible images of a vertex

For complex coordinates use the bilinear quadratic form
$Q(X)=X_1^2+X_2^2$. For a base $uv$ with $Q(u-v)\ne0$ write
$$
 \ell_{uv}(X)^2=
        \frac{\det(X-u,X-v)^2}{Q(u-v)},\qquad
 f_{uv}(X)=\frac{Q(X-u)Q(X-v)}{\ell_{uv}(X)^2}.
$$
At genuine real triangles $f_{uv}(X)=4R(Xuv)^2$.

Fix $x\in V$. Use as edges the
unordered pairs $ab$ such that $xab$ is retained, ordering each
pair by a fixed convention for sampling. There are at least $d$
edges. The side $xa$ and a radius specify at most two circles,
each with room for at most one further vertex of $P$. Thus the
maximum degree in this graph is at most
$$
         \Delta=\min(n,2|\mathcal R|)
              \le\min(n,2A n^{3/4+2\sigma}).
$$
We will test alternative complex images $y$ of $x$ using
$$
                       f_{ab}(y)=f_{ab}(x).                  \tag{3}
$$
Say that $y$ passes a test if (3) holds with nonzero denominator.

**Few edges can pass a wrong image.** For any fixed $y\ne x$ in
$\mathbb C^2$ at most $O(n^{17/10})=o(d)$ edges pass. Here are
the details of the two level sets used in
[the quadratic note, §1](quadratic.md).
In complex coordinates $z=X_1+iX_2$, $w=X_1-iX_2$, write
$U_x(a)=(z_a-z_x)/(w_a-w_x)$ and define $U_y$ likewise.
On an edge passing the test, all these differences are nonzero,
since $Q(a-y)Q(b-y)\ne0$ follows from (3). For
$v=U_x(a)/U_x(b)$ direct substitution gives
$$
                 v+v^{-1}=2-\frac{4Q(a-b)}{f_{ab}(x)}.
$$
Thus the corresponding ratio at $y$ equals $v$ or $v^{-1}$.
The two ends of the edge have equal values of either $U_x/U_y$
or $U_x U_y$.

Each level of the first function is cut out by
$$
 (z-z_x)(w-w_y)-\lambda(z-z_y)(w-w_x)=0,
$$
which is a nonzero polynomial for $x\ne y$. Its real points lie
on a line or circle or form a bounded set, by taking a nonzero
real or imaginary part in the original coordinates. Each level
of the second function has equation
$$
 (z-z_x)(z-z_y)-\mu(w-w_x)(w-w_y)=0,\qquad \mu\ne0.
$$
Its quadratic part in the original coordinates has trace zero,
so an irreducible real conic here cannot be a circle. Reducible
conics and conics not invariant under conjugation give bounded
populations. The displayed equation of the second level vanishes
also at $x$. Hence if the level is an absolutely irreducible real
conic with more than $n^{7/10}$ input points, any triangle $xab$
from that level was removed in §1. Thus in
either case each $a$ has $O(n^{7/10})$ possible partners. This
proves the bound.

**A finite list of tests.** For every two disjoint edges take all
intersection points over $\mathbb C$ of the two possible circles
on the first base and the two on the second, each base using its
actual prescribed radius from the retained family. The cleared
equation (3) factors into these circles, as seen by taking the
base to $(-1,0),(1,0)$ by a similarity. In these coordinates the
two factors have equations
$$
       X^2+Y^2-1\ \pm\ 2\sqrt{R^2-1}\,Y=0
$$
for the rescaled radius $R$. These circles are irreducible over
$\mathbb C$ and no two from disjoint bases coincide, since that
would put four input points on a circle. Thus there are at most
eight possible images per two disjoint edges, and $O(n^4)$
in total.

Use the following tasks for $x$. First require a sampled edge,
even if any specified set of at most two vertices is forbidden
as endpoints. This permits finding two disjoint edges. For each
candidate $y\ne x$ in the finite list also require a sampled edge
where $y$ fails. Each task allows $\gg d$ edges, since forbidding
two endpoints costs at most $2n$ edges and we just bounded the
cost for $y$. There are $O(n^5)$ tasks across all $x\in V$.

## 3. Sampling two endpoints when the radii are given

In any one task let $D\gg d$ count its allowed edges. Make two
independent samples of $V$, including vertices independently with
probability
$$
                     p=C_A t^{-1}n^{-7/8}.
$$
For large $n$ this is less than one. Let $Z$ count the allowed
edges whose first endpoint is in the first sample and whose
second endpoint is in the second. Then $\mathbb E Z=Dp^2$.
For any first edge at most $2\Delta$ other edges agree in one
endpoint in the same position. Their joint inclusion probability
is $p^3$. All remaining distinct edges have independent tests,
including those sharing a vertex in different positions. Thus
$$
 \frac{\operatorname{Var} Z}{(\mathbb E Z)^2}
     \le \frac{Dp^2+2D\Delta p^3}{D^2p^4}
     \ll \frac{1}{d p^2}+\frac{\Delta}{d p}.                   \tag{4}
$$
In the entire range $0\le\sigma\le1/4$ we have
$$
 \frac{1}{d p^2}=10 C_A^{-2}t n^{-\sigma},\qquad
 \frac{\Delta}{d p}\ll_A C_A^{-1}
           \min(n^{1/8-\sigma},n^{-1/8+\sigma})\ll C_A^{-1}.
$$
Fix $C_A$ sufficiently large. Chebyshev's inequality gives failure
probability at most $1/2$ for each task. Repeat the two samples
independently $O(\log n)$ times, using a sufficiently large
constant. A union bound shows that with probability tending to
one every task succeeds in at least one repetition. The expected
size of the union is $O_A(t^{-1} n^{1/8}\log n)$, so by Markov's
inequality a union $S$ of the asserted size meeting all tasks
exists.

For each $x$ take two successful disjoint edges, first finding
one and then excluding its endpoints. Any image of $x$ under an
embedding fixing $F$ and their endpoint coordinates must pass
both tests (3), since the given values $f_{ab}(x)$ lie in $F$
and the denominators are nonzero. The at most eight candidates
from §2 include $x$. For each of the at most seven other
candidates take a successful edge excluding it. Let $S_x$ consist
of the endpoints of these at most nine edges. Thus $|S_x|\le18$
and every embedding of $F(S_x)(x)$ into $\mathbb C$ fixing
$F(S_x)$ fixes $x$.

In characteristic zero this puts both coordinates of $x$ in
$F(S_x)$. Indeed a transcendental coordinate can be moved by
extending it to a transcendence basis, and an algebraic coordinate
outside the field has a distinct conjugate. Either embedding
extends to the finitely generated field inside $\mathbb C$ by
choosing remaining transcendence generators independently and
using algebraic closedness. Since $S_x\subset S\subset V$,
this proves (1).

## 4. Replacing the list of radii by more anchors

For (2) use the same tasks from §2. This time sampling an edge
will include sampling one of the reserved witness triangles of
its prescribed radius.

**Five sampled positions.** In any one task take all records
$(a,b,c_1,c_2,c_3)$ where $ab$ is allowed and $c_1c_2c_3$ is one of
the $m$ reserved witnesses of radius $R(xab)$, in a fixed order.
The number $N$ of records is at least a constant times $dm$.
Sample $P$ independently for each of the five positions with
inclusion probability
$$
                         p_0=C_A t^{-1}n^{-3/4}.
$$
Use independent choices across positions even for the same vertex.
For large $n$ this probability is less than one. The number $Z_0$
of present records has expectation $Np_0^5$.

Fix a first record. For a second record let $i$ count identical
positions among the first two slots, and $j$ among the last three.
When $j\le2$, the number of choices of the second record is at
most an absolute constant times
$$
        B_i C_j,\qquad
 (B_0,B_1,B_2)=(N/m,\Delta,1),\qquad (C_0,C_1,C_2)=(m,n,2).
$$
Indeed after choosing the base, the number of triangles of a
given radius at one vertex is at most $n$ by the two-circle rule
and at a given side it is at most two. The contributions to
$\operatorname{Var} Z_0/(\mathbb E Z_0)^2$ are bounded by a
constant times $B_i C_j/(Np_0^{i+j})$, omitting $i=j=0$ by
independence. For the nonzero indices the two separate factors
are bounded using
$$
 \frac{\Delta}{d p_0}\ll_A C_A^{-1}n^{-1/4+\sigma},\qquad
 \frac{1}{d p_0^2}\ll C_A^{-2}t n^{-1/4-\sigma},
$$
$$
 \frac{n}{m p_0}\ll_A C_A^{-1}n^{-1/4+\sigma},\qquad
 \frac{2}{m p_0^2}\ll_A C_A^{-2}t n^{-1/2+\sigma}.
$$
For $j=3$ the second record has a prescribed radius. With $x$
fixed this leaves at most $n$ choices of base if $i=0$, at most
two if $i=1$, and at most one if $i=2$. Hence the remaining
variance terms are at most a constant times
$$
      \frac{n}{dm p_0^3}+
      \frac{2}{dm p_0^4}+\frac{1}{dm p_0^5}
            \ll_A C_A^{-3}
$$
for $C_A\ge1$, since $dm\gg_A t^2 n^{15/4}$.
Thus each task succeeds with probability at least $1/2$ for
sufficiently large $C_A$. As in §3, repeat $O(\log n)$ times
and unite all sampled vertices to get $S_0$ of the asserted size
meeting all tasks simultaneously for every $x$.

For each $x$ choose two successful records with disjoint bases.
Their two prescribed values of $4R^2$ are now rational functions
of the sampled witness coordinates. Any image under an embedding
fixing the coordinates of the two records must lie among at most
eight candidates, one of which is $x$. For each of the at most
seven wrong candidates choose one further successful record
excluding it. Every embedding fixing all the coordinates of the
chosen records fixes $x$, since the actual equalities involve
only $x$ and these coordinates. The field argument in §3 proves
that $x$ belongs to the field of at most $5(2+7)=45$ points
of $S_0$. This proves (2).

## 5. The fourth-power threshold

For [Erdős 827](https://www.erdosproblems.com/827), write
$\alpha(P)$ for the largest size of a subset with all circumradii
different. If $\alpha(P)\le n^{1/4+o(1)}$ along a sequence, then
[the energy reduction, §1](many-radii.md) gives
$\sum_R m_R^2\ge n^{19/4-o(1)}$ for the triangle counts $m_R$.
The two-circle rule gives $m_R\le n^2$. One dyadic class
$m\le m_R<2m$ contributes at least $n^{19/4-o(1)}$.
Since $\sum_R m_R\le n^3$, we have $m\ge n^{7/4-o(1)}$.
Set $\sigma=\min(1/4,2-\log_n m)$. Then
$$
 m=n^{2-\sigma+o(1)},\qquad
 \#\{R\text{ in the class}\}\ge n^{3/4+2\sigma-o(1)}.
$$
Keep at most $\lfloor n^{3/4+2\sigma}\rfloor$ of these radii,
retaining as many as possible. Their triangles satisfy the
theorem with $t=n^{-o(1)}$. Consequently a family of at least
$n^{11/4+\sigma-o(1)}$ triangles on at least $n^{15/16-o(1)}$
vertices has its coordinates in the field of the chosen squared
radii and $n^{1/8+o(1)}$ of its own vertices. Without the list of
radii, $n^{1/4+o(1)}$ input vertices suffice for the same
family by (2). Indeed the vertex count follows from $T/2\ll
|V|^2|\mathcal R|$ by the two-circle rule, and the degree
of each vertex is at most $|V|^2$. Thus the exponent for the
vertex count is at least
$\max(1-\sigma/2,7/8+\sigma/2)-o(1)\ge15/16-o(1)$.

This conclusion describes one possible obstruction at the
fourth-power threshold. It provides no general bound excluding
that obstruction.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed the
argument under Fahd Afwallah's direction. It awaits external review.
