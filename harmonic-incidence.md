# An incidence bound with harmonic numbers

**Fahd Afwallah · 22 December 2026 · Research proof for review**

Let $r,w\ge1$ be upper bounds for the numbers of distinct real
plane points and distinct absolutely irreducible real plane
curves of a fixed degree. Assume the projective coefficient
vectors of the curves lie on a complex algebraic variety of
bounded degree and dimension at most $s$, with $s\ge2$ fixed.
The degree bound controls the sum of degrees of all components.
Put $H_j=\sum_{i=1}^j 1/i$. Write $\lesssim$ for a bound allowing
any factor $(2+r+w)^\epsilon$, with the constant allowed to
depend on $\epsilon$, the degree bounds and $s$.

**Theorem.** The number of incidences satisfies
$$
             I\lesssim w+\sum_{j=1}^s
                      r^{1/H_j} w^{1-1/(jH_j)} .               \tag{1}
$$
In the range $r^{(s-1)/(1+H_{s-1})}\le w\le r^s$ it suffices to
use the term $j=s$. In particular, for $s=8$ this gives
$$
             I\lesssim r^{280/761} w^{726/761}.                 \tag{2}
$$

The main inputs are [comparison with a shared set of marks](marked-jets.md)
and polynomial partitioning of curves. A Wronskian argument gives
the terminal bound directly in the original coefficient family.
We use the low and high vertex counting idea of
[the earlier seven-mark estimate](seven-jet-threshold.md),
now with consecutive orders throughout. The
[application to distinct circumradii](harmonic-threshold.md)
uses only the indicated range in (2).

## 1. Choice of scales

Set
$$
        T=\max\left(1,\max_{1\le j\le s}
                         (r^j/w)^{1/(jH_j)}\right).
$$
Our target is $wT$. For $w\le r$ the pairwise Bézout bound
$I=O(r+w^2)$ alone need not suffice. Instead by Cauchy–Schwarz
on point degrees $I^2\le r(I+O(w^2))$, so $I=O(r+w\sqrt r)$.
This suffices for $w\le\sqrt r$, when $T\ge r/w$.
We henceforth assume $w>\sqrt r$. Then $1\le T\le\sqrt r$.
For $j=1$ the latter bound follows immediately. For $j\ge2$
use $1-1/(2j)\le H_j/2$.

Let $p$ be the first $j$ in $2,\ldots,s-1$ with $w\le T^j$,
or $s$ if there is none. Thus $w\ge T^{p-1}$, and $B_j=w/T^j$
is at least one for every $1\le j<p$. To see the asserted
single-term range in (1), the term $j+1$ dominates $j$ exactly
when $w\ge r^{j/(1+H_j)}$, by cross multiplication.
The thresholds increase with $j$ and the last term also
dominates $w$ if $w\le r^s$.

## 2. A terminal bound on common marks

We first show that each graph can be cut at boundedly many
positions so that any $s$ distinct points occur together on
a surviving piece of only boundedly many distinct curves.

Stratify the coefficient variety into finitely many smooth
locally closed parts of bounded complexity by irreducible
decomposition and passage to singular loci. Work in affine
charts normalized by one nonzero coefficient. For a curve $F$
on a stratum of dimension $d>0$, choose a complex basis of
tangent variations $F_1,\ldots,F_d$ to its normalized coefficients.
At a smooth point of the stratum we may work on its closure
near that point, taking strata open in the smooth loci of their closures.
The restrictions of the variations to any regular real graph
of $F=0$ are linearly independent over $\mathbb C$. Indeed a
combination vanishing on a graph is divisible by $F$ by Bézout,
so is a scalar times $F$ by the degree bound, and the normalized
coefficient is zero in every variation.

Cut at the zeros of every initial Wronskian of this ordered
basis with respect to the graph abscissa. For clarity about
complex coefficients, take **real tangent bases** as follows.
First close the coefficient variety under conjugation by adding
its conjugate. For any irreducible component not fixed by
conjugation, its real points lie on the intersection with its
conjugate. Replace it by that intersection and decompose again.
Thus real coefficient points are covered by boundedly many
conjugation-invariant irreducible varieties of bounded degree,
and we treat singular loci in the same way. On their smooth
real points a real basis of the tangent space complexifies to
a complex basis. Use these real bases before taking Wronskians.

Each initial Wronskian is not identically zero by analyticity
and independence. Indeed one can take a constant invertible
change of that initial basis to give distinct orders of vanishing
at a regular point, and the leading Wronskian term has a
nonzero Vandermonde factor. The numbers of zeros are bounded
by implicit differentiation and Bézout. On any remaining
interval evaluations at any $d$ distinct points have rank $d$.
To see this, divide by the first function, which is nonzero,
and differentiate the other ratios. Their initial Wronskians
are nonzero by the identity
$$
 W((g_2/g_1)',\ldots,(g_j/g_1)')=W(g_1,\ldots,g_j)/g_1^j .
$$
Rolle's theorem and induction give at most $d-1$ zeros for any
nonzero real linear combination. Full real rank is full complex
rank as well.

For fixed $s$ marks each such coefficient point is therefore
isolated in the intersection of its stratum closure with the
$s$ evaluation hyperplanes. By Bézout the total number of
isolated points is bounded, including in dimension zero. This
proves the assertion. All cuts in this step are independent
of $r,w$ in number per curve.

## 3. Marked blocks and labels

By rotating, assume distinct abscissae for the input points,
and use their set as $X$ in the [marked comparison](marked-jets.md).
At exceptional fibers of the discriminant or leading coefficient
in the second variable there are only $O(1)$ points per curve,
using a generic rotation to avoid vertical lines. There are
$O(1)$ regular graphs per curve.

Apply the [planar polynomial partition theorem](https://arxiv.org/pdf/1410.8871#page=1)
of degree $O(T)$, with $O(r/T^2)$ points per open chamber.
Curves dividing its polynomial cost $O(r+T^2)$ incidences
by charging each incidence after the first at each point to a
pair of such curves, using Bézout. The other curves meet the
wall in $O(T)$ points each. Discard these points and cut there.
Include also the cuts of §2. All costs so far are $O(wT)$
since $T^2\le r\le wT$.

Define fixed block lengths by $\ell_p=p$ and
$\ell_j=2\ell_{j+1}-1$ down to $j=2$. In each open graph
remaining, use disjoint blocks of $\ell_2$ consecutive incident
points and omit the final remainder. The cost is $O(wT)$.
Each block is represented by the closed arc from its first to
its last mark. All these arcs on a single curve are disjoint.
The number of distinct pairs among marks in a common block
is $O(r^2/T^2)$ since the marks lie in the same open chamber.
We seek an upper bound $\lesssim wT$ for the number of blocks.

For each $2\le j<p$, and also $j=p$ if $p<s$, we give the
blocks labels of index $j$, with the following properties
after $\lesssim wT$ block discards.

1. Any fixed $j$ marks in a block occur in at most
   $\lesssim 1$ different labels of this index.
2. Each open terminal label uses $\lesssim w/T^j$ curves
   when $j<p$, and at most $\lesssim 1$ curves when $j=p<s$.
3. At a wall terminal label $j$ marks determine their block.

Here and below $\lesssim1$ allows an arbitrarily small power
loss. Labels are made **independently** for each $j$ and the
union of all discards is used.

### Constructing the tree first

Lift the full regular graphs to their jets of order $j-1$
in $\mathbb R^{j+1}$. These are one-dimensional semialgebraic
sets of bounded complexity by implicit differentiation. For
each input curve take the Zariski closure of the lift on the
locus where the implicit derivatives are defined. This is an
irreducible algebraic curve of bounded complexity. Indeed the lift
is the graph of rational functions with bounded degrees on an
open subset of the input curve and projects back to it. Its
closure has bounded degree by clearing denominators and taking
the component meeting the open set, by Bézout. It is defined by
boundedly many equations of bounded degree, for instance by
eliminating one variable for the inverse of the common
denominator in this fixed format. Its real part contains the
regular graph lift. Different plane curves have different
closures by projection, and a single closure accounts for
$O(1)$ regular graphs.

At each node partition the distinct closures of the incoming
lifts by a polynomial of degree at most $b$ using
[Guth, Theorem 0.3](https://arxiv.org/pdf/1410.8871#page=2).
Here $b$ is a sufficiently large fixed integer. Each open
chamber meets at most $C/b^j$ times the parent number of lifts,
with $C$ independent of $b$, since the curves have dimension one
in ambient dimension $j+1$. Send each whole lift to each
open chamber it meets, and at that node finish any lift
contained in the wall. A lift not contained in the wall meets it
at $O(b)$ points by Bézout after clearing the implicit derivative
denominators. Consequently the sum of open-child populations
is at most $C_1 b$ times the parent population. Finish singleton
nodes early. Use $\lfloor\log_b T\rfloor$ rounds.

At any depth $i$ there are $O(w(C_1 b)^i)$ graph occurrences,
counting repeated paths. The number of graphs per final open
node is at most $O(1+w(C/b^j)^{\lfloor\log_b T\rfloor})$.
Thus the total graph occurrences over all depths are
$\lesssim wT$, and the terminal open-node capacities satisfy
property 2 by taking $b$ large enough for the desired loss.
Constant factors depending only on the fixed degree and $j$
in the two growth estimates are absorbed by this choice.

Each block follows its unique path unless its closed arc
touches a partition wall on a noncontained lift. Discard
these blocks at the first such encounter. There are $O(b)$
discards per graph occurrence since its block arcs are
disjoint. A block following a contained lift terminates at
that wall, even if other graphs enter open children.

### Coloring the terminal paths

Now apply [the marked comparison theorem](marked-jets.md)
**once** per graph with each of its terminal paths, including
the ones ending on walls. Take $m=j-1$ and the list of all
partition polynomials on that path including its terminal
wall if present. This costs polylogarithmically many additional
cuts per occurrence, since $b$ is fixed and the list length is
$O(1+\log T)$. Discard each block on that path touching one
of the new cuts. Define its label otherwise by the path with
terminal designation and the single color of its piece.

In a fixed color, two blocks containing the same $j$ marks
must have the same path. For distinct curves, a first separation
at a node with a common partition polynomial is excluded by
the comparison theorem, which also excludes either graph
lying in that wall. Two different blocks on the same curve
cannot have a common mark. This proves properties 1 and 3.
Only a single palette per index has been charged, regardless
of the number of levels.

If $p=s$, §2 gives a bounded number of blocks containing any
fixed $p$ marks. If $p<s$, properties 1–3 and disjointness on
a curve give $\lesssim 1$ such blocks.

## 4. Consecutive orders

Put
$$
     A_p=1,\qquad M_j=(B_j/A_{j+1})^{1/(j+1)},\qquad
     A_j=M_j A_{j+1}= B_j/M_j^j \quad (2\le j<p).
$$
For $2\le j<p$ we have $M_j\ge1$ and $1\le A_j\le B_j$ by descending induction
since $B_j$ is nonincreasing and $B_{p-1}\ge1$ when used.
We claim that given any subcollection of the remaining blocks,
selecting $\ell_j$ of their marks in each and letting $U_j$
be the number of distinct $j$-sets in these selections, we have
$$
           \#\text{blocks}\lesssim wT+A_j U_j.                  \tag{3}
$$
This holds for $j=p$ by §3.

Given the result at $j+1$, use labels of index $j$. The sum
of counts of distinct $j$-sets over labels is $\lesssim U_j$.
Thus wall terminals cost $\lesssim U_j$. On each open label
form the simple $j$-uniform hypergraph of the selected $j$-sets.
Use $M=M_j$. Call a vertex low if its degree is at most
$M^{j-1}$, and high otherwise. In each block retain $\ell_{j+1}$
marks all low or all high, possible by the block lengths.

**Low vertices.** At a low vertex of degree $a>0$, any
$(j+1)$-set in the new choices containing the vertex gives
a $j$-tuple in its link with all $(j-1)$-projections among
at most $(j-1)!a$ ordered possibilities. By the discrete
Loomis–Whitney inequality there are $O_j(a^{j/(j-1)})=O_j(aM)$
such tuples. Indeed in a uniform random tuple the sum of the
entropies of the projections is at least $j-1$ times the entropy
of the tuple by the chain rule, since conditioning on fewer earlier
coordinates only increases each conditional entropy. Summing
over low vertices and labels gives $\lesssim M U_j$ new sets.

**High vertices.** Let $v$ be the number of high vertices in
one label. Over the open labels $\sum v\lesssim U_j/M^{j-1}$.
For $v>M$ partition these vertices in the plane at degree
$O(L)$ with $L=\sqrt{v/M}$. As in §3 the curves dividing
the wall cost $O(v+L^2)$ incidences with high vertices. This
pays for all their high blocks by disjointness. The other
curves have $\lesssim B_j L$ block arcs meeting the wall.
The total cost in this label is $\lesssim v B_j/M$ since
$B_j\ge M$ and $L\le v/M$. Each remaining high block lies
in a single open chamber containing $O(M)$ high vertices, so
the total number of distinct high $(j+1)$-sets there, summed
over chambers, is $O(vM^j)$. For $v\le M$ this bound holds
without partitioning.

Over all labels the cost of the high blocks discarded is
$\lesssim U_j B_j/M^j=A_j U_j$ up to the allowed loss,
and the remaining high choices give $\lesssim M U_j$ distinct
$(j+1)$-sets. Thus we can apply (3) at $j+1$ to the union
of the remaining low and high choices, using
$A_{j+1}M=A_j$. This proves (3). There are only boundedly
many steps for fixed $s$.

Finally the product recursion gives
$$
       A_j=\prod_{i=j}^{p-1} B_i^{j/(i(i+1))}
           =w^{1-j/p}T^{-j(H_p-H_j)} .
$$
Since $U_2\ll r^2/T^2$, we have
$$
     A_2 U_2\ll r^2 w^{1-2/p}T^{1-2H_p}\le wT
$$
by the choice of $T$. This also covers $p=2$ with the empty
product. Including the initial disjoint blocks and discarded
incidences proves (1).

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments under Fahd Afwallah's direction. They await external review.
