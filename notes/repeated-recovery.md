# Repeated recovery after arbitrary deletions

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $P$ have $n\ge1$ real plane points, no three collinear and no four
concyclic, and let $\alpha$ be its maximum rainbow size. Use the
four [finite list rules](fewer-anchors.md#5-an-unconditional-consequence-for-every-ordering).
A support for $x$ is a set of input points other than $x$ on which
one of those rules lists $x$, using all members of the set. It may
use a member in several slots. The rules have absolute complexity
and give at most 28 candidates per application. They only use the
coordinates of the inputs.

**Theorem.** For a sufficiently small absolute constant $c>0$ put
$$
\begin{array}{c|rrrr}
 q&6&8&9&10\\ \hline
 a_q&5/2&5/3&5/4&1
\end{array}
\qquad
 t_q=\lfloor c n/\alpha^{a_q}\rfloor .
$$
There is **one** $H\subseteq P$ of size at least $n/2$ with the
following property for every $q$ with $t=t_q\ge1$ and every $x\in H$.
Delete any set $D\subset H\setminus\{x\}$ of at most $t$ points.
Independently sample the rest of $H\setminus\{x\}$ outside $D$ at
rate $1/(t+1)$. With probability at least $9/10$ the sample
contains a support of size at most $q$ for $x$.

The assertion is uniform in $x,D$ with an individual probability
bound. It does not claim that a single random sample works for
every $x,D$. In particular within $H$ every $x$ has more than
$t/q$ pairwise disjoint supports of size at most $q$, by greedily
deleting the union of the supports used so far. Even after any
allowed deletion, for some $1\le j\le q$ there are at least
$9(t+1)^j/(10q)$ distinct $j$-element supports for $x$, by the union
bound over all supports and grouping by size.

## Proof

Write $C\alpha^{a_q}$ for a common upper bound on the number of
retained points in the [single pass](fewer-anchors.md#5-an-unconditional-consequence-for-every-ordering),
valid on every ordered subset of $P$ since its rainbow number is at
most $\alpha$. While the current set violates a required probability
bound, remove one offending vertex $x$, recording $q$ and an offending
deletion set $D_x$ in the current set. The test only uses the current
remaining vertices. All rates stay fixed using the original $n,\alpha$.

Fix $q$ and take the sequence of vertices removed with this index,
in **reverse** removal order. Let $M_q$ be its length. Independently
sample this sequence at rate $p=1/(t+1)$, preserving its order.
For each vertex $x$ of the sequence, earlier sampled points in the
sequence come from the set remaining just after its removal. With
probability at least $(1-p)^t\ge e^{-1}$ none of them lies in $D_x$.
Independently of these exclusions, the sampled predecessors outside
$D_x$ have probability at least $1/10$ of containing no support
of size at most $q$ for $x$. Indeed their underlying pool is a subset
of the pool on which $x$ violated the probability bound. Couple the
samples by restriction. These events are independent of sampling
$x$ itself. When all three occur, the single pass on the sampled
sequence must retain $x$. Earlier retained points form a subset
of earlier sampled points.

By linearity of expectation, $M_q p/(10e)\le C\alpha^{a_q}$.
For $t\ge1$ we have $t+1\le2cn/\alpha^{a_q}$, so
$M_q\le20e C c n$. Sum over the at most four indices with
positive $t_q$ and choose $c\le 1/(160e C)$. At most $n/2$
points are removed. Termination gives the claimed $H$.

## What this excludes

For $\alpha\le n^{1/4+o(1)}$, every point of the same $H$ must
have disjoint support families of the following sizes, with
disjointness within each family.

| Slots | Number of disjoint supports at least |
|---|---|
| 6 | $n^{3/8-o(1)}$ |
| 8 | $n^{7/12-o(1)}$ |
| 9 | $n^{11/16-o(1)}$ |
| 10 | $n^{3/4-o(1)}$ |

The [many-output construction](many-outputs.md) makes any one of
its own inputs essential for an output to be algebraic over the
other **original anchors**. Thus it cannot provide even two disjoint
supports on those anchors alone. The table allows other outputs
as inputs and applies internally to $H$. Bounding the size of sets
with these simultaneous requirements and small rainbow number
remains open. A subquartic bound for them would imply one in general
by the size of $H$ and monotonicity of the rainbow number, taking
the requirements in their original form with $c$ fixed and with
a target upper bound $k$ in place of $\alpha$. Indeed the parameters
$\lfloor c |H|/k^{a_q}\rfloor$ can only decrease for $k\ge\alpha$,
so there are fewer deletions to handle and the sampling rates only
increase.
