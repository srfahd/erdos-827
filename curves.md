# Points on an algebraic curve

**Supplement to Erdős 827 and 831 · Fahd Afwallah · 21 December 2026**

**Theorem.** Suppose $P$ consists of $n$ points in general position in
the plane (no three collinear, no four concyclic), all on the zero set
of a nonzero polynomial of degree at most $D$, with $D$ fixed.
Then $P$ contains $\gg_D n^{3/10}$ points whose triangles have
pairwise distinct circumradii. Also $P$ determines $\gg_D n^{3/2}$
distinct circumradii for $n\ge3$. Thus $O_D(k^{10/3})$ points suffice
for the subset problem under this additional hypothesis.

For comparison, [Martínez and Roldán-Pensado, Lemma 4.1](https://arxiv.org/pdf/1402.6276)
give $O(k^5)$ on irreducible curves of degree at most six. Our proof
uses the four-variable Elekes–Szabó theorem twice. One use bounds the
energy of the radii, the other counts pairs of triangles with one common
vertex. The latter is necessary because the trivial $O(n^4)$ bound on such
pairs is too large for the sampling probability used here.

## 1. A differential test on the curve

It suffices to work on a single irreducible complex component $\Gamma$
containing at least $n/D$ points. For large $n$ this component is defined
over the reals, since otherwise its conjugate meets it in at most $D^2$
points. General position rules out lines and circles as such a component.
We may discard the $O_D(1)$ singular points by Bézout. In the rest of the
proof $n$ denotes the remaining size. For small sizes adjust the constants.

Use the complex bilinear dot product, $Q(v)=v\cdot v$, and define

$$
f_x(a,b)=\frac{Q(a-x)Q(b-x)Q(a-b)}
                 {4\det(a-x,b-x)^2}.
$$

Work on the open set where the determinant and the three squared
lengths are nonzero. It contains every triple of distinct input points.
For a fixed pair with nonzero squared distance, each fibre in the
remaining argument is finite on $\Gamma$ with size $O_D(1)$. Indeed
a circle centre lies on the perpendicular bisector of the fixed pair.
The prescribed squared radius gives a quadratic there with nonzero
leading coefficient, so there are at most two circles. These have
finite intersection with $\Gamma$. This argument works over $\mathbb C$
by solving the two linear equations for the circumcentre.

Let $\partial$ denote the tangent vector field $(G_y,-G_x)$ on $\Gamma$
for an irreducible equation $G$. Set
$q_x(a,b)=\partial_b f_x(a,b)/\partial_a f_x(a,b)$. Both derivatives are
generically nonzero by the finite fibres in characteristic zero.
We claim that, except for $O_D(1)$ pivots $x\in\Gamma$, the rational
identity

$$
q_x(a,b)q_x(a',b')=q_x(a,b')q_x(a',b)
\qquad (1)
$$

**fails** on $\Gamma^4$. Thus $q_x$ cannot factor into functions of the
two individual variables even on an analytic product of open arcs.
Such a factorization would give (1) on an open set and hence identically.

For the right-angle construction temporarily allow $Q(a-x)=0$.
Work in the smooth locus of $\Gamma^3$ with
$Q(a-b)Q(x-b)\det(a-b,x-b)\ne0$.
Choose generic $a,b$ on $\Gamma$ and take $x\ne b$ on
$\Gamma$ with $(a-b)\cdot(x-b)=0$. This is possible since as $a$ varies
the perpendicular through $b$ is a generic member of the pencil through
the smooth point $b$. A generic line of this pencil meets the projective
curve of degree $d\ge2$ simply at $b$ and in $d-1$ further finite points
counted with multiplicities. It avoids singular points and isotropic
directions. The determinant and the squared
lengths of the two perpendicular sides are consequently nonzero.

In this open set take an irreducible component of the right-angle
locus dominating $(a,b)$.
It has dimension two. Its projection to $(a,x)$ has finite fibres
since $b$ must lie on the circle with diameter $ax$, even if it degenerates.
The projection to $(b,x)$ has finite fibres since $a$ lies on a line.
Both projections are therefore dominant onto $\Gamma^2$. In particular
$Q(a-x)\ne0$ generically. On these triples use

$$
f_x(a,b)=\frac{Q(a-x)}4
\left(1+\frac{((a-b)\cdot(x-b))^2}{\det(a-b,x-b)^2}\right).
$$

Thus $\partial_b f_x=0$ whereas
$\partial_a f_x=(a-x)\cdot\partial a/2\ne0$ generically. Here $\partial a$
is the tangent vector at $a$, and for each smooth $a$ the excluded $x$
lie on a line. By the dominant projections, independent generic $a',b'$
make the other three quotients finite and nonzero. This contradicts (1)
on the product with variable $x$.

For uniformity, write $f=N/(4\Delta^2)$ where $\Delta=\det(a-x,b-x)$.
Then $q=B/A$ with $A=\Delta\partial_a N-2N\partial_a\Delta$ and
$B=\Delta\partial_b N-2N\partial_b\Delta$. Both have degree at most
five in $x$, since $N$ has degree at most four and $\Delta$ at most one
there. Clear (1) by the four factors $A$ and fix $a,b,a',b'$ from the
witness. The resulting polynomial in $x$ has degree at most 20 and is
nonzero at the witness pivot. At every pivot where (1) is a rational
identity the cleared polynomial vanishes for all quadruples by density,
including this fixed quadruple. Hence at most $20d$ pivots are
exceptional by Bézout.

## 2. Two applications of the four-variable theorem

We use [Raz, Sharir and de Zeeuw, Theorem 1.1](https://arxiv.org/pdf/1607.03600#page=2).
For an irreducible hypersurface of bounded degree in $\mathbb C^4$
whose defining polynomial depends on each variable, the number of
points on a grid of side sizes $s_i$ is

$$
O_D\left((s_1s_2s_3s_4)^{2/3}+\sum_{i<j}s_i s_j\right)
$$

unless at generic points its equation has the local analytic form
$\sum_i\phi_i(z_i)=0$ with invertible analytic changes of coordinates.
We apply this to the following relations on the open sets just described.

* The graph $f_x(a,b)=r$ in $\Gamma^3\times\mathbb C$.
* For a fixed nonexceptional $x\in P$, the relation
  $f_x(a,b)=f_x(c,d)$ in $\Gamma^4$.

Here are details of the reduction to hypersurfaces. Take a generic
linear coordinate on the plane, injective on the finite set $P$ and
finite on $\Gamma$ (its direction at infinity avoids the projective curve).
Apply it to each curve coordinate separately and keep $r$ unchanged.
The graph is irreducible of dimension three. Each nonempty component
of the second relation has dimension three, as it is cut out by one
nontrivial equation in the open part of the fourfold product.
By the finite fibres proved in Section 1, forgetting any one of the four
entries has finite fibres for either relation. Thus each component
projects dominantly onto any three entries. This continues to hold
after the coordinate maps. The Zariski closure of each image is then
an irreducible hypersurface in $\mathbb C^4$ whose polynomial involves
all four variables. There are $O_D(1)$ such hypersurfaces of degree
$O_D(1)$, by clearing denominators, taking the components meeting
the open set and using Bézout and the degree bound for linear projections.
In fact the sums of degrees before projection are at most $6d^3$ and
$10d^4$, respectively, using the $d$-degree curve equations and one
equation of degree at most six or ten. Passing to the closures only enlarges the grid counts.

Suppose the exceptional analytic form holds for one such image.
Lift it at a generic point to local curve coordinates, where the linear
projection on each curve is unramified. On the graph differentiate in
$a$ and $b$ with $x$ fixed. The two equations give
$q_x(a,b)=\partial_b\phi_b/\partial_a\phi_a$, writing $\phi_a,\phi_b$
for the pulled-back one-variable functions. This contradicts Section 1
since $x$ can be chosen nonexceptional. On the second relation the
projection to $(a,b,c)$ is dominant. At a generic point
$\partial_d f_x(c,d)\ne0$ by dominance onto $(c,d)$ and finite fibres.
Thus one can hold $c$ fixed and solve locally for $d$ as $a,b$ vary. Differentiating both $f_x(a,b)=f_x(c,d)$ and the
additive equation gives the same separated quotient. Explicitly,

$$
q_x(a,b)=\frac{\partial_b d}{\partial_a d}
=\frac{\partial_b\phi_b}{\partial_a\phi_a}
$$

in a local coordinate for $d$. This is again impossible.
All differentiations are at generic points where the relevant partials
are nonzero by finite fibres and dominance. Thus the grid estimate applies
to every component.

## 3. Energy and deletion

Fix a list of $L\ge1$ distinct positive radii and let $T(L)$ count
unordered triangles of the retained points with a listed radius.
Taking side sizes $n,n,n,L$ on the graph, with $r$ ranging over the
squares of the listed radii, gives

$$
T(L)\ll_D n^2 L^{2/3}+n^2+n L .
$$

Write the triangle counts as $m_1\ge m_2\ge\cdots$. For $1\le i\le n^{3/2}$
this bound on the first $i$ radii gives $m_i\ll_D n^2 i^{-1/3}$.
For larger $i$ use $m_i\le n^3/i$. Summing squares gives

$$
\sum m_i^2\ll_D n^4\sum_{i\le n^{3/2}} i^{-2/3}
+n^6\sum_{i>n^{3/2}} i^{-2}\ll n^{9/2}.
$$

Now $\sum m_i=\binom n3$, so Cauchy–Schwarz yields $\gg_D n^{3/2}$ radii.

A conflict is a pair of different unordered triangles with equal radii.
On the second relation use four sides of size $n$. There are
$O_D(n^{8/3})$ comparisons per nonexceptional pivot. For each of the
$O_D(1)$ exceptional pivots there are $O(n^3)$ comparisons by fixing
three endpoints and solving for the last. Thus conflicts using five
vertices number $O_D(n^{11/3})$. Those on four vertices number
$O(n^3)$ by fixing one triangle and a shared edge.

Sample with probability $p=c n^{-7/10}$ for a sufficiently small
constant $c>0$ depending only on $D$. The expected number of conflicts
is at most

$$
O_D(n^3p^4+n^{11/3}p^5+n^{9/2}p^6)
=O_D(c^4n^{1/5}+c^5n^{1/6}+c^6n^{3/10}).
$$

For small $c$ this is less than half the expected sample size
$c n^{3/10}$. Deleting one point from each conflict proves the theorem.
The argument needs the bounded-degree hypothesis throughout.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed and checked
this supplement at Fahd Afwallah's request. It has no human referee
report or formal verification.
