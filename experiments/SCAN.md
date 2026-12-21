# Searching for repeated radii

Use the repository root as the working directory. None of the discovery
programs are premises of the [two theorems](../hyperbola.md).

## Proof checks

~~~sh
python3 -B experiments/witnesses.py
python3 -B experiments/common.py
python3 -B experiments/nine.py
~~~

Python 3.10+ suffices. The programs use exact arithmetic for all tests
and convert to floating point only for a few printed diagnostics. The
first checks the list of seven centres and the Jacobian on the free
columns. The second checks a different eleven-label family including
the motion of every coordinate. The third enumerates classes of triples
up to a possibly incomplete reduction by relabelling. The reduction
never merges inequivalent families. An extension of a deleted family
has its relabelled counterpart among the extensions of the retained one.

## Searching from patterns

~~~sh
python3 -B experiments/discover.py --seed 1207381 --trials 300
~~~

This is a numerical rerun starting with just the incidence lists for
$k=6,\ldots,11$ and the moving construction. It ignores the stored
coordinates. Solve the differences of quadratic scores from Gaussian
initial vectors, taking Newton steps perpendicular to the current
vector and normalizing after each step. For eight labels the search
also asks for $013=025$ to make the step square. The proof does not
use that extra equality. For the moving example the auxiliary triple
is included, and the output is scaled to score one. Different runs or
platforms may select different roots. To certify a new root, round a
candidate to rationals and repeat the inverse, separation, covering
and contraction checks, including the last-column check for the
moving construction. The centres printed in the paper are sufficient
without reproducing any random search.

## Earlier integer search on GPU and CPU

The three C++17 programs have both CPU and CUDA implementations.
The small run is a quick regression test. The full run is much larger,
especially on CPU. The script builds in a temporary directory, deletes
that directory on exit, and checks the outputs byte for byte.

~~~sh
bash experiments/scan.sh
bash experiments/scan.sh cuda small
bash experiments/scan.sh cuda full
~~~

The GPU run used a RunPod NVIDIA GeForce RTX 4090, CUDA 12.4.131,
and compilation with nvcc -O3 -std=c++17 -arch=sm_89. Set CUDA_ARCH
to adjust the target. The CPU test uses c++ -O3 -std=c++17 -x c++.
For the small search both platforms gave exactly 137 seeds at
$M=18$ and 61 rows after extending with two labels at $M=20$.
Both extension implementations give the same small output.

A row contains distinct integer labels. Reject any zero four-sum with
multiplicity at most two per label. In the first step, take the label
of largest absolute value positive by simultaneous negation.
For every six of the seven labels require an equal-score pair of
triples whose union has size five. The program precomputes extensions
of each four-set as bit masks. It then considers the
$\binom{128}{6}=5,423,611,200$ prefixes in the range from $-64$ to
$63$ and tests positive completions up to 64 by mask intersections.
This is the count of potential prefixes, including early exits.

Subsequent rows append one label or an increasing pair to a previously
retained row. The range for new labels is $[-M,M]$. Each $k$-subset of
the extended labels must contain a pair of different triples with
equal $Q$, allowing both five- and six-label supports. Each step is
conditional on the previous filters. The search makes no completeness
claim for arbitrary real roots or for patterns omitted by earlier
filters. A label set can occur in multiple orders.

| Labels | Input labels | $k$ | $M$ | Recorded rows |
|---:|---:|---:|---:|---:|
| 7 | — | 6 | 64 | 24,412 |
| 8 | 7 | 6 | 128 | 0 |
| 9 | 7 | 7 | 64 | 5,169 |
| 10 | 9 | 7 | 128 | 9 |
| 11 | 9 | 8 | 64 | 12,905 |
| 12 | 11 | 8 | 64 | 2,979 |
| 13 | 11 | 9 | 48 | 232,062 |

The [compressed rows](data) are the original final outputs. An early
version reserved 80 equal-score pairs per candidate. It retained
overflows for later checks. We discarded those results and reran
with space for 512. The final runs reported zero overflows. Integer
scores are compared in full even when hash buckets coincide.

Two small-run rows lift to actual configurations. The nine-label row
requires closing equality classes under transitivity. For a negative
control the nine ten-label rows coincide up to order and reflection.
They pass the score filter but the independent lift criterion fails.

~~~sh
uv run --with sympy==1.14.0 python -B experiments/lift.py -9 -4 0 1 5 6 10
uv run --with sympy==1.14.0 python -B experiments/lift.py --transitive --k 7 -10 -8 -3 -1 4 6 11 -15 18
# Expected exit status 1 for the negative control
uv run --with sympy==1.14.0 python -B experiments/lift.py --transitive --k 7 -31 -23 -7 1 17 25 41 -55 -47 49
~~~

The GPU found integer candidates. The stronger final constructions
came from solving for real labels with chosen incidence patterns.
Their verification requires the analytic argument in the paper.
