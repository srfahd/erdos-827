# Distinct circumradii in the plane

**Fahd Afwallah** · 21 December 2026 · Research note for external review

## Problem and results

A finite set in the Euclidean plane is in general position if no three
of its points are collinear and no four are concyclic. In
[Erdős problem 827](https://www.erdosproblems.com/827) the task is to
determine $n_k$, the least integer such that every set of $n_k$ points
in general position contains $k$ points whose $\binom{k}{3}$ triangles
have pairwise distinct circumradii.

The known lower bound and our proposed upper bound give for every $\varepsilon>0$ and
all sufficiently large $k$.

$$
c\, k^2\frac{\log\log k}{\log k}
\ \le\ n_k\ \le\ C_\varepsilon k^{200/41+\varepsilon}.
$$

The main upper-bound argument controls how many triangles can use any list
of $L$ radii. If $T$ of the triangles of an $n$-point set use such radii,
then $T^2\ll_\varepsilon n^{199/40+\varepsilon}L$. Taking all radii gives
a consequence for [Erdős problem 831](https://www.erdosproblems.com/831).
The minimum number $h(n)$ of distinct circumradii satisfies

$$
h(n)\gg_\varepsilon n^{41/40-\varepsilon}.
$$

These bounds leave both the threshold and the order of $h(n)$ open.
All proofs are independent of the experimental code.

## Relation to earlier work

[Martínez and Roldán-Pensado](https://arxiv.org/abs/1402.6276) obtained
$O(k^9)$ and introduced the degree-six comparison curves used here.
[Martínez-Sandoval, Raggi and Roldán-Pensado](https://arxiv.org/abs/1505.05170)
give $O(k^5/\log k)$ in Corollary 1(1). The
[Math Not Slop transfer note](https://github.com/alexlegeartis/MathNotSlop/blob/e8c1dbbb814cd9b101cf76857bba8d118df9b6ce/results/geometry/erdos-827-rich-circle-transfer/solution.md)
already isolates disjoint equal-radius triangles as the important conflicts.
A [December 2026 Lean record for problem 104](https://isitsolved.com/lean/receipts/9973b85029fb)
reports a subquadratic bound for three-rich unit circles. By rescaling,
that bound already gives superlinear growth for $h(n)$, since in general
position every triple determines a different circle. The saving there is
smaller than a fixed power of $n$.

Our contribution on this side is a power saving for the sum of squared
multiplicities. We group nearby bases using one partition and bound
multiplicities of the comparison curves by the dimensions of their parameter
fibres. On the lower-bound side,
[SamKorsky](https://www.erdosproblems.com/forum/thread/827#post-7019)
obtained $k^2\exp(-4\sqrt{(\log 2)\log k}-O(\log\log k))$. The lattice shell and inward shifts giving the stronger lower bound above
already appear in [Ranbaixin, 16 December 2026](https://github.com/Ranbaixin/distinct-circumradii-lower-bound/blob/5fe4bea576d09f87afb7f7a8319f263b048c546f/PAPER.md). We missed that paper in the first version.
The last section reproduces its argument with different parameters.

## Reading the note

The two proofs are independent. In the first, the critical point is the
multiplicity table in Section 2. A comparison curve may occur many times,
but a component occurring often belongs to a smaller family. Section 3
uses this trade-off before the partition argument in Sections 4–5.
The second proof uses only elementary geometry, probability and counting.

**Disclosure.** OpenAI Codex (GPT-6) and its agents derived the bounds,
wrote the note and code, and performed the internal checks at Fahd Afwallah's
request. There has been no human referee review or formal verification of this note.
