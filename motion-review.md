# Fourth derivatives, repeated radii and first-order motions

**Fahd Afwallah · 22 December 2026 · Partial results for [Erdős 827](https://erdosproblemaday.com/problem/827)**

Given $n$ points in the real Euclidean plane, no three collinear
and no four concyclic, let $\alpha$ be the maximum size of a subset
with all its circumradii distinct. The threshold $n_k$ is the least
$n$ guaranteeing $\alpha\ge k$. We propose
$$
             n_k\le k^{2785/593+o(1)},\qquad 2785/593=4.69645868\ldots
$$
The order of $n_k$ remains open. This improves the exponent
$395/84$ in the [earlier proposal](four-threshold.md) by
$295/49812$ if all geometric arguments survive review.

## Suggested review order

1. **General bound.** [The seven-mark proof](seven-jet-threshold.md)
   explains the full application. At a terminal list of $T^5$ curves,
   use separate partitions for pairs, triples and four-element subsets.
   A recursive count with 49 marked points per block ends at seven
   common points. The resulting incidence powers in dimension eight
   are $168/437$ and $416/437$. Sections 3–5 explain the transfer to
   energy and selection, including the inputs from the earlier
   [comparison loci](incidences.md) and [motion argument](nested.md).
2. **Main new input.** [The fourth-jet proof](fourth-jets.md)
   yields cuts of cost $O_\epsilon(N^{6/5+\epsilon})$ leaving at most
   six meetings for pieces of distinct bounded-degree curves. This
   uses the compactness, linearization and Laurent arguments of
   [seven-meetings.md](seven-meetings.md) and the scale transition of
   [five-meetings.md](five-meetings.md). We do not obtain four as
   the maximum here. The application still uses
   [four-meetings.md](four-meetings.md) for a coarser labeling.
3. **Independent rank estimate.** [The motion bound](motion-rank.md),
   §§1–3, gives a short proof using only the two energies of the input
   and matrix scaling. If $\alpha\le n^{1/4+o(1)}$, the corollary
   in §4 forces a subset carrying half the energy with very few
   independent infinitesimal motions preserving ties on disjoint
   triples. The exponent for the nullity is $15/68$ using only the
   earlier [center sweep](center-sweep.md) and its inputs, or
   $413/2228$ using the general bound above.
4. **Exact example.** [Rigidity of the projected cubes](cube-motion.md)
   proves local rigidity up to affine projections for binary cubes
   in every dimension $d\ge4$. For comparisons of a triangle and
   its translate, general position alone suffices. The exact
   seven-cube projection from the [finite example](cubes67.md)
   has nullity 16. The verified value [of the Sidon number](orbit/README.md)
   and the local deformation claim have separate proofs.

## Three additional results

* [Rational reconstruction](radius-field.md) gives field generation
  from $n^{1/8+o(1)}$ points and the chosen squared radii in a
  hypothetical obstruction at four. It uses $n^{1/4+o(1)}$ points
  without the list. This concerns exact field membership. The
  smaller exponent for motions above bounds transcendence degree.
* [A common side length](matched-sides.md) bounds five-point ties
  with a shared length by $O_\epsilon(n^{13/4+\epsilon})$, using
  the Sharir–Zahl estimate. Ties with no shared length remain.
* [Rational denominators](denominator.md) proves a restricted result
  for rational points with sufficiently large private contributions
  from primes congruent to three modulo four. No absolute height
  bound is imposed.

## Reproduction

Run at the repository root with Python 3.10+ and SymPy 1.14.0.
Only the weights script needs SymPy.

```sh
python3 -B -O experiments/four_threshold.py
python3 -B -O experiments/seven_jet_threshold.py
python3 -B -O experiments/radius_field.py
python3 -B -O experiments/cubes67.py
python3 -B -O experiments/cube_motion.py
python3 -B -O experiments/denominator.py
uv run --with sympy==1.14.0 python -B -O experiments/jet_weights.py
```

The programs verify identities, exponent comparisons, examples
and finite rank certificates. They do not verify the compactness,
cutting or incidence proofs. No external verdict is claimed.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these results, wrote the programs and performed internal adversarial
reviews. Fahd Afwallah directed the research.
