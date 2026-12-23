# Local lists on arbitrary sides

**Fahd Afwallah · 23 December 2026 · Research proof for review**

Let $P$ have $n$ points in general position in the real Euclidean
plane, with no three collinear and no four concyclic. Label
each unordered triangle by $u=4R^2$, using its circumradius.
Write $m_u(\mathcal H)$ for the multiplicity in a family
$\mathcal H$ of triangles. Let $\alpha(P)$ be the largest size
of a subset whose triangles have pairwise distinct labels.

We use the genus-five input U5 stated in [the arithmetic
paper](../arithmetic.md). Write LD for
[the label proof](../label-degree.md), and S for
[several lists at each vertex](several-lists.md).

**Theorem under U5.** Give each unordered pair of vertices up to
$B$ lists, independently from pair to pair. Each list has a
tuple $t$ of at most $D$ real parameters. For each value $u$ in
the list there must be a polynomial $F$ of total degree
at most $D$ such that
$$
             F(t,u)=0,\qquad F(t,Y)\not\equiv0.
$$
Its coefficients must be individually of degree at most $D$
over a common purely
transcendental field $K=\mathbb Q(\mathcal T)\subseteq\mathbb R$.
One can take $K=\mathbb Q$. Only the tuple is common within a
list. The polynomials may vary.

Let $\mathcal H$ consist of any triangles which can choose
one of their three sides and a list at that side containing
their label. For every fixed $\eta>0$,
$$
      \sum_u m_u(\mathcal H)^2
                  \ll_{D,\eta}n^{14/3}+B n^{9/2+\eta}.        \tag{1}
$$
In particular this gives the same estimate as S, although
there are up to $\binom n2 B$ different parameter tuples.
It allows one separate rational vector space of bounded
dimension per side when $B=1$. No coordinate or height
hypothesis is required.

If every triangle whose original label occurs at least $n^{5/3}$
times can make such a choice and $B\le n^{1/4-\delta}$ for
fixed $0<\delta\le1/4$, then
$$
          \alpha(P)\ge n^{1/4+\min(1/60,\delta/5)-o(1)} .      \tag{2}
$$
This crosses exponent four on such inputs to
[Erdős 827](https://erdosproblemaday.com/problem/827).
The proof uses only one of the side lists. Its labels can
be used wherever they occur, even on triangles missing both
endpoints of that side.

## 1. What one successful list would yield

Remove triangles on rich curves as in LD §2. Namely, remove
a triangle if at least two of its vertices lie on a common
irreducible complex plane curve of degree at most six with at
least $\lceil n^{3/5}\rceil$ input points. Their combined
energy is $O(n^{14/3})$ by LD.

Fix $1\le L\le n^{4/3}$ labels, and let $T$ count the remaining
triangles of $\mathcal H$ carrying them. Set $k=\lfloor T/n^2\rfloor$.
Suppose
$$
                k\ge C(n^{2/3}+n^{1/25}L^{18/25})             \tag{3}
$$
for $C$ sufficiently large depending only on $D,\eta$.
Repeatedly delete the triangles on any pair with positive
current multiplicity less than $k$. The cost is at most
$\binom n2 k\le T/2$. In the resulting family $\mathcal G$
every used pair has at least $k$ completions.

We claim that for any single list of the allowed type, even
one unrelated to the assignments, at most $n^{5/2+\epsilon}$
triangles of $\mathcal G$ have labels in the list, for any
fixed $0<\epsilon<\min(1/10,\eta)$, with $C$ chosen also
in terms of $\epsilon$. We assume $n$ sufficiently large.

Suppose otherwise. Fix a witnessing polynomial for each used
label in this list. Each specialized polynomial then gives a
finite set of possible values. In this one-list subfamily delete
vertices with fewer than $nd$ incident triangles, where
$d=n^{1/2+\epsilon}/2$. At most $n^2d$ triangles are lost,
so a nonempty family $\mathcal F$ remains with minimum vertex
degree at least $nd$. All deletions here are temporary and do
not affect $\mathcal G$.

Choose a vertex $x$ of $\mathcal F$. Its link has at least $nd$
edges. By peeling vertices of degree below $d/2$ retain a
nonempty subgraph of minimum degree at least $d/2$. Apply
[the graph observation in S](several-lists.md#starting-with-a-sparse-link)
with exponent $\epsilon/2$. A bounded number of seeds and
steps with two known neighbors produces a known set $W$ of
at least $d/4$ vertices of this link. Indeed two neighbors
$b,c$ describe a point $w$ by the labels of $xbw,xcw$.
These are in the chosen list, and the two-circle argument
of LD §3 applies with the two witnessing circles required to
be distinct. Here and below a known vertex has a finite list
of positions containing its true position, described over
the common tuple and the seed coordinates, including $x$,
by boundedly many polynomial conditions and quantifiers over
$\mathbb C$ of bounded format. Each formula involves boundedly
many coefficients of bounded individual degree over $K$.
All bounds can depend on $D,\epsilon$.

## 2. Recover both ends from four pivots

Count records $(w,\{y,z\})$ with $w\in W$ and $wyz\in\mathcal F$
using the whole vertex-pruned family. We have at least $nd|W|$
records. Discard pairs occurring with fewer than four pivots
in $W$. Their cost is at most $3\binom n2=o(nd|W|)$. Each
surviving pair contributes at most $|W|$ records, so there
are at least $nd/2$ such pairs.

For each pair choose four of its witnessing pivots and their
labels. Both endpoints now have bounded finite descriptions.
Here are details on possible spurious inputs in this step.
Given a choice of four candidate pivot positions $p_i$ and
four candidate labels $r_i$ over $\mathbb C$, use the system
of [pivot signatures §1](../pivot-signatures.md#1-recovering-a-base-from-four-entries)
in the eight scalar variables $m,\nu,t_1,\ldots,t_4$ where
$m,\nu\in\mathbb C^2$. With $Q(v)=v_1^2+v_2^2$, require
$$
 \begin{aligned}
 Q(\nu)&=1,\quad t_i^2-t_1^2=(r_i-r_1)/4\quad(i=2,3,4),\\
 Q(m-p_i)+2t_i\nu\cdot(m-p_i)+t_i^2&=r_i/4
                                  \quad(i=1,2,3,4).
 \end{aligned}
$$
Require the $t_i$ pairwise distinct. Test also that this
system with the distinctness requirements has at most 1296
complex solutions, by excluding 1297 pairwise different
solutions with these fixed inputs. This is a fixed formula.
For the true pivot positions and labels the cited proof
establishes this bound **over the complex numbers**. The
actual four centers are distinct by general position. Now
recover the endpoints as $m\pm\rho J\nu$, where $J$ is the
quarter-turn and $\rho^2=r_1/4-t_1^2\ne0$. All choices give
a finite union of finite sets, including the desired pair.

## 3. Returning to the global family

Use these $M_0\ge nd/2$ pairs to start the
[unmarked rounds of S](several-lists.md#restoring-a-large-family-of-pairs).
These pairs are used by $\mathcal G$, so we may count **all**
their completions there. The loss of $6nL$ per round is
negligible, since by (3)
$$
      \frac{kM_0}{nL}\gg\frac{kd}{L}
             \gg n^{1/2+\epsilon+1/25}L^{-7/25}
             \ge n^{1/6+\epsilon}.
$$

As in S each surviving completion has three disjoint bases
sharing one unspecified label. [The three-base lemma](one-side.md#1-recovering-a-pivot-from-disjoint-bases)
continues the finite descriptions without any new parameters.
In at most two rounds there are $\gg k^2$ active pairs. Twelve
more rounds give one with $M\gg k^2$ active pairs and $M'$
pairs after expansion, with $M'/M\ll(n/k)^{1/6}$.
The simultaneous transfer and arithmetic count of LD §§4–5
therefore apply to the $\gg kM$ records of this round. They give
$$
 k\ll_{D,\epsilon}(n/k)^{1/24}L^{3/4}
            +(n/k)^{1/6}n^{3/5}+(nL+n^2)/k^2 .
$$
As in LD §5 this contradicts (3) for sufficiently large $C$.
The claim on an arbitrary single list is proved.

## 4. Counting the uses of a label

Fix an assignment of each triangle of $\mathcal G$ to a side
and a list at that side. For an index $i$ (side, list slot),
take the set $A_i$ of labels assigned to it and set
$$
       m_u=m_u(\mathcal G),\qquad q_i=\sum_{u\in A_i}m_u.
$$
Thus $q_i$ counts all uses in the peeled family, regardless
of assignment. At most two uses of $u$ can be assigned to
a fixed index since that side determines at most two possible
circles. Therefore $u$ occurs in at least $m_u/2$ of the sets
$A_i$, counting indices. Under (3) we obtain
$$
       \frac{T^2}{8L}\le\frac12\sum_u m_u^2
               \le\sum_i q_i
               \le B\binom n2 n^{5/2+\epsilon}.               \tag{4}
$$
Including the case in which (3) fails,
$$
    T\ll_{D,\epsilon}
          n^{8/3}+n^{2+1/25}L^{18/25}
                          +n^{9/4+\epsilon/2}\sqrt{BL}.
$$

Sort the remaining counts in decreasing order. Use $O(n^2)$
up to rank $n^{2/3}$ and $n^3/j$ above rank $n^{4/3}$.
For intermediate ranks $j$ divide the bound on $T$ at $L=j$
by $j$. The first two terms give $O_{D,\epsilon}(n^{14/3})$
after summing squares as in LD §6. The extra cost is
$$
      O\left(B n^{9/2+\epsilon}\sum_{j\le n^{4/3}}1/j\right)
                    \ll_\eta B n^{9/2+\eta}
$$
on taking $\epsilon=\min(\eta/2,1/20)$.
Add back the rich-curve triangles by the triangle inequality.
This proves (1). The selection in S, using the short harmonic
estimate of LD §6, now gives (2) unchanged.

**Scope.** The proof does not give a list cover for arbitrary
point sets. More generally (4) uses only a budget of $B\binom n2$
list indices and at most two assigned triangles of a given label
per index. The geometry at the chosen side is used for this
capacity, not for the reconstruction. A large number of
triangles with the same label cannot be charged to a single
list index in this argument.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
