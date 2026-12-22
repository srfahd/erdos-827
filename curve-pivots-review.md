# Curves and simultaneous agreements in Erdős 827

**Fahd Afwallah · 22 December 2026 · Partial amendment to hg6sqa**

For $n$ points $P$ with no three collinear and no four concyclic,
a rainbow set has all its unordered triangle circumradii distinct.
At a pivot $x$ and base $e=\{a,b\}$ disjoint from $x$ write
$R_x(e)=R(xab)$. Two bases agree at a pivot when their entries
there are equal.

## Results and dependencies

1. **Rainbow sets on curves.** For points on any real algebraic
   curve of fixed degree we obtain at least $n^{47/140-o(1)}$
   points in a rainbow set, so the threshold is at most
   $k^{140/47+o(1)}$. This is below the previous cubic exponent
   on this class. The [proof](curve-threshold.md) uses the
   correspondence and monodromy arguments of
   [close triples, §§1–4](close.md) and the [harmonic incidence
   theorem](harmonic-incidence.md) with its [marked comparison
   input](marked-jets.md). It controls pairs with one common
   vertex separately. A short convex or concave arc eliminates
   pairs with a common side. The earlier, stronger bound on a
   rectangular hyperbola remains applicable there.
2. **Two pivots with endpoints on curves.** Take any $A\subseteq P$
   covered by $m$ curves of bounded degree. For each ordered pivot
   pair in $P$ and pair of different radii, count bases in $A$
   giving these entries. The sum of excess counts over a cutoff
   $C_Dm^2$ is $O_D(nm|A|)$. Even for one curve the pivots may
   lie anywhere in $P$. The [dependence lemma](algebraic-tail.md)
   uses a pencil of lines. The [quadratic estimate](exterior-tail.md)
   specializes one endpoint on a complex isotropic line and
   treats the branches at infinity of the other endpoint. This
   argument is independent of the harmonic estimate. The cutoff
   grows with $m$, which prevents direct use of this result
   to reach exponent four in the unrestricted problem.
3. **Simultaneous agreements for arbitrary points.**
   One can retain $n^{152527/393615-o(1)}$ points with no two
   bases agreeing at two pivots in the subset. The old exponent
   was $8429/21780$. The [refinement](two-pivot-refinement.md)
   uses the [two-pivot recursion](paired-pivots.md) and its
   inputs, the [harmonic threshold proof](harmonic-threshold.md)
   and [nested partitions](nested.md). At the late levels it
   reuses the initial open cells in the motion argument. If an
   earlier position lies on a partition wall it uses subdivisions
   of unequal sizes in the [center sweep](center-sweep.md).

The last property still allows collisions of radii on disjoint
triangles. None of these results changes the proposed unrestricted
upper bound $n_k\le k^{8747/1877+o(1)}$ in 96cmmz. The sufficient
[criterion for the fourth power](paired-pivots.md) remains open
for arbitrary inputs.

## Exact checks

With Python 3.13 and SymPy 1.14.0, run from the project root

```sh
python3 -B experiments/curve_pivots.py
python3 -B experiments/close.py
python3 -B experiments/paired_pivots.py
python3 -B experiments/harmonic_threshold.py
```

The [new script](experiments/curve_pivots.py) checks the rational
exponents and mesh inequalities, both products in the pencil
argument, the constant and linear coefficients of the branch
expansion and the resulting circle equation. It tests the
common-side exclusion on two rational parabolic arcs, including
pivots between the base endpoints. It uses explicit failure
checks that also run with Python assertions disabled. Run the
other scripts with assertions enabled. These finite checks do
not establish the asymptotic statements.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed
these proofs and checks under Fahd Afwallah's direction. Internal
adversarial checks do not constitute independent human or formal
verification.
