# Distinct circumradii in the plane

[**Main note**](output/pdf/circumradii.pdf) · [**Curve supplement**](output/pdf/curves.pdf) · [Problem 827](https://www.erdosproblems.com/827) · [Research log](RESEARCH.md) · [Submission record](SUBMISSION.md)

**Fahd Afwallah · 21 December 2026 · Partial results for external review**

Let $n_k$ be the least size of a planar point set that guarantees a subset of
$k$ points whose triangles have pairwise distinct circumradii. General position
means no three collinear and no four concyclic. The note gives, for every
$\varepsilon>0$ and all sufficiently large $k$,

$$
c\, k^2\frac{\log\log k}{\log k}
\ \le\ n_k\ \le\ C_\varepsilon k^{34/7+\varepsilon}.
$$

The exact threshold remains open. **Priority correction, 21 December 2026.**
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

## Reproduce the checks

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

## Build the PDF

With Pandoc 3.15 on the executable path, run

~~~sh
uv run --with typst==0.15.2 --with reportlab==5.1.3 --with pypdf==7.4.2 python build_pdf.py
~~~

The script typesets the Markdown sources and writes [the note](output/pdf/circumradii.pdf) and [the supplement](output/pdf/curves.pdf).

## Authorship and review

OpenAI Codex (GPT-6) and a team of subagents performed the research, drafting,
computations and internal adversarial review at Fahd Afwallah's request.
No independent human review, priority certification or Lean verification
of this note is claimed.
