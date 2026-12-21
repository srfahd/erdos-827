# Research log · Erdős 827

## Question and status — 21 December 2026

Determine the least integer $n_k$ such that every set of $n_k$ points in the
Euclidean plane, with no three collinear and no four concyclic, has a subset of
size $k$ whose triples have pairwise different circumradii.
The target is the function for general $k$, including both directions of the
threshold. A lower bound alone is partial.

[Catalogue](https://www.erdosproblems.com/827) ·
[Tracker](https://erdosproblemaday.com/problem/827) ·
[Community database](https://github.com/teorth/erdosproblems/blob/7525dcb9f1d9f40a42aee188498dee783cf15984/data/problems.yaml)
(open, no registered formal solution at this snapshot) ·
[Formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/827.lean).

## Selection and prior work

The 20 December tracker snapshot lists 615 open problems, including some
with Lean proofs. After screening graph, sequence and geometry problems,
the team chose 827 for the gap between the known bounds and a testable geometric
construction. The [12 December submission](https://erdosproblemaday.com/submission/rpcxqa)
concerns five points on one branch of a parabola. It does not determine the
general threshold.

* [Martínez and Roldán-Pensado](https://arxiv.org/abs/1402.6276)
  obtain a polynomial upper bound, allowing some collinear triples.
* [SamKorsky, 16 June 2026](https://www.erdosproblems.com/forum/thread/827#post-7019)
  forces a repeated radius by projecting a lifted grid with few differences.
  This gives a lower bound of $k^2$ times
  $\exp(-4\sqrt{(\log 2)\log k}-O(\log\log k))$.
  The projection and parallelogram obstruction are from this post.

## Current result

Submitted as a partial result on 21 December 2026.
[Receipt qncgrv and submitted text](SUBMISSION.md). External verdict pending. The [note](output/pdf/circumradii.pdf)
proves, for all fixed $\varepsilon>0$,

$$
k^2\frac{\log\log k}{\log k}\ll n_k\ll_\varepsilon k^{200/41+\varepsilon}.
$$

The main geometric estimate is $T^2\ll_\varepsilon n^{199/40+\varepsilon}L$
for the number of triangles using any list of $L$ radii. It also gives
$h(n)\gg_\varepsilon n^{41/40-\varepsilon}$ for
[problem 831](https://www.erdosproblems.com/831). Neither threshold is
determined. The [scripts and commands](README.md) distinguish exact finite
checks from the two general proofs.

## Further references and priority check

* [Martínez-Sandoval, Raggi and Roldán-Pensado, Corollary 1(1)](https://arxiv.org/abs/1505.05170)
  gives $O(k^5/\log k)$. The [Math Not Slop note](https://github.com/alexlegeartis/MathNotSlop/blob/e8c1dbbb814cd9b101cf76857bba8d118df9b6ce/results/geometry/erdos-827-rich-circle-transfer/solution.md)
  already relates disjoint equal-radius conflicts to a large subset with
  no repetitions. Random deletion and the comparison polynomial are prior tools.
* The [December 19 receipt for a quantitative extension of 104](https://isitsolved.com/lean/receipts/9973b85029fb)
  records $U(n)\le n^2\exp(-c\log\log n/\log\log\log n)$ for three-rich unit
  circles. Rescaling and counting triples gives $h(n)\ge\binom n3/U(n)$.
  Our estimate concerns the distribution over radii. It does not improve
  the single-radius bound for 104.
* See [the 831 forum](https://www.erdosproblems.com/forum/thread/831#post-7017)
  for a construction in the other direction and
  [the December note on five points](https://doi.org/10.5281/zenodo.25382661)
  for the small-parameter question. The disputed published argument for
  $n_5\le37$ is irrelevant to our bounds and is not used.
* Searches of arXiv, Zenodo, GitHub, the two trackers and adjacent problems
  have not identified an earlier general fixed-power saving on the upper side.
  The original search **missed** [Ranbaixin, 16 December 2026](https://github.com/Ranbaixin/distinct-circumradii-lower-bound/blob/5fe4bea576d09f87afb7f7a8319f263b048c546f/PAPER.md). A targeted GitHub commit search
  for “distinct circumradii” found this prior lower bound. See the
  [verification record](PRIOR-ART.md). Priority of the upper bound remains
  subject to external checking.
* Proof inputs are
  [Coste, §§3–4](https://arxiv.org/abs/2611.31550),
  [Sharir–Zahl, Theorem 1.3](https://arxiv.org/abs/1604.07877),
  [Guth, Theorems 0.1–0.2](https://arxiv.org/abs/1410.8871)
  and [Barone–Basu, Theorem 1.1](https://arxiv.org/abs/1104.0636).

## Attempts and changes of direction

1. Counting every difference of a lifted box introduces an exponential
   factor in the dimension. Short translates give a smaller support.
   A Euclidean ball with nonpositive inner products avoids boundary loss.
   The lift still spends a coordinate on many heights. A modularly filtered
   lattice instead permits a shell of squared width comparable to the
   squared lattice minimum, preserving separation without the extra height.
2. Simply thickening that shell does not remove the remaining loss.
   Every line parallel to a shortest lattice vector contains at most two
   selected points. In a ball of radius $R$ enlarged by the shortest length
   $\lambda$, every such line meeting the original ball contains at least
   $\lfloor 2\sqrt{2R/\lambda+1}\rfloor$ lattice points of the same coset.
   For $R/\lambda$ of order $m$ this already costs a square-root factor
   in dimension in an argument counting the enlarged ball.
3. On the upper side a naive coincidence count includes the diagonal.
   More than $n^{2/3}$ cells can make this contribution alone exceed the
   lower count when $L$ is of order $n$. We keep $n^{13/20}$ cells and
   bound the whole second moment, including that diagonal.
4. Assuming bounded multiplicity for a common component fails. Antipodal
   chords on $xy=1$ supply many copies of one conic. The symbolic experiment
   isolates the issue. Classifying factors by degree first gave a weaker
   exponent. Counting the dimensions of the real fibres over coefficients
   gives the stronger trade-off in Section 2 of the final proof.

## Adversarial review

Twenty Codex subagents worked in batches on screening, constructions,
upper bounds, priority, examples and review. Readers with no verdict
provided were asked to refute the candidate arguments. The final two
independent reads found no outstanding mathematical objection. They were
AI reviews within one model family. The site review and human review are
separate. No proof assistant was used for our arguments.

* The lattice review required explaining independence only for the random
  coset, keeping the full symmetric shift set, and proving the generic
  change of coordinates avoids concyclicity. All are in the construction.
* The geometric review covered parallel bases and intersections at infinity,
  the exceptional complex fibres, and the two uses of uniform finiteness.
  The weighted lemma now explicitly restricts all endpoints to $P$. Allowing
  arbitrary external bases would invalidate it.
* The partition review separated perturbed copies from original pivots,
  checked the wall loss and verified every exponent. The arithmetic script
  uses rational numbers and failed-parameter controls.

## Concrete next step and obstruction

Check the external verdict against the frozen submission and address any
specific mathematical objection before using the bounds in further work.

The method loses information when it replaces the actual comparison
quadruples by all quadruples with a given component. The $s=6$ term at
$u=n^{3/10}$ is critical in the incidence table. To improve it, study
components for which the subset of $B_G$ with all four endpoints on
$\Gamma$ has dimension two. In particular, test whether the second root
in a bidegree $(2,2)$ fibre induces an involution forcing those components
into a family of dimension at most five. No such classification is assumed
here. Even that improvement would leave a large gap to the lower construction.
An exact determination of $n_k$ needs further ideas.
