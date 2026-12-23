# Four seeds for a large block of vertices

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $P$ have $n$ points in the real Euclidean plane, no three
collinear and no four concyclic. The label of a triangle is
$u=4R^2$, its squared circumdiameter. Write $E(P)=\sum_u m_u^2$
for the sum of squares of the label multiplicities.

Fix a list $U$ of $L\ge1$ labels and any family $\mathcal H$
of $T$ distinct unordered triangles carrying labels from $U$.
Put
$$
                 F=\mathbb Q(U),\qquad A=T^2/L .
$$
For $S\subset P$ write $F(S)$ for the field obtained by adjoining
both coordinates of every point of $S$. We sharpen the first
reconstruction in [the radius-field paper](../radius-field.md).
The label list is given throughout. No arithmetic uniformity
hypothesis is used.

**Theorem.** Fix $\tau,\epsilon>0$. Suppose $A\ge n^{14/3+\tau}$
and $n$ is sufficiently large. There are $S\subseteq V\subseteq P$
with
$$
 \#\{H\in\mathcal H:H\subseteq V\}\ge T/2,\qquad
 F(V)=F(S),\qquad
 |S|\ll_{\tau,\epsilon} n^{1+\epsilon}(n^2/A)^{1/3}.             \tag{1}
$$
Each recovered vertex can be written by one of a fixed finite
collection of rational maps over $\mathbb Q$ using at most 36
points of $S$ and boundedly many labels in $U$. The maps and
the bound depend only on $\tau,\epsilon$. The construction uses
four seeds at a time, then joins the blocks in one further step.

More generally suppose every $s$-point set in general position
has energy at most $s^{\beta+o(1)}$, for some fixed
$14/3<\beta\le5$. Then we may replace the bound on $|S|$ by
$$
          O_{\tau,\epsilon,\beta}
               \left(n^{1+\epsilon}(n^2/A)^{1/(\beta-2)}\right), \tag{2}
$$
with dependence also on the energy estimate. The two-circle
rule gives $\beta=5$ directly, since each pair admits at most
two completions at a given label, so that $m_u=O(s^2)$.

For example if $A\ge n^{19/4-o(1)}$, (1) gives at most
$n^{1/12+\epsilon}$ seeds for every fixed $\epsilon>0$,
by using a smaller $\epsilon$ in (1). With
[the harmonic estimate](../harmonic-threshold.md) the exponent
$1/12$ here improves to
$$
       1-\frac{11/4}{43097/8747-2}=\frac{6195}{102412}.
$$
In the notation of the radius-field paper,
$T\ge t n^{11/4+\sigma}$ and $L\le C n^{3/4+2\sigma}$ give
$A\ge C^{-1}t^2 n^{19/4}$. Even for $t\ge n^{-1/100}$ we can
take $\tau=1/25$ for large $n$, obtaining
$|S|\ll_{C,\epsilon}t^{-2/3} n^{1/12+\epsilon}$ from (1).

## 1. Two tests for recovering a pair

We work over $\mathbb C$ with the bilinear squared distance
$Q(v)=v_1^2+v_2^2$. The rational label of a triple $a,b,c$ is
$$
       f_{bc}(a)=
       \frac{Q(b-c)Q(a-b)Q(a-c)}{\det(a-b,a-c)^2}.
$$
In all candidate triangles require nonzero side squares and
nonzero determinants. Lists below are given by polynomial
equations, inequations and quantifiers over $\mathbb C$, using
rational coefficients and specified inputs. Bounded format
means bounded numbers of variables and conditions and bounded
degrees, independently of $n$.

**Four known pivots.** Given four known distinct vertices $a_i$
and four labels $u_i$ for the triangles $a_i b c$, there are
boundedly many ordered complex pairs $b,c$ satisfying the
equations and the above nonvanishings, provided we require
nonzero squared distances, noncollinearity and nonzero
four-point circle determinants among the six points.
This holds with complex candidate pivots as well.

Here are details of the complex step in the
[four-entry theorem](../pivot-signatures.md#1-recovering-a-base-from-four-entries).
Put $q=Q(b-c)/4$ and let $m$ be the midpoint of the base.
Take a unit normal $\nu$ to the base, possible since $q\ne0$.
The four centers $m+t_i\nu$ are distinct by the four-point
tests, and $t_i^2=u_i/4-q$. In the two isotropic coordinates
$(X_1+\mathrm iX_2,X_1-\mathrm iX_2)$ write
$$
         a_i=(z_i,w_i),\quad m=(B,C),\quad \nu=(v,1/v).
$$
Both coordinate lists of the pivots are separately pairwise
distinct. The center equations are
$$
            (B+t_i v-z_i)(C+t_i/v-w_i)=u_i/4 .                \tag{3}
$$
For fixed $q$ and one choice of distinct $t_i$, any fixed
$v\ne0$ gives finitely many solutions in $B,C$. The conics in
(3) are irreducible and cannot all coincide, since that would
put the pivots on one line. An infinite constructible set of
possible $v$ would be cofinite. As $|v|\to\infty$ at least
two first factors grow at least proportionally to $|v|$,
forcing $C$ close to two distinct $w_i$. This is impossible.

For variable $q$ the parameter curve in $q,t_i$ is irreducible
once we impose the necessary opposite signs at repeated labels.
No label occurs more than twice, since the $t_i$ are distinct.
The linear polynomials $u_i/4-q$ for distinct labels have
independent square classes in $\mathbb C(q)$ by their simple
zeros. The squarefree monomials in the corresponding roots span
the coordinate ring over $\mathbb C[q]$ and are independent over
$\mathbb C(q)$, proving the assertion. An infinite projection
to this curve would contain a cofinite subset by elimination.
Set $q=-h^2$ for arbitrarily large positive $h$, choosing two
roots $t_i=h+O(1/h)$ and two $t_i=-h+O(1/h)$, respecting all
oppositions. Exchange the two isotropic coordinates if necessary
to arrange $|v|\ge1$. The first factors in opposite groups
differ by $\gg h|v|$, so in one group both have magnitude
$\gg h|v|$. For its indices $i,j$, (3) gives
$w_i-w_j=(t_i-t_j)/v+O(1/(h|v|))$, again impossible.
The implicit constants here can depend on the fixed pivots
and labels. Uniform finiteness follows by Bézout on the fixed
system, adjoining an inverse for the product of the required
nonvanishings. The midpoint, normal and $q$ determine at most
two orders of the base. This proves the claimed finite-list
test. Its formula can simply use $f_{bc}(a_i)=u_i$ and the
nonvanishings, without the isotropic coordinates.

**One known pivot with candidate lists.** Call a complex
irreducible plane curve of degree at most six rich if it contains
at least $\lceil n^{11/20}\rceil$ points of $P$. Call a triangle
clean if none of its pairs lies on a rich curve.
Suppose that for each of some vertices $b$ we have a fixed
list $\mathcal B_b\subset\mathbb C^2$ of at most $J$ possible
positions including $b$. There are at most
$$
                      O_J(n^{2+11/20})                         \tag{4}
$$
ordered clean triples $(a,b,c)$ admitting a different ordered
choice $(b',c')\in\mathcal B_b\times\mathcal B_c$ with
$f_{b'c'}(a)=f_{bc}(a)$ and the required triangle nonvanishings.
Here $a$ is kept at its actual position. The lists may have
been chosen using the entire configuration, but the list at
each vertex is fixed before counting.

Indeed use [the comparison sextic argument](../arithmetic.md#2-bounded-degree-for-each-point-separately).
For coincident base lines, a moved endpoint $b$ and its image
$b'$ fix the line containing $c$, so at most two input points
are possible for $c$. Including the symmetric case costs
$O_J(n^2)$ triples even when the two endpoints are exchanged.
Otherwise the cleared comparison is a nonzero polynomial of
degree at most six and every nonlinear irreducible component
contains $b$ or $c$. To recall why, its degree-six
homogenization restricts to the line $bc$ with double zeros
at $b,c$ and at $p=bc\cap b'c'$, adding multiplicities if
they coincide. A nonlinear component avoiding $b,c$ would
have to be a smooth conic tangent at $p$ with $p\ne b,c$.
Both terms of the comparison vanish to order at least two
at $p$, forcing the cofactor to vanish there too, contrary to
the restriction having order exactly two. This includes
parallel lines. A nonlinear component contributing a clean
triple therefore has fewer than $\lceil n^{11/20}\rceil$
possible pivots. Lines contain at most two input points.
Summing over the $O_J(n^2)$ choices of the two bases proves (4).

**Rationality.** When a list defined by a bounded formula over
the inputs gives a unique point, that point is given by one
of boundedly many rational maps over $\mathbb Q$ of bounded
degree. Indeed eliminate all variables except one target
coordinate and the inputs as in
[the finite-list argument](../label-degree.md#4-simultaneous-specialization-of-finite-lists).
In a true conjunction some equality gives a nonzero univariate
polynomial, since inequations alone would allow cofinitely
many values. Take the squarefree part of the gcd of the nonzero
equalities and divide out its gcd with the product of the
inequations. The resulting monic polynomial is linear by
uniqueness. Branching on degrees in division gives the claimed
finite collection of maps. Apply this to each coordinate.

## 2. A large block with four seeds

Delete the triangles of $\mathcal H$ that are not clean.
Their energy is $O(n^{14/3})$ by
[the rich-curve argument](../label-degree.md#2-removing-concentrated-triples).
That argument works with $11/20$ in place of $3/5$ since
$36n/n^{11/10}=o(1)$ in the bound for the sum of populations.
By Cauchy the number deleted is $O(\sqrt L\,n^{7/3})=o(T)$.
Keep this definition of clean throughout.

Suppose a subset of $P$ still supports more than $T/4$ clean
triangles of $\mathcal H$. Within that subset repeatedly
peel all triangles on a used vertex of degree below $D$ or
a used pair of degree below $k$, where
$$
                     D=T/(32n),\qquad k=T/(32n^2).
$$
The total loss is at most $nD+\binom n2k<T/4$. We get a
nonempty family $\mathcal G$ with both lower bounds.
Since $T/L\le n^2$ by the two-circle rule,
$T\ge A/n^2\ge n^{8/3+\tau}$. In particular
$k\gg n^{2/3+\tau}$ and $D=nk$.

Choose any used vertex $x$ and take its link in $\mathcal G$,
omitting isolated vertices. This graph has minimum degree at
least $k$. Some two vertices $y,z$ have at least $k(k-1)/n$
common neighbors by averaging paths of length two. Starting
with seeds $x,y,z$, all these common neighbors have bounded
lists using their two prescribed labels, on the bases $xy,xz$.
For each base the nonzero prescribed label gives at most two
circles through its endpoints. Require distinct circles for
the two witnesses and nonzero squared distances and triangle
determinants, as in [the two-circle construction](../label-degree.md#3-reconstruction-from-three-seeds).
The actual circles differ by no four concyclic. Over $\mathbb C$
two distinct irreducible circles of nonzero squared radius
have only finitely many intersections.

Add all vertices of this link with at least two neighbors
in the common neighborhood just constructed, using the same
two-circle test for their lists. If the common neighborhood
has size $s$, at least $ks-n$ directed edges from it go to
such vertices. Since $ks\ge k^2(k-1)/n\gg n^{1+3\tau}$,
there are at least $k/2$ of them. We now have a set $W_0$
of at least $k/2$ vertices with bounded lists over the three
seeds and boundedly many labels per vertex.

For $w\in W_j$ take every triangle $wbc$ of $\mathcal G$.
Whenever a pair $bc$ occurs with at least four distinct
such $w$, add $b,c$ to $W_j$ to form $W_{j+1}$. Give each
new vertex just one list by choosing one qualifying pair
containing it and four witnesses. Use the first test of §1
with their candidate lists and the four actual labels.
Take the union of possible answers over the four input
lists and project onto the desired vertex. All lists so
obtained are finite and contain the true positions. For
boundedly many rounds they have bounded size and format by
expanding the witnesses, using independent copies as needed.

Fix a small $\xi>0$. Within $\lceil 2/\xi\rceil$ rounds
there is one with $W=W_{j+1}$ of size $s$ satisfying
$s\le n^\xi |W_j|$, by multiplying the growth ratios.
At most $3\binom n2$ records from $W_j$ have a pair with
fewer than four witnesses. The rest are internal to $W$,
each triangle counted at most three times. Since
$D|W_j|\ge Dk/2\gg n^{7/3+2\tau}$, this gives
$$
                |\mathcal G[W]|\gg Ds n^{-\xi}.               \tag{5}
$$
By Cauchy and the elementary energy bound $O(s^5)$ we have
$D^2s^2 n^{-2\xi}\ll Ls^5$. Thus
$$
          s\gg (A/n^2)^{1/3}n^{-2\xi/3}
             \ge n^{8/9-2\xi/3}
$$
up to an absolute constant. In particular (5) is
$\gg n^{23/9+\tau-5\xi/3}$, which exceeds the loss (4)
by a power for $0<\xi<1/1000$, since
$23/9-51/20=1/180$.

Discard every triangle in $\mathcal G[W]$ failing uniqueness
in the second test of §1 at any of its three vertices, using
the fixed lists on $W$. By (4) and (5) at least a constant
multiple of $Ds n^{-\xi}$ triangles remain. Peel vertices
of degree below a sufficiently small absolute multiple of
$D n^{-\xi}$ to obtain a nonempty family of this minimum
vertex degree. Choose a vertex $a$ in it as the fourth seed.
Starting with $Y_0=\{a\}$, let $Y_{j+1}$ include $Y_j$ and
the other vertices of every remaining triangle meeting it.
Every vertex added is rational over the four seeds and the
labels. Indeed given one true vertex use the second test on
the lists of the two others with the actual label. The answer
is unique. The rationality observation in §1 applies, and
boundedly many steps still use boundedly many labels per
vertex and one of a fixed finite collection of rational maps.

Again take a round within $\lceil 2/\xi\rceil$ steps with
$Y=Y_{j+1}$ of size $m\le n^\xi |Y_j|$. Counting incidences
from $Y_j$ gives $\gg Dm n^{-2\xi}$ internal triangles on $Y$.
By Cauchy and the assumed $m^{\beta+o(1)}$ energy bound,
$$
            m^{\beta-2+o(1)}\gg (A/n^2)n^{-4\xi}.
$$
Here $m$ grows by a power of $n$ already by the elementary
bound. The block $Y$ therefore has at least
$(A/n^2)^{1/(\beta-2)} n^{-4\xi/(\beta-2)-o(1)}$
vertices up to constants, all reconstructed using the same
four seeds.

## 3. Covering the family

Repeat §2 on the vertices outside all blocks chosen so far
until the remaining vertices support at most $T/4$ clean
triangles. The blocks are disjoint. Let $W$ be their union
and $S$ the set of all seeds, which need not lie in their
own blocks. The lower bound on each block gives (2) by
choosing $\xi$ sufficiently small in terms of $\epsilon$.
In particular (1) follows using $\beta=5$.

It remains to recover triangles meeting both $W$ and its
complement. Repeat the four-pivot step once with the actual
known positions on $W$, using all clean triangles of
$\mathcal H$. As before at most $3\binom n2$ records with
pivot in $W$ are missed. Each added vertex uses the actual
positions of just four anchors in $W$ and four labels to
give one fixed bounded list. Use singleton lists on $W$.
Apply (4) once to these lists. Except in $O(n^{51/20})$
further records, the actual pivot in $W$ and the actual
label select a unique ordered pair from the two lists.
This gives rational formulas using at most nine vertices
of $W$, hence at most 36 seeds. For each newly recovered
vertex choose any one successful record.

Take $V$ to include $W$, the newly recovered vertices and $S$.
The total number of triangles lost is at most
$T/4+o(T)+O(n^2+n^{51/20})<T/2$. This proves the theorem.

**An extremal consequence.** Let $\beta_*$ be the limsup of
$\log E(P)/\log |P|$ over all general-position sets with
$|P|\to\infty$. If $\beta_*\ge19/4$, take a sequence realizing
this exponent. A dyadic multiplicity class supplies a list with
$T^2/L\ge n^{\beta_*-o(1)}$, since there are $O(\log n)$
classes and the multiplicities within each differ by at most
a factor two. Applying (2) with $\beta=\beta_*$ gives, for
each fixed $\epsilon>0$, a reconstruction of at least half the
triangles of that class with at most $n^\epsilon$ seed points
in addition to the given labels. This concerns an extremal
sequence. It gives no general improvement of the rainbow
threshold without further control of the label field.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
