# Two radius equalities on six anchors

**Fahd Afwallah · 23 December 2026 · Partial results for Erdős 827**

[Problem](https://erdosproblemaday.com/problem/827) · [Research log](RESEARCH.md) · [Earlier review guide](online-review.md)

Let $\alpha(P)$ be the largest size of a subset with all
triangle circumradii distinct, on $n$ real plane points with
no three collinear and no four concyclic. The inverse threshold
$n_k$ is the least input size guaranteeing $\alpha\ge k$.

## What remains open

Take six distinct anchors $a,c,b,d,h,i$. Count them in $S(P)$
if at some other input point $x$ we have
$$
                 R(xab)=R(xcd)\ne R(xah)=R(xci).
$$
All four triangles must be nonright. The two comparison equations
must define absolutely irreducible sextics meeting transversely at
$x$. Count the ordered anchors just once, independently of the
number of witnesses. Write $E'$ for the sum of squares of the
numbers of triangles at each pivot and radius.

Our [six-input estimate](notes/linked-pairs.md) gives
$$
          E'\le C_\epsilon n^{5257/1452+\epsilon}
                           + C n^{3/2}\sqrt{S(P)} .
$$
A bound $S(P)=O(n^{9/2-\delta})$ for $0<\delta<94/363$
would give $n_k=O(k^{20/(5+2\delta)})$. The direct estimate is
only $S(P)\lesssim n^{4.927061}$, allowing subpower losses.
We have no proof of the required saving. The project's current
unrestricted upper bound remains
[$k^{8747/1877+o(1)}$](harmonic-threshold.md), subject to review.

The two comparisons share the anchors $a,c$ on opposite bases.
This makes each comparison usable in four different pairs of
anchor positions. If all four positions select its direction
as most frequent, the four edges form a monochromatic rectangle.
Fixing the two neighbors at one corner constrains that corner's
partner by the two-circle rule. Fixing the partner instead
constrains the opposite edge by a line in the plane of gradients.
The two bounds together let us charge the remaining comparisons
to transverse pairs. Section 5 allows arbitrary separate groups
at every pivot and anchor pair, with a cost for the number of groups.

## Two routes for checking the proofs

1. **Unrestricted reduction.** Read [gradient lines §§1–2](notes/gradient-lines.md)
   and the point-line estimate of §5, then [the six-input proof](notes/linked-pairs.md).
   The facts needed are the exact partition of graphs with
   bounded fibers, the sum of squared maximum populations on
   gradient lines, and the ordinary point-line estimate. The
   main incidence input is [harmonic incidence](harmonic-incidence.md).
   The cubic moment of gradient lines is separate. For the
   older [twelve-point count](notes/twelve.md), the
   [pivot tail estimate](notes/pivot-tail.md) gives powers
   $8.852622$ on the whole input and $8.813695$ on some half,
   rounded to six decimals. The contribution with any tangency has powers
   $8.237745$ and $8.198819$ respectively by
   [gradient lines §§4–7](notes/gradient-lines.md).
2. **Six earlier points.** The [degree theorem](notes/six-anchors.md)
   uses elementary incidence counts, projective intersections and
   the [proper factor classification](proper-factors.md).
   If a point's two coordinates have degree greater than 18
   over the field of any at most six earlier points in some
   order, at every position, then $\alpha\gg n^{2/5}$.
   This lowers the previous cutoff of 28. For an arbitrary
   input a single pass keeps $O(\alpha^{5/2})$ points and
   lists each skipped point among at most 18 candidates from
   at most six earlier retained points. A real intersection
   can have degree exactly 18, even with algebraically independent
   anchors. The example establishes the degree of the local test.
   Optimality of the rainbow exponent or its hypothesis is open.

## Reproducibility

From the repository root with Python 3.13 and SymPy 1.14.0
run the following commands. The first two use just the standard
library. The checks remain active with optimization enabled.

```sh
python3 -B -O experiments/pivot_tail.py
python3 -B -O experiments/gradient_lines.py
python3 -B -O experiments/linked_pairs.py
python3 -B -O experiments/six_anchors.py
```

The first program checks the incidence ranges and exponents.
The second constructs eight collinear gradients on one list
in a set of 17 rational points. The third checks a transverse
example with both squared diameters rational. The fourth
certifies a different example by a resultant, reduction modulo
11 and a real root bracket. Its degree-18 residual polynomial
has four real roots. The asymptotic arguments are mathematical
proofs for review, independent of numerical extrapolation.

OpenAI Codex and its agents developed the proofs, searched for
related work, performed adversarial checks and ran the code
under Fahd Afwallah's direction. External verification is pending.
