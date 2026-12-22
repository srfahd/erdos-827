# Four and five lists in the rainbow circumradius problem

**Fahd Afwallah · 22 December 2026 · Partial results for review**

[Erdős 827](https://erdosproblemaday.com/problem/827) asks for
the least number of points forcing a rainbow subset of size $k$,
assuming no three collinear and no four concyclic. Here a subset
is rainbow if its unordered triangles have pairwise distinct
circumradii. The sharp answer and the general fourth-power
bound remain open.

## What changes at the fifth pivot

For a fixed base $ab$ and a pivot $x$, the entry is $R(xab)$.
Admissible bases are in general position together with the
fixed pivots. Give each pivot a list of $m$ possible values.

* For four pivots there are at most $648m^4$ bases by
  [four-entry finiteness, §1](pivot-signatures.md#1-recovering-a-base-from-four-entries).
  The [four-column construction](notes/four-columns.md) realizes
  all $m^4$ rows on disjoint bases in a single configuration.
  It even keeps the four lists in one consecutive block of
  the global radius order. The lists are chosen in the construction.
* For **any five pivots and any five lists** the
  [five-column theorem](five-columns.md) gives at most
  $m^{39/11+o(1)}$ bases, allowing endpoints anywhere in the
  plane. This saves a factor $m^{5/11-o(1)}$ over using just four
  columns. The key check is the nonvanishing Jacobian in §§1–3.
  Section 4 converts it into bounded multiplicity and uses
  [Sharir and Zahl, Theorem 1.3](https://arxiv.org/pdf/1604.07877#page=5).
* When **two of the five entries are fixed**, even at equal
  radii, [the three remaining lists](notes/three-levels.md) give
  only $O(m^{12/7})$ bases. The argument checks the obstruction
  to the [Solymosi–Zahl estimate](https://www.sciencedirect.com/science/article/abs/pii/S009731652300081X)
  using two complex limits of the circumcenters. This separate
  result is not needed for the rank condition.

## Application and remaining gap

[Rank width](rank-width.md) uses the first two counts to obtain
a sufficient condition for $n_k\le k^{59/15+o(1)}$ within a class
of configurations. Group radii by dyadic multiplicity. For each
sufficiently large class, partition the pivots at the scale
specified in §1. At each pivot separately one can permute the
class. The sum of within-cell rank widths over cells and bases
must be at most $Vn^2 L$, where $L$ is the class size.
For $V=n^{o(1)}$ the displayed conditional threshold follows.
Any fixed power below **$V=n^{5/172}$** still gives an exponent
strictly below four. The proof uses the [existing pinned energy
bound](harmonic-threshold.md) only to control overlapping triangles.
The [variant in §5](rank-width.md#5-a-variant-for-larger-widths)
also uses the [three-pivot endpoint lemma](three-pivot-refinement.md).

For a full set of records, ordinary planar partitioning permits
$V=O(n^{1/2})$. No general bound at the required scale has
been proved. The numerical test below uses signed points of
a rectangular hyperbola. This family already has stronger
bounds via [a different method](close.md).

An independent [parameter degree estimate](notes/parameter-degree.md)
in this repository gives a necessary condition for attaining
the current unrestricted energy exponent. It is not an input
to the list estimates.

## Reproduction

Run from the root of the repository with Python 3.13,
SymPy 1.14.0 and the standard library, or use the following loop.

```sh
for file in four_columns five_columns three_levels rank_width; do
  uv run --no-project --python 3.13 --with sympy==1.14.0 \
    python -B -O "experiments/$file.py" || exit 1
done
```

The checks cover the divided differences, circle determinants,
Jacobian identities, an exact Wronskian example, the pencil and
its two limits, exponent arithmetic and finite rank tests.
They do not certify the universal quantifiers or substitute for
checking the arguments and cited inputs.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these proofs and programs under Fahd Afwallah's direction and
performed internal adversarial reviews. Independent review is
pending.
