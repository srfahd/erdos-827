# Repeated circumradii at triples of pivots

**Fahd Afwallah · 22 December 2026 · Partial results for review**

[Erdős 827](https://erdosproblemaday.com/problem/827) asks for
the least number of points forcing $k$ points whose unordered
triangles have pairwise distinct circumradii. General position
means no three collinear and no four concyclic. Below $P$ is
an arbitrary such set of size $n$. An entry at pivot $x$ for
base $e=\{a,b\}$ is $R(xab)$. The unrestricted problem is open.

## One bound over all triples

For an ordered pivot triple $X$ and a vector of three radii
$\rho$, let $k_X(\rho)$ count the unordered bases disjoint
from the pivots that give these entries. The entries may be
equal. Let $H_j$ denote the harmonic numbers. For fixed
$\delta>0$ and $T\ge n^\delta$ the
[joint tail estimate](notes/three-exceptions.md#5-a-joint-tail-over-all-pivot-triples)
is
$$
      \#\{(X,\rho):k_X(\rho)\ge T\}
             \le n^{o(1)}\sum_{j=1}^9 n^jT^{-jH_j}.
$$
The sum on the right pays for **all** triples of pivots.
In particular, for any fixed $\epsilon>0$ one can retain
$\gg_\epsilon n^{125/149-\epsilon}$ points so that every triple
of retained pivots has every signature at most $O_\epsilon(1)$
times among retained bases. A [fixed triple](pivot-signatures.md#5-three-entries-really-can-have-linear-multiplicity)
can have a signature of linear multiplicity before selection.
The selected points may still have many equiradial triangles.

**Proof order.**

1. [Exceptional triples, §§1–4](notes/three-exceptions.md)
   shows that one fixed eligible algebraic curve containing
   the first endpoints of a family of solutions allows only
   boundedly many triples of pivots. There is no prescribed
   curve for the other endpoint. At a complex point above a
   pivot we compare orders on the first curve itself, before
   any possible ramification in the family. This forces either a
   discriminant or leading coefficient to vanish, or a specific
   second pivot to satisfy a reflection identity.
2. The [two-cycle lemma](notes/two-cycle.md) treats the remaining
   possibility of two pivots pointing to one another. It can
   occur only with repeated levels. In the coordinates
   $(v,t)=(W/Z,ZW)$, a positive-dimensional family would require
   symmetry under $(v,t)\mapsto(-v,1-t)$. The square condition
   and the original equations eliminate the residual quartics.
3. [Exceptional triples, §§5–6](notes/three-exceptions.md#5-a-joint-tail-over-all-pivot-triples)
   uses [endpoint polynomials and their multiplicity](pivot-signatures.md#2-a-curve-of-endpoints-for-three-prescribed-entries)
   and the [harmonic incidence theorem](harmonic-incidence.md),
   then samples at $T=n^{48/149}$.

## Implications for pairs

[Large pair agreements](robust-pairs.md) applies the joint tail.
For example if the energy $\sum_R m_R^2$ of triangle multiplicities
is at least $n^{4.92-o(1)}$, many central bases admit disjoint
groups of $\lfloor n^{0.038}\rfloor$ pivots. Within one group,
each pair has more than $n^{0.243}$ other bases agreeing with
the central base at exactly those two pivots of the group.
All these witnesses can have disjoint endpoints across pairs.
One can even forbid agreements at another $\lfloor n^{0.038}\rfloor$
points chosen separately for each pair. The proof uses
[list ranks](paired-pivots.md#1-nearby-pivots-and-ranks) and
the symmetric Lovász local lemma. No contradiction to such a
configuration is established.

[Row masses](row-masses.md) is a separate application of
[five lists](five-columns.md). It gives a sufficient condition
for a threshold $k^{75/19+o(1)}$, allowing the preferred entries
at the second pivot to depend on each exact entry at the first.
It needs no common partition or ordering. Section 4 compares
the condition with the [rank test](rank-width.md). The hypothesis
is unproved on arbitrary inputs. The earlier unconditional
estimate [in this project](harmonic-threshold.md) remains
$k^{8747/1877+o(1)}$.

## Why additional geometry is needed

The [abstract obstruction](block-colors.md) is a random coloring
of **unordered** triangles. With $g=9385/8747$ its largest
rainbow set has size $n^{g/5+o(1)}$, even with no color repeated
on a side, bounded three-pivot multiplicities, few two-pivot
agreements in aggregate and the separator estimates for lists.
It also satisfies the conclusion on large pair agreements above.
Its minimum rank width parameter on a dense class has order
$\sqrt n$ and the new row condition fails at subpower cost.

The [last two sections](block-colors.md#5-even-the-equality-pattern-is-locally-nongeometric)
prove that even its equality pattern on sufficiently large
subsets cannot be realized by circumradii. In particular its
block counts violate an estimate for real points. The coloring
gives no lower bound for the actual planar problem.

## Reproduction

Run at repository root with Python 3.13 and SymPy 1.14.0.

```sh
for file in three_exceptions row_masses block_colors; do
  uv run --no-project --python 3.13 --with sympy==1.14.0 \
    python -B -O "experiments/$file.py" || exit 1
done
```

[Algebra checks](experiments/three_exceptions.py) tests 21
identities, the consecutive differences and the exponents in
the sampling argument. [Pair checks](experiments/row_masses.py)
tests both examples of the exclusion theorem and the exponent
mix in the sufficient condition. It also computes the row statistic
on 28 points $(a,1/a)$ with $a=\pm2,\ldots,\pm15$. Both nonempty
dyadic classes give $\Psi=22$ at $B=1$. The second class passes
the density cutoff and the first is included for illustration.
[Color checks](experiments/block_colors.py) counts the bin
agreements in two ways on small inputs, checks the exponents and
exhausts the conditional law on a six-vertex constraint graph.
The finite checks do not prove the uniform estimates.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these proofs and programs under Fahd Afwallah's direction and
conducted internal adversarial reviews. Independent external
review is pending.
