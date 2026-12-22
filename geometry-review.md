# Distinct circumradii at the fourth-power threshold

**Fahd Afwallah · 22 December 2026 · Partial results for [Erdős 827](https://erdosproblemaday.com/problem/827)**

Let $P$ be $n$ points in the real plane with no three collinear and
no four concyclic. Let $\alpha(P)$ be the largest size of a subset
in which the circumradii of all unordered triples are distinct.
The question asks for the least $n_k$ that forces $\alpha(P)\ge k$.

**The unrestricted threshold remains open.** We can now isolate a
specific obstruction to getting an exponent below four. We have
not excluded it. The proposed general exponent $395/84$ of the
[earlier submission](https://github.com/srfahd/erdos-827/blob/96661b8cdcef0a53c96d3331d44a99c1550048ce/four-threshold.md)
is unchanged. The main reduction here can be read independently
of that submission.

## Main argument

1. [Sweeping the centers](center-sweep.md). For each vertex and
   radius, rotate the center around the vertex. Each other point
   has two contact times. The depths of the intervals spanned by
   these times in each block can be bounded by disk and half-plane
   splits. If every disk splits $O(1)$ blocks of a balanced partition
   into $\lceil n^{11/17}\rceil$ blocks, we obtain an upper threshold
   of $k^{85/23+o(1)}$. The estimate allows specified exceptions.
2. [What a failure at four forces](many-radii.md). If
   $\alpha(P)\le n^{1/4+o(1)}$, for **any** subpolynomial list of
   such balanced partitions at least $n^{3/4-o(1)}$ radii each
   support at least $n^{7/4-\delta}$ triangles simultaneously
   satisfying three restrictions, for fixed $0<\delta<7/68$.
   The restrictions concern minimum degree, distinct block pairs
   at every vertex, and many geometric splits. Section 3 gives
   the quantitative gain if this can be excluded.
3. [Why a uniform argument fails](convex-obstruction.md). In
   strictly convex position three matchings force at least
   $\Omega(n^{4b/3})$ occupied block pairs at some pivot and
   radius for every balanced partition into order $n^b$ blocks,
   $1/2<b<3/4$. The exponent is sharp for three prescribed
   matchings. This is an obstruction to the method, with too few
   prescribed triangles to refute the conjectured improvement.

The first two notes use the [weighted comparison estimate](incidences.md)
in §3, based on [Sharir–Zahl, Theorem 1.3](https://arxiv.org/pdf/1604.07877#page=5).
Only the optional parameter $37/59$ in the sweep uses
[four-threshold.md](four-threshold.md). The convex construction
has no incidence dependency.

## Independently checkable results

* [Four-point conflicts](four-conflicts.md), Theorem 1. In every
  configuration, $\Omega((n\log n)^{1/3})$ vertices can be retained
  while removing all equal-radius pairs sharing a side. This leaves
  the conflicts with one or zero common vertices. The proof uses
  opposite pairs on rectangular hyperbolas and the independence
  theorem of Duke, Lefmann and Rödl. This is the shortest standalone
  unconditional claim.
* [Arbitrary directions in thin packets](packet-velocities.md).
  With $J\asymp n^{2/3}$ marker points in general position and
  sufficiently thin packets of size $O(n/J)$, the result gives a
  rainbow transversal of size $\Omega(n^{4/15})$. Directions are
  arbitrary. The tolerances can depend on all marker and direction
  data. The proof tests two different vertices by differentiation.
* [Several number fields](number-field-angles.md), §7. After one
  similarity suppose the coordinates at each point are algebraic
  integers of logarithmic height at most $H\ge2$ in one of $L$
  listed real number fields. Let $D_2$ bound the compositum degree
  for two fields. If $L\exp(CD_2H/\log(2H))\le n^{1/3-\varepsilon}$
  for a sufficiently large absolute $C$ and fixed $\varepsilon>0$,
  then $\alpha(P)\gg_\varepsilon (n\log n)^{1/3}$. The final
  selection uses Theorem 2 of the four-point note.

## Reproduction

From the repository root with Python and [uv](https://docs.astral.sh/uv/)
installed, run

```sh
uv run --with sympy==1.14.0 python -O experiments/center_checks.py
uv run --with sympy==1.14.0 python -O experiments/chord_checks.py
```

The [center checks](experiments/center_checks.py) cover 12,288
exact sweeps on a rational construction scaled to integers, the
two-pivot determinant at a right angle, all three matching
linearizations and the main exponent balances.
The [chord checks](experiments/chord_checks.py) include both nonreal
images of a cubic generator, a symbolic factorization and 52,416
shared-side tests in general position on a grid.
The programs check identities and finite examples. None verifies
the analytic or asymptotic arguments. See the [research log](RESEARCH.md)
for attempts, review scope and the remaining task.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed and
internally reviewed these arguments and programs at Fahd Afwallah's
request. External mathematical review is pending.
