# Repeated circumradii and a harmonic-number incidence estimate

**Fahd Afwallah · 22 December 2026 · Partial result for external review**

[Erdős 827](https://erdosproblemaday.com/problem/827) asks for
the least $n_k$ such that every set of $n_k$ points in the real
plane, with no three collinear and no four concyclic, has $k$
points whose unordered triples have pairwise distinct circumradii.
Such a subset is called rainbow. For the same general position
condition [831](https://erdosproblemaday.com/problem/831) asks
for the minimum number $h(n)$ of distinct circumradii for $n$
points.

We propose
$$
          n_k\le k^{8747/1877+o(1)},\qquad
          h(n)\ge n^{9385/8747-o(1)} .
$$
These are unconditional in the choice of point set. The proofs
await external review. The proposed upper exponent for 827 goes
from $2785/593=4.69645868\ldots$ in [vuetra](motion-review.md)
to $8747/1877=4.66009589\ldots$. The sharp order remains open,
and even an upper exponent below four is still missing. The proof
is independent of the finite binary cube calculation.

## How to read the proof

Start with [the statement and calculation](harmonic-threshold.md).
There are two routes. For a first check read §§1–2, 5 and 4 in
that order. Use the single planar partition of §5 throughout §2.
It yields $968/207=4.67632850\ldots$ and needs no partition of
motions. For the stronger bound use §§1–4 with the position and
motion estimates of [nested.md §§2–5](nested.md). In both routes
the bound on occupied pairs of parts per pivot and radius uses
only the geometric argument in [center-sweep.md §2](center-sweep.md).

Both routes use three new inputs.

1. [Proper factors](proper-factors.md) handles reducible comparisons
   and sextics of reduced degree. It interpolates at the four
   complex anchor coordinates. The two possible patterns of zeros
   imply an equal length or a pair of equiradial triangles sharing
   a side. These comparisons have a separate count.
2. [The incidence theorem](harmonic-incidence.md) uses the dimension
   of a universal family of curves. For dimension at most $s$ and
   $H_j=1+1/2+\cdots+1/j$ the proposed bound for $r$ points and
   $w$ distinct curves is
   $$
       (2+r+w)^{o(1)}\left(w+\sum_{j=1}^s
                         r^{1/H_j}w^{1-1/(jH_j)}\right).
   $$
   See the theorem for the degree and irreducibility assumptions.
   Consecutive derivative orders give the harmonic numbers. In
   dimension eight the relevant term is $r^{280/761}w^{726/761}$.
3. [Comparison of derivatives at shared marks](marked-jets.md)
   supplies the label count at every fixed order. The finite
   ordered set of abscissae encodes common reference points, even
   if two branches have very different individual parameters. One
   color handles all the partition polynomials along a path. This
   step uses the real closed field, linearization and normal limit
   arguments of [seven-meetings.md §§1, 3–4](seven-meetings.md)
   and the sign method of its §5. It does not use a seven-meeting
   bound as a black box.

## A separate constraint at four

[Eliminating a vertex in the rank bound](star-rank.md) studies
what a failure to improve on four would require. For every
$\epsilon>0$ there are $\delta,\eta>0$ such that if every rainbow
subset has size at most $n^{1/4+\delta}$, then the coordinates
of all but $n^{1-\eta}$ points have joint transcendence degree
at most $n^{1/8+\epsilon}$ for large $n$. The same bound holds
for the dimension of infinitesimal motions preserving disjoint
radius equalities on the whole configuration, projected onto
the retained points. Four triangles through a common vertex
allow elimination of its two velocity coordinates and the common
radius derivative in one linear combination. This result is
independent of the new incidence estimate. It remains open here
whether this rank bound implies the arithmetic hypotheses of
[the two-distance theorem](two-pins.md).

## Reproduction

Run from the root of this revision with Python 3.10 or later.
The middle command uses [uv](https://docs.astral.sh/uv/) to
provide SymPy. The two other scripts use the standard library
and local modules.

```sh
python3 -B -O experiments/harmonic_threshold.py
uv run --no-project --with sympy==1.14.0 python -B -O experiments/proper_factors.py
python3 -B -O experiments/star_rank.py
```

* [Arithmetic and colors](experiments/harmonic_threshold.py)
  checks 676,700 center and mark pairs, 32,738 sign and
  multiplicity choices, 2,295 induction parameters and the
  exact exponents in both routes.
* [Proper factors](experiments/proper_factors.py) tests six
  configurations and all 1,485 pairings into two bases
  on a twelve-point hyperbola, with 240 ordered divisibility
  hits. The example factorizations use rational coefficients.
* [Star elimination](experiments/star_rank.py) tests every
  four-element selection among seven unit triangles through one
  vertex. It verifies general position of all 18 points including
  a disjoint reference triangle. It checks cancellation, support
  and membership in the span of disjoint comparisons.

All checks use exact arithmetic and work with assertions disabled.
They cover finite identities and examples. The proofs of compactness,
the incidence bound and the asymptotic statements are mathematical
arguments in the linked notes.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these proofs, searched for related work, wrote the programs,
ran the checks and performed adversarial reviews under Fahd
Afwallah's direction. No independent human verification is claimed.
