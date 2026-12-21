# Distinct circumradii in the plane

[**Reconstruction**](output/pdf/reconstruction.pdf) · [**Incidence bound**](output/pdf/circumradii.pdf) · [**Curve supplement**](output/pdf/curves.pdf) · [Problem 827](https://www.erdosproblems.com/827) · [Research log](RESEARCH.md) · [Submission record](SUBMISSION.md)

**Fahd Afwallah · 21 December 2026 · Partial results for external review**

Let $n_k$ be the least size of a planar point set that guarantees a subset of
$k$ points whose triangles have pairwise distinct circumradii. General position
means no three collinear and no four concyclic.

## Quadratic threshold outside finitely many affine images

[Submission 78fsg2](SUBMISSION.md) is in the queue for review.

[**Five-page paper**](output/pdf/metrics.pdf) · [Proof](metrics.md) · [Exact checks](experiments/metrics.py)

Fix any planar point pattern with no three collinear and vary its
invertible affine image, up to similarity. For $n\ge C_0 k^2$,
at most $O(k^{10})$ images in general position lack a rainbow
$k$-subset. On a fixed line of metrics the count is $O(k^5)$.
The exponent two is optimal for the variant allowing finitely
many exceptions. The original metric could lie in that finite list.

~~~sh
uv run --with sympy==1.14.0 python -B experiments/metrics.py
~~~

## A smaller exponent for the upper bound

[Submission cdvk4f](SUBMISSION.md) is in the queue for review.

[**Combined paper with path lemma**](output/pdf/paths.pdf) · [Application](tangent.md) · [Path lemma](paths.md) · [Arithmetic checks](experiments/tangent.py)

Put $\gamma=28003/27200$ and $A=9\kappa/34$, with $\kappa\ge1$
any fixed logarithmic exponent valid for degree six in
[Sharir–Zahl, Lemma 3.1](https://arxiv.org/pdf/1604.07877#page=14).
For

$$
K=k^{136000/28003}(\log(2k))^{(A-1)/\gamma}
$$

we obtain $n_k=O(K)$ and an exact algorithm using $\exp(O(K))$
bit operations. The minimum number of circumradii on $n$ points
is $\gg n^\gamma(\log(2n))^{-A}$.
These are partial results. The sharp order of $n_k$ is unknown.

The paper improves the exponent $34/7$ by $102/196021$.
To compare two nearby bases, move both endpoints along a path in
one chamber of a polynomial partition in positions and velocities.
Each pivot uses its own instant along this path. This avoids the
[obstruction to one common tangent](proximity.md).
The earlier [incidence](incidences.md), [exchange](exchange.md)
and [extension](filter.md) notes supply the inputs.

~~~sh
python3 -B experiments/tangent.py
~~~

## Lower bounds on one rectangular hyperbola

The [submission y4dv9r](SUBMISSION.md) entered the review queue on
21 December 2026. A verdict is pending.

[**Read the six-page paper**](output/pdf/hyperbola.pdf) · [Proof and certificates](hyperbola.md) · [Reproduction guide](experiments/SCAN.md)

Write $H_k$ for the least size forcing a rainbow $k$-set on $xy=1$.
For every $k\ge5$ we get

$$
n_k\ge H_k\ge 1+2\max\left\{
\left\lfloor\frac{12(k-1)}7\right\rfloor,
\left\lfloor\frac{11(k-2)}6\right\rfloor\right\}.
$$

| $k$ | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Lower bound | 13 | 17 | 21 | 25 | 27 | 31 | 35 |

On one branch **eight** is the largest size for which a fixed radius
can occur at least twice in every six-set. With multiple radii the
threshold remains open. The first construction uses seven explicitly
certified blocks. The second keeps the same radius across arbitrarily
many blocks. The [five-point precedent and the analytic method](PRIOR-ART.md#finite-configurations-and-prescribed-radii)
are due to previous work. The known planar lower bound is stronger
asymptotically.

~~~sh
python3 -B experiments/witnesses.py
python3 -B experiments/common.py
python3 -B experiments/nine.py
~~~

These checks require only Python 3.10 or later. They verify the
rational data and finite combinatorics in the paper. The [CUDA and
CPU searches](experiments/SCAN.md) are separate discovery experiments.

### Nine points on one branch

The [finite proof](nine.md) shows that the maximum multiplicity of
one radius on nine positive-branch points is **nine**, and gives a
configuration attaining it. A counterexample on nine such points
to the existence of a rainbow six-set would have at most 73 distinct
radii. The [common-base supplement](units.md) excludes several
families of geometric progressions of squared abscissae.

~~~sh
python3 -B experiments/cover10.py
python3 -B experiments/multiplicity.py
~~~

## Earlier upper bounds and reconstruction

The [consolidated submission hw549x](SUBMISSION.md) is in the review
queue. The site has not yet issued a verdict.

[**Counting possible extensions**](output/pdf/filter.pdf) · [**Single exchange**](output/pdf/exchange.pdf) · [Proof of the bounds](filter.md) · [Proof of the reconstruction](exchange.md)

These notes reduce the input to a single round of intersections from
at most $2(k-1)$ anchors. They also give an upper bound and an exact
evaluation algorithm on a common scale. Set

$$
K=k^{34/7}(\log(2k))^{(9\kappa-34)/35},
$$

where $\kappa\ge1$ is any fixed logarithmic exponent valid in
[Sharir–Zahl, Lemma 3.1](https://arxiv.org/pdf/1604.07877#page=14)
for degree six. We obtain $n_k=O(K)$ and a cost of $\exp(O(K))$ bit
operations to compute $n_k$. The numerical value of $\kappa$ is not
specified in the lemma. The algorithm uses no such constant as input.
The upper bound has improved from an arbitrary power loss to a
polylogarithmic loss. This version has main exponent $34/7$.

The proof bounds simultaneous collisions between an anchor set and
potential additions, even when the new points fail general position
among themselves. This lets the algorithm exclude points with too few
conflicts and enumerate all remaining choices recursively. The argument
also gives $h(n)\gg n^{35/34}(\log(2n))^{-9\kappa/34}$ for
[problem 831](https://www.erdosproblems.com/831).

~~~sh
python3 -B experiments/mixed.py
python3 -B experiments/filtering.py
python3 -B experiments/prior37.py
uv run --with sympy==1.14.0 python -B experiments/exchange.py
uv run --with sympy==1.14.0 python -B experiments/proximity.py
~~~

* The power calculations use rational arithmetic. The filter agrees with
  brute force on every size in the four-cube and in small synthetic
  tables. An independent nine-point example exercises positive cutoffs
  directly. The recursive split first allows a positive cutoff at size 44.
* The exchange check tests 23 maximum rainbow sets across two examples,
  including a choice of removed anchor that would repeat the same
  hyperbola. It uses rational intersection points. It does not construct
  all the possible sextic components.
* The [proximity check](proximity.md) treats the local rank of the
  sextic family. Even very close corresponding endpoints need eight
  parameters for the full family. This follow-up explains a limitation
  of a possible improvement and is separate from the submitted estimates.
* The 37-point test concerns [an external claim about an intermediate bound](PRIOR-ART.md#follow-up-searches-and-independent-37-point-check).
* The reference function uses the original circle tables with the new
  recursive filter. The complexity theorem allows either family of tables.


## Exact reconstruction and finite formula

[Read the nine-page paper](output/pdf/reconstruction.pdf) · [Markdown proof](reconstruction.md) · [Reference code](experiments/threshold.py)

Any set without a rainbow $k$-subset can be reconstructed from
$O(k\log k)$ of its own points, using one round of circle intersections.
Allowing successive constructions reduces the starting set to at most
$\lfloor 3(k-1)/2\rfloor$ points. Section 2 determines the maximum
number of points having fewer than two witness bases, for every $k$.

Sections 3–5 turn reconstruction into an exact arithmetic formula.
For a finite list of realizable tables, $B_T$ is the independence
polynomial of a hypergraph on the point slots. Both the list and the
hypergraphs are specified from $k$ alone. The result is

$$
n_k=1+\deg\left(\sum_{T\in\mathcal T_k} B_T(z)\right)
\quad(k\ge4).
$$

Section 6 proves that even recording just the rainbow six-subsets gives
$n^{(10+o(1))n}$ different labelled tables in the unrestricted problem.
The reconstructed list only needs to cover the obstructions.

**Scope.** This is an algorithmic determination. The formulas and
experiments have not produced a new evaluated small threshold or a sharp
asymptotic. The earlier [proposal by asieke](https://github.com/lefttosolve2/open-math-agents/pull/261260)
already gave an arithmetic approach. We make no claim of priority for
computability or of an accepted full resolution.

### Reproduce the reconstruction checks

Use Python 3.10 or later, with assertions enabled.

~~~sh
python3 -B experiments/sharp.py
python3 -B experiments/seeds.py
python3 -B experiments/contacts.py
python3 -B experiments/radical.py
python3 -B experiments/table.py
uv run --with python-flint==0.9.0 --with sympy==1.14.0 python experiments/hermite.py
uv run --with python-flint==0.9.0 --with sympy==1.14.0 python experiments/threshold.py
uv run --with python-flint==0.9.0 --with sympy==1.14.0 python experiments/replay.py
~~~

| Check | What is verified |
|---|---|
| Exceptional points | The six integral points have exactly three collisions, one witness base per point and no rainbow five-subset. |
| Generating sets | The projected four-cube has 400 minimum generating subsets of size seven. Both centres are verified for every external point. |
| Ten anchor choices | The constructed 22-point set has exactly four prescribed repeated radii. All 128 queries have the predicted answers. |
| Radical signs | Nested and dependent square roots, both tangencies, near-zero signs and degenerate inputs. |
| Table counts | Direct counts agree with inclusion–exclusion on a small table. A separate exhaustive check validates the pruning by block index. |
| Hermite traces | Multiple roots, nonreal conjugate pairs, three-parameter interval certificate, two roots $2^{-201}$ apart and an excluded boundary. |
| Predicate replay | On a four-anchor restriction with one intersection, 1,442 predicates agree after eight substitutions, including three disabled branches. This local test bypasses sign sampling. |
| Composition | The initial values, fixed six-point data, a variable coincidence test and intersections in homogeneous coordinates. |

The command-line scripts run small examples. The function
`threshold(k)` is a reference implementation of the composition.
**Do not run the unrestricted construction for $k\ge4$ on a workstation.**
The memory and time requirements are prohibitive. The proof gives the
algorithm in arbitrary-precision arithmetic. This Python version also
faces ordinary machine and library size limits. It stores conflict
supports sufficient for the hypergraph calculation. It does not emit
the full equality patterns counted in Section 6. The optional
`hermite.py --full` only exercises the three formal parameters on
one variable and can take substantial time.

## Quantitative bounds for the original problem


Before the logarithmic refinement above, the incidence note gave, for every
$\varepsilon>0$ and all sufficiently large $k$,

$$
c\, k^2\frac{\log\log k}{\log k}
\ \le\ n_k\ \le\ C_\varepsilon k^{34/7+\varepsilon}.
$$

The asymptotic gap remains open. **Priority correction, 21 December 2026.**
The lower bound and its method were already given by [Ranbaixin, 16 December 2026](https://github.com/Ranbaixin/distinct-circumradii-lower-bound/blob/5fe4bea576d09f87afb7f7a8319f263b048c546f/PAPER.md).
The first release missed that paper. The contribution submitted for
assessment concerns the **upper bound**, the concentration theorem and the separate result on algebraic curves.

* [Upper bound](incidences.md). If $T$ triangles among $n$ points use a list
  of $L$ radii, then $T^2\ll_\varepsilon n^{169/34+\varepsilon}L$.
  The proof groups bases by cells and bounds the number of times a comparison
  curve can occur. Taking all radii gives a lower bound of
  $c_\varepsilon n^{35/34-\varepsilon}$ distinct radii for
  [problem 831](https://www.erdosproblems.com/831).
* [Points on a curve](curves.md). If all points lie on an algebraic curve of
  fixed degree at most $D$, the threshold is at most $O_D(k^{10/3})$.
  There are $\Omega_D(n^{3/2})$ radii. The degree restriction is essential
  to this argument and is absent from the general question.
* [How the exponent was optimized](RESEARCH.md#balance-and-obstruction). The first submission gave $200/41$ in the exponent. The revision uses an explicit irreducible sextic to reduce it to $34/7$, with an arbitrarily small positive loss in both bounds.
* [Prior lower bound, reproduced](construction.md). A thin lattice shell has no three collinear
  points. Counting its translates rules out large Sidon subsets. A generic
  projection gives a planar set where every $k$ points contain a parallelogram.

[Context and attribution](overview.md) · [Internal review and remaining gap](RESEARCH.md)

### Reproduce the quantitative checks

The proofs do not rely on code. Use Python 3.10 or later. The first three
scripts use only the standard library. Each remaining script uses SymPy and should
be run with assertions enabled.

~~~sh
python3 experiments/exponents.py
python3 experiments/cube.py
python3 experiments/shell.py
uv run --with sympy==1.14.0 python experiments/factors.py
uv run --with sympy==1.14.0 python experiments/sextic.py
uv run --with sympy==1.14.0 python experiments/curves.py
~~~

| Check | Expected outcome |
|---|---|
| Exponent audit | All nine incidence exponents are at most 3 before epsilon losses. The three negative controls detect invalid changes. |
| Irreducible sextic | Both polynomial gcds are one, the smooth point has $x$-derivative 209382888 and all three negative controls are caught. |
| Differential test | Determinants $3/10$ and $18657/60746933$ on the parabola and hyperbola grids. The circle has constant radius and both separated controls have zero determinant. |
| Projected 4-cube | All 12,870 eight-point subsets have repeated radii. The largest subset with distinct radii has size 7. This reproduces [sallerk's example](https://www.erdosproblems.com/forum/thread/827#post-9156). |
| Lattice shell | In dimension 6 the script counts 143,237 points in the shell, 13,789 shifts and 4,745,916 possible support points. The translates argument applies with $k=6162$. |
| Comparison curves | On twelve points of $xy=1$, the hyperbola occurs in 30 of the 1,485 comparisons of disjoint chords. Generic and parallel controls are included. |

The shell check counts vectors in $\mathbb Z^6$ by squared norm and
$\sum_{i=1}^6 i x_i\bmod 13$, adding one coordinate at a time. Use residue
one at squared norms 194 through 196. The kernel has squared minimum three,
so the shell has no three collinear points. Take kernel shifts of squared norm
at most 32. For pairs with nonpositive inner product the sum has squared norm
at most 228 and residue one. The support size is strictly below $6162^2/8$.
This illustrates the finite counting argument, without a claim of priority for
this numerical instance.

## Build the PDFs

With Pandoc 3.15 on the executable path, run

~~~sh
uv run --with typst==0.15.2 --with reportlab==5.1.3 --with pypdf==7.4.2 python build_pdf.py
~~~

The script typesets the Markdown sources and writes [the affine paper](output/pdf/metrics.pdf), [the simultaneous path paper](output/pdf/paths.pdf), [the hyperbola note](output/pdf/hyperbola.pdf), [the mixed estimate](output/pdf/filter.pdf), [the exchange note](output/pdf/exchange.pdf), [the reconstruction paper](output/pdf/reconstruction.pdf), [the incidence note](output/pdf/circumradii.pdf) and [the supplement](output/pdf/curves.pdf).

## Authorship and review

OpenAI Codex (GPT-6) and a team of subagents performed the research, drafting,
computations and internal adversarial review at Fahd Afwallah's request.
No independent human review, priority certification or Lean verification
of this note is claimed.
