# Priority check and corrections · 21 December 2026

## A further submission and independent checks

[Fernando Moreno Ruiz's yq6v7j](https://erdosproblemaday.com/submission/yq6v7j)
is a partial submission. We read the
[main source](https://github.com/f3rnandomoreno/erdos-827-distinct-circumradii/blob/1cb87c4ea5cb0612ab1cfc87f582593e088e9c3c/circumradii.tex)
and [finite supplement](https://github.com/f3rnandomoreno/erdos-827-distinct-circumradii/blob/1cb87c4ea5cb0612ab1cfc87f582593e088e9c3c/finite.tex)
at the fixed commit. The following checks are independent of his
programs. We did not run code from that repository.

* In the shell proof the expected sum of the ball kernel and the
  short-vector indicator over nonzero lattice vectors tends to
  $1+1/d$. A forbidden short vector costs at least two with its
  negative. Translation averaging then gives at least the shell
  volume. This short argument works with any nonnegative continuous
  compactly supported kernel of integral one. We use it with credit
  in [the projection note](projection.md) §3.
* We checked the converse in Moreno Ruiz's §4 against the
  [pinned source](https://github.com/f3rnandomoreno/erdos-827-distinct-circumradii/blob/1cb87c4ea5cb0612ab1cfc87f582593e088e9c3c/circumradii.tex).
  Comparing the irreducible determinant in the denominator to
  the linear factors in the numerator recovers edge directions.
  Equal scale then gives a translation or central reflection.
  With no three collinear, a repeated difference follows. Thus
  the Sidon problem in [the fourth-moment note](moments.md) is
  exactly the rainbow problem on each generic projection. The
  degree-four test itself remains a relaxation.
* For his radial coordinate the uniform ball shift has limiting
  normal law of mean $a/2$ and variance $a$. The dual test against
  the reflected density has integral $e^{-a/4}/(2\sqrt{\pi a})$,
  from completing the square. The size coefficient is
  $a^{3/2}e^{-a/4}/(8\sqrt\pi)$, maximized at $a=6$. This gives
  the same $0.23127049\ldots$ as [our radial calculation](radial.md).
  The claimed selection bound on a fixed-degree support and the
  bounds for $6\le k\le10$ are consistent with our earlier
  [arithmetic](arithmetic.md) and [hyperbola](hyperbola.md) notes.
  Neither settles the unrestricted threshold. We do not rely on
  his curve proof, the seven-point parabola certificate or the
  conditional application of problem 104.
* We independently verified his **$n_{16}\ge57$** using
  [a separate exact search](experiments/moreno.py). The 56 columns
  after applying the indicated projection have 27,720 noncollinear
  triples and 367,290 nonconcyclic quadruples. The 1,540 pair sums
  have 883 different values and give 2,268 parallelograms. Every
  equality of projected pair sums lifts to the original vectors.
  Thus permutation of the eight indices preserves the whole relation.
* In a hypothetical Sidon 16-set one sign occurs at least eight
  times. Make it positive and view these positive vectors as edges
  on eight indices. Give index zero maximum degree $d$, label its
  neighbors $1,\ldots,d$, then sort by decreasing degree within the
  two groups. Every graph has such a labeling. The search enumerates
  all possible remaining positive edges with this ordering and
  distinct sums. For each of the 1,958 surviving positive selections
  it tries every feasible extension by negatives, pruning a vertex
  as soon as it would repeat a sum. None reaches 16. The same code
  finds 15 points whose 455 squared circumradii are all distinct.
  Thus 15 is the maximum for this particular projection.
* Our other new input comes from
  [OpenAI, Ten Advances, chapters 1–2](https://cdn.openai.com/pdf/ten-proofs-oai.pdf).
  We use the residual Gram identity in the spherical-code proof
  and a Fourier concentration inequality. The projection note
  specifies the pages, equations and hypotheses. These are external
  mathematical inputs. We did not reprove the full chapters.

## Lower bound already established

The lower bound in the first version of our note is prior work by
[Ranbaixin, 16 December, paper at commit 5fe4bea](https://github.com/Ranbaixin/distinct-circumradii-lower-bound/blob/5fe4bea576d09f87afb7f7a8319f263b048c546f/PAPER.md).
The first search missed it. A follow-up GitHub search for commits containing
“distinct circumradii” found the proof and its
[companion Lean source](https://github.com/Ranbaixin/palomar-sidon-shell/blob/8b8bcde7fbfa15f8f0f60d3090400d788dd6d715/Solution.lean).
The [Palomar entry](https://palomar-registry.org/entry?id=PALOMAR-2026-12-20-000038&version=1)
was registered on 20 December, as confirmed by the
[registry data](https://data.palomar-registry.org/entries/PALOMAR-2026-12-20-000038-v1.json).
Both the asymptotic statement and the key method coincide. The original
submission is preserved for traceability. We withdraw any implication of
novelty for the lower bound.

### Independent mathematical check of the paper

The following checks use Ranbaixin's notation and parameters. The paper
is independent of Lean. We read the source of the formal statement but
did not rebuild the Lean project or use it as a premise.

* **Energy.** Symmetry supplies at least half the shift pairs in the enlarged
  ball. Even counting collisions outside it costs at most $km+m(m-1)$
  when there are $m\ge k$ shifts, which gives the required $k^2/8$.
* **Rounding.** In dimension $d$ the unit-cube error is $\sqrt d/2$.
  With $d\le X\le 2d$, the paper's radius bounds give $dh/R\le1/20$.
  The annulus fraction is at least $0.95-e^{-0.95}>1/2$ and
  $1+2R^2/d^2\le80001d$. Thus the lower estimate on the chosen bin holds.
* **Single random choice.** Distinct shell points remain distinct modulo
  $p$ as $2R<p$. Appending the coordinate $-1$ makes the two affine
  conditions independent. The expected number of short nonzero kernel
  vectors is bounded by $(7.5/100)^d$. The enlarged-ball failure probability
  is at most $8\cdot10^{-4}e^5<0.12$. Together with the Chebyshev bound
  these estimates give simultaneous success for large $d$.
* **Shifts and projection.** Since $X^{d/2}=k$, the largest residue class
  in the half-radius shift ball has size at least $10^{-4}(1.4)^d k$.
  Differences from one member, together with their negatives, suffice.
  The kernel minimum strictly exceeds $\sqrt d$, ruling out collinear
  triples by the squared-norm interpolation identity. The projection
  determinants are nonzero polynomials, including for dependent four-point
  differences, where the mixed coefficient is nonzero. A repeated difference
  then yields a parallelogram and two equal circumradii.
* **Conclusion.** The proof gives the claimed order
  $k^2\log\log k/\log k$. The constants and scaling in our presentation
  differ without improving that order.

## Other GitHub leads and their scope

Searches covered repositories, commits, files, issues and pull requests
using the terms “circumradii”, “distinct circumradii”, “erdos_827”,
“Erdos827.erdos_827”, “upper bound”, “energy” and “Sharir”. Results were
checked against the actual conclusions. The links below are scope checks,
not adopted mathematical dependencies.

* [Open Math Agents submission 261260, source](https://github.com/lefttosolve2/open-math-agents/blob/9859f88b188c4fc88ba67d04864e4cc5c1ef2045/proofs/Erdos827.erdos_827.lean)
  encodes the minimum by a finite arithmetic search. The cutoff is of
  order $k^5$, as its first comment and the definitions of the cutoff
  and final minimum show. It does not assert sharp growth. We did not
  run this Lean proof or treat a decision procedure as a sharp estimate.
* [Chambersmason's five-point calculation](https://github.com/chambersmason/erdos827-n5-le-64/blob/049d261e77afd5a8ebba392c8addd5baf599501b/README.md)
  and its [statement](https://github.com/chambersmason/erdos827-n5-le-64/blob/049d261e77afd5a8ebba392c8addd5baf599501b/Challenge.lean)
  target $n_5\le64$. For a fixed triangle each of its edges
  has at most one other completion of its radius. At each
  vertex the other triangles sharing only that vertex give
  a graph of maximum degree two on the $N-3$ outside points,
  hence at most $N-3$ choices. Double counting gives
  $2\binom N5\le\binom N3(3(N-4)+3(N-3))$ if no five-set
  is rainbow. At 64 the two sides are 15,249,024 and
  15,124,032, a contradiction. At 63 they are 14,057,694 and
  14,176,827. This checks the count independently. We did not
  run the Lean project or use it as an input to a general bound.
* [The five-point files](https://github.com/yeezy888/erdos827-lean) and
  [the shape-rank investigations](https://github.com/janm67/erdos-827-lean)
  concern a fixed $k=5$. The [formal-conjectures issue](https://github.com/google-deepmind/formal-conjectures/issues/8736)
  highlights an overlap in a published count. No numerical assertion for
  five points from these sources is used here.
* [The threshold project](https://github.com/lean4human/L4H-20261217-010626-B543-FiniteThresholdForDistinctTriangleCircumradii)
  asks for finiteness. [The minimum-radii project](https://github.com/lean4human/L4H-20261217-011146-C6CB-BoundsForMinimumDistinctCircumradiiInGeneralPosition)
  has a linear lower target. Neither target would supply the fixed-power
  bounds on the upper side of our note.
* [The Math Not Slop transfer](https://github.com/alexlegeartis/MathNotSlop/blob/e8c1dbbb814cd9b101cf76857bba8d118df9b6ce/results/geometry/erdos-827-rich-circle-transfer/solution.md)
  explicitly uses the number of disjoint equal-radius conflicts. It does
  not supply our bound on that number. Our proof gives the elementary
  sampling step in full and does not assume the sharper hypergraph transfer.

## Scope of the supplement

The [original Lemma 4.1](https://arxiv.org/pdf/1402.6276) assumes an
irreducible algebraic curve of degree at most six and gives $O(k^5)$.
We checked the statement directly. Our supplement treats arbitrary
fixed degree via [the four-variable theorem](https://arxiv.org/pdf/1607.03600#page=2).
Additional GitHub code and commit searches paired “circumradii” with
“Elekes”, “algebraic curve” and “10/3”. We checked the following leads
for scope without adopting their proofs.

* [The GPT Erdős candidate for 831](https://github.com/neelsomani/gpt-erdos/blob/21b48ae6b97279e9fe6781e3744e1cdd835e2cc1/data/solutions/831/candidate_solution.md)
  counts triangles at a fixed pair, giving a linear estimate.
* [Craig Vander Galien's note](https://github.com/CraigVG/erdos-831-general-position-circles/blob/a4b95dc983c282a2bddf2a63a685a5a67eb6a6bc/note.tex)
  targets the exact values for five, six and seven points. The discussion
  of projective images of regular polygons concerns a restricted class of
  subsets on conics. No finite computation from the paper is used here.
* [Lean Genius metadata for 827](https://github.com/rjwalters/lean-genius/blob/cdf4f0f68af711f82131b4b1a4fa014777870eb8/src/data/proofs/erdos-827/meta.json)
  labels the entry as axiomatized and suggests Elekes–Rónyai methods.
  A suggestion of a method provides no estimate to transfer.

This search cannot rule out other work. It also illustrates why a repository
description, a search snippet or a formalization label alone is insufficient
evidence of an asymptotic theorem.

## Follow-up searches and independent 37-point check

A further search for “Erdos827.erdos_827”, “circumradii” with “rainbow”,
and “circumradii” with “34/7” led to four other kinds of records.

* [Open Math Agents, issue 279043](https://github.com/lefttosolve2/open-math-agents/issues/279043)
  refutes a proposed intermediate counting bound for $k=5$.
  [The independent check](experiments/prior37.py) scales the 37 rational
  points to integers. It checks every triple, every four-point determinant,
  and every five-set containing one of the four designated opposite
  pairs. Exactly 25,982 such sets have a repetition, exceeding 21,978.
  The parameters 2 through 6 themselves give ten different radii.
  This separates the failed intermediate lemma from the threshold
  question. We did not rely on the issue's report of a local Lean proof.
* [Formal Conjectures, issue 9178](https://github.com/google-deepmind/formal-conjectures/issues/9178)
  is expressly about rectangular hyperbolas. We did not use its claimed
  sharp threshold as a premise.
* [The conflict transform](https://github.com/morluto/jacobian/issues/2493)
  and [the inversion transform](https://github.com/morluto/jacobian/issues/2110)
  describe useful operations. The first is precisely the familiar union
  of equally coloured triples. For the second, translating the pivot to
  zero transforms a circle $|z|^2=2c\cdot z$ by $w=z/|z|^2$ to the line
  $2c\cdot w=1$, at distance $1/(2|c|)$ from zero.
* [The bounded research task](https://github.com/grandchallenge/MATH-PROGRAMME/issues/2098)
  is a problem brief. We found no proof of the required general estimate
  there.

The choice of a polylogarithmic factor in the new paper uses exactly the
weak bound of [Sharir–Zahl, Lemma 3.1](https://arxiv.org/pdf/1604.07877#page=14).
[The newer planar division result, Theorem 1.6](https://arxiv.org/pdf/2612.07619)
concerns pseudo-circles or pseudo-parabolas. We have no proof of its
two-intersection hypothesis for arbitrary comparison sextics.

## Finite configurations and prescribed radii

* [The tracker](https://erdosproblemaday.com/problem/827) lists a
  [12 December submission on a parabola](https://erdosproblemaday.com/submission/rpcxqa).
  The unrestricted threshold is a different question.
* [Atreides-coder's project](https://github.com/Atreides-coder/erdos827-hyperbola)
  records the twelve-point example and both announcements for the
  sharp value on the hyperbola. The
  [Palomar entry](https://delphi.science/r/palomar/PALOMAR-2026-12-04-000003)
  concerns five points. We use no external Lean result to prove the
  lower bound. Adding generic opposite pairs to their example already
  gives $H_k\ge2k+3$, including $H_6\ge15$. We do not claim these
  consequences as improvements.
* [Zi Ye and Weiqi Tao](https://doi.org/10.5281/zenodo.25382661),
  [Proposition 6.1, pp. 14–15](https://zenodo.org/records/25382661/files/Ye_Tao_Erdos827_EN.pdf#page=14),
  use hyperbolic functions, a quadratic limit, the implicit function
  theorem and a nonzero four-sum check. We read those pages, expanded
  the product of hyperbolic cosines in the equivalent coordinates on
  $xy=1$ and tested their vector independently.
  Running the following gives a rank-three certificate at their centre,
  with a different choice of free columns.

~~~sh
uv run --with sympy==1.14.0 python -B experiments/lift.py --transitive --k 5 -35 -131 69 -75 121 -71
~~~

* The larger incidence lists, the eleven-variable family with one
  moving auxiliary equation, the fixed-radius obstruction and the
  budget argument are the contributions submitted here. Follow-up
  searches on GitHub and the web used the problem identifiers with
  terms including “hyperbola”, “circumradii”, “n_six”, “n_6”, “n_7”
  and “one radius”. We found no resolution of the general problem
  or earlier proof of these particular results. A search cannot
  certify priority. The [ordinary-line theorem](https://mathworld.wolfram.com/SylvestersLineProblem.html)
  is applied to the transformed point sets in §5.

## Explicit lower coefficient and Sidon selection · 21 December 2026

[The lower-bound manuscript](https://github.com/Ranbaixin/distinct-circumradii-lower-bound/blob/5fe4bea576d09f87afb7f7a8319f263b048c546f/PAPER.md)
uses $c_0=10^{-4}$ and proves $n_k>c_0 k^2/(320004d)$, where
$d\sim 2\log k/\log\log k$. Our [radial refinement](radial.md)
changes the coefficient, keeping both the order of growth and the
lattice approach. The value in the manuscript is a lower estimate.
Neither coefficient is asserted optimal.

* [Pach and Zakharov, *Combinatorica* 45, 26 (2025)](https://real.mtak.hu/221002/1/s00493-025-00151-5.pdf#page=4)
  give the closest random-selection argument we found. Their
  [preprint, pp. 4–6](https://arxiv.org/pdf/2409.03128#page=4)
  proves the embedding step and estimates for three and four
  prescribed points using a random affine parabola.
* [Bailleul and Riblet, Theorems 2.1–2.2](https://arxiv.org/pdf/2605.03181#page=3)
  give a better constant for the size by itself.
  [Tao, Lemma 1.7](https://arxiv.org/pdf/2409.01343#page=5)
  and [Bloom, Theorem 7](https://arxiv.org/pdf/2501.09470#page=16)
  are related uses of four-point estimates.
* The [six-point proof](six.md) uses affine images over the prime
  field of a half-circle defined over its quadratic extension.
  A two-dimensional affine subspace over the prime field cannot
  contain five labels. For six labels in a hyperplane one must
  still count solutions to two independent homogeneous equations.
  Web, arXiv and GitHub searches did not locate the full six-point
  statement. This does not certify priority.

## Fourier test, arithmetic inputs and review status · 21 December 2026

A repeat GitHub commit search for distinct circumradii, Erdős 827
and circumradii with Sidon found the
[Palomar Lean project of Ranbaixin](https://github.com/Ranbaixin/palomar-sidon-shell/blob/8b8bcde7fbfa15f8f0f60d3090400d788dd6d715/README.md).
Its stated coefficient is $1/640000000000000$ with a specified
range. It formalizes a version of that author's shell lower bound.
We checked the statement and parameters and have not replayed the
project. The argument in [frequency.md](frequency.md) starts
from the same construction. It uses a square in frequency space
and a uniform bound on the overlap density for two different
sphere radii. These searches do not establish priority.

* [Carlen and Loss](https://doi.org/10.1155/S1073792893000224)
  give the best Nash constant. We use the normalization in
  [Bouin, Dolbeault and Schmeiser, Theorem 1.1](https://www.ceremade.dauphine.fr/~dolbeaul/Preprints/Fichiers/Nashproof-9.pdf#page=1).
  [Ehm, Gneiting and Richards, Theorems 3.8 and 5.1](https://doi.org/10.1090/S0002-9947-04-03502-0)
  give Rudin's decomposition and the related second moment result.
  The sharpness statement in [nash.md](nash.md) needs the small
  radius concentration, not just a second moment.
* [Alpöge, Anonymous and Claude, UniformMordellCount.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/UniformMordellCount.lean)
  states the general arithmetic input used in §§1–5 of the
  [arithmetic note](arithmetic.md). We compared the definitions
  of the smooth curve, genus and point count with the informal
  hypotheses and read the [project 08 verification report](https://math.mit.edu/~drew/alpoge-anon-claude/projects/08-uniform-mordell-count/index.html).
  The public statement file is a specification with a placeholder.
  The report covers the proof submitted separately. It does not
  certify the mathematical translation or the geometric argument.
  None of the unrestricted bounds needs this input.
* The [problem page](https://erdosproblemaday.com/problem/827)
  lists six automated reviews of earlier submissions. The
  [hyperbola review](https://erdosproblemaday.com/submission/y4dv9r)
  reproduced the finite constructions by high-precision computation.
  Its verification has explicit limits. The two most recent
  displayed upper-bound attempts were marked unverified because
  the reviewer did not check the main geometric proofs.

## Angular tests and close triples · 21 December 2026

* [Cohn and Zhao, proof of Theorem 3.4](https://arxiv.org/pdf/1212.5966#page=9)
  provide the transform from a spherical weight to a Euclidean
  kernel. Their discussion of the Kabatyanskii–Levenshtein bound
  gives the related angle and entropy parameters. We take a square
  of a band of orthogonal polynomials and need concentration of the
  resulting probability distribution. The application to Sidon
  subsets uses the shell and projection ideas credited above.
* [Orit E. Raz](https://arxiv.org/abs/2510.12191) uses nearby
  triples for incidence problems. The adaptation in [close.md](close.md)
  concerns equal circumradii on arbitrary algebraic curves of
  bounded degree, with a critical-value and monodromy argument for
  the repeated components and a second incidence problem.
  [Hidalgo, Reyes-Carocca and Vega](https://arxiv.org/pdf/1611.07880#page=6)
  give the orbit description of components. The incidence and
  complexity inputs are linked at the relevant steps of the proof.
* We repeated the checks for GitHub submissions mentioning Erdős
  827, distinct circumradii, and circumradii together with Sidon
  constructions. The specific lower coefficient, family limit and
  close-triple bounds are proposals for review. We have no exhaustive
  novelty check. The unrestricted threshold is unresolved.
