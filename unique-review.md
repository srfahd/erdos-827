# Unique pivot recovery and a sharp bound in the reverse direction

**Fahd Afwallah · 23 December 2026 · Partial results for Erdős 827**

[Problem](https://erdosproblemaday.com/problem/827) · [Earlier finite lists](fiber-review.md) · [Research log](RESEARCH.md)

For a set $P$ of $n$ real plane points with no three collinear
and no four concyclic let $\alpha$ be its maximum rainbow size.
A subset is rainbow if all its unordered triangles have pairwise
distinct circumradii. The problem asks for the least $n_k$
guaranteeing $\alpha\ge k$.

## What changes

* For two distinct real pivots, count the bases $ab$ with each
  ordered pair of circumradii $(R(xab),R(yab))$. The sum of
  squares of the counts is $O(n^{8/3})$, including equal entries.
  $\Omega(n^{4/3})$ signatures occur. The estimate
  holds for every input in general position.
* More than $Cn^{19/7}$ base comparisons $R(Xab)=R(Ycd)$
  at the same two real pivots uniquely determine those pivots.
  The equations after clearing have no other complex solution.
  Five comparisons on 20 distinct inputs suffice.
* In the reverse direction, prescribe pairs of pivots and find
  the two unknown bases, allowing nonzero unequal squared lengths.
  If the pivot data have no cover of total degree at most 216
  by one plane equation on each side, there are at most **two**
  pairs of unordered bases. The bound is attained even in real general position.

**Global consequence.** Three comparisons on at most 15 distinct
sample points suffice to recover each point apart from
$O(\alpha^3)$ exceptions, using the same sample of size
$O(\alpha(1+\log^+(n/\alpha^3)))$. At $\alpha\le n^{1/4}$ the
exceptional count is $O(n^{3/4})$. A sample of just $O(\alpha)$
points recovers at least $n/8$ points when $n>C\alpha^3$.
To obtain $n_k\ll k^3$ one must still prove that bound on
the class of sets reconstructed from a sample of size $O(k)$.
This work leaves the unconditional threshold open.

## Suggested order of review

The two directions can be reviewed independently.

1. [Two-pivot energy](notes/two-pivot-energy.md) is the central
   estimate. Its §1 uses a pencil of circles through the pivots.
   For real pivots §3 uses the exceptional polynomial of
   [the second derivative proof](notes/two-pivot-jets.md), §§2–5.
   In particular check the two orders of the parameters in the
   resultant argument. The mixed case enlarges the degree
   cutoff only for a fixed polynomial, independently of the
   number of supporting curves.
2. [Moving zeros after inversion](notes/one-pivot-components.md)
   excludes local additive structure on every pair of eligible
   curves. [Radius lists](notes/pivot-lists.md) uses this to
   count the levels when just one pivot changes. Its proof
   uses only §§1–2 of the moving zero argument and the
   popular-curve theorem of Raz, Sharir and de Zeeuw.
   [Unequal size bounds](notes/unbalanced-pivot.md) also give
   single-pivot energy $O_D((mn)^{5/4})$ for sets of sizes $m,n$
   on two such curves.
3. [Reconstruction outside a small set](notes/global-pivots.md)
   derives the global consequence. Its proof uses the earlier
   [hyperbola energy estimate](close.md#5-a-stronger-estimate-on-the-rectangular-hyperbola).
   It uses the two-pivot bound with the same unknown point
   on both sides when many triangles share a vertex.
4. For the reverse problem start with [two bases](notes/two-bases.md).
   The [circle factorization and trace](notes/angle-cycles.md)
   force sign changes of the offsets. Two exceptional surfaces
   require separate length calculations. For sharpness see the
   [real construction](notes/two-options.md).
5. [Short certificates](notes/short-cuts.md) strengthen the
   previous lists for almost every tie under the same small
   rainbow assumption. [Joint recovery](notes/joint-fields.md)
   uses those certificates to control extensions over the free
   coordinates in the two stages of the marked comparison argument.
   It has the additional hypotheses stated there.

## Reproducible checks

Run from the repository root with Python 3.13 and SymPy 1.14.0.
These commands use uv to select the interpreter.

~~~sh
uv run --no-project --python 3.13 python -B -O experiments/two_pivot_jets.py
uv run --no-project --python 3.13 --with sympy==1.14.0 python -B -O experiments/two_bases.py
uv run --no-project --python 3.13 python -B -O experiments/pivot_powers.py
~~~

The [derivative certificate](experiments/two_pivot_jets.py)
is part of the proof. It must give degrees 6 and 28 after
removing the two pole factors from the determinant, and monic
gcd 1 modulo 1009. The [symbolic checks](experiments/two_bases.py)
test the exceptional equations and a ten-point rational seed for
the inverse function theorem. The [power checks](experiments/pivot_powers.py)
verify exponent margins and 91 bases with identical entries
at opposite pivots on a rectangular hyperbola. The latter two
programs are consistency checks only.

**Disclosure.** Developed by OpenAI Codex (GPT-6) and its agents
under Fahd Afwallah's direction. External review is pending.
