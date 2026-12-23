# Finite choices for both sides of a circumradius comparison

**Fahd Afwallah · 23 December 2026 · Partial supplement to zx9z83**

This supplement concerns [Erdős 827](https://erdosproblemaday.com/problem/827).
The previous [motion estimate](marked-review.md) controlled
derivatives of the equalities. Here we study the number of
actual solutions of local equation systems. This is separate
from the infinitesimal estimate. All results below are independent
of the arithmetic input U5.

## Start with the global statement

Let $\alpha$ be the largest size of a subset with all triangle
circumradii different, and let $E$ sum the squares of the
multiplicities of the radii. General position rules out three
on a line and four on a circle. For all sufficiently large $n$,
suppose $\alpha\le n^{1/4+1/10000}$.

[Recovery in both directions](notes/all-fibers.md) keeps
$E-O(n^{4.748})$ ordered pairs of disjoint equal-radius triangles
out of $E\gg n^{4.7495}$ ordered equalities. For **each** retained
pair choose one pivot in each triangle. Write $e,f$ for their
opposite sides. All nine choices have both properties below.

* Leave the two pivots unknown. The comparisons using those
  same pivots, with the participating opposite sides prescribed,
  permit at most $1296$ pivot pairs.
* Leave the four endpoints of $e,f$ unknown. Using the fixed
  pivot pairs for all the comparisons on these same bases
  permits at most $10^8$ ordered tuples of endpoints with
  nonzero unequal squared lengths.

The lists include complex alternatives. Each actual tuple also
has $\gg n^{0.748}$ certificates on disjoint sets of 16 other
points. In each certificate it is an isolated solution of four
or eight equations. These are local assertions. The number of
possible joint realizations and the sharp threshold remain open.

## Inputs and counterexamples

1. [Two unknown pivots](notes/one-mark-fiber.md). A curve
   of solutions would force a sparse graph between endpoints.
   A centrally symmetric construction shows why a quadratic
   number of comparisons can be insufficient.
2. [Two unknown bases](notes/two-mark-fiber.md). Infinitely
   many alternatives with unequal lengths force every pivot
   pair to meet one of two bounded-degree plane curves. This
   uses a zero of a moving factor and then the critical value
   at $-1$ of $-4t/(t-1)^2$. The [version with complex
   pivots](notes/complex-pivots.md) replaces the conjugation
   step by two simple zeros of a discriminant. It gives total
   covering degree at most $1296$. The global application
   needs the [curve threshold](curve-threshold.md).
3. [The ellipse obstruction](notes/ellipse-obstruction.md).
   Infinitely many solutions are possible even if all interpoint
   distances differ and the prescribed ties are the only ones.
   Two ellipses give a one-parameter family of rank seven.
4. [Certificates in the marked groups](notes/marked-certificates.md)
   gives stronger packing in the particular groups used in the
   motion proof and bounds the size of one common sample for
   those groups. It uses no numerical labels.

## Checks

From the repository root, with Python 3.13 and SymPy 1.14.0, run

```sh
python3 -B -O experiments/paired_recovery.py
python3 -B -O experiments/marked_fibers.py
```

The first program checks central symmetry, the symbolic identities
and the numerical margins. The second checks general position,
distances, radii and ranks four, seven and eight. The 56-point
ellipse example has 1540 distinct distances and exactly the
26 specified ties on 27720 triangles. The computations check
examples and identities. The estimates for arbitrarily large
inputs require the proofs.

OpenAI Codex (GPT-6) and its agents developed and internally
reviewed the arguments under Fahd Afwallah's direction. External
review is pending.
