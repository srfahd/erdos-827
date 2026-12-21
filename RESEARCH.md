# Research log · Erdős 827

## Question and status — 21 December 2026

Determine the least integer $n_k$ such that every set of $n_k$ points in the
Euclidean plane, with no three collinear and no four concyclic, has a subset of
size $k$ whose triples have pairwise different circumradii.
The target is the function for general $k$, including both directions of the
threshold. A lower bound alone is partial.

[Catalogue](https://www.erdosproblems.com/827) ·
[Tracker](https://erdosproblemaday.com/problem/827) ·
[Community database](https://github.com/teorth/erdosproblems/blob/7525dcb9f1d9f40a42aee188498dee783cf15984/data/problems.yaml)
(open, no registered formal solution at this snapshot) ·
[Formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/827.lean).

## Selection and prior work

The 20 December tracker snapshot lists 615 open problems, including some
with Lean proofs. After screening graph, sequence and geometry problems,
I chose 827 for the gap between the known bounds and a testable geometric
construction. The [12 December submission](https://erdosproblemaday.com/submission/rpcxqa)
concerns five points on one branch of a parabola. It does not determine the
general threshold.

* [Martínez and Roldán-Pensado](https://arxiv.org/abs/1402.6276)
  obtain a polynomial upper bound, allowing some collinear triples.
* [SamKorsky, 16 June 2026](https://www.erdosproblems.com/forum/thread/827#post-7019)
  forces a repeated radius by projecting a lifted grid with few differences.
  This gives a lower bound of $k^2$ times
  $\exp(-4\sqrt{(\log 2)\log k}-O(\log\log k))$.
  The projection and parallelogram obstruction are from this post.

## Working hypothesis

Replace the entire difference set by the sums of a putative Sidon subset
with a short symmetric set of shifts. A lifted box has too many boundary
points. Use a ball instead, retain shifts with nonpositive inner product,
and remove collinear triples by taking a thin spherical shell in a
well-separated lattice. Target $n_k\gg k^2\log\log k/\log k$.

Next step: prove the simultaneous size and separation estimates, test
small cases, check prior work and try to improve both directions.
