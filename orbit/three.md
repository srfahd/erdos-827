# Three layers of the six-cube

**Fahd Afwallah · 22 December 2026 · Computer-assisted proof for review**

Let $Q_j=\{0,1\}^j$ with addition in $\mathbb Z^j$.
A Sidon set has distinct unordered pair sums including doubles.
Let $L=\{(0,0),(1,0),(0,1)\}$. Let $n_k$ be the threshold
in [Erdős 827](https://erdosproblemaday.com/problem/827).

**Theorem.** The maximum size of a Sidon subset of $Q_6\times L$
is 31. An explicit integer projection of its 192 vertices has no
three collinear and no four concyclic, with maximum rainbow size 31.
In particular
$$
          n_{32}\ge193,\qquad
          n_{10m+2}\ge64m+1\quad(m\ge3).
$$
We also obtain $f(8)\le41$ for the full binary eight-cube. The
maximum in the full eight-cube and the general threshold remain open.

## 1. Why three layers matter

Write $S_i\subseteq Q_6$ for the sets in the three layers.
They may overlap after forgetting the layer. Since $L$ is Sidon,
the last two coordinates of any sum determine the unordered layer
pair. Thus we need exactly the following conditions.

* Every $S_i$ is Sidon.
* The nonzero ordered difference sets of the $S_i$ are pairwise
  disjoint. Indeed, $a+b=a'+b'$ in a fixed pair of distinct
  layers is equivalent to $a-a'=b'-b$.

In any pair of layers we have precisely the two-slice problem in
[the seven-cube proof](README.md). Hence $|S_i|+|S_j|\le24$
by $f(7)=24$, the sole result covered by
[review ame9zv](https://erdosproblemaday.com/submission/ame9zv).
Taking all three inequalities gives only 36. We must test whether a
second layer, after consuming some differences, leaves enough room
for the third.

For any $m\ge3$ distinct layer labels, even if they are not Sidon,
the two conditions are still necessary. Hence any three of the
layers are bounded by the maximum for $Q_6\times L$. Sorting the
layers in decreasing size, the third and every subsequent one
has size at most one third of that maximum rounded down.
Thus there are at most $31+10(m-3)=10m+1$ points. Taking the four
labels in $Q_2$ proves $f(8)\le41$. Taking $m$ distinct unit vectors
and using the generic projection of [the cube note §4](../cubes67.md)
proves the general finite bound above. This improves the weighted
bound of that note for $3\le m\le6$, for instance $n_{42}\ge257$.

## 2. Exhaustive exclusion

By heredity restrict to total 32. Let the three sizes in decreasing
order be $t,b,c$. For each $t\ge\lceil 32/3\rceil$ try every integer
$$
     \left\lceil\frac{32-t}{2}\right\rceil\le b\le\min(t,24-t),
      \qquad c=32-t-b .
$$
No cap on a layer weight is used. Size 16 for a single layer
is excluded in [the earlier computation](../cubes67.md) and
the present search also aborts if its first-layer tree reaches 16.

[The verifier](three.cpp) uses Proof A of [the seven-cube
supplement](README.md) to enumerate one representative of each
first-layer orbit, starting with the same 94 four-point prefixes.
The proof of coverage there is independent of the target cardinality.
The only change in the first-layer recursion is its minimum size.
Coordinate permutations and complements are applied simultaneously
to all three layers. The linear part is a signed permutation, so
the compatibility of *all* layers is preserved. No canonical form
is imposed on the second or third layer.

For a first layer $S$ form a graph on all 64 vertices. An edge
is present if its difference, up to sign, does not occur inside
$S$. As in Proof A the digits of a binary vector read in base
three encode all pair sums without carries. Hence differences
are compared by the absolute difference of two codes, since an
equality of differences is an equality of sums after rearrangement.
Search the graph for a Sidon clique of size $b$. The greedy coloring
and fourth-vertex exclusions are precisely those of Proof A.
There is one essential change at the last vertex. Every possible
completion must now be tried, so recursion continues until the
remaining need is zero.

For each complete second layer save the adjacency masks. Remove
every directed edge whose difference up to sign occurs in this
second layer. Restart the same Sidon clique search at size $c$
on **all 64 vertices**, without carrying over the second layer's
vertex restrictions. This is exactly the joint condition in §1.
Restore all adjacency masks before backtracking. Thus every compatible
third layer is considered for each possible second layer.

From the project root, using Clang or GCC with C++17 and 64-bit
`unsigned long long`, run

```sh
c++ -O3 -std=c++17 orbit/three.cpp -o /tmp/three
/tmp/three 32
python3 -B orbit/three.py
```

The C++ exit status is 1 for a witness, 2 for invalid arguments and
0 after exhaustion. Alternatively run `/tmp/three 32 i 6` for each
integer $i=0,\ldots,5$. For each size separately the zero-based
representative counter modulo 6 selects a worker. The counters
depend only on the common first-layer traversal. All six workers
must finish with status zero and the exclusion line to give the
same proof. The orbit totals repeat on each worker while the
search counts must be summed.

Both the single run and all six workers completed for 32.
[Logs](runs/three/) include the unpartitioned output

```text
size 11 orbits 781287
triple 11 11 10 searches 781287
size 12 orbits 599634
triple 12 10 10 searches 599634
triple 12 11 9 searches 599634
triple 12 12 8 searches 599634
size 13 orbits 194832
triple 13 10 9 searches 194832
triple 13 11 8 searches 194832
size 14 orbits 20943
triple 14 9 9 searches 20943
triple 14 10 8 searches 20943
size 15 orbits 479
triple 15 9 8 searches 479
excluded 32, shard 0/1
```

For 31, worker 1 of 6 found the witness given below. The other
workers were stopped since the direct check suffices for existence.

## 3. Positive certificate and planar realization

[The check](three.py) uses the binary digits of $0,\ldots,191$,
least significant first. These give exactly the three layers.
The first six projection columns are those in
[the earlier examples](../cubes67.md). The last two translate
the copies by $(-12647,-86257)$ and $(57503,-94057)$.

The selected vertices in each copy are

```text
0 1 2 12 23 29 43 47 48 54 59
7 9 18 26 29 35 44 49 52 58
6 17 24 31 36 40 43 45 55 58
```

The Python program compares all 496 binary vector sums including
doubles by adding the coordinate tuples directly. For every projected
triangle take the least-index vertex as origin and write $u,v$ for
the other two translated vertices. The program checks that the
determinant is nonzero and solves $2u\cdot c=|u|^2$,
$2v\cdot c=|v|^2$ using integers over a common denominator.
It compares the reduced centers separately for each origin. A
concyclic quadruple would give a repeated center at its least
vertex. The 1,161,280 triangles pass these tests. The selected
triangles have 4,495 distinct reduced values of $|c|^2$.

Any larger subset has a sum collision with four distinct points,
since doubles in a binary cube have unique representations.
The projection preserves this equality and the projected points
are in general position. The resulting parallelogram has two
triangles exchanged by a half-turn, hence equal circumradii.
This proves the assertion for the displayed projection.

OpenAI Codex (GPT-6) and its subagents developed the proof and
computations under Fahd Afwallah's direction. No separate human
review or priority claim is implied.
