# Local degrees and two rainbow classes

**Fahd Afwallah · 23 December 2026 · Partial results for Erdős 827**

[Problem](https://www.erdosproblems.com/827) · [Research log](RESEARCH.md) · [Previous results](unique-review.md)

Consider $n$ points in the real plane with no three collinear and
no four concyclic. Let $\alpha$ denote the maximum size of a subset
in which the circumradii of all triangles are pairwise distinct.
Erdős asks for the least $n_k$ that guarantees $\alpha\ge k$.

## Main result

Fix an order. For each point take the degree of its two coordinates
jointly over the field generated over the rationals by any set of
earlier points. A transcendental extension counts as infinite.

| Earlier points used | Required degree |
|---|---|
| At most 8 | Greater than 28 |
| 9 | Greater than 16 |
| 10 | Greater than 8 |

If all tests hold, we can always choose from two colors at each
arrival and keep every color class rainbow, even with arbitrary
two-element lists and any valid history. **Each strict threshold
is optimal**, even for an ordinary partition into two rainbow sets
with all points known. The examples weakening one row satisfy all
the other tests. This is a sharp result about a sufficient condition
for two colors. The unrestricted $n_k$ is still open.

## Reading order

1. [Two colors and sharpness](notes/online.md). The upper bound
   uses only the first section of [single exchange](exchange.md)
   for the geometry of the components. The converse uses the
   exact intersection calculation below, a rational parametrization
   and a sparse hypergraph of four-point blocks.
2. [Short lists](notes/fewer-anchors.md). Keeping the degree
   conditions only up to six, eight or nine earlier points gives
   $\alpha\gg n^{2/5}, n^{3/5}, n^{4/5}$ respectively. On **every**
   input a single pass in any order provides finite lists using
   earlier retained points only, with at most 28 candidates per
   application and no exceptions.
3. [Geometric limitation](notes/many-outputs.md). Six inputs per
   list still allow $\Omega(s^4)$ outputs from $s$ anchors with
   genuine equalities between circumradii and general position
   on all points. The proof uses [the exclusion of circle factors](proper-factors.md#2-circle-components).
4. [Repeated recovery](notes/repeated-recovery.md). In a hypothetical
   family with $\alpha\le n^{1/4+o(1)}$, the same subset of at
   least half the points must give each of its members many
   disjoint supports at four different input sizes. This leaves
   the task of counting how many outputs can also act as inputs
   in these repeated comparisons.

5. [Two disjoint six-input recoveries](notes/twelve.md). This
   isolates a sufficient counting estimate. Write $W$ for the
   number of ordered configurations of twelve points specified
   there. We bound the pinned energy by
   $O(n^{7/2}+n^{7/4}W^{1/4})$. A uniform saving below $n^8$
   for $W$ is missing. The existing estimates here only give
   $W\le n^{8.927061+o(1)}$.

A [separate extension on two incident sides](notes/joint-sides.md)
recovers all but $O_\epsilon(\alpha^{140/47+\epsilon})$ points,
for small fixed $\epsilon>0$, from one sample of size
$O_\epsilon(\alpha(1+\log^+(n/\alpha^{140/47+\epsilon})))$.
Each certificate uniquely recovers one or three points over
the complex numbers. This uses the earlier incidence results.
The two-color theorem and its consequences above are independent
of that argument and of arithmetic uniformity conjectures.

## Reproduction

Run from the root with Python 3.13 and SymPy 1.14.0. Only the
first program needs SymPy.

```sh
python3 -B -O experiments/online.py
python3 -B -O experiments/many_outputs.py
```

[The intersection check](experiments/online.py) verifies the
input triples, the leading coefficients in the eliminated variable,
the degrees 28, 16 and 8, square-freeness and 14, 8 and 6 real roots.
It also checks irreducibility over the rationals for the specialized
examples. The parametrization handles generic degree in the proof.
[The transverse example](experiments/many_outputs.py) verifies
general position, three radii equal to 5 and the exact nonzero
Jacobian $45660/96679$.

The notes received internal adversarial checks. No independent
external verification of the full arguments is claimed.
