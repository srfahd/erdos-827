# Repeated circumradii from two, three and four pivots

**Fahd Afwallah · 22 December 2026 · Partial result for [Erdős 827](https://erdosproblemaday.com/problem/827)**

Take $n$ points, no three collinear and no four concyclic.
Look at the table with rows indexed by points $x$ and columns
by unordered pairs $e=\{a,b\}$. An entry is $R(xab)$ if
$x\notin e$, and is left blank otherwise. We compare columns
on rows where both are defined. A rainbow subset is one whose
**unordered triangles** all have distinct radii.

## Claims for review

1. **A sufficient condition for $n_k=O(k^4)$.** Choose two
   distinct rows. For each ordered pair of different radii,
   retain up to $U$ columns with those entries. Write $B$ for
   the number of excess columns summed over all ordered row
   pairs. If $U$ is bounded and $B=O(n^3)$, there is a rainbow
   subset of size $\Omega(n^{1/4})$. There is also a quantitative
   version for arbitrary $U$. The proof by nearby pivots and
   differences of ranks is in [§§1–2](paired-pivots.md).
   It uses planar point partitioning and does not depend on
   the earlier incidence estimates. On a rectangular hyperbola
   $U=4$ always works, and three can fail badly, as shown in
   [§7](paired-pivots.md#7-a-sharp-test-of-the-two-pivot-condition).

2. **An unconditional selection theorem.** Restrict points,
   rows and bases to the same subset. One can retain at least
   $n^{8429/21780-o(1)}$ points with no two columns agreeing
   on more than one row. The [proof in §§3–6](paired-pivots.md#3-a-partition-for-two-simultaneous-entries)
   iterates separate partitions of the endpoint and pivot
   planes. It uses the [center sweep](center-sweep.md),
   [factor classification](proper-factors.md),
   [hyperbola count](four-conflicts.md) and
   [harmonic incidence theorem](harmonic-incidence.md),
   which in turn uses [shared marks](marked-jets.md).
   The terminal count and the treatment of cuts on real
   algebraic walls are useful places to scrutinize.

3. **Three fixed rows.** For every choice of rows, let $k(r)$
   be the number of columns with a given vector $r$ of entries.
   We obtain $\sum k(r)^2\le n^{24/11+o(1)}$, hence at least
   $n^{20/11-o(1)}$ vectors. [The proof](three-pivot-refinement.md)
   uses a polynomial on each possible endpoint and a second
   incidence count. Section 2 restricts high multiplicity via
   the two lines of tangent directions in isotropic coordinates.
   [The first count](pivot-signatures.md) gives a shorter
   route to exponent $20/9$ for the sum of squares.

4. **Four fixed rows.** A prescribed vector allows at most
   648 columns. With three rows the maximum can grow linearly
   in $n$, even for different entries, though also prescribing
   base length restores bounded multiplicity. See
   [§§1 and 5](pivot-signatures.md). These assertions use
   neither the incidence theorem nor the selection result.

## What remains open

The first criterion concerns the full input. Applying it on the
subset in claim 2 would yield an exponent only
$8429/(4\cdot21780)$ for the rainbow size. In particular these
claims do not improve the [previous unrestricted threshold](harmonic-threshold.md)
or give a solution to the general problem. All theorems are
proposed for external review. No priority claim is intended.

## Reproduction

The programs require only standard Python 3. They test finite
statements and exponent arithmetic. The asymptotic proofs are
in the linked manuscripts.

```sh
python3 -B -O experiments/paired_pivots.py
python3 -B -O experiments/pivot_signatures.py
```

The [first program](experiments/paired_pivots.py) checks the
recursion with fractions, the four weighted costs, and the
hyperbola threshold by evaluating squared diameters directly
from determinants. It finds 87,360 excess columns on 32 points
at $U=3$ and none at four. The [second program](experiments/pivot_signatures.py)
computes a Taylor expansion with rational coefficients and
checks the four nonzero residues used to obtain arbitrarily
many bases with the same three radii.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these proofs and checks under Fahd Afwallah's direction. The
internal adversarial checks were performed by AI agents. No
independent human verification is claimed.
