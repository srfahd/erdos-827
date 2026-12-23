# Radii under addition and multiplication

**Fahd Afwallah · 23 December 2026 · Partial results for review**

[Erdős 827](https://erdosproblemaday.com/problem/827) asks for
the least number of points forcing $k$ points with distinct
circumradii on all their unordered triples. We work with $n$
points in the real Euclidean plane, no three collinear and no
four concyclic. Below a record is a triangle with one of its
vertices marked as pivot. Its other two vertices form its base.
The sharp threshold remains open.

## A short route through the new proofs

Start with any finite positive list $A$ capturing $u n^3$ records.
For either operation, uniformly over nonempty finite positive $B$,
$$
     \min\{|A+B|,\ |AB|\}
          \ \ge\ n^{23/36-o(1)}u^{53/36}|B|^{1/2}.             \tag{1}
$$
Differences and quotients are included by allowing negative
translates in the additive version and using inverse sets in
the multiplicative one. With $A$ all realized radii and $B=A$,
(1) gives at least $n^{41/36-o(1)}$ sums and as many products
by the two-circle rule alone. Using the
[earlier radius bound](harmonic-threshold.md) in this project,
the exponent becomes $1.1753585\ldots$.

1. [Products](products.md) needs only two published results,
   the planar polynomial partition theorem and the three-parameter
   incidence bound of Sharir and Zahl. At a fixed pivot pair
   the sine rule expresses the ratio test by a quartic in two
   slopes. The counting step measures gaps in the larger list
   $AB$, averaging over all multipliers. It avoids any regular
   spacing assumption on the radii.
2. [Sums](sums.md) uses the same gaps. A complex fiber through
   the shared base vertex rules out repeated curve components.
   The two assertions have separate geometric proofs.
3. [Multiplicative groups](cosets.md) handles sparser classes
   by a different argument. For each base prescribe a coset of
   any multiplicative group of rank at most $r$. The number of
   records in their prescribed cosets is at most
   $e^{O(1+r)} n^{8/3}$. The core lemma bounds the number of
   pivots common to three disjoint bases by a unit equation and
   the possible orders of poles on a plane curve.

## How this bears on the fourth power

Suppose the radii of multiplicity at least $n^{5/3}$ are covered
by $s$ finite positive lists, each of multiplicative doubling
$|AA|/|A|\le K$. There is an absolute $C$ such that
$$
     \sum_R m_R^2\ll (1+sK^C)n^{14/3},\qquad
     \alpha(P)\gg (1+sK^C)^{-1/5}n^{4/15}.
$$
Here $m_R$ counts triangles and $\alpha$ is the maximum rainbow
size. See [the group proof, §§4–5](cosets.md). Only selection
uses the previous harmonic bound on five-point conflicts.
When $s,K=n^{o(1)}$ the conditional threshold exponent is $15/4$.
For general inputs, failure of a power gain at the critical
energy $n^{19/4}$ forces a dyadic class on which every such
cover satisfies $sK^C\ge n^{1/12-o(1)}$. This is a restriction
on possible obstructions. We have no proof of the required cover
for arbitrary inputs. A large product set is compatible with a
much smaller list of single radii.

## Additional results in this revision

* [The previous three-pivot package](triples-review.md) gives
  the joint multiplicity tail, its consequences for pairs and
  the first abstract model. It is included here because its
  separate form submission reached the intake limit.
* [The grid model](notes/grid-colors.md) satisfies the
  numerical agreement test for every subfamily of ordered
  quadruples and every partition of the endpoints, with
  agreement summed over all pivots. It attains the current
  energy and rainbow exponents **as a coloring**. This gives
  no construction in the real plane.
* [Rotated vectors](notes/rotated.md) records the vector
  from each pivot to the circumcenter, with an arbitrary
  common rotation per base. Its pinned energy is at most
  $n^{18/5+o(1)}$. The [two-pivot phase](notes/relative-phase.md)
  and [three-vector lists](notes/vector-lists.md) notes give
  separate estimates retaining angular data. Removing those
  data is an open step.

## Reproduction

From the repository root, with uv installed, run

```sh
for file in products rotated grid_colors three_exceptions row_masses block_colors; do
  uv run --no-project --python 3.13 --with sympy==1.14.0 python -B -O "experiments/$file.py" || exit 1
done
```

[Products and sums](experiments/products.py) checks identities,
pole signs, dimension and exponent calculations, and finite
gap counts on rational examples. [Vectors](experiments/rotated.py)
checks the formulas and exceptional cases including one corrected
Laurent expansion. [Grid](experiments/grid_colors.py) checks the
symbolic identities and margins in the probability estimates.
The final three programs are described in the
[earlier guide](triples-review.md). These are checks on parts
of the proofs. No finite computation is used to infer an
asymptotic exponent.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed the proofs, searched for related work, wrote the programs, ran exact checks and performed adversarial reviews. Fahd Afwallah directed the research. No independent human verification is claimed.
