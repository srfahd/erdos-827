# Cutting algebraic curves to at most two intersections

**Fahd Afwallah · 21 December 2026 · Research note for review**

**Theorem.** Fix $D$ and $\epsilon>0$. Given $N$ distinct absolutely
irreducible real plane algebraic curves of degree at most $D$, one
can remove a total of $O_{D,\epsilon}(N^{4/3+\epsilon})$ points,
counting removals on each curve separately, leaving at most that
order of open Jordan arcs. Two distinct remaining arcs have at most
two common points.

This is the bounded-degree, $k=2$ case of
[Zahl's Conjecture 5](https://arxiv.org/pdf/1807.06580#page=2),
using the open-arc convention of
[Sharir and Zahl](https://arxiv.org/pdf/1604.07877#page=2).
Real irreducible curves that split over the complex numbers have
only $O_D(1)$ real points by Bézout on conjugate components, so
these can be included as well. The result uses Theorem 1 of
[Separating algebraic graphs at three common points](https://github.com/srfahd/erdos-827/blob/f91f038899f287af26a68b2fc3df5914f94e032e/triples.md)
as its main input. We refer to it as the comparison theorem.

## 1. Removing the wall exception

Fix a nonzero polynomial $H$ of degree at most $b$ in four variables.
Consider finitely many regular open graph branches $y=f(x)$ of
our curves whose second jets $(x,f,f',f'')$ lie on $H=0$ throughout.
After $O_{D,b}(1)$ cuts per graph no two of their pieces from
distinct curves have three points in common.

To prove this choose for each such graph a point $x_f$ in its
interval where $H(x_f,\cdot,\cdot,\cdot)$ is a nonzero polynomial.
There is one quadratic $q$ strictly positive on the real axis for
which

$$
 H(x_f,(f+q)(x_f),(f+q)'(x_f),(f+q)''(x_f))\ne0
$$

for all these graphs. In fact the three evaluations of $q,q',q''$
at any fixed point form an invertible linear map on the space of
quadratics. Avoid a finite union of proper algebraic subsets inside
the open cone of positive definite quadratics.

For all sufficiently small $e>0$, neither $f+e q$ nor $f-e q$ lies
identically on the wall in second jet space. At $x_f$ the test is
a nonzero polynomial in the signed parameter. Each new graph lies
on a curve of degree at most $2D$ by a triangular polynomial
automorphism, preserving absolute irreducibility and regularity
of the graph.

Apply the comparison theorem simultaneously to the original graphs
and their two perturbations. Along a sequence $e\downarrow0$, pass
to a subsequence so that the lengths of all ordered cut lists are
constant and each entry converges in the compactified real line.
On each original graph remove the interior limit abscissae of its
three lists. There are $O_{D,b}(1)$ of them.

Suppose two remaining pieces of $f,g$ on distinct curves meet three
times. Choose three disjoint small closed intervals about those zeros
of $f-g$, containing no other zeros and inside the common open
domain of the two pieces. Their closed convex hull contains no cuts on
$f\pm e q$ or $g$ for sufficiently late members of the subsequence.
At a sign change both perturbations of $f$ meet $g$ inside that
small interval. At a zero without a sign change one of them meets
$g$ at least twice there, by comparing the values at the center
and the two ends. This uses $q>0$ and the isolation of the zeros.
The two signs thus give at least six meetings in total. For one
sign at least three lie on the same pair of uncut graphs. One
graph has its jet on the wall and the other off it, contradicting
the comparison theorem.

## 2. Iterating the partition

Rotate coordinates to avoid vertical line components and cut into
$O_D(1)$ regular disjoint open graphs per curve by removing the
exceptional fibers of the discriminant and leading coefficient.
Each such fiber costs $O_D(1)$ points. Lift each original
curve $F=0$ admitting a graph to its regular second jets

$$
 F=0,\quad F_x+sF_y=0,\quad
 F_{xx}+2sF_{xy}+s^2F_{yy}+tF_y=0,\qquad F_y\ne0.
$$

This is a one-dimensional semialgebraic set of bounded complexity,
a rational graph. Distinct originals give distinct lifts.

At a node containing pieces of $m>1$ distinct original curves,
apply [Agarwal, Aronov, Ezra and Zahl, Theorem 3.6](https://arxiv.org/pdf/1812.10269#page=13)
in four dimensions to their full lifts, with a large fixed degree
$b$. The partition polynomial $H$ has $O(b^4)$ open chambers,
each meeting at most $A_D m/b^3$ of the lifts. Equivalently use their
[Proposition 2.5](https://arxiv.org/pdf/1812.10269#page=6) and
multiply the partitioning tuple, since each chamber has one strict
sign condition. Apply the comparison
theorem to the original full regular graphs at this node and restrict
the resulting cuts to the incoming pieces. This charges only
$O_{D,b}(m)$ new cuts regardless of the incoming piece count.
Any graph following the wall on an open interval follows it on
its whole connected domain by analyticity. Finish all such graphs
at the node with the cuts of §1. Send the remaining pieces to the
child of their chamber. A node with one curve needs no further cuts.

If two final pieces on distinct curves met at three points, their
ancestors could never separate into different chambers or into
a wall and an open chamber. They would have to finish together
on a wall, ruled out by §1. Pieces of the same original are disjoint.

For $\alpha=4/3+\epsilon$ the child counts satisfy

$$
 \sum_i m_i^\alpha \le C b^4 (A_D m/b^3)^\alpha
 \le m^\alpha/2
$$

when $b$ is sufficiently large in terms of $D,\epsilon$.
Also $A_D/b^3<1$. Summing the cost of new cuts over depths gives
$O_{D,\epsilon}(N^\alpha)$ in total, since $m\le m^\alpha$.
Adding the initial graphs proves the theorem.

## 3. Incidences in coefficient families

Here is an alternative derivation of Theorem 2 of
[the second derivative note](https://github.com/srfahd/erdos-827/blob/f91f038899f287af26a68b2fc3df5914f94e032e/curvature.md), also giving other
dimensions and ranges. Write $\lesssim$ for a bound allowing a
factor $(2+r+w)^\delta$ for every $\delta>0$ with its own constant.

Take $r$ points in the plane and $w$ distinct absolutely irreducible
real curves of bounded degree with coefficients in a fixed complex
projective variety of dimension at most $s$, where $s\ge3$ is an
integer. Their incidence count satisfies

$$
 I\lesssim r+w+r^{3/5}w^{4/5}
             +r^{3s/(8s-9)}w^{(8s-12)/(8s-9)} . \qquad (1)
$$

Discard vertical lines at a cost of at most $r$. For each exact degree
intersect the parameter variety with the linear subspace of equations
up to that degree and use affine charts there, so all tangent forms
have at most the degree in question. We assume positive
counts and $w\ge\sqrt r$, since otherwise charging all incidences
after the first at each point to pairs of curves gives $O_D(r)$.

Use the coefficient partition in §1 of the second derivative note,
with $s$ in place of eight. For selected arcs of disjoint interiors
along each curve, with the two endpoints and an interior mark as
in that note, let $U$ count the different triples of marks. For
$1\le K\le w^{1/s}$ the number of such arcs is

$$
 \lesssim w + U K^{s-3}+w^{4/3}K^{-s/3}.
$$

Indeed the rank-three test there is independent of the ambient
parameter dimension. At dimension $d\ge3$ each open step of
capacity ratio $k^{-s}$ sends a surviving triple to
$O(k^{s(d-3)/d})=O(k^{s-3})$ children. Lower dimensions and
exceptions are unchanged. At ordinary leaves use our theorem
in place of the pseudo-segment bound. Each triple survives at
most once per leaf since the remaining open pieces intersect at
most twice. A cut hits at most two selected arcs on its curve.
The leaf sizes sum to at most $w$ and are at most $w/K^s$,
so the sum of their $4/3$ powers is at most $w^{4/3}K^{-s/3}$.
As before, all arbitrarily small losses fit the convention above.

Partition the points in the plane at degree $O(T)$, $1\le T\le w$,
using [point partitioning](https://arxiv.org/pdf/1410.8871#page=1).
At most $O(T)$ distinct defining forms divide the wall polynomial.
Their incidences cost $O_D(r+T^2)$ by the same pair count. On all
other curves, including those with finite real locus, remove wall
intersections by Bézout and exceptional fibers at total cost $O_D(wT)$.
Each remaining graph is in one chamber. Group successive marks
into disjoint blocks of three there, taking the closed subarc of
each block. There are $O_D(wT)$ leftover marks and
$U=O(r^3/T^4)$ since each open chamber has $O(r/T^2)$ points.
Thus

$$
 I\lesssim r+wT+r^3 T^{-4} K^{s-3}+w^{4/3}K^{-s/3}.
$$

Take

$$
 T=\max\{1,(r^3/w)^{1/5},(r^s/w)^{3/(8s-9)}\},
 \qquad K=\max\{1,(w/T^3)^{1/s}\}.
$$

The condition $r\le w^2$ ensures $T\le w$ since $s\ge3$.
The last term costs at most $wT$. For $K=1$ the triple term is
at most $wT$ by $T^5\ge r^3/w$. For $K>1$ this follows from
$T^{8s-9}\ge r^{3s}/w^3$. This proves (1).

When $s>6$ and $w=r^a$ with fixed
$(5s-12)/(5s-14)<a<s$, both mixed terms in (1) improve in power
on $r^{2s/(5s-4)}w^{(5s-6)/(5s-4)}$ from
[Sharir and Zahl, Theorem 1.3](https://arxiv.org/pdf/1604.07877#page=14).
For $s=8$ and $r^{9/8}\le w\le r^8$ the bound becomes
$r^{24/55}w^{52/55}$ with the stated losses. This gives the
incidence input for the upper bound $n_k\le k^{1045/217+o(1)}$
in §4 of the second derivative note.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these arguments at Fahd Afwallah's request. They await external review.
