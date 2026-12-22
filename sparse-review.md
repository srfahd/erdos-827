# Reconstruction near exponent four and a two-distance theorem

**Fahd Afwallah · 22 December 2026 · Partial results for [Erdős 827](https://erdosproblemaday.com/problem/827)**

Given $n$ points $P$ in the Euclidean plane, no three collinear and
no four concyclic, let $\alpha(P)$ be the largest size of a rainbow
subset, one whose unordered triples have pairwise distinct circumradii.
Erdős asks for the least $n_k$ guaranteeing $\alpha(P)\ge k$.

The general threshold remains open. This supplement does not change
the proposed bound $n_k\le k^{2785/593+o(1)}$ in [vuetra](motion-review.md).
The two theorems below have different hypotheses. There is a specific
obstruction to inferring the second hypothesis from the first conclusion.

## 1. What must happen at exponent four

For every fixed $\epsilon>0$ there exist $\delta,\eta>0$ such that
for all large $k$, if $\alpha(P)<k$ and $n\ge k^{4-\delta}$, then

* a rainbow sample of size at most $k^{2/3+\epsilon}$ generates at
  least $(1-k^{-\eta})n$ of the points by a fixed finite collection
  of rational functions over $\mathbb Q$ of bounded arity, without
  radius data, and
* all those generated points admit a simultaneous realization with
  the same equivalence relation on triangles by circumradius.
  The coordinates are algebraic integers in a common number field.
  Its degree and the absolute logarithmic heights of the coordinates
  are at most $\exp(k^{2/3+\epsilon})$.

Thus it suffices to beat four by a power for this algebraic class,
for any one fixed $\epsilon>0$. The reduction allows different
power savings before and after the transfer. Neither assertion
settles the unrestricted exponent.

**Proof order.** [Trees of equalities](sample-trees.md) give the
sample exponent $1/6+\epsilon$ in terms of $n$. Sections 1–2
use the [center sweep](center-sweep.md) at $b=11/17$,
[the auxiliary partition](many-radii.md) and
[the incidence estimate](incidences.md). They do not use the
fourth-derivative comparison in the earlier submission.
Sections 3–4 compose two circle tests at each step, excluding
spurious complex candidates at the final root. Section 5 is the
second moment argument for sampling. [Small models](small-models.md)
then use uniform sampling in a smaller set, followed by a
determinant argument bounding the joint field degree.

## 2. Two structured distance lists

Suppose there exist two distinct points of the plane, possibly
external to $P$, for which both lists of squared distances to $P$
lie in generalized arithmetic progressions of bounded rank and
polynomial length. The two progressions can have different arbitrary
real steps. Bounded additive doubling of each list suffices by
[Green and Ruzsa, Theorem 1.1](https://arxiv.org/pdf/math/0505198#page=2).

Let $m_R$ count triangles of radius $R$, and $m_{p,R}$ those
containing $p$. Uniformly for fixed parameters we obtain
$$
 \sum_{p,R}m_{p,R}^2\le n^{3+o(1)},\qquad
 \max_R m_R\le n^{1+o(1)},\qquad
 \alpha(P)\gg (n\log n)^{1/3}.
$$
In particular there are at least $n^{2-o(1)}$ distinct radii,
and the restricted threshold is $O(k^3/\log(2k))$.

**Proof order.** [Two pins](two-pins.md) §§1–3 specialize the
distance lists in a field of bounded degree. The points can use
unboundedly many different quadratic extensions. An exceptional
triangle admits reflection of just one vertex across the line of
the two pins. Counting these reflections in §§4 and 6 gives
the energy estimates and, by [the four-point theorem](four-conflicts.md),
the restricted threshold. Section 5 gives a preliminary fixed-radius
bound. The [midpoint proof](pin-multiplicity.md) improves that
bound using two factorizations for a specified reflected vertex.
Both proofs use the [divisor lemma](number-field-angles.md) in
bounded degree and logarithmic height $O(\log n)$, much smaller
than the bounds of §1 above.

## 3. Two limitations

* [The reciprocal examples](harmonic.md) are rainbow sets recoverable
  from random samples of size $\lceil n^\theta\rceil$ for **every** fixed
  $\theta>0$ below one, using maps of bounded arity depending on
  $\theta$. Even one suitable pin can fail to exist. The integer
  examples rule out coefficients up to $2^n$. Section 6 also bounds
  the population of every algebraic curve by a function of its degree
  alone. These examples separate the generic rational-map conclusion
  from the two-distance assumption. They do not have the trees of
  actual radius equalities used to prove that conclusion.
* [A rigid product](rigid-product.md) has 400 points with exactly
  1,517 triangles at one chosen radius. In that class 1,092,217
  unordered disjoint triangle pairs with no shared side length
  give comparisons of Jacobian rank 796. Even after accounting for
  cycle relations, there are 720 extra dependencies. The example
  tests a possible route via [first-order motions](motion-rank.md).
  Its size is fixed, so it leaves asymptotic questions open.

## Reproduction

Run at repository root with Python 3.10 or later. Only the determinant
examples require SymPy. The last program checks the exact inequalities
used in the proof of the 400-point example.

```sh
python3 -B -O experiments/sample_trees.py
uv run --with sympy==1.14.0 python -B -O experiments/small_models.py
python3 -B -O experiments/two_pins.py
python3 -B -O experiments/harmonic.py
python3 -B -O experiments/rigid_product.py
```

The first four programs check finite cases, exponents and identities.
They do not verify the general arguments. In particular, finding a
factor of the limiting determinant does not assert that every root
of the determinant corresponds to a real minimizer.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed these
arguments, wrote the programs and performed adversarial checks under
Fahd Afwallah's direction. No independent human verification is claimed.
