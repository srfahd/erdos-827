# Distinct circumradii and the dimension of infinitesimal motions

**Fahd Afwallah · 23 December 2026 · Partial results for external review**

[Problem 827](https://erdosproblemaday.com/problem/827) asks for
the least number of points guaranteeing a subset of size $k$
with distinct circumradii on all unordered triples. We assume
no three points collinear and no four concyclic. Write $\alpha$
for the largest size of such a subset of a given set of $n$ points.

## Main result without arithmetic assumptions

Suppose $\alpha\le n^{1/4+1/20000}$ for sufficiently large $n$.
Except for fewer than $n^{1-1/20000}$ vertices, the coordinate
field has transcendence degree at most $n^{23/200}$.
The same upper bound holds for the dimension of the projection
of all infinitesimal motions preserving equalities of squared
circumradii between disjoint triangles. All equations on the
original point set are kept when projecting. The result
improves the earlier exponent $1/8$ in this project by $1/100$.

1. [Marked positions](notes/marked-rank.md) gives the proof.
   Concentration of comparisons at a pair of vertices lets us
   record a witness for one triangle position. Each new witness
   keeps enough comparisons by recording its degree at its radius.
   Degrees of witnesses at two marked positions have a product
   bound. Three marks contradict the energy estimate on small
   sets. With one or two marks, respectively five or nine
   comparisons suffice to eliminate the marked velocity blocks.
2. [Dense bases](notes/dense-bases-rank.md) treats the other
   critical case. Keep one scalar per radius and eliminate the
   endpoints of a base with five pivots. The quantitative bound
   in §1 of the marked proof uses the matrix scaling of
   [the star argument](star-rank.md). The dense case requires
   scaling both scalar and two-dimensional blocks.
3. The numerical estimate uses [harmonic incidences](harmonic-incidence.md)
   and the [shorter single partition argument](harmonic-threshold.md#5-a-shorter-route-to-a-slightly-weaker-exponent).
   An alternative in §6 gives $39/320$ for
   $\alpha\le n^{1/4+1/10000}$ using the earlier
   [center sweep](many-radii.md) and [comparison estimates](incidences.md).

The statement does not bound the degree of an algebraic extension
or the number of isolated solutions of the radius equations.
A small space of motions is consistent with all points being
algebraic of large degree. The sharp threshold and the unrestricted
exponent four question remain open.

## Reconstruction and two limits on reconstruction

* [Four seeds](notes/four-seeds.md) assumes the list of $L$
  squared circumdiameters is supplied. If $T$ triangles use this
  list and $T^2/L\ge n^{19/4-o(1)}$, the vertices of at least
  half those triangles are rationally recoverable from the labels
  and at most $n^{1/12+\epsilon}$ input points. Each vertex uses
  at most 36 seed points. The harmonic estimate reduces $1/12$
  to $6195/102412$. This is independent of the motion estimate.
* [Local blocks](notes/local-blocks.md) concerns abstract proper
  colorings. With $O(n^g)$ colors and $1<g\le5/4$, even solving
  for bounded blocks at once under the equation-count rule can
  require seed cost $n^{(2g-1)/9-o(1)}$ to reach almost all
  vertices. The ordered model has a distinct threshold for
  growing beyond a constant multiple of the cost. No geometric
  counterexample follows.
* [Lists on sides](notes/side-lists.md) extends the
  [previous package](recovery-review.md). Under the genus-five
  input U5 of [the arithmetic paper](arithmetic.md), lists of
  bounded degree over bounded parameter tuples can vary at
  **every side**. Each covered triangle may use one of $B$ lists
  at any one side. The energy of the covered family is at most
  $O_{D,\epsilon}(n^{14/3}+B n^{9/2+\epsilon})$. This crosses
  exponent four if $B\le n^{1/4-\delta}$ for fixed $\delta>0$
  and all triangles on radii of multiplicity at least $n^{5/3}$
  are covered. We have no such cover for an arbitrary input.
* [Logarithmically many conjugates](notes/log-embeddings.md)
  gives quantitative restrictions on the labels under U5.
  Generic projection, predetermined blocks of axes and tests
  with fixed rules for supplying rows have different hypotheses.
  A multiquadratic example defeats an unrestricted test on all
  axes and also shows why the choice of blocks matters.

## Reproducing the finite checks

From the repository root with Python 3.13, standard library only,
run the following commands.

```sh
python3 -B -O experiments/marked_rank.py
python3 -B -O experiments/four_seeds.py
python3 -B -O experiments/block_limits.py
python3 -B -O experiments/log_embeddings.py
```

The motion checks use two configurations of 22 rational points
in general position. They eliminate four or eight velocity
coordinates and test all 126 choices of five pivots on one
base. The reconstruction example checks 15 pairs and all
120 triangles on ten points. The last two programs check small
models, rank computations and rational inequalities.
These checks do not prove the asymptotic statements or U5.

OpenAI Codex (GPT-6) and its agents developed the proofs, ran
the programs and performed adversarial reviews under Fahd
Afwallah's direction. Independent external review is pending.
