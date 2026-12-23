# Joint recovery of the marked and free points

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Use the comparison families of [marked certificates §1](marked-certificates.md#1-hypotheses-and-conclusions),
including the sizes of the selected groups. In particular we use
$N$ points in general position, $h=1$ or $2$ marked positions per
triangle, and
$$
 \begin{gathered}
   \gamma=1/98,\qquad \lambda=1/3000,\qquad w=7/8+\gamma,\\
   t=3-q,\quad \mu=7/4+u,\quad -\lambda\le u\le2\gamma,\quad
   0\le q\le u+\lambda,\quad s\le w .
 \end{gathered}
$$
The alternative constants $\gamma=1/300$, $\lambda=1/1200$
also work. A vertex at a given radius occurs in at most
$N^{s+o(1)}$ triangles of the family, and a radius occurs at
most $N^{\mu+o(1)}$ times. A triangle admits at most $N^{K+o(1)}$
witness tuples. The number of comparisons, counted with their
witnesses, is $M=N^{3-q+\mu+K+o(1)}$. Assume
$\alpha(P)\le N^{0.251}$ in **both** cases.
We do not need the additional cross-pair hypothesis of
[marked certificates §5](marked-certificates.md#5-including-the-free-vertices-of-most-comparisons).

**Theorem.** There is a sample $S$ of vertices occurring in
free positions with
$$
             |S|\ll N D^{-1/(6-2h)}\log N                      \tag{1}
$$
where the group sizes are between $D$ and $2D$. Put
$k=\mathbb Q(S)$, adjoining both coordinates of each point.
For a family of $(1-o(1))M$ comparisons we have the following
simultaneously.

* If $h=1$, all six vertices of every comparison are defined
  over $k$.
* If $h=2$, all six vertices of each comparison are defined
  over $k$ or over **one common quadratic extension** of $k$
  for that comparison. At most $N^{q+o(1)}$ different extensions
  are needed for the entire family.

In particular the field generated jointly by all the vertices
in the second assertion, over $k$, has degree at most
$2^{N^{q+o(1)}}$, with $q\le 2\gamma+\lambda<0.021$. By adding
at most $N^{q+o(1)}$ further vertices, now allowing marked ones,
the field becomes that of the enlarged sample. Take a vertex
outside $k$ from each necessary extension.

The point of the bound is to coordinate the choices over
the same **free** sample. Multiplying constant bounds for
individual tuples would give an exponentially larger estimate.
This is a result for the indicated stages of the marked
comparison argument, conditional on their hypotheses. It is
not an assertion that all inputs reach those stages.

## 1. Starting with the marked data

By the [short certificates](short-cuts.md), start with a sample
$S_0$ satisfying (1). Discard the equal-length groups in the
two-mark case, at negligible cost as proved there. With one
mark both marked vertices are already defined over
$k_0=\mathbb Q(S_0)$. With two marks each **unordered** marked
base pair has orbit of size at most two under automorphisms
of $\mathbb C$ over $k_0$, and any automorphism fixing either
base setwise fixes the other too. This uses the no-sharing
property of the short certificate in its own group.

For every fixed degree bound, every nonzero plane polynomial
of that degree has at most $N^{0.748}$ zeros in $P$ for
sufficiently large $N$. Indeed $0.748\cdot47/140>0.251$, so this
follows from [the curve threshold](../curve-threshold.md).
Taking a real or imaginary coefficient part gives the same
conclusion for complex polynomials. Consequently the
[unique pivot theorem](two-pivot-jets.md) applies as soon as
we have at least $N^{2.749}$ distinct base comparisons for
a prescribed pair of pivots. We will use the strict inequality
$$
          4.749<19/4-\lambda\le3-q+\mu .                       \tag{2}
$$

## 2. Two marks and the graph of bases

Make a graph whose vertices are the unordered marked bases.
Join two when they occur opposite one another in a remaining
comparison. One unordered pair of bases accounts for
$O(N^{1+K+o(1)})$ comparisons. There are at most $N$ choices
of the first pivot, at most two choices of the other pivot
at the same radius by general position and at most
$N^{K+o(1)}$ witness tuples, with a bounded factor for orders.

Repeatedly remove graph vertices of degree below $N^{1.74}$
and all comparisons on the incident edges. As there are at
most $N^2$ vertices, this costs at most $N^{4.74+K+o(1)}=o(M)$.
The surviving graph has at most $N^{0.26}$ connected components.

In each component, an automorphism over $k_0$ fixing one
unordered base fixes all of them by propagation along edges.
Their joint orbit therefore has size at most two. The unordered
bases can be encoded by the coefficients of
$$
     \prod_{v\in e}(T+v_1 U+v_2 V)
$$
in formal variables $T,U,V$, by unique factorization. Hence
their coefficient field over $k_0$ is either $k_0$ or a quadratic
extension. Indeed the orbit is finite, and in characteristic
zero all embeddings of a finite extension into $\mathbb C$
extend to automorphisms. Finiteness also rules out transcendental
coordinates, which would have infinitely many images.

If a point occurs in two distinct bases of one component, the
intersection recovers it over the component field. In each
component discard comparisons using any base with an endpoint
that occurs in no other base of that component. There are at
most $N$ such bases per component, by assigning one such endpoint
to each. Each base occurs in at most $N^{1+\mu+K+o(1)}$
comparisons, by choosing its pivot and then the other triangle.
Thus this costs at most $N^{2.26+\mu+K+o(1)}=o(M)$.
All field information from before this deletion remains valid.
Every surviving comparison now has all four marked endpoints
in its original component field.

## 3. Recovering both free vertices

Let $E_0$ be the compositum of these component fields. Thus
$[E_0:k_0]\le 2^{N^{0.26}}$. Group the remaining comparisons
by their ordered pair of free vertices $x,y$. Forgetting the
witnesses, count distinct ordered pairs of unordered bases in
each group. Delete groups with fewer than $N^{2.749}$ such
records. By (2) this costs at most $N^{4.749+K+o(1)}=o(M)$.

The unique pivot theorem now puts the two free vertices of
**every** surviving comparison in $E_0$. Starting with $S_0$,
adjoin one surviving free vertex outside the current field at a
time until all of them belong to the resulting field $k$.
Each adjunction at least doubles the degree over $k_0$, so at
most $N^{0.26}$ free vertices have been added. This fits (1),
since $D\le 2N$ for two marks. Over $k$, the compositum of
$k$ with any one component field still has degree at most two.

## 4. Bounding the number of quadratic fields

Consider first comparisons with at most one point outside $k$
in each triangle. Designate one pivot per triangle, choosing
that point if present and any vertex otherwise. Again group
by the two pivots and delete groups with fewer than $N^{2.749}$
distinct records. The same cost bound applies, since the base
pair and pivot pair determine the triangles and hence allow at
most $N^{K+o(1)}$ comparisons. All four opposite endpoints are
in $k$. The unique pivot theorem puts both pivots in $k$ too.

Every other comparison uses two vertices outside $k$ in one
triangle, in the same quadratic extension $L$ of $k$.
Put $A_L=\{v\in P:k(v)=L\}$. These sets are disjoint, and the
number of such comparisons for $L$ is at most
$$
                  |A_L|^2\, N^{1+\mu+K+o(1)} ,
$$
by choosing the two vertices, their third vertex, the other
triangle at the prescribed radius and the witnesses. Write
$B=N^{1+\mu+K+o(1)}$ for a uniform bound on the factor after
$|A_L|^2$, including the choice of order. Remove comparisons
with $|A_L|<M/(BN\log N)$. Their total number is at most
$M/\log N$ since $\sum_L |A_L|\le N$. Each remaining set has
size at least $N^{1-q+o(1)}$. Thus at most $N^{q+o(1)}$ fields
suffice, as claimed.

## 5. One mark

For completeness, in this case we can recover the other four
vertices rationally using a small additional free sample.

Choose one of the two free positions on each side as pivot.
Group by that ordered pair of pivots. Within a group keep
a single copy of each distinct base record for purposes of
recovery. If there are multiple choices of which point on
a base is marked, fix one actual representation. Delete the
groups with fewer than $N^{2.749}$ distinct records at total
cost $o(M)$ by (2).

The marked point on each base is defined over $k_0$. We
need only sample the two other endpoints per record. In any
of the five successive cuts of the unique pivot theorem,
at least half the group's records remain available for large
$N$, since the uniform loss in the cut is $O(N^{2.748})$. One
prescribed free endpoint occurs in $O(N^2)$ records, by choosing
its partner and a vertex on the other base, leaving at most two
choices for the last endpoint. Two prescribed free endpoints
occur in $O(N)$ records, by choosing the partner of the first.

Sample the free vertices with probability $p_0=N^{-0.73}$
independently. For the number $Z$ of available records with
both required points sampled, the second moment calculation
of [marked certificates §4](marked-certificates.md#4-a-common-sample)
gives
$$
      \frac{\operatorname{Var} Z}{(\mathbb E Z)^2}
        \ll \frac{N^2}{N^{2.749}p_0}
             +\frac{N}{N^{2.749}p_0^2}=o(1).
$$
Take $O(\log N)$ fresh trials per step for all groups together,
choosing the next cut on the basis of the trials so far.
With probability tending to one all five steps work for all
groups by a union bound. Repeat for the other free positions.
The expected additional sample size is $O(N^{0.27}\log N)$.
It fits (1) by $D\le N^{2+s+o(1)}$, obtained by fixing the
first triangle and then using the opposite marked vertex.
Markov's inequality gives a joint choice of the desired size.
Both choices of pivots are now recovered uniquely over the
enlarged sample by the five cuts. This proves the theorem.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
