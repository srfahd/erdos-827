# Several lists at each vertex

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Use the notation of [the local parameter theorem](vertex-scale.md)
and [the label proof](../label-degree.md), called LD.
The label is $u=4R^2$, and heavy means multiplicity at least
$n^{5/3}$ among all triangles.

**Theorem under U5.** Give each vertex $x$ up to $B$ different
tuples of real parameters, each of length at most $D$, for
an integer $B\ge1$. Use a common purely
transcendental base $K$ as in LD. Take a family $\mathcal H$
of triangles. Each can choose a vertex $x$ and one of its tuples
$t$ for which its label satisfies
$$
         F(t,u)=0,\qquad F(t,Y)\not\equiv0 ,
$$
where $F$ has total degree at most $D$ and coefficients
individually of degree at most $D$ over $K$. Allow a different
$F$ on every triangle. Then for every fixed $0<\eta<1/20$,
$$
     \sum_u m_u(\mathcal H)^2
             \ll_{D,\eta} n^{14/3}+B n^{9/2+\eta}.            \tag{1}
$$
In particular there is no loss in the bound $O_{D,\eta}(n^{14/3})$
up to $B\le n^{1/6-\eta}$. For $B\le n^{1/4-\delta}$ with fixed
$0<\delta\le1/4$, if all heavy triangles are covered, then
$$
     \alpha(P)\ge n^{1/4+\min(1/60,\delta/5)-o(1)}.             \tag{2}
$$
Indeed the light triangles cost at most $n^{14/3}$ in energy.
For an upper bound $U\ge n^{14/3}$ on total energy furnished
by (1) and this light contribution, use $p=c(n/U)^{1/5}$ in
LD §6. The four- and five-vertex errors relative to $np$
only decrease as $U$ grows. Then take $\eta$ arbitrarily small.

## Starting with a sparse link

**Graph observation.** Let a graph on at most $n$ vertices
have minimum degree $d\ge n^{1/2+\eta}$ for fixed $\eta>0$.
Allow a seed to be chosen freely, and allow all vertices with
two distinct already known neighbors to become known in one
step. In $O_\eta(1)$ steps and seeds we can make both endpoints
of $\gg d^2$ edges known.

In fact begin with one seed. Let $W$ be the known set of size
$s<d/2$. If at least $d/2$ vertices have two or more neighbors
in $W$, take them. Otherwise fewer than $sd/2$ directed edges
from $W$ end at such vertices. At least $sd/2$ vertices have
exactly one neighbor in $W$. Each has at least $d-1$ neighbors
outside $W$. By averaging, some new seed outside $W$ is
adjacent to at least $sd(d-1)/(2n)$ of those vertices. They
now have two distinct known neighbors. The new population is
at least $s n^\eta$ for large $n$, counting even those already
in $W$ only once. Thus after boundedly many steps $s\ge d/2$.
Activate all vertices with at least two neighbors in $W$
one last time. Of the $sd$ or more directed edges from $W$,
all but at most $n$ now have known endpoints. This proves the
observation.

Remove the rich-curve triangles as in LD §2. For any list of
$L\le n^{4/3}$ labels, count the remaining triangles on that
list by $T$. Put $k=\lfloor T/n^2\rfloor$. Assume
$$
     k\ge C\left(n^{2/3}+B n^{1/2+\eta}+(B^2 n L)^{1/3}\right)
$$
with $C$ sufficiently large. Assign one witness to each
triangle. Ignoring the marks, peel all used pairs with fewer
than $k$ current completions as in LD §3. At least $T/2$
triangles remain, with minimum pair degree at least $k$.

Among at most $nB$ choices of vertex and tuple one link has
at least $nk/(2B)$ edges. Peel just that link to minimum degree
$d\ge k/(4B)$, leaving the global family intact. Use the graph
observation in this link. Add every seed's coordinates to the
common parameters, together with the marked vertex and its one
tuple. Two known neighbors give finite position lists by the
two-circle argument in [the marked link](vertex-scale.md#1-one-marked-link).
Take as the $M_0\gg(k/B)^2$ initial active pairs the edges
of the pruned link with both endpoints known. Even if $B$
grows, only boundedly many parameters and witnesses are used
per vertex.

## Restoring a large family of pairs

In every subsequent round take all completions of active pairs
in the peeled **global** family. If a completion occurs for
at most $6L$ pairs, discard its records. Otherwise one label
occurs on at least seven bases. Each vertex occurs in at most
two of these bases by the two-circle rule. Greedy matching
gives three disjoint bases, so the [three-base lemma](one-side.md#1-recovering-a-pivot-from-disjoint-bases)
gives a finite list for this completion as in the local parameter
proof. Add all pairs from surviving triangles and keep the old
pairs. The cost per round is at most $6nL$, as small a fraction
as desired of $kM_0$ by the choice of $C$.

We may reach $\gg k^2$ active pairs in at most two such rounds.
Suppose $M_0<k^2$. In the first round at least half the initial
pairs retain at least $k/2$ completions. Their endpoints
therefore include at least $c\sqrt{M_0}$ distinct vertices,
each having at least $k/2$ active incident pairs after the
round, for some absolute $c>0$. At each of these vertices
consider the records of its incident active pairs in the
second round. They start with at least $k^2/2$ records per
vertex. Losses across these vertices total at most $12nL$,
each discarded record being charged at most twice.

Since $k^2\sqrt{M_0}\ge kM_0$, some such vertex has
$\gg k^2$ surviving records. For this vertex every opposite
pair occurs at most twice. This proves the claimed recovery.

Run twelve more rounds. As in LD §3 at least one of them
starts with $M\gg k^2$ active pairs and ends with $M'$ pairs
where $M'/M\ll(n/k)^{1/6}$. Transfer the $\gg kM$ surviving
records of that round as in LD §4. The number of seeds and
depth of each formula are bounded in terms of $\eta$, and
all extra nonvanishings for the three-base witnesses are as
in the local parameter proof. Thus LD §5 gives
$$
      k\ll_{D,\eta}(n/k)^{1/24}L^{3/4}
                       +(n/k)^{1/6}n^{3/5}+(nL+n^2)/k^2 .
$$
Including the cases set aside, this gives
$$
 T\ll_{D,\eta}n^2\big(J+(B^2 n L)^{1/3}
                            +n^{1/25}L^{18/25}\big),\quad
 J=B n^{1/2+\eta}+n^{2/3}.
$$
If $J\ge n$ even the full energy is $O(n^5)\ll n^4 J$ by
the two-circle rule. Otherwise proceed as follows.

Use $O(n^2)$ per label through rank $\lceil J\rceil$.
The sum of squares up to $n^{4/3}$, including the three terms
of the last display divided by rank above $\lceil J\rceil$, is
$$
 O_{D,\eta}\left(n^4\left(
       J+(B^2n)^{2/3}J^{-1/3}+n^{2/25}n^{(4/3)(11/25)}
                                \right)\right).
$$
Since $J\ge B\sqrt n$, the middle term in parentheses is at
most $B\sqrt n$. The last is $n^{2/3}$. The tail and the
rich-curve contribution are unchanged. This proves (1).

**Other permitted data.** The same estimates hold if the
chosen tuple describes one of the following instead of the
label, with $x$ the marked vertex.

* The area squared.
* The squared sine of an angle at a vertex other than $x$.
* A ratio of squared lengths of two distinct sides with shared vertex other
  than $x$.
* The squared length or a finite slope of the side opposite $x$.

Split into families by type, and use the triangle inequality
in $\ell^2$. The only use of the data is to recover a vertex
of the marked link from two known neighbors. The first three
cases use [the distinct curves at an eligible center](one-angle.md#1-curves-for-the-missing-vertex).
The last uses [circles or lines at two parents](one-side.md#2-a-weighted-graph-on-the-marked-sides).
As there, require distinct curves in all hypothetical choices.
The subsequent unmarked rounds are identical.

## Limit of the two-neighbor rule

The exponent $1/2$ in the graph observation has a concrete
obstruction for the stated rule. For a prime $q$ take one
part of $q^2$ points $(a,b)$ in $\mathbb F_q^2$ and a second
part of $q^2$ lines $b=sa+t$ with $s,t\in\mathbb F_q$.
Join incident points and lines. The graph has $N=2q^2$
vertices, is $q$-regular and has at most one common neighbor
per pair. With $r$ seeds in total and $h$ steps the known
population is bounded by the $h$-fold iteration of
$s\mapsto s+\binom s2$ starting at $r$, even if the seeds
are chosen adaptively. Indeed we may grant all chosen seeds
at the start, and each pair supplies at most one new vertex
per round. For fixed $r,h$ this exposes only boundedly many
edges as $q\to\infty$.

This concerns abstract link graphs. It does not construct
a point configuration with repeated circumradii or rule out
recovery using several links at once.

## Conjugate labels separately at each vertex

Here is a consequence under U5 for a high-energy sequence.
Use the algebraic realizations and single common random tuple
of $m$ embeddings in [Galois labels](galois-labels.md), called G.
Let $E/n^{14/3}\to\infty$ and assign each triangle $T$ of label
$u_T$ weight $w_T=m_{u_T}/E$. For any fixed $m,d$, in probability,
$$
  \sup_{(H_x)_{x\in P}}
     \sum_{T:\ \exists x\in T,\ X_m(u_T)\in H_x} w_T
                           \longrightarrow0 .
$$
Each $H_x$ may be a different hypersurface cut out by a nonzero
polynomial of degree at most $d$. All may be chosen after the
embeddings are seen.

Draw a triangle with these weights and then one of its vertices
$x$ uniformly. Write $p_x$ for the marginal distribution of
$x$ and $\mu_x$ for the conditional distribution of the label.
For each fixed $D$ let $h_x$ be the maximum $\mu_x$-mass of a
subset described with bound $D$ in the sense of G §2. Choose
a maximizing subset for each $x$. Every triangle contributing
to the event that the selected vertex accepts its label
belongs to a family $\mathcal H$ covered by the theorem above.
Indeed mark any accepting vertex and take its anchors as its
own parameters. Take real or imaginary parts of the defining
polynomials as in G §4 if necessary. Thus by Cauchy,
$$
     \sum_x p_x h_x\le\sum_{T\in\mathcal H}w_T
                 \ll_D\sqrt{n^{14/3}/E}=o(1).
$$

Let $Z_x$ be the maximum $\mu_x$-mass on any such hypersurface
after embedding. For each $\epsilon>0$ there is a uniform
$c>0$ and $D$ such that $\mathbb E Z_x\ge\epsilon$ implies
$h_x\ge c$. Otherwise take examples with $D=j,c=1/j$ to
contradict G §3 and boundedness of $Z_x$. Consequently
$\sum_x p_x\mathbb E Z_x\le\epsilon+o(1)/c$. The supremum
in the claim is at most $3\sum_x p_x Z_x$. Markov's inequality
and the arbitrariness of $\epsilon$ finish the proof. No
independence between different vertices is required.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
