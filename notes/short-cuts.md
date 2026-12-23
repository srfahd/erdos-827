# Five or nine comparisons suffice for recovery

**Fahd Afwallah · 23 December 2026 · Research proof for review**

We strengthen the local lists in [recovery in both directions](all-fibers.md)
and [marked certificates, §§1–4](marked-certificates.md). One extra
comparison in each direction lets us bound the entire complex
solution set on the stated domain. The sizes of the common samples
in the marked construction stay the same.

Let $P$ have $N$ real plane points, no three collinear and no four
concyclic. A comparison uses two disjoint triangles of equal
circumradius. Write $h$ for the number of marked vertices in each
triangle. A group fixes the marked vertices on each side and
contains $g$ distinct comparisons. In a marked group the witness
tuple is also fixed, so the two triangles determine the comparison.
The $f=6-2h$ other vertices of a comparison are called free.
We prescribe their coordinates and the grouping into triangles.

Use the bilinear convention $Q(u)=u_1^2+u_2^2$ and clear the
denominators in each equation
$$
      F_e(X)=F_{e'}(Y),\qquad
      F_{\{a,b\}}(X)=\frac{Q(a-b)Q(X-a)Q(X-b)}
                                {\det(X-a,X-b)^2}.             \tag{1}
$$
The two planes are distinguished. We retain **no determinant
tests** on the unknowns. A certificate is an ordered tuple of
comparisons in one group, all its free vertices distinct, with
the following conclusion for the corresponding value of $h$.

| $h$ | Unknowns | Comparisons | Free vertices | Complex solutions |
|---|---|---|---|---|
| 1 | Ordered pivots $(X,Y)$ | 5 | 20 | The true pair only |
| 2 | Ordered pair of unordered bases $(e,e')$ | 9 | 18 | At most two on the length domain below |

For $h=2$ require $LL'(L-L')\ne0$, where $L,L'$ are the two
squared base lengths. The true pair belongs to this domain in
every group considered below. If two solutions survive, their
first bases differ and their second bases differ. Thus prescribing
either unordered base on its own side fixes the other one.

Let $K$ be generated over $\mathbb Q$ by the prescribed coordinates
of a certificate. For $h=1$ the four unknown coordinates belong
to $K$. For $h=2$ the list of at most eight ordered endpoint tuples
is defined over $K$. Each tuple has joint degree at most eight
over $K$ and is obtainable by at most three successive quadratic
extensions. In both cases the list is given by the fixed equations
(1) and, only for $h=2$, the length condition.

## 1. Group sizes and the conclusions for samples

Write $\alpha(P)$ for the maximum size of a subset with distinct
circumradii on all its triangles. The conclusions below hold for
large $N$ in either of the following settings. In each group put
$r=4h+1$. There are $(1-o(1))g^r$ certificates, uniformly over
the groups. The packing counts below are **within each group**.
Disjointness of certificates refers to their sets of free vertices.
The sample for each value of $h$ is **common to all its groups**,
containing all free vertices of at least one certificate for each.
Only vertices occurring in free positions need to be sampled.

**All retained ties.** Take $N=n$ and the family $\mathcal A$ of
[all-fibers, §1](all-fibers.md#1-removing-ties) under
$\alpha(P)\le N^{1/4+1/10000}$. Use every ordered pivot pair that
occurs for $h=1$, and every ordered pair of opposite bases that
occurs for $h=2$, with all incident ties in each case. The latter
bases have unequal lengths since no side length is common to the
two triangles. The group size lower bounds and our conclusions are

| $h$ | Lower bound $D$ for $g$ | Disjoint certificates | Common sample size |
|---|---|---|---|
| 1 | $N^{2.748}$ | $\gg N^{0.748}$ | $O(N^{0.313}\log N)$ |
| 2 | $N^{0.748}$ | $\gg N^{0.748}$ | $O(N^{0.626}\log N)$ |

In particular every vertex used in $\mathcal A$ is a pivot in
some group for $h=1$, since all nine choices are available per
tie. The first sample alone generates the coordinates of **all**
these vertices over $\mathbb Q$. Each vertex uses at most 20
sampled points. This assertion concerns the vertices of the
retained family, with the combinatorial comparisons supplied.

**Marked groups.** Use the hypotheses of
[marked certificates, §1](marked-certificates.md#1-hypotheses-and-conclusions),
requiring $\alpha(P)\le N^{0.251}$ for both $h=1$ and $h=2$.
Use either of the two choices
$$
 (\gamma,\lambda)=(1/98,1/3000)\quad\text{or}\quad(1/300,1/1200).
$$
For $h=2$ discard the equal-length groups as in
[§2 there](marked-certificates.md#2-group-sizes-and-exceptional-equations).
They account for a vanishing fraction of the comparisons.
Write
$$
  w=7/8+\gamma,\quad b=23/8-2\lambda-3\gamma,\quad
  \kappa=1-2\lambda-4\gamma.
$$
The retained group sizes are between $D$ and $2D$, where
$$
      D\ge
      \begin{cases}
        N^{b-o(1)} & (h=1),\\
        N^{\kappa-o(1)} & (h=2).
      \end{cases}
$$
Here $b>2.84$ and $\kappa>0.95$ for both choices. In particular
we use the one-mark improvement only in groups larger than
$N^{2.749}$ by a power. In either case one can pack at least
$N^{\kappa-o(1)}$ disjoint certificates per group. The common
sample $S$ satisfies
$$
    |S|\ll N D^{-1/f}\log N\ \le\
    \begin{cases}
       N^{9/32+\lambda/2+3\gamma/4+o(1)} & (h=1),\\
       N^{1/2+\lambda+2\gamma+o(1)} & (h=2).
    \end{cases}                                                \tag{2}
$$
These statements concern the marked vertices. They do not use
the additional cross-pair test in §5 of marked certificates.

## 2. How many records can preserve unwanted solutions?

Let $\mu_*$ be the largest population of $P$ on any nonzero
plane polynomial of degree at most a fixed absolute $d_*$.
Take $d_*$ at least 216 and large enough for
[the two-pivot estimate](two-pivot-jets.md). Complex polynomials
obey the same bound on real points by taking a nonzero real or
imaginary coefficient part. The [curve threshold](../curve-threshold.md)
on $m$ such points gives $\alpha(P)\ge m^{47/140-o(1)}$. Thus
$$
    \mu_*\le
    \begin{cases}
         N^{0.746} &\text{for all retained ties},\\
         N^{0.7485}\le N^{0.749} &\text{for marked groups}.
    \end{cases}
$$
Indeed $0.746\cdot47/140>0.2501$ and
$0.7485\cdot47/140>0.251$.

**One mark.** For any complex pair different from the true
pivots, the number of comparisons it satisfies in a fixed group
is
$$
             O(N^{8/3}+N^2\mu_*)=o(D) .                       \tag{3}
$$
This is the uniform alternative-pair bound of
[two-pivot jets, §7](two-pivot-jets.md#7-unique-recovery-and-certificates).
The prescribed data are distinct ordered pairs of disjoint bases.
The bound includes alternatives with zero determinants.
In the first setting the larger cost exponent is $2.746<2.748$,
and in the second it is at most $2.749<b$.

**Two marks.** Here the prescribed data are distinct ordered
pivot pairs. A given vertex can occur at most twice on each side.
Indeed fixing one pivot specifies the radius via its true marked
base. The other true base then admits at most two pivots by
general position.

For any three distinct ordered pairs of unordered bases in the
length domain, at most $O(\mu_*)$ comparisons admit all three.
Apply [the two-bases theorem](two-bases.md) to the pivot pairs
of precisely those comparisons. They are covered by two plane
polynomials of total degree at most 216, and each covered point
accounts for at most two pairs on its side.

The same $O(\mu_*)$ bound holds for two different solutions
sharing the same base on one side. For instance let the solutions
be $(e,f_1)$ and $(e,f_2)$ with $f_1\ne f_2$.
At most two input points $X$ can lie on the complex line of $e$
by general position, costing $O(1)$ comparisons. For every other
$X$ we can eliminate $F_e(X)$ to obtain the cleared equation
$$
                         F_{f_1}(Y)=F_{f_2}(Y).
$$
This elimination uses no division by a determinant at $Y$.
The polynomial in $Y$ has degree at most six and is nonzero.
Indeed the rational function of a plane pivot determines the
base. Its only affine pole line is the line of the base, and
the two roots of its numerator on that line are precisely the
endpoints since the squared length is nonzero. This gives
$O(\mu_*)$ records as claimed. Exchanging sides handles a common
second base. In both settings $\mu_*=o(D)$ for two marks.

## 3. Successive cuts

At each step we show that a fraction $1-o(1)$ of the group
remains eligible, uniformly over all previous choices made by
the construction. We also exclude all comparisons containing
any free vertex already used in this certificate. The latter
cost is $o(D)$ by the bounds in §4.

For one mark begin in complex affine four-space. During the
first four cuts, choose one point other than the true pair
on each positive-dimensional irreducible component of the
current zero set. Avoid every comparison satisfied by any
of these points. The number of components is bounded by
$6^4$ by successive applications of Bézout, since the equations
have degree at most six. Thus (3) excludes only $o(D)$ choices.
The selected equation cuts every positive-dimensional component
properly. After four cuts at most $6^4$ points remain. For the
fifth comparison avoid every equation satisfied by any false
point on this list. The true pair survives alone.

For two marks work in complex affine eight-space with ordered
endpoints. Let $\Omega$ denote the open length domain above.
Each cleared equation has degree at most ten in the unknowns.
At each of the first eight steps consider **every** positive-
dimensional component of the current closed zero set that meets
$\Omega$. Its intersection with $\Omega$ contains three distinct
pairs of unordered bases because the endpoint-ordering fibers
are finite. Choose any such triple on this component. Exclude
all records satisfying all three members of any chosen triple.
There are at most $10^8$ components by Bézout, so this costs
$O(\mu_*)=o(D)$ by §2. The new equation cuts each of those
components properly. Components disjoint from $\Omega$ stay
disjoint from it after any later cuts.

After eight steps the entire solution set in $\Omega$ is finite
of size at most $10^8$ with endpoint orderings. Pass to unordered
bases on this list. In the ninth step exclude the comparisons
admitting any three distinct entries, and also those admitting
any two distinct entries with the same base on the same side.
There are boundedly many triples and pairs to consider, so §2
again excludes only $o(D)$ records. What remains after this cut
is the asserted list containing the true base pair.

All lists are defined over $K$ by construction. For one mark
the unique complex point is fixed by all automorphisms over $K$,
so its coordinates lie in $K$. For two marks the finite set of
ordered solutions consists of algebraic points over $K$, since
a transcendental coordinate would have infinitely many images
under automorphisms of $\mathbb C$ over $K$. As in
[two bases, §5](two-bases.md#5-conclusion-and-field-degrees),
the Galois action on the at most two pairs of unordered bases
becomes trivial after an extension of degree at most two.
Each of the two bases in one selected pair can then be ordered
at the cost of at most one further quadratic extension. This
gives the joint degree bound. The field assertions use
characteristic zero.

## 4. Counting, packing and sampling

Let $\Delta_j$ bound the number of comparisons in a group
containing any $j$ specified distinct free vertices. We use
the following bounds.

| Setting | $h$ | $\Delta_1$ | $\Delta_2$ | $\Delta_3$ | $\Delta_4$ |
|---|---|---|---|---|---|
| All retained ties | 1 | $O(N^2)$ | $O(N)$ | $O(1)$ | $O(1)$ |
| Marked groups | 1 | $N^{1+w+o(1)}$ | $O(N)$ | $O(1)$ | $O(1)$ |
| Either | 2 | $O(1)$ | $O(1)$ | | |

For one mark, specifying one free vertex leaves at most $N$
choices to complete its triangle. At the resulting radius the
opposite marked vertex is on at most $N$ triangles, and at most
$N^{w+o(1)}$ in the marked family by its degree hypothesis.
Two free vertices on the same side determine the triangle.
With one on each side, completing one triangle fixes the
radius and leaves at most two choices on the other side.
Three prescribed free vertices already include a complete
side and one vertex on the other side. The two-mark bounds
follow from the two occurrences per side in §2.

In particular $\Delta_1=o(D)$. This justifies the disjointness
condition in §3. Multiplying the numbers of choices at the
$r$ successive steps proves the count $(1-o(1))g^r$.
Any one free vertex occurs in at most $r\Delta_1 g^{r-1}$
ordered tuples. Greedily taking certificates and forbidding
their free vertices therefore gives $\gg g/\Delta_1$ disjoint
certificates. For all retained ties this is $\gg N^{0.748}$
in either direction. For the marked groups use
$b-1-w=\kappa$ to get at least $N^{\kappa-o(1)}$.

For a common sample fix the setting and $h$. At each step of
the construction in §3 at least $D/2$ comparisons are eligible
in every group. In a fresh trial sample the free vertices with
independent probability $\pi=C D^{-1/f}$ for a sufficiently
large constant $C$. If $Z$ counts eligible comparisons of one
group whose free vertices are all sampled, then
$$
       \frac{\operatorname{Var}Z}{(\mathbb E Z)^2}
           \ll \sum_{j=1}^f \frac{\Delta_j}{D\pi^j}.
$$
Indeed comparisons on disjoint free sets give independent events.
For each first comparison at most $\binom fj\Delta_j$ others
share exactly $j$ free vertices, allowing the diagonal for $j=f$.
Each joint probability is $\pi^{2f-j}$.

For one mark the first three terms tend to zero. In the first
setting $3(2.748)/4>2$ and $2.748/2>1$. In the second,
$3b/4>1+w$ and $b/2>1$. For two marks the first term tends to
zero as well. The last term in either case is $O(C^{-f})$.
Thus each group succeeds in a trial with probability at least
$1/2$ by Chebyshev.

Use sufficiently many independent trials of order $\log N$
per step, shared across all groups, and choose one successful
comparison for each group at that step. Conditional on the
choices through the preceding step, the fresh trials obey
the same bounds. There are at most $N^{3h}$ groups, counting
the witnesses when present. A union bound over groups and
steps gives success with probability tending to one.
The expected size of the union of the samples is
$O(ND^{-1/f}\log N)$, so Markov's inequality gives a joint
choice within that bound. Substitution of the respective
lower bounds for $D$ gives the sizes in §1.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
